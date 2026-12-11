# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Chase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Chase.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_CHASE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_CHASE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_Chase(CBotAiAction):

    # public:  (we are all consenting adults here)

    class eATTACKTYPE(IntEnum):
        ATTACKTYPE_ATTACK = 0x0
        ATTACKTYPE_SKILL = 0x1

    def __init__(self, pBot, AttackType, fSkillAttackRange): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnContinue(self) -> None: ...
    def OnPause(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    def BreakupAttack(self, pTarget) -> "bool": ...
    def BreakupAttack_ShortDistance(self, byBotCount) -> "bool": ...
    def BreakupAttack_GreatDistance(self, byBotCount) -> "bool": ...
    def BreakupSkill(self, pTarget) -> "bool": ...
    def BreakupSkill_ShortDistance(self, byBotCount) -> "bool": ...
    def BreakupSkill_GreatDistance(self, byBotCount) -> "bool": ...
    def IsBreakupAIRun_ShortDistance(self) -> "bool": ...
    def IsBreakupAIRun_GreatDistance(self) -> "bool": ...
    def Following(self, pTarget) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_dwElapsedTimeSincedNextMovementApplied: "DWORD" = None
    self.m_AttackType: "CBotAiAction_Chase.eATTACKTYPE" = None
    self.m_fSkillAttackRange: "float" = None
    self.m_bIsPathFindingUsed: "bool" = None
    self.m_fBreakupStartPos: "float" = None
    self.m_bIsBreakup: "bool" = None


# #endif
