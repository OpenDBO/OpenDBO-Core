# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CombatTargetFallbackPolicy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CombatTargetFallbackPolicy.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __COMBAT_TARGET_FALLBACK_POLICY_H__  (preprocessor? i barely know her)
__COMBAT_TARGET_FALLBACK_POLICY_H__ = True

# Target-switch rules for monsters whose current target died or became invalid.
# No game server types, so the rules can be tested on their own; CNpc adapts them.
#
# Off by default: [GAMECONFIG] MonsterTargetFallback = 1 enables them.
#
# Rules:
# 1. A dead/fainting/departed entry is never chosen.
# 2. Among the hate-list entries that are alive, in the same world, attackable
#    within sight and reachable, the highest aggro wins (2nd, 3rd, ...).
# 3. Only when the hate list has nobody engageable, a fight participant (anyone
#    who entered the hate list during this fight: damage, heal threat, help
#    call) that is alive, attackable and reachable is re-engaged.
# 4. Entries that are alive and in sight but only momentarily untargetable
#    (HTB, sandbag, direct play, turning) are kept on the hate list.
# 5. While nobody is engageable but a living, visible, non-hidden fighter is
#    still around, the fight is kept for at most MaxTargetGapMs instead of
#    leaving combat (no Return, BOT_ACTIONSTATUS_DOING_BATTLE stays set).
# 6. With nobody left the caller leaves the fight: the normal Return runs.
# 7. Every monster (any grade) keeps fighting ranged attackers and healers
#    up to WideCombatKeepRange (or their own sight/scan range if larger)
#    instead of dropping them at the table sight range. The nest leash
#    (BotAiCondition_OutOfNest) still bounds the chase.

class combat_target_fallback:  # namespace (namespaces are just classes if you squint)
    MaxTargetGapMs = 10000
    MaxFightParticipants = 64
    WideCombatKeepRange = 40

    # Range a monster in combat uses to keep/choose targets.
    def CombatKeepRange(wSightRange, wScanRange, bWideCombatRange) -> "short":
        if not bWideCombatRange:
            return wSightRange
        wRange = wSightRange > wScanRange ? wSightRange : wScanRange
        return wRange > WideCombatKeepRange ? wRange : WideCombatKeepRange

    @dataclass  # was a struct
    class Candidate:
        def __init__(self):
            super().__init__()  # was a C++ initializer list: handle(0xFFFFFFFF), aggro(0), fromAggroList(false), alive(false), sameWorld(false),
            def inSight(self, false):
                pass

            self.handle: "int" = None
        self.aggro: "int" = None
        self.fromAggroList: "bool" = None  # false: fight participant no longer on the hate list
        self.alive: "bool" = None  # initialized, LP > 0, not fainting/despawning/leaving/teleporting
        self.sameWorld: "bool" = None
        self.inSight: "bool" = None
        self.attackable: "bool" = None  # CCharacter::IsTargetAttackble with the combat sight range
        self.reachable: "bool" = None  # path found or a chase collision point exists
        self.transient: "bool" = None  # HTB / sandbag / direct play / turning
        self.hidden: "bool" = None  # fake death / invisible / transparent: a deliberate aggro drop

    def IsEngageable(c) -> "bool":
        return c.alive and c.sameWorld and c.attackable and c.reachable

    def IsTemporarilyBlocked(c) -> "bool":
        return c.alive and c.sameWorld and c.inSight and not c.attackable and c.transient and not c.hidden

    def KeepsFightAlive(c) -> "bool":
        return c.alive and c.sameWorld and c.inSight and not c.hidden

    # Index of the next target, or -1 when nobody can be engaged.
    def SelectNext(pCandidates, nCount) -> "int":
        nBest = -1
        for i in range(0, nCount):
            c = pCandidates[i]
            if not c.fromAggroList or not IsEngageable(c):
                continue
            if nBest < 0 or c.aggro > pCandidates[nBest].aggro:
                nBest = i
        if nBest >= 0:
            return nBest

        for i in range(0, nCount):
            if not pCandidates[i].fromAggroList and IsEngageable(pCandidates[i]):
                return i
        return -1

    def AnyKeepsFightAlive(pCandidates, nCount) -> "bool":
        for i in range(0, nCount):
            if KeepsFightAlive(pCandidates[i]):
                return True
        return False

    # Continuous time without an engageable target while someone still fights.
    @dataclass  # was a struct
    class GapTimer:
        def __init__(self, ms):
            pass

        # true: keep the fight state this tick.
        def Observe(self, bAnyKeepsFightAlive, dwTickDiff) -> "bool":
            if not bAnyKeepsFightAlive or ms >= MaxTargetGapMs:
                ms = 0
                return False
            if dwTickDiff >= MaxTargetGapMs - ms:
                ms = MaxTargetGapMs  # saturate: one long tick cannot wrap the counter
            else:
                ms += dwTickDiff
            return True

        def Reset(self) -> None:
            ms = 0

        self.ms: "int" = None

# #endif
