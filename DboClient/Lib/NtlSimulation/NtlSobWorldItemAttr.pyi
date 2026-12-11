# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobWorldItemAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobWorldItemAttr.h` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: CNtlSobWorldItem.h
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 7. 12
# Abstract		: Simulation object World item attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOB_WORLDITEM_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_WORLDITEM_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)

sITEM_OPTION_SET = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobWorldItemAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    class eDROPTYPE(IntEnum):
        DROPTYPE_NONE = 0
        DROPTYPE_ITEM = auto()
        DROPTYPE_MONEY = auto()

    # private:  (we are all consenting adults here)

    self.m_eType: "eDROPTYPE" = None

    self.m_pItemTbl: "sITEM_TBLDAT" = None
    self.m_uiRank: "RwUInt32" = None
    self.m_uiGrade: "RwUInt32" = None

    self.m_bUnidentified: "RwBool" = None
    self.m_ucBattleAttribute: "RwUInt8" = None

    self.m_uiMoneyAmount: "RwUInt32" = None
    self.m_pItemOptionSet: "sITEM_OPTION_SET" = None

    # public:  (we are all consenting adults here)

    def __init__(self, arg1):
        m_eType = DROPTYPE_NONE
        m_pItemTbl = None
        m_uiGrade = 0xFFFFFFFF
        m_uiRank = 0xFFFFFFFF
        m_uiMoneyAmount = 0
        m_bUnidentified = False
        m_pItemOptionSet = None

    def __del__(self): ...
    def Create(self, arg1) -> "RwBool":
        SetClassID(SLCLASS_WORLD_ITEM)
        return True
    def Destroy(self, arg1) -> "VOID":
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    # public:  (we are all consenting adults here)

    def SetItemTbl(self, pItemTbl) -> "VOID": ...
    def GetItemTbl(self, arg1) -> "sITEM_TBLDAT": ...
    def GetGrade(self, arg1) -> "RwUInt32": ...
    def GetRank(self, arg1) -> "RwUInt32": ...

    def GetBattleAttribute(self, arg1) -> "RwUInt8": ...
    def GetItemOptionSet(self) -> "sITEM_OPTION_SET": ...

    def SetMoney(self, uiMoney) -> "VOID": ...
    def GetMoney(self, arg1) -> "RwUInt32": ...

    def IsItem(self, arg1) -> "RwBool": ...
    def IsMoney(self, arg1) -> "RwBool": ...
    def IsIdentified(self, arg1) -> "RwBool": ...
    def IsDragonBall(self, arg1) -> "RwBool": ...


def SetItemTbl(self, pItemTbl) -> "VOID":
    m_pItemTbl = sITEM_TBLDAT(pItemTbl)

def GetItemTbl(self, arg1) -> "sITEM_TBLDAT":
    return m_pItemTbl

def GetGrade(self, arg1) -> "RwUInt32":
    return m_uiGrade

def GetRank(self, arg1) -> "RwUInt32":
    return m_uiRank

def GetBattleAttribute(self, arg1) -> "RwUInt8":
    return m_ucBattleAttribute

def GetItemOptionSet(self) -> "sITEM_OPTION_SET":
    return m_pItemOptionSet

def SetMoney(self, uiMoney) -> "VOID":
    m_uiMoneyAmount = uiMoney

def GetMoney(self, arg1) -> "RwUInt32":
    return m_uiMoneyAmount

def IsItem(self, arg1) -> "RwBool":
    return ( m_eType == DROPTYPE_ITEM ) ? True : False

def IsMoney(self, arg1) -> "RwBool":
    return ( m_eType == DROPTYPE_MONEY ) ? True : False

def IsIdentified(self, arg1) -> "RwBool":
    return not m_bUnidentified

# #endif
