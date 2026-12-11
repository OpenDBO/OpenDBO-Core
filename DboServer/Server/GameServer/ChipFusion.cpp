#include "stdafx.h"
// Chip Fusion at the scouter merchants. Rules: DboShared/NtlShared2/ChipFusionPolicy.h, settings: [CHIP_FUSION] in the ini.
// UG_CHIP_FUSION_REQ -> validate the player, the NPC and the three chips, roll on the server, consume the chips and the zeni,
// create the new chip on success (normal item / zeni packets and queries) -> GU_CHIP_FUSION_RES.
#include "NtlPacketGU.h"
#include "NtlPacketUG.h"
#include "NtlResultCode.h"
#include "GameServer.h"
#include "NtlRandom.h"
#include "CPlayer.h"
#include "Npc.h"
#include "ItemManager.h"
#include "item.h"
#include "ObjectManager.h"
#include "ChipFusionPolicy.h"
#include "NtlMovement.h"
#include "TableContainerManager.h"

using namespace chip_fusion_policy;

namespace
{
void SendChipFusionResult(CPlayer* pPlayer, WORD wResult, BYTE byReason, TBLIDX resultTblidx = INVALID_TBLIDX, BYTE byDestroyed = 0, DWORD dwCost = 0)
{
	CNtlPacket packet(sizeof(sGU_CHIP_FUSION_RES));
	sGU_CHIP_FUSION_RES* res = (sGU_CHIP_FUSION_RES*)packet.GetPacketData();
	res->wOpCode = GU_CHIP_FUSION_RES;
	res->wResultCode = wResult;
	res->byReason = byReason;
	res->resultTblidx = resultTblidx;
	res->byDestroyed = byDestroyed;
	res->dwCost = dwCost;
	packet.SetPacketLen(sizeof(sGU_CHIP_FUSION_RES));
	pPlayer->SendPacket(&packet);
}

bool IsChipFusionNpc(CNpc* pNpc)
{
	if (!pNpc || !pNpc->GetTbldat())
		return false;
	const BYTE byJob = pNpc->GetTbldat()->byJob;
	return byJob == NPC_JOB_SCOUTER_MERCHANT || byJob == NPC_JOB_SPECIAL_SCOUTER_MERCHANT
		|| byJob == NPC_JOB_SCOUTER_MERCHANT2 || byJob == NPC_JOB_SPECIAL_SCOUTER_MERCHANT2;
}

// In the bag, not locked or equipped, identified, not sealed, no timer, not reserved.
bool InputItemUsable(CPlayerItemContainer* pBag, CItem* pItem)
{
	if (!pItem || pItem->GetCount() == 0 || !pItem->GetTbldat() || !IsInvenContainer(pItem->GetPlace()))
		return false;
	if (pItem->IsLocked() || pItem->NeedToIdentify() || pItem->IsExpired())
		return false;
	if (pItem->GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL)
		return false;
	if (pItem->GetDurationtype() != eDURATIONTYPE_NORMAL || pItem->GetUseEndTime() != 0)
		return false;
	return !pBag->IsInventoryReserved(pItem->GetPlace(), pItem->GetPos());
}
}

void CClientSession::SendChipFusionInfo()
{
	const Config& cfg = Cfg();
	if (!cPlayer || !cfg.bEnabled)
		return;

	CNtlPacket packet(sizeof(sGU_CHIP_FUSION_INFO_NFY));
	sGU_CHIP_FUSION_INFO_NFY* res = (sGU_CHIP_FUSION_INFO_NFY*)packet.GetPacketData();
	res->wOpCode = GU_CHIP_FUSION_INFO_NFY;
	res->firstChip = cfg.firstChip;
	res->byFamilyCount = (BYTE)cfg.familyCount;
	res->byLevelCount = (BYTE)cfg.levelCount;
	res->bySuccessPercent = (BYTE)cfg.nSuccessPercent;
	res->byFailConsumes = (BYTE)cfg.nFailConsumes;
	res->bRequireSameFamily = cfg.bRequireSameFamily;
	for (unsigned i = 0; i <= MAX_LEVELS; ++i)
		res->adwCost[i] = cfg.adwCost[i];
	packet.SetPacketLen(sizeof(sGU_CHIP_FUSION_INFO_NFY));
	cPlayer->SendPacket(&packet);
}

