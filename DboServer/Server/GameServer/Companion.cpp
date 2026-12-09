#include "stdafx.h"
#include "Companion.h"
#include "GameServer.h"
#include "CPlayer.h"
#include "SummonPet.h"
#include "item.h"
#include "ObjectManager.h"
#include "BuffManager.h"
#include "Buff.h"
#include "World.h"
#include "Party.h"
#include "battle.h"
#include "TableContainerManager.h"
#include "SystemEffectTable.h"
#include "UseItemTable.h"
#include "ItemTable.h"
#include "SkillTable.h"
#include "NPCTable.h"
#include "NtlResultCode.h"
#include "NtlPacketGU.h"
#include <map>
#include <vector>

// Everything fails closed: Enabled=0 (default), a missing table row, a forbidden world, another pet already summoned or a
// failed spawn all leave the item untouched and the cooldown unstarted.
namespace companion
{
	namespace
	{
		struct State
		{
			int pet;                    // index in Cfg().aPet
			HOBJECT summonHandle;       // caster handle stored on the companion buffs
			DWORD expireTick;
			DWORD nextPulseTick;
		};

		std::map<CHARACTERID, State> g_state;   // one companion per character (one summon pet per player anyway)
		bool g_petOk[MAX_PETS] = {};             // per pet: all rows validated against the loaded tables

		void Refuse(CPlayer* p, const WCHAR* text)
		{
			if (!p || !text) return;
			CNtlPacket packet(sizeof(sGU_SYSTEM_DISPLAY_TEXT));
			sGU_SYSTEM_DISPLAY_TEXT* res = (sGU_SYSTEM_DISPLAY_TEXT*)packet.GetPacketData();
			res->wOpCode = GU_SYSTEM_DISPLAY_TEXT;
			res->wMessageLengthInUnicode = (WORD)wcslen(text);
			res->byDisplayType = SERVER_TEXT_SYSTEM;
			NTL_SAFE_WCSCPY(res->awchMessage, text);
			packet.SetPacketLen(sizeof(sGU_SYSTEM_DISPLAY_TEXT));
			p->SendPacket(&packet);
		}

		sSKILL_TBLDAT* SkillRow(TBLIDX id)
		{
			CSkillTable* t = g_pTableContainer ? g_pTableContainer->GetSkillTable() : NULL;
			return t ? (sSKILL_TBLDAT*)t->FindData(id) : NULL;
		}

		bool WorldAllowed(CPlayer* p)
		{
			CWorld* w = p ? p->GetCurWorld() : NULL;
			if (!w) return false;
			if (p->IsPvpZone() || p->GetPcIsFreeBattle()) return false;
			return WorldRuleAllowed(Cfg(), (int)w->GetRuleType());
		}

		// Removes the companion buffs that hCaster left on target (hCaster INVALID = any companion caster).
		void RemoveBuffsFrom(CCharacter* target, HOBJECT hCaster)
		{
			if (!target || !target->GetBuffManager()) return;
			const Config& c = Cfg();
			for (unsigned int i = 0; i < c.petCount; ++i)
			{
				for (unsigned int b = 0; b < c.aPet[i].buffCount; ++b)
				{
					CBuff* buff = target->GetBuffManager()->FindBuff((TBLIDX)c.aPet[i].aBuff[b], (BYTE)DBO_OBJECT_SOURCE_SKILL);
					if (!buff) continue;
					bool remove = hCaster != INVALID_HOBJECT && buff->GetCasterHandle() == hCaster;
					if (hCaster == INVALID_HOBJECT)
					{
						CSummonPet* caster = g_pObjectManager->GetSummonPet(buff->GetCasterHandle());
						remove = caster == NULL || PetOfSource(c, (unsigned int)caster->GetSourceTblidx()) >= 0;
					}
					if (remove)
						target->GetBuffManager()->RemoveBuff(buff->GetBuffIndex(), buff->GetBuffType(), CBuff::BUFF_REMOVAL_REASON_ETC);
				}
			}
		}

