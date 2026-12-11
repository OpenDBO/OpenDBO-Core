# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMonsterAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMonsterAttr.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobMonsterAtt.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object monster attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBMONSTER_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBMONSTER_ATTR_H__ = True

from NtlDragonBall import *  # noqa: F403 (it is fine)

from NtlSobAttr import *  # noqa: F403 (it is fine)

class CNtlSobMonsterAttr(CNtlSobBattleAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_pMobTbl: "sMOB_TBLDAT" = None
    /** mob table data pointer */
    self.m_pMovePatternTbl: "sMOVE_PATTERN_TBLDAT" = None

    self.m_byMovePatternId: "RwUInt8" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_MONSTER)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def GetMobTbl(self) -> "sMOB_TBLDAT": ...

    def GetMovePatternTbl(self) -> "sMOVE_PATTERN_TBLDAT": ...

    def SetMovePatternId(self, byPatternId) -> None: ...

    def GetMovePatternId(self) -> "RwUInt8": ...

    def IsHaveDragonBall(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    self.m_eDragonBallType: "eDRAGON_BALL_TYPE" = None

def GetMobTbl(self) -> "sMOB_TBLDAT":
    return m_pMobTbl

def GetMovePatternTbl(self) -> "sMOVE_PATTERN_TBLDAT":
    return m_pMovePatternTbl

# #endif
