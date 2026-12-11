# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotBreakUp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotBreakUp.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_BOTBREAKUP_H__  (preprocessor? i barely know her)
__INC_DBOG_BOTBREAKUP_H__ = True

from NtlSharedType import *  # noqa: F403 (it is fine)
CCharacter = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")
CNtlVector = object  # forward declaration (python: "what is a forward declaration")
import vector  # surely this is on PyPI


class CBotBreakUp:
    HOBJ_VEC = list
    RADIAN_VEC = list

    # public:  (we are all consenting adults here)
    class eDIR(IntEnum):
        DIR_1 = 0x0
        DIR_2 = 0x1
        DIR_3 = 0x2
        DIR_4 = 0x3
        DIR_COUNT = 0x4
        INVALID_DIR = 0xFFFFFFFF

    class eBREAKUP_MOVETYPE(IntEnum):
        BREAKUP_MOVETYPE_LEVEL1 = 0x0
        BREAKUP_MOVETYPE_LEVEL2 = 0x1
        BREAKUP_MOVETYPE_LEVEL3 = 0x2
        BREAKUP_MOVETYPE_LEVEL4 = 0x3
        BREAKUP_MOVETYPE_CHASE = 0x4

    class eDEFINE(IntEnum):
        BREAKUP_LEVEL1_SIZE = 0x8
        BREAKUP_MAX_SIZE = 0x10


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pChar) -> "bool": ...
    def Destroy(self) -> None: ...
    def Init(self) -> None: ...
    def Reset(self) -> None: ...
    def Reserve(self, byCurBotCount) -> "bool": ...
    def AddNavMove(self, pBotNpc, fAttackRange, byBotCount, eMoveType) -> "bool": ...
    def ResetPosition(self) -> None: ...
    def UnsetBreakUp(self, hEnemy) -> None: ...

    # private:  (we are all consenting adults here)

    def GetPosition(self, pBotNpc, rDir, byDirCount, byBotCount) -> "bool": ...
    def GetPosition(self, pBotNpc, rDir, byBotCount) -> "bool": ...

    def GetCoordinates(self, nPosIdx) -> "CBotBreakUp.eDIR": ...

    def GetRadianToCoordinates(self, pRes, eDir, fRadian) -> "CNtlVector": ...
    def GetArrayPosition(self, pBotNpc, rDir) -> "BYTE": ...

    def IsNullPos(self, byArrayPos) -> "bool": ...

    def SetBreakUp(self, hEnemy, byArrayPos) -> None: ...
    def AllUnsetBreakUp(self) -> None: ...
    def InitRadian(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetChaseSlot(self) -> "int": ...
    def SetChaseSlot(self, nBreakUpSlot) -> None: ...
    def CalcBreakUpSlot(self, pChar) -> "int": ...
    def SetBreakUpSlot(self, nSlot, pChar) -> None: ...
    def GetBreakUpLocation(self, rVecRes, nBreakUpSlot, pAttacker) -> "CNtlVector": ...

    # private:  (we are all consenting adults here)

    def AddMove_Level1(self, pBotNpc, fAttackRange, byBotCount) -> "bool": ...
    def AddMove_Level2(self, pBotNpc, fAttackRange, byBotCount) -> "bool": ...
    def AddMove_Level3(self, pBotNpc, fAttackRange, byBotCount) -> "bool": ...
    def AddMove_Level4(self, pBotNpc, fAttackRange, byBotCount) -> "bool": ...
    def AddMove_Chase(self, pBotNpc, fAttackRange, byBotCount) -> "bool": ...
    def Following(self, pBotNpc, rDestLoc) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_pOwnerChar: "CCharacter" = None
    self.m_byOldMaxMobCount: "BYTE" = None
    self.m_byCurMobCount: "BYTE" = None

    self.m_vecBotSave: "HOBJ_VEC" = None
    self.m_vecRadian: "RADIAN_VEC" = None

    self.m_fRed: "float" = None
    self.m_nBreakUpSlot: "int" = None
    self.m_ahBreakup = [None] * 16  # was int[16]


# #endif