		// The companion only buffs its owner and the owner's party, so those are the ones to clean.
		void RemoveCompanionBuffs(CPlayer* owner, HOBJECT hCaster)
		{
			if (!owner || hCaster == INVALID_HOBJECT) return;
			RemoveBuffsFrom(owner, hCaster);
			CParty* party = owner->GetPartyID() != INVALID_PARTYID ? owner->GetParty() : NULL;
			if (!party) return;
			for (BYTE i = 0; i < party->GetPartyMemberCount() && i < NTL_MAX_MEMBER_IN_PARTY; ++i)
			{
				CPlayer* m = g_pObjectManager->GetPC(party->GetMemberInfo(i).hHandle);
				if (m && m != owner)
					RemoveBuffsFrom(m, hCaster);
			}
		}

		void DespawnCompanion(CPlayer* p, const char* why, const WCHAR* playerText)
		{
			HOBJECT hCaster = INVALID_HOBJECT;
			std::map<CHARACTERID, State>::iterator state = g_state.find(p->GetCharID());
			if (state != g_state.end()) hCaster = state->second.summonHandle;
			if (CSummonPet* pet = p->GetSummonPet())
			{
				if (PetOfSource(Cfg(), (unsigned int)pet->GetSourceTblidx()) >= 0)
				{
					hCaster = pet->GetID();
					pet->Despawn(true);
				}
			}
			RemoveCompanionBuffs(p, hCaster);
			g_state.erase(p->GetCharID());
			ERR_LOG(LOG_USER, "[COMPANION] char %u companion despawned: %s", p->GetCharID(), why);
			if (playerText) Refuse(p, playerText);
		}

		// Registers one buff skill (its first effect) on target when the target does not have it yet. Same RegisterBuff path as
		// the native bless buffs; the buff keeps the skill row as its source, so the client shows it in the buff bar.
		void ApplyBuff(CSummonPet* pet, CCharacter* target, TBLIDX skillId)
		{
			if (!target || !target->IsInitialized() || target->IsFainting() || !target->GetBuffManager()) return;
			if (target->IsPC() && !WorldAllowed(static_cast<CPlayer*>(target))) return;
			if (target->GetBuffManager()->FindBuff(skillId, (BYTE)DBO_OBJECT_SOURCE_SKILL)) return;
			sSKILL_TBLDAT* skill = SkillRow(skillId);
			CSystemEffectTable* effects = g_pTableContainer ? g_pTableContainer->GetSystemEffectTable() : NULL;
			if (!skill || !effects || skill->dwKeepTimeInMilliSecs == 0) return;
			eSYSTEM_EFFECT_CODE codes[NTL_MAX_EFFECT_IN_SKILL];
			sDBO_BUFF_PARAMETER params[NTL_MAX_EFFECT_IN_SKILL];
			memset(params, 0, sizeof(params));
			for (int e = 0; e < NTL_MAX_EFFECT_IN_SKILL; ++e) codes[e] = INVALID_SYSTEM_EFFECT_CODE;
			codes[0] = effects->GetEffectCodeWithTblidx(skill->skill_Effect[0]);
			if (codes[0] == INVALID_SYSTEM_EFFECT_CODE) return;
			if (codes[0] == ACTIVE_HEAL_OVER_TIME)
			{
				params[0].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_HOT;
				params[0].buffParameter.fParameter = HotPerTick((float)skill->aSkill_Effect_Value[0], (int)target->GetMaxLP());
			}
			else
			{
				params[0].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DEFAULT;
				params[0].buffParameter.fParameter = (float)skill->aSkill_Effect_Value[0];
			}
			DWORD keep = skill->dwKeepTimeInMilliSecs;
			target->GetBuffManager()->RegisterBuff(keep, codes, params, pet->GetID(), BUFF_TYPE_BLESS, skill);
		}

