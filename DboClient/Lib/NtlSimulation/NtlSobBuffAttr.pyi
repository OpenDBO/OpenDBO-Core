# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobBuffAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobBuffAttr.h` (158 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobSkillAttr.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 4. 24
# Abstract		: Simulation object skill attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBBUFF_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBBUFF_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)

class CNtlSobBuffAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_byBuffIndex: "BYTE" = None  # index of buff
    self.m_byType: "BYTE" = None
    /** item or skill */
    self.m_pBaseSkillTbl: "sSKILL_TBLDAT" = None
    /** skill table data pointer */
    self.m_SkillTbl: "sSKILL_TBLDAT" = None
    /** skill table data effected by passive skill*/
    self.m_pItemTbl: "sITEM_TBLDAT" = None
    /** skill table data pointer */
    self.m_bBlessType: "RwBool" = None
    /** bless or curse */
    self.m_bCanDrop: "RwBool" = None  # can be dropped (or switched on/off) by clicking the icon
    self.m_bDropConfirm: "RwBool" = None  # ask before dropping (sub buff items like auto pots)

    self.m_bActive: "bool" = None  # is buff active?
    self.m_aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_pBaseSkillTbl = None
        m_pItemTbl = None
        m_bBlessType = False
        m_bCanDrop = False
        m_bDropConfirm = False
        m_bActive = True

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_BUFF)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def SetBuffIndex(self, byIndex) -> None: ...
    def GetBuffIndex(self) -> "BYTE": ...

    def SetBuffType(self, byType) -> None: ...
    def GetBuffType(self) -> "BYTE": ...

    def SetBuffActive(self, bFlag) -> None: ...
    def GetBuffActive(self) -> "bool": ...

    def SetBuffParameter(self, pParam) -> None: ...
    def GetBuffParameter(self, nSlot) -> "sDBO_BUFF_PARAMETER": ...

    def GetTblIdx(self) -> "TBLIDX": ...

    def SetSkillTbl(self, pSkillTbl) -> None: ...
    def GetSkillTbl(self) -> "sSKILL_TBLDAT": ...
    def GetBaseSkillTbl(self) -> "sSKILL_TBLDAT": ...

    def SetItemTbl(self, pItemTbl) -> None: ...
    def GetItemTbl(self) -> "sITEM_TBLDAT": ...

    def IsBlessType(self) -> "RwBool": ...
    def CanDrop(self) -> "RwBool":
        return m_bCanDrop
    def NeedDropConfirm(self) -> "RwBool":
        return m_bDropConfirm

def SetBuffIndex(self, byIndex) -> None:
    m_byBuffIndex = byIndex

def GetBuffIndex(self) -> "BYTE":
    return m_byBuffIndex

def SetBuffType(self, byType) -> None:
    m_byType = byType

def GetBuffType(self) -> "BYTE":
    return m_byType

def SetBuffActive(self, bFlag) -> None:
    m_bActive = bFlag

def GetBuffActive(self) -> "bool":
    return m_bActive

def SetBuffParameter(self, pParam) -> None:
    memcpy(m_aBuffParameter, pParam, len(sDBO_BUFF_PARAMETER) * NTL_MAX_EFFECT_IN_SKILL)

def GetBuffParameter(self, nSlot) -> "sDBO_BUFF_PARAMETER":
    return &m_aBuffParameter[nSlot]

def SetSkillTbl(self, pSkillTbl) -> None:
    m_pBaseSkillTbl = sSKILL_TBLDAT(pSkillTbl)
    m_SkillTbl = *pSkillTbl

def GetSkillTbl(self) -> "sSKILL_TBLDAT":
    return &m_SkillTbl

def GetBaseSkillTbl(self) -> "sSKILL_TBLDAT":
    return m_pBaseSkillTbl

def SetItemTbl(self, pItemTbl) -> None:
    m_pItemTbl = sITEM_TBLDAT(pItemTbl)

def GetItemTbl(self) -> "sITEM_TBLDAT":
    return m_pItemTbl

def IsBlessType(self) -> "RwBool":
    return m_bBlessType

# #endif
