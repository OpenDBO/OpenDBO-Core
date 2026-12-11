# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobPlayerAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobPlayerAttr.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobPlayerAtt.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object player attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBPLAYER_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBPLAYER_ATTR_H__ = True

from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)


class CNtlSobPlayerAttr(CNtlSobSocialAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_PLAYER)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...


    # public:  (we are all consenting adults here)

    def SetMainBattleAttr(self, bAttr) -> None:
        m_ucBattleAttr = bAttr
    def SetArmorBattleAttr(self, bAttr) -> None:
        m_ucBattleAttrArmor = bAttr
    def GetMainBattleAttr(self) -> "RwUInt8":
        return m_ucBattleAttr
    def GetArmorBattleAttr(self) -> "RwUInt8":
        return m_ucBattleAttrArmor

    def SetPcTbl(self, pPcTbl) -> None: ...
    def GetPcTbl(self) -> "sPC_TBLDAT": ...


    def SetInvisibleTitleNameFlag(self, bFlag) -> None: ...
    def GetInvisibleTitleNameFlag(self) -> "bool": ...

    def SetTitleName(self, pwcTitleName) -> None: ...
    def GetTitleName(self) -> "WCHAR": ...

    def SetIsInFreePvpZone(self, bFlag) -> None: ...
    def GetIsInFreePvpZone(self) -> "bool": ...

    # Dragonball scramble
    def SetIsInDBSBattle(self, bFlag) -> None:
        m_bIsInDBSBattle = bFlag
    def GetIsInDBSBattle(self) -> "bool":
        return m_bIsInDBSBattle

    def SetDBSBallFlag(self, byFlag) -> None:  #/< bit flag of the battle dragonballs carried (bit 0 = 1 star)
        m_byDBSBallFlag = byFlag
    def GetDBSBallFlag(self) -> "RwUInt8":
        return m_byDBSBallFlag

    # public:  (we are all consenting adults here)

    self.m_pPcTbl: "sPC_TBLDAT" = None
    /** pc table data pointer */

    self.m_ucBattleAttr: "RwUInt8" = None
    self.m_ucBattleAttrArmor: "RwUInt8" = None

    #////////////////////////////////////////////////////////////////////////

    self.m_bInvisibleTitleNameFlag: "bool" = None
    self.m_wszTitleName: "str" = None

    self.m_bIsInFreePvpZone: "bool" = None

    self.m_bIsInDBSBattle: "bool" = None  #/< joined the dragonball scramble
    self.m_byDBSBallFlag: "RwUInt8" = None

def SetPcTbl(self, pPcTbl) -> None:
    m_pPcTbl = sPC_TBLDAT(pPcTbl)

def GetPcTbl(self) -> "sPC_TBLDAT":
    return m_pPcTbl

def SetInvisibleTitleNameFlag(self, bFlag) -> None:
    m_bInvisibleTitleNameFlag = bFlag

def GetInvisibleTitleNameFlag(self) -> "bool":
    return m_bInvisibleTitleNameFlag

def GetTitleName(self) -> "WCHAR":
    if m_wszTitleName.length() == 0:
        return None

    return m_wszTitleName.c_str()

def SetIsInFreePvpZone(self, bFlag) -> None:
    m_bIsInFreePvpZone = bFlag

def GetIsInFreePvpZone(self) -> "bool":
    return m_bIsInFreePvpZone


# #endif