void CClientSession::RecvChipFusionReq(CNtlPacket* pPacket)
{
	if (!cPlayer || !cPlayer->IsInitialized())
		return;
	if (pPacket->GetPacketDataSize() < sizeof(sUG_CHIP_FUSION_REQ))
		return;

	const sUG_CHIP_FUSION_REQ* req = (const sUG_CHIP_FUSION_REQ*)pPacket->GetPacketData();
	const Config& cfg = Cfg();
	const DWORD dwNow = GetTickCount();

	if (!cfg.bEnabled)
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_DISABLED);
		return;
	}
	if (m_dwNextChipFusionTick != 0 && (int)(m_dwNextChipFusionTick - dwNow) > 0)
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_BUSY);
		return;
	}
	m_dwNextChipFusionTick = dwNow + cfg.dwCooldownMs;

	if (cPlayer->IsFainting() || cPlayer->IsTeleporting() || cPlayer->IsTrading() || cPlayer->HasPrivateShop()
		|| cPlayer->GetCurWorld() == NULL || cPlayer->GetCurWorld()->GetRuleType() != GAMERULE_NORMAL || cPlayer->GetPcIsFreeBattle())
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_STATE_BLOCKED);
		return;
	}

	CNpc* pNpc = g_pObjectManager->GetNpc(req->hNpcHandle);
	const float fRange = cfg.fMaxNpcDistance > 0.0f ? cfg.fMaxNpcDistance : DBO_DISTANCE_CHECK_TOLERANCE;
	if (!IsChipFusionNpc(pNpc) || pNpc->GetCurWorld() != cPlayer->GetCurWorld() || !cPlayer->IsInRange(pNpc, fRange))
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_TOO_FAR);
		return;
	}

	CPlayerItemContainer* pBag = cPlayer->GetPlayerItemContainer();
	CItem* apItem[INPUT_COUNT] = { NULL, NULL, NULL };
	SlotRef refs[INPUT_COUNT];
	unsigned counts[INPUT_COUNT] = { 0, 0, 0 };
	std::uint32_t ids[INPUT_COUNT] = { 0, 0, 0 };
	for (unsigned i = 0; i < INPUT_COUNT; ++i)
	{
		refs[i].byPlace = req->abyPlace[i];
		refs[i].byPos = req->abyPos[i];
		apItem[i] = IsInvenContainer(req->abyPlace[i]) ? pBag->GetItem(req->abyPlace[i], req->abyPos[i]) : NULL;
		if (!apItem[i] || !apItem[i]->GetTbldat())
		{
			SendChipFusionResult(cPlayer, GAME_FAIL, REASON_INVALID_CHIP);
			return;
		}
		ids[i] = apItem[i]->GetTbldat()->tblidx;
		counts[i] = apItem[i]->GetCount();
	}

	const Reason check = ValidateInputs(cfg, ids);
	if (check != REASON_FUSED)
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, (BYTE)check);
		return;
	}
	for (unsigned i = 0; i < INPUT_COUNT; ++i)
	{
		if (!InputItemUsable(pBag, apItem[i]))
		{
			SendChipFusionResult(cPlayer, GAME_FAIL, REASON_ITEM_LOCKED);
			return;
		}
	}
	if (!StackUsageOk(refs, counts))
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_STACK_TOO_SMALL);
		return;
	}

	const DWORD dwCost = CostForTarget(cfg, Level(cfg, ids[0]) + 1);
	if (dwCost == 0xFFFFFFFF || cPlayer->GetZeni() < dwCost)
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_NO_ZENI, INVALID_TBLIDX, 0, dwCost == 0xFFFFFFFF ? 0 : dwCost);
		return;
	}

	// The result needs a slot, checked as if the fusion succeeds: a stack emptied by it, or a free bag slot.
	bool bSlotFreed = false;
	for (unsigned i = 0; i < INPUT_COUNT; ++i)
	{
		if (FirstRefOfStack(refs, i) && UnitsToRemoveFromRef(cfg, true, refs, i) >= counts[i])
			bSlotFreed = true;
	}
	if (!bSlotFreed && pBag->GetEmptyInventory().first == INVALID_BYTE)
	{
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_INVENTORY_FULL);
		return;
	}

	const std::uint32_t newTblidx = ResultChip(cfg, ids, (unsigned)RandomRange(0, (int)INPUT_COUNT - 1));
	if (g_pTableContainer->GetItemTable()->FindData(newTblidx) == NULL)
	{
		ERR_LOG(LOG_USER, "[CHIP_FUSION] char %u: result chip %u is missing in the item table", cPlayer->GetCharID(), newTblidx);
		SendChipFusionResult(cPlayer, GAME_FAIL, REASON_INVALID_CHIP);
		return;
	}

	const unsigned roll = (unsigned)RandomRange(0, 99);
	const bool bSuccess = RollSuccess(cfg, roll);

	// Consume once per distinct stack; at 0 the item is deleted (GU_ITEM_DELETE + GQ_ITEM_DELETE_REQ).
	unsigned destroyed = 0;
	CItem* apStack[INPUT_COUNT] = { NULL, NULL, NULL };
	unsigned remove[INPUT_COUNT] = { 0, 0, 0 };
	for (unsigned i = 0; i < INPUT_COUNT; ++i)
	{
		if (!FirstRefOfStack(refs, i))
			continue;
		apStack[i] = apItem[i];
		remove[i] = UnitsToRemoveFromRef(cfg, bSuccess, refs, i);
	}
	for (unsigned i = 0; i < INPUT_COUNT; ++i)
	{
		if (!apStack[i] || remove[i] == 0)
			continue;
		destroyed += remove[i];
		apStack[i]->SetCount((BYTE)(counts[i] - remove[i]), false, true);
	}
	cPlayer->UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_MIX_MAKE, dwCost, false);

	if (bSuccess && !g_pItemManager->CreateItem(cPlayer, newTblidx, 1))
		ERR_LOG(LOG_USER, "[CHIP_FUSION] char %u: could not create chip %u after a successful fusion", cPlayer->GetCharID(), newTblidx);

	ERR_LOG(LOG_USER, "[CHIP_FUSION] char %u: inputs %u/%u/%u cost %u roll %u/%d -> %s, destroyed %u, result %u",
		cPlayer->GetCharID(), ids[0], ids[1], ids[2], dwCost, roll, cfg.nSuccessPercent, bSuccess ? "success" : "fail",
		destroyed, bSuccess ? newTblidx : 0);

	SendChipFusionResult(cPlayer, GAME_SUCCESS, bSuccess ? (BYTE)REASON_FUSED : (BYTE)REASON_FAILED_ROLL,
		bSuccess ? newTblidx : INVALID_TBLIDX, (BYTE)destroyed, dwCost);
}