		void Pulse(CPlayer* owner, CSummonPet* pet, const Pet& def)
		{
			std::vector<CPlayer*> targets;
			targets.push_back(owner);
			CParty* party = owner->GetPartyID() != INVALID_PARTYID ? owner->GetParty() : NULL;
			if (Cfg().bBuffParty && def.bBuffParty && party)
			{
				for (BYTE i = 0; i < party->GetPartyMemberCount() && i < NTL_MAX_MEMBER_IN_PARTY; ++i)
				{
					CPlayer* m = g_pObjectManager->GetPC(party->GetMemberInfo(i).hHandle);
					if (!m || m == owner || !m->IsInitialized() || m->GetWorldID() != owner->GetWorldID()) continue;
					if (!pet->IsInRange(m, Cfg().fBuffRange)) continue;
					targets.push_back(m);
				}
			}
			for (size_t t = 0; t < targets.size(); ++t)
				for (unsigned int b = 0; b < def.buffCount; ++b)
					ApplyBuff(pet, targets[t], (TBLIDX)def.aBuff[b]);
		}

		const Pet* LivePet(CCharacter* a)
		{
			if (!a || !a->IsSummonPet()) return NULL;
			const int idx = PetOfSource(Cfg(), (unsigned int)static_cast<CSummonPet*>(a)->GetSourceTblidx());
			return idx >= 0 ? &Cfg().aPet[idx] : NULL;
		}
	}

	bool ValidateAgainstActiveTables()
	{
		g_state.clear();
		for (unsigned int i = 0; i < MAX_PETS; ++i) g_petOk[i] = false;
		Config& c = Cfg();
		if (!c.bEnabled)
			return true;
		if (!g_pTableContainer || !g_pTableContainer->GetItemTable() || !g_pTableContainer->GetUseItemTable()
			|| !g_pTableContainer->GetSkillTable() || !g_pTableContainer->GetNpcTable() || !g_pTableContainer->GetSystemEffectTable())
		{
			c.bEnabled = false;
			ERR_LOG(LOG_GENERAL, "[COMPANION] tables unavailable: companions disabled");
			return false;
		}
		unsigned int ok = 0;
		for (unsigned int i = 0; i < c.petCount; ++i)
		{
			const Pet& def = c.aPet[i];
			sITEM_TBLDAT* item = (sITEM_TBLDAT*)g_pTableContainer->GetItemTable()->FindData(def.item);
			sUSE_ITEM_TBLDAT* use = item ? (sUSE_ITEM_TBLDAT*)g_pTableContainer->GetUseItemTable()->FindData(item->Use_Item_Tblidx) : NULL;
			sNPC_TBLDAT* npc = (sNPC_TBLDAT*)g_pTableContainer->GetNpcTable()->FindData(def.npc);
			sSKILL_TBLDAT* summon = SkillRow(def.summonSkill);
			bool good = item && use && npc && summon && use->dwCoolTimeInMilliSecs > 0 && use->dwCool_Time_Bit_Flag != 0;
			// the summon skill must be ACTIVE_SUMMON of this NPC
			good = good && g_pTableContainer->GetSystemEffectTable()->GetEffectCodeWithTblidx(summon->skill_Effect[0]) == ACTIVE_SUMMON
				&& (TBLIDX)summon->aSkill_Effect_Value[0] == (TBLIDX)def.npc;
			for (unsigned int b = 0; good && b < def.buffCount; ++b)
			{
				sSKILL_TBLDAT* buff = SkillRow(def.aBuff[b]);
				good = buff && buff->dwKeepTimeInMilliSecs > 0
					&& g_pTableContainer->GetSystemEffectTable()->GetEffectCodeWithTblidx(buff->skill_Effect[0]) != INVALID_SYSTEM_EFFECT_CODE;
			}
			g_petOk[i] = good;
			if (good) ++ok;
			else ERR_LOG(LOG_GENERAL, "[COMPANION] Pet%u (item %u): rows missing or invalid in the loaded tables, disabled", i + 1, def.item);
		}
		ERR_LOG(LOG_GENERAL, "[COMPANION] enabled, pets valid %u/%u, lifetime %us, pulse %us, rules 0x%X, party %d",
			ok, c.petCount, c.dwLifetimeSeconds, c.dwPulseSeconds, c.dwAllowedRuleMask, c.bBuffParty ? 1 : 0);
		return true;
	}

