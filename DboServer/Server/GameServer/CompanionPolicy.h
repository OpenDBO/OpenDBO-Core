#pragma once
// Companion items: a permanent item (not consumed) summons an NPC as the player's summon pet for a while. The companion
// fights with basic attacks (damage capped against what its owner would deal) and keeps buff skills on its owner and,
// optionally, the owner's party. Everything is off by default and fails closed.
//
// No game server types here, so the rules can be tested standalone.
//
// GameServer ini, optional section; a missing key keeps the value in brackets:
//   [COMPANION]
//   Enabled = 0              [0]     1 = the companions listed below can be summoned
//   LifetimeSeconds = 1800   [1800]  60..86400, the companion leaves after this time
//   PulseSeconds = 5         [5]     2..60, how often its buffs are renewed when missing
//   BuffRangeMeters = 30     [30]    5..60, party members farther than this get no buff
//   BuffParty = 1            [1]     0 = owner only (a pet can also opt out with its own flag)
//   AllowedWorldRules = 0    [0]     comma list of eGAMERULE_TYPE values where it may stay (0 = normal world).
//                                    Rank battle, budokai, dojo, CCBD, DWC and tutorial rules are always refused.
//   CooldownSeconds = 0      [0]     0 = cooldown of the use item row, else 60..86400
//   Pet1 = item, summonSkill, npc, damageCapPercent, buffParty, buffSkill1[, buffSkill2[, buffSkill3]]
//   ...
//   Pet32 = ...
//
// item         item table index of the companion item (needs a use item row with a cooldown)
// summonSkill  skill table index of an ACTIVE_SUMMON skill whose value is the npc; it is the pet's source index.
//              No player class may learn it (class bit flag 0).
// npc          npc table index of the companion
// damageCap    1..100: one companion hit never exceeds this % of the owner's own basic hit on the same target
// buffParty    0/1
// buffSkill    skill rows with a keep time; the first effect of each is kept on the owner (and party)

#include <cstdlib>
#include <cstring>

namespace companion
{
	const unsigned int MAX_PETS = 32;
	const unsigned int MAX_BUFFS = 3;
	const unsigned int INVALID_ID = 0xFFFFFFFFu;

	// eGAMERULE_TYPE values (NtlWorld.h), plain numbers so this header stays standalone.
	const int RULE_NORMAL = 0, RULE_RANKBATTLE = 1, RULE_MUDOSA = 2, RULE_DOJO = 3, RULE_RAID = 4, RULE_HUNT = 5, RULE_TIMEQUEST = 6,
		RULE_TUTORIAL = 7, RULE_MINORMATCH = 8, RULE_MAJORMATCH = 9, RULE_FINALMATCH = 10, RULE_TEINKAICHIBUDOKAI = 11, RULE_TLQ = 12,
		RULE_DWC = 13, RULE_CCBATTLEDUNGEON = 14;

	struct Pet
	{
		unsigned int item;
		unsigned int summonSkill;
		unsigned int npc;
		unsigned int damageCapPercent;
		bool bBuffParty;
		unsigned int buffCount;
		unsigned int aBuff[MAX_BUFFS];
	};

	struct Config
	{
		bool bEnabled;
		unsigned int dwLifetimeSeconds;
		unsigned int dwPulseSeconds;
		float fBuffRange;
		bool bBuffParty;
		unsigned int dwAllowedRuleMask;   // bit n = eGAMERULE_TYPE n
		unsigned int dwCooldownSeconds;   // 0 = the use item row
		unsigned int petCount;
		Pet aPet[MAX_PETS];
		Config() : bEnabled(false), dwLifetimeSeconds(1800), dwPulseSeconds(5), fBuffRange(30.0f), bBuffParty(true),
			dwAllowedRuleMask(1u << RULE_NORMAL), dwCooldownSeconds(0), petCount(0)
		{
			memset(aPet, 0, sizeof(aPet));
		}
	};

	inline Config& Cfg() { static Config c; return c; }

	// Rules where a companion is never allowed, whatever the ini says.
	inline unsigned int HardBlockedRuleMask()
	{
		return (1u << RULE_RANKBATTLE) | (1u << RULE_MUDOSA) | (1u << RULE_DOJO) | (1u << RULE_TUTORIAL) | (1u << RULE_MINORMATCH)
			| (1u << RULE_MAJORMATCH) | (1u << RULE_FINALMATCH) | (1u << RULE_TEINKAICHIBUDOKAI) | (1u << RULE_DWC) | (1u << RULE_CCBATTLEDUNGEON);
	}

	inline unsigned int Clamp(unsigned int v, unsigned int lo, unsigned int hi) { return v < lo ? lo : (v > hi ? hi : v); }

