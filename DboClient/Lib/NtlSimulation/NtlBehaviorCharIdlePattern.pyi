# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharIdlePattern.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharIdlePattern.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorCharIdlePattern.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2008. 12. 23
#
# Desc         :
#

# #ifndef __NTL_BEHAVIOR_CHAR_IDLE_PATTERN_H__  (preprocessor? i barely know her)
__NTL_BEHAVIOR_CHAR_IDLE_PATTERN_H__ = True

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CMobMovePatternTable = object  # forward declaration (python: "what is a forward declaration")

class CNtlBehaviorCharIdlePattern:
    # private:  (we are all consenting adults here)

    class ECharIdlePattern(IntEnum):
        IDLE_PATTERN_MOVE = auto()
        IDLE_PATTERN_NORMAL_IDLE = auto()
        IDLE_PATTERN_SPECIAL_IDLE1 = auto()
        IDLE_PATTERN_SPECIAL_IDLE2 = auto()

    self.m_eCurrPattern: "ECharIdlePattern" = None
    self.m_byCurrTime: "RwReal" = None
    self.m_byIdleTime: "RwReal" = None

    self.m_pActor: "CNtlSobActor" = None

    # private:  (we are all consenting adults here)

    def IsVaildIncrementPattern(self) -> "RwBool": ...

    def IncrementTablePatternId(self) -> None: ...

    def GetTablePatternId(self) -> "RwUInt8": ...

    def GetCurrentUnitId(self) -> "RwUInt8": ...

    def MoveProc(self) -> None: ...

    def NormalIdleProc(self, fLifeTime) -> None: ...

    def NormalSpecialIdleProc(self, ePattern) -> None: ...

    def ExceptIdleProc(self) -> None: ...

    def CurrentUnitProc(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetActor(self, pActor) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SyncUnit(self) -> None: ...

    def NextUnit(self) -> None: ...


# #endif
