# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobSkillAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobSkillAttr.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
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


# #ifndef __NTL_SOBSKILL_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOBSKILL_ATTR_H__ = True

from NtlSobAttr import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sNtlSLUpdatedData:
    enum APPLYTYPE { CASTING_TIME_DOWN = 0x01, COOL_TIME_DOWN = 0x02, SYSTEM_EFFECT_VALUE_UP = 0x04, KEEP_TIME_UP = 0x08,
    REQUIRED_EP_DOWN = 0x10, APPLY_RANGE_TYPE = 0x20, APPLY_AREA_SIZE_UP = 0x40, USE_RANGE_MAX_UP = 0x80 }

    def __init__(self, arg1):
        fCasting_Time = 0.0
        wCool_Time = 0
        wKeep_Time = 0
        wRequire_EP = 0
        byApply_Range = 0
        byApply_Area_Size_1 = 0
        byApply_Area_Size_2 = 0
        byUse_Range_Max = 0

        for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
            aSkill_Effect_Value[i] = 0.0

        m_flagApply = 0

    # DBO_SKILL_PASSIVE_EFFECT_CASTING_TIME_DOWN
    self.fCasting_Time: "float" = None

    # DBO_SKILL_PASSIVE_EFFECT_COOL_TIME_DOWN
    self.wCool_Time: "WORD" = None

    # DBO_SKILL_PASSIVE_EFFECT_SYSTEM_EFFECT_VALUE_UP
    self.aSkill_Effect_Value = [None] * NTL_MAX_EFFECT_IN_SKILL  # was double[NTL_MAX_EFFECT_IN_SKILL]

    # DBO_SKILL_PASSIVE_EFFECT_KEEP_TIME_UP
    self.wKeep_Time: "WORD" = None

    # DBO_SKILL_PASSIVE_EFFECT_REQUIRED_EP_DOWN
    self.wRequire_EP: "WORD" = None

    # DBO_SKILL_PASSIVE_EFFECT_APPLY_RANGE_TYPE
    self.byApply_Range: "BYTE" = None

    # DBO_SKILL_PASSIVE_EFFECT_APPLY_AREA_SIZE_UP
    self.byApply_Area_Size_1: "BYTE" = None
    self.byApply_Area_Size_2: "BYTE" = None

    # DBO_SKILL_PASSIVE_EFFECT_USE_RANGE_MAX_UP
    self.byUse_Range_Max: "BYTE" = None

    # Apply Flag
    self.m_flagApply: "RwUInt32" = None

class CNtlSobSkillAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)
    self.m_SkillTbl: "sSKILL_TBLDAT" = None
    self.m_pBaseSkillTbl: "sSKILL_TBLDAT" = None
    /** skill table data pointer */
    self.m_stUpdatedData: "sNtlSLUpdatedData" = None

    # public:  (we are all consenting adults here)
    self.m_uiExp: "RwUInt32" = None
    self.m_uiMaxExp: "RwUInt32" = None
    self.m_byRPBonusType: "RwUInt8" = None
    self.m_bRPBonusAutoMode: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_pBaseSkillTbl = None
        m_uiExp = 0
        m_uiMaxExp = 0
        m_byRPBonusType = 0xFF
        m_bRPBonusAutoMode = False

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_SKILL)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def SetSkillTbl(self, pSkillTbl) -> None: ...
    def GetSkillTbl(self) -> "sSKILL_TBLDAT": ...
    def GetBaseSkillTbl(self) -> "sSKILL_TBLDAT": ...

    def IsMasterSkill(self) -> "RwBool": ...

    def UpdatePassiveEffect(self, pPassiveEffectData) -> None: ...
    def RefreshPassiveEffect(self) -> None: ...

def SetSkillTbl(self, pSkillTbl) -> None:
    m_pBaseSkillTbl = sSKILL_TBLDAT(pSkillTbl)
    m_SkillTbl = *pSkillTbl

def GetSkillTbl(self) -> "sSKILL_TBLDAT":
    return &m_SkillTbl

def GetBaseSkillTbl(self) -> "sSKILL_TBLDAT":
    return m_pBaseSkillTbl


# #endif