	bool TryUse(CPlayer* p, CItem* pItem, sITEM_TBLDAT* pItemTbldat, sUSE_ITEM_TBLDAT* use, WORD& rw)
	{
		if (!p || !pItem || !pItemTbldat || Cfg().petCount == 0) return false;
		const int idx = PetOfItem(Cfg(), (unsigned int)pItemTbldat->tblidx);
		if (idx < 0) return false;
		const Pet& def = Cfg().aPet[idx];

		rw = GAME_ITEM_CANT_USE_NOW;
		if (!use || !Cfg().bEnabled || !g_petOk[idx]) return true;
		if (!p->IsInitialized() || p->IsFainting() || !WorldAllowed(p))
		{
			Refuse(p, L"Your companion cannot be summoned here.");
			return true;
		}
		// another companion replaces the active one (only reachable once the item cooldown is over)
		if (CSummonPet* current = p->GetSummonPet())
			if (PetOfSource(Cfg(), (unsigned int)current->GetSourceTblidx()) >= 0)
				DespawnCompanion(p, "replaced by another companion", NULL);
		if (p->GetCurrentPetId() != INVALID_HOBJECT)
		{
			Refuse(p, L"You already have a pet summoned.");
			return true;
		}

		sNPC_TBLDAT* npc = (sNPC_TBLDAT*)g_pTableContainer->GetNpcTable()->FindData((TBLIDX)def.npc);
		if (!npc) return true;
		CSummonPet* pet = (CSummonPet*)g_pObjectManager->CreateCharacter(OBJTYPE_SUMMON_PET);
		if (!pet) { rw = GAME_FAIL; return true; }
		if (!pet->CreateDataAndSpawn(p->GetID(), (TBLIDX)def.summonSkill, npc, p->GetWorldID(), p->GetCurLoc(), p->GetCurDir()))
		{
			g_pObjectManager->DestroyCharacter(pet);
			rw = GAME_FAIL;
			return true;
		}
		pet->Spawn(p);

		CGameServer* app = (CGameServer*)g_pApp;
		const DWORD now = app->GetCurTickCount();
		State st;
		st.pet = idx;
		st.summonHandle = pet->GetID();
		st.expireTick = now + Cfg().dwLifetimeSeconds * 1000;
		st.nextPulseTick = now;   // first buffs on the next tick
		g_state[p->GetCharID()] = st;

		// the item is NOT consumed; only the item cooldown of its use row starts
		const DWORD cooldownMs = CooldownMs(Cfg(), use->dwCoolTimeInMilliSecs);
		p->BeginItemCooldown(use->dwCool_Time_Bit_Flag, cooldownMs, cooldownMs);

		// the client starts its cooldown display on the item action (no skill results: nothing else happens)
		{
			CNtlPacket packet(sizeof(sGU_CHAR_ACTION_ITEM));
			sGU_CHAR_ACTION_ITEM* res = (sGU_CHAR_ACTION_ITEM*)packet.GetPacketData();
			res->wOpCode = GU_CHAR_ACTION_ITEM;
			res->handle = p->GetID();
			res->wResultCode = GAME_SUCCESS;
			res->dwLpEpEventId = g_pObjectManager->AcquireLpEpEventID();
			res->itemTblidx = pItemTbldat->tblidx;
			res->bySkillResultCount = 0;
			packet.SetPacketLen(sizeof(sGU_CHAR_ACTION_ITEM));
			p->SendPacket(&packet);
		}
		rw = GAME_SUCCESS;
		ERR_LOG(LOG_USER, "[COMPANION] char %u summoned Pet%d (item %u, npc %u), lifetime %us", p->GetCharID(), idx + 1,
			(unsigned)pItemTbldat->tblidx, (unsigned)npc->tblidx, Cfg().dwLifetimeSeconds);
		return true;
	}