	inline Config Sanitize(Config c)
	{
		c.dwLifetimeSeconds = Clamp(c.dwLifetimeSeconds, 60u, 86400u);
		c.dwPulseSeconds = Clamp(c.dwPulseSeconds, 2u, 60u);
		c.fBuffRange = c.fBuffRange < 5.0f ? 5.0f : (c.fBuffRange > 60.0f ? 60.0f : c.fBuffRange);
		c.dwAllowedRuleMask &= ~HardBlockedRuleMask();
		if (c.dwCooldownSeconds != 0) c.dwCooldownSeconds = Clamp(c.dwCooldownSeconds, 60u, 86400u);
		if (c.petCount > MAX_PETS) c.petCount = MAX_PETS;
		for (unsigned int i = 0; i < c.petCount; ++i)
		{
			c.aPet[i].damageCapPercent = Clamp(c.aPet[i].damageCapPercent, 1u, 100u);
			if (c.aPet[i].buffCount > MAX_BUFFS) c.aPet[i].buffCount = MAX_BUFFS;
		}
		return c;
	}

	inline bool WorldRuleAllowed(const Config& c, int rule)
	{
		if (rule < 0 || rule > 31) return false;
		const unsigned int bit = 1u << rule;
		if (HardBlockedRuleMask() & bit) return false;
		return (c.dwAllowedRuleMask & bit) != 0;
	}

	// Index of the pet whose item is itemTblidx, -1 when none.
	inline int PetOfItem(const Config& c, unsigned int itemTblidx)
	{
		for (unsigned int i = 0; i < c.petCount; ++i)
			if (c.aPet[i].item == itemTblidx) return int(i);
		return -1;
	}

	// Index of the pet whose summon skill (the source index of a live summon pet) is sourceTblidx, -1 when none.
	inline int PetOfSource(const Config& c, unsigned int sourceTblidx)
	{
		for (unsigned int i = 0; i < c.petCount; ++i)
			if (c.aPet[i].summonSkill == sourceTblidx) return int(i);
		return -1;
	}

	// True when skillTblidx is a buff of any configured pet (one buff per slot and target, whichever pet gave it).
	inline bool IsCompanionBuff(const Config& c, unsigned int skillTblidx)
	{
		for (unsigned int i = 0; i < c.petCount; ++i)
			for (unsigned int b = 0; b < c.aPet[i].buffCount; ++b)
				if (c.aPet[i].aBuff[b] == skillTblidx) return true;
		return false;
	}

	// Whole string must be a finite decimal number.
	inline bool ParseFloat(const char* text, float& out)
	{
		if (!text || !*text) return false;
		char* end = NULL;
		const double v = std::strtod(text, &end);
		if (end == text) return false;
		while (*end == ' ' || *end == '\t' || *end == '\r' || *end == '\n') ++end;
		if (*end != '\0' || !(v == v) || v > 1.0e6 || v < -1.0e6) return false;
		out = static_cast<float>(v);
		return true;
	}

	// Comma list of unsigned integers. Fails on a bad token or more than maxCount values.
	inline bool ParseUintList(const char* text, unsigned int* out, unsigned int maxCount, unsigned int& count)
	{
		if (!text) return false;
		count = 0;
		const char* p = text;
		while (*p)
		{
			while (*p == ' ' || *p == '\t') ++p;
			char* end = NULL;
			const unsigned long v = std::strtoul(p, &end, 10);
			if (end == p || *p == '-' || v > 0xFFFFFFFFul || count >= maxCount) return false;
			out[count++] = (unsigned int)v;
			p = end;
			while (*p == ' ' || *p == '\t' || *p == '\r' || *p == '\n') ++p;
			if (*p == ',') { ++p; continue; }
			if (*p != '\0') return false;
		}
		return count > 0;
	}

	// "0,4,5" -> bit mask; a bad token or a value outside 0..31 rejects the whole list.
	inline bool ParseRuleList(const char* text, unsigned int& outMask)
	{
		unsigned int values[32];
		unsigned int count = 0;
		if (!ParseUintList(text, values, 32, count)) return false;
		unsigned int mask = 0;
		for (unsigned int i = 0; i < count; ++i)
		{
			if (values[i] > 31) return false;
			mask |= 1u << values[i];
		}
		outMask = mask;
		return true;
	}

