#ifndef __COMBAT_TARGET_FALLBACK_POLICY_H__
#define __COMBAT_TARGET_FALLBACK_POLICY_H__

// Target-switch rules for monsters whose current target died or became invalid.
// No game server types, so the rules can be tested on their own; CNpc adapts them.
//
// Off by default: [GAMECONFIG] MonsterTargetFallback = 1 enables them.
//
// Rules:
// 1. A dead/fainting/departed entry is never chosen.
// 2. Among the hate-list entries that are alive, in the same world, attackable
//    within sight and reachable, the highest aggro wins (2nd, 3rd, ...).
// 3. Only when the hate list has nobody engageable, a fight participant (anyone
//    who entered the hate list during this fight: damage, heal threat, help
//    call) that is alive, attackable and reachable is re-engaged.
// 4. Entries that are alive and in sight but only momentarily untargetable
//    (HTB, sandbag, direct play, turning) are kept on the hate list.
// 5. While nobody is engageable but a living, visible, non-hidden fighter is
//    still around, the fight is kept for at most MaxTargetGapMs instead of
//    leaving combat (no Return, BOT_ACTIONSTATUS_DOING_BATTLE stays set).
// 6. With nobody left the caller leaves the fight: the normal Return runs.
// 7. Every monster (any grade) keeps fighting ranged attackers and healers
//    up to WideCombatKeepRange (or their own sight/scan range if larger)
//    instead of dropping them at the table sight range. The nest leash
//    (BotAiCondition_OutOfNest) still bounds the chase.

namespace combat_target_fallback
{
	static const unsigned int MaxTargetGapMs = 10000;
	static const unsigned int MaxFightParticipants = 64;
	static const unsigned short WideCombatKeepRange = 40;

	// Range a monster in combat uses to keep/choose targets.
	inline unsigned short CombatKeepRange(unsigned short wSightRange, unsigned short wScanRange, bool bWideCombatRange)
	{
		if (!bWideCombatRange)
			return wSightRange;
		unsigned short wRange = wSightRange > wScanRange ? wSightRange : wScanRange;
		return wRange > WideCombatKeepRange ? wRange : WideCombatKeepRange;
	}

	struct Candidate
	{
		Candidate()
			: handle(0xFFFFFFFF), aggro(0), fromAggroList(false), alive(false), sameWorld(false),
			inSight(false), attackable(false), reachable(false), transient(false), hidden(false) {}

		unsigned int	handle;
		unsigned int	aggro;
		bool			fromAggroList;	// false: fight participant no longer on the hate list
		bool			alive;			// initialized, LP > 0, not fainting/despawning/leaving/teleporting
		bool			sameWorld;
		bool			inSight;
		bool			attackable;		// CCharacter::IsTargetAttackble with the combat sight range
		bool			reachable;		// path found or a chase collision point exists
		bool			transient;		// HTB / sandbag / direct play / turning
		bool			hidden;			// fake death / invisible / transparent: a deliberate aggro drop
	};

	inline bool IsEngageable(const Candidate& c)
	{
		return c.alive && c.sameWorld && c.attackable && c.reachable;
	}

	inline bool IsTemporarilyBlocked(const Candidate& c)
	{
		return c.alive && c.sameWorld && c.inSight && !c.attackable && c.transient && !c.hidden;
	}

	inline bool KeepsFightAlive(const Candidate& c)
	{
		return c.alive && c.sameWorld && c.inSight && !c.hidden;
	}

	// Index of the next target, or -1 when nobody can be engaged.
	inline int SelectNext(const Candidate* pCandidates, int nCount)
	{
		int nBest = -1;
		for (int i = 0; i < nCount; ++i)
		{
			const Candidate& c = pCandidates[i];
			if (!c.fromAggroList || !IsEngageable(c))
				continue;
			if (nBest < 0 || c.aggro > pCandidates[nBest].aggro)
				nBest = i;
		}
		if (nBest >= 0)
			return nBest;

		for (int i = 0; i < nCount; ++i)
		{
			if (!pCandidates[i].fromAggroList && IsEngageable(pCandidates[i]))
				return i;
		}
		return -1;
	}

	inline bool AnyKeepsFightAlive(const Candidate* pCandidates, int nCount)
	{
		for (int i = 0; i < nCount; ++i)
		{
			if (KeepsFightAlive(pCandidates[i]))
				return true;
		}
		return false;
	}

	// Continuous time without an engageable target while someone still fights.
	struct GapTimer
	{
		GapTimer() : ms(0) {}

		// true: keep the fight state this tick.
		bool Observe(bool bAnyKeepsFightAlive, unsigned int dwTickDiff)
		{
			if (!bAnyKeepsFightAlive || ms >= MaxTargetGapMs)
			{
				ms = 0;
				return false;
			}
			if (dwTickDiff >= MaxTargetGapMs - ms)
				ms = MaxTargetGapMs;	// saturate: one long tick cannot wrap the counter
			else
				ms += dwTickDiff;
			return true;
		}

		void Reset() { ms = 0; }

		unsigned int ms;
	};
}

#endif