	void OnPlayerTick(CPlayer* p)
	{
		if (!p || g_state.empty()) return;
		std::map<CHARACTERID, State>::iterator it = g_state.find(p->GetCharID());
		if (it == g_state.end()) return;
		State& st = it->second;
		const Pet& def = Cfg().aPet[st.pet];
		CSummonPet* pet = p->GetSummonPet();
		const bool petPresent = pet && (unsigned int)pet->GetSourceTblidx() == def.summonSkill;
		if (!petPresent || !p->IsInitialized())
		{
			// death, logout, teleport or a replaced pet already despawned it: just forget the state
			RemoveCompanionBuffs(p, st.summonHandle);
			g_state.erase(it);
			return;
		}
		if (pet->GetWorldID() != p->GetWorldID())
		{
			DespawnCompanion(p, "owner changed world", L"Your companion could not follow you.");
			return;
		}
		if (pet->GetID() != st.summonHandle)
		{
			RemoveCompanionBuffs(p, st.summonHandle);
			st.summonHandle = pet->GetID();
		}
		if (!Cfg().bEnabled)
		{
			DespawnCompanion(p, "disabled", NULL);
			return;
		}
		CGameServer* app = (CGameServer*)g_pApp;
		const DWORD now = app->GetCurTickCount();
		if (TickReached(now, st.expireTick))
		{
			DespawnCompanion(p, "lifetime ended", L"Your companion has left. You can summon it again when the cooldown ends.");
			return;
		}
		if (p->IsFainting() || !WorldAllowed(p))
		{
			DespawnCompanion(p, "owner fainted or world rule", L"Your companion cannot stay here and has left.");
			return;
		}
		// assist: the native pet only joins on a new attack; join the running fight too
		if (p->GetAttackProgress() && pet->GetAttackTarget() == INVALID_HOBJECT)
		{
			CCharacter* target = g_pObjectManager->GetChar(p->GetTargetHandle());
			const bool valid = target && target->IsInitialized() && !target->IsPC() && !target->IsFainting()
				&& p->GetCurWorld() && target->GetCurWorld() == p->GetCurWorld() && p->GetCurWorld()->CanDoBattle(pet, target);
			if (AssistWanted(pet->GetToggleAttack(), true, true, valid))
				pet->SetAttackTarget(target->GetID());
		}
		if (!TickReached(now, st.nextPulseTick)) return;
		st.nextPulseTick = now + Cfg().dwPulseSeconds * 1000;
		Pulse(p, pet, def);
	}

	void OnPlayerLeave(CPlayer* p)
	{
		if (!p) return;
		// a player that logs out inside a refused world keeps no companion buff from someone else
		if (Cfg().petCount > 0 && !WorldAllowed(p))
			RemoveBuffsFrom(p, INVALID_HOBJECT);
		if (g_state.empty()) return;
		std::map<CHARACTERID, State>::iterator it = g_state.find(p->GetCharID());
		if (it == g_state.end()) return;
		RemoveCompanionBuffs(p, it->second.summonHandle);
		g_state.erase(it);
	}

	bool IsCompanionAttacker(CCharacter* a)
	{
		return Cfg().petCount > 0 && LivePet(a) != NULL;
	}

	float CapPetHit(CCharacter* a, CCharacter* v, float dmg)
	{
		const Pet* def = v && Cfg().petCount > 0 ? LivePet(a) : NULL;
		if (!def) return dmg;
		if (v->IsPC()) return 0.0f;   // a companion never hurts players
		CPlayer* owner = static_cast<CSummonPet*>(a)->GetOwner();
		const float ref = (owner && owner->IsInitialized()) ? CalcMeleeDamage(owner, v) : 0.0f;
		return CapHit(dmg, ref, def->damageCapPercent);
	}

	float PetSkillScale(CCharacter* a, CCharacter* v, float total)
	{
		const Pet* def = v && total > 0.0f && Cfg().petCount > 0 ? LivePet(a) : NULL;
		if (!def) return 1.0f;
		if (v->IsPC()) return 0.0f;
		CPlayer* owner = static_cast<CSummonPet*>(a)->GetOwner();
		const float ref = (owner && owner->IsInitialized()) ? CalcMeleeDamage(owner, v) : 0.0f;
		return CapScale(total, CapHit(total, ref, SkillCapPercent(def->damageCapPercent)));
	}
}