	// "item, summonSkill, npc, damageCapPercent, buffParty, buff1[, buff2[, buff3]]"
	inline bool ParsePet(const char* text, Pet& out)
	{
		unsigned int v[5 + MAX_BUFFS];
		unsigned int count = 0;
		if (!ParseUintList(text, v, 5 + MAX_BUFFS, count) || count < 6) return false;
		if (v[0] == 0 || v[0] == INVALID_ID || v[1] == 0 || v[1] == INVALID_ID || v[2] == 0 || v[2] == INVALID_ID) return false;
		if (v[3] < 1 || v[3] > 100 || v[4] > 1) return false;
		Pet p;
		memset(&p, 0, sizeof(p));
		p.item = v[0];
		p.summonSkill = v[1];
		p.npc = v[2];
		p.damageCapPercent = v[3];
		p.bBuffParty = v[4] != 0;
		p.buffCount = count - 5;
		for (unsigned int b = 0; b < p.buffCount; ++b)
		{
			if (v[5 + b] == 0 || v[5 + b] == INVALID_ID) return false;
			p.aBuff[b] = v[5 + b];
		}
		out = p;
		return true;
	}

	// Adds a parsed pet unless its item or summon skill is already used by another pet.
	inline bool AddPet(Config& c, const Pet& p)
	{
		if (c.petCount >= MAX_PETS || PetOfItem(c, p.item) >= 0 || PetOfSource(c, p.summonSkill) >= 0) return false;
		c.aPet[c.petCount++] = p;
		return true;
	}

	inline bool ApplyKey(Config& c, const char* key, const char* value)
	{
		if (!key || !value) return false;
		if (std::strcmp(key, "AllowedWorldRules") == 0) return ParseRuleList(value, c.dwAllowedRuleMask);
		float v = 0.0f;
		if (!ParseFloat(value, v) || v < 0.0f) return false;
		if (std::strcmp(key, "Enabled") == 0) { if (v != 0.0f && v != 1.0f) return false; c.bEnabled = v != 0.0f; return true; }
		if (std::strcmp(key, "BuffParty") == 0) { if (v != 0.0f && v != 1.0f) return false; c.bBuffParty = v != 0.0f; return true; }
		if (std::strcmp(key, "CooldownSeconds") == 0) { c.dwCooldownSeconds = (unsigned int)v; return true; }
		if (std::strcmp(key, "LifetimeSeconds") == 0) { c.dwLifetimeSeconds = (unsigned int)v; return true; }
		if (std::strcmp(key, "PulseSeconds") == 0) { c.dwPulseSeconds = (unsigned int)v; return true; }
		if (std::strcmp(key, "BuffRangeMeters") == 0) { c.fBuffRange = v; return true; }
		return false;
	}

	// One companion hit: never above capPercent % of the owner's own basic hit on the same victim.
	// ownerReferenceHit <= 0 (owner missing) gives the smallest possible hit.
	inline float CapHit(float hit, float ownerReferenceHit, unsigned int capPercent)
	{
		if (!(hit > 0.0f)) return 0.0f;
		if (!(ownerReferenceHit > 0.0f)) return 1.0f;
		const float cap = ownerReferenceHit * (float)capPercent / 100.0f;
		const float capped = cap < 1.0f ? 1.0f : cap;
		return hit > capped ? capped : hit;
	}

	// Skills of a companion: one hit may be twice the basic cap, never above 100 % of the owner's own basic hit.
	inline unsigned int SkillCapPercent(unsigned int basicCapPercent)
	{
		const unsigned int v = basicCapPercent * 2u;
		return v > 100u ? 100u : v;
	}

	// Scale for the damage effects of one skill hit so that their sum respects the cap (1 = keep, 0 = no damage).
	inline float CapScale(float totalDamage, float cappedDamage)
	{
		if (!(totalDamage > 0.0f) || !(cappedDamage > 0.0f)) return 0.0f;
		return cappedDamage >= totalDamage ? 1.0f : cappedDamage / totalDamage;
	}

	// Item cooldown started by a successful summon: the ini override, else the use item row.
	inline unsigned int CooldownMs(const Config& c, unsigned int tableMs)
	{
		return c.dwCooldownSeconds != 0 ? c.dwCooldownSeconds * 1000u : tableMs;
	}

	// An idle companion joins the fight its owner is already in (never against players).
	inline bool AssistWanted(bool toggleAttack, bool petIdle, bool ownerAttacking, bool targetValidNonPlayer)
	{
		return toggleAttack && petIdle && ownerAttacking && targetValidNonPlayer;
	}

	// Heal over time: the skill value is a permille of the target's max LP (15 = 1.5 %), at least 1 per tick.
	inline float HotPerTick(float skillValue, int targetMaxLp)
	{
		if (!(skillValue > 0.0f) || targetMaxLp <= 0) return 1.0f;
		const float heal = (float)targetMaxLp * skillValue / 1000.0f;
		return heal < 1.0f ? 1.0f : heal;
	}

	// Wrap safe "now >= deadline" for 32 bit millisecond tick counters.
	inline bool TickReached(unsigned int now, unsigned int deadline) { return (int)(now - deadline) >= 0; }
}
