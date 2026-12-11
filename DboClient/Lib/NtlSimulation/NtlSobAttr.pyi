# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobAttr.h` (465 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobAtt.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOB_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_ATTR_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLServerDeclear import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////////
# simualtion object factory macro
#//////////////////////////////////////////////////////////////////////////////////////////////////

#
#
# class CNtlSobAttr;
#
# class CNtlSLAttrFactory
# {
# public:
#
# static CNtlSLAttrFactory *m_pFactory[MAX_SLCLASS];
#
# public:
#
# CNtlSLAttrFactory() {}
# virtual CNtlSobAttr* CreateFactory(void) const { return NULL; }
# };
#
#
#
# #define DECLEAR_SLSOB_ATTR_FACTORY(class_name, classid) \
# protected: \
# class class_name##Factory : public CNtlSLAttrFactory \
# { \
# public: \
# class_name##Factory() \
# { \
# m_pFactory[classid] = this; \
# } \
# CNtlSobAttr* CreateFactory(void) const { return NTL_NEW class_name; } \
# };\
# public:\
# static class_name##Factory m_##class_name##Factory;
#
#
#
# #define DEFINITION_SLSOB_ATTR_FACTORY(class_name)\
# class_name::class_name##Factory class_name::m_##class_name##Factory;
#

class CNtlSobAttr(RWS.CEventHandler):
    # protected:  (we are all consenting adults here)

    self.m_uiClassID: "RwUInt32" = None

    def __init__(self):
        m_uiClassID = INVALID_SLCLASS_ID

    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    def Create(self) -> "RwBool":
        return True
    def Destroy(self) -> None:
        pass
    def HandleEvents(self, pMsg) -> None:
        pass

    # public:  (we are all consenting adults here)

    def SetClassID(self, uiClassID) -> None: ...
    def GetClassID(self) -> "RwUInt32": ...

def SetClassID(self, uiClassID) -> None:
    m_uiClassID = uiClassID

def GetClassID(self) -> "RwUInt32":
    return m_uiClassID

#////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobLifeAttr(CNtlSobAttr):
    # private:  (we are all consenting adults here)

    self.m_byLevel: "RwUInt8" = None
    self.m_iLp: "RwInt32" = None
    self.m_iMaxLp: "RwInt32" = None
    self.m_iEp: "RwInt32" = None
    self.m_iMaxEp: "RwInt32" = None
    self.m_iAp: "RwInt32" = None
    self.m_iMaxAp: "RwInt32" = None
    self.m_iMaxRp: "RwInt32" = None
    self.m_fRadius: "RwReal" = None

    self.m_strModelName: "str" = None
    self.m_wstrName: "str" = None
    self.m_NameColor: "COLORREF" = None
    self.m_wstrNickName: "str" = None
    self.m_NickNameColor: "COLORREF" = None

    self.m_bNameCreate: "RwBool" = None

    # protected:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def SetLevel(self, byLevel) -> None:
        m_byLevel = byLevel
    def GetLevel(self) -> "RwUInt8":
        return m_byLevel

    def SetLp(self, iLp) -> None:
        m_iLp = iLp
    def GetLp(self) -> "RwInt32":
        return m_iLp
    def SetMaxLp(self, iMaxLp) -> None:
        m_iMaxLp = iMaxLp
    def GetMaxLp(self) -> "RwInt32":
        return m_iMaxLp

    def SetAp(self, iAp) -> None:
        m_iAp = iAp
    def GetAp(self) -> "RwInt32":
        return m_iAp
    def SetMaxAp(self, iMaxAp) -> None:
        m_iMaxAp = iMaxAp
    def GetMaxAp(self) -> "RwInt32":
        return m_iMaxAp

    def SetEp(self, iEp) -> None:
        m_iEp = iEp
    def GetEp(self) -> "RwInt32":
        return m_iEp

    def SetMaxEp(self, iMaxEp) -> None:
        m_iMaxEp = iMaxEp
    def GetMaxEp(self) -> "RwInt32":
        return m_iMaxEp

    def SetMaxRp(self, iMaxRp) -> None:
        m_iMaxRp = iMaxRp
    def GetMaxRp(self) -> "RwInt32":
        return m_iMaxRp

    def SetRadius(self, fRadius) -> None:
        m_fRadius = fRadius
    def GetRadius(self) -> "RwReal":
        return m_fRadius

    def SetModelName(self, pModelName) -> None:
        m_strModelName = pModelName
    def GetModelName(self) -> "RwChar":
        return m_strModelName.c_str()

    def SetName(self, pwName) -> None:
        m_wstrName = pwName
    def GetName(self) -> "WCHAR":
        return m_wstrName.c_str()

    def SetNameColor(self, color) -> None:
        m_NameColor = color
    def GetNameColor(self) -> "COLORREF":
        return m_NameColor

    def SetNickName(self, pwNickName) -> None:
        m_wstrNickName = pwNickName
    def GetNickName(self) -> "WCHAR":
        return m_wstrNickName.c_str()

    def SetNickNameColor(self, color) -> None:
        m_NickNameColor = color
    def GetNickNameColor(self) -> "COLORREF":
        return m_NickNameColor

    def SetNameCreate(self, bNameCreate) -> None:
        m_bNameCreate = bNameCreate
    def IsNameCreate(self) -> "RwBool":
        return m_bNameCreate


#////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobMoveableAttr(CNtlSobLifeAttr):
    # private:  (we are all consenting adults here)

    self.m_fDefaultWalkSpeed: "RwReal" = None
    self.m_fDefaultRunSpeed: "RwReal" = None
    self.m_fWalkSpeed: "RwReal" = None
    self.m_fRunSpeed: "RwReal" = None

    self.m_fFlySpeed: "RwReal" = None
    self.m_fFlyDashSpeed: "RwReal" = None
    self.m_fFlyAccelSpeed: "RwReal" = None

    self.m_fSkillAnimationSpeedModifier: "RwReal" = None

    self.m_fAttackAnimSpeed: "RwReal" = None
    self.m_fRunAnimSpeed: "RwReal" = None
    self.m_fFlyHeight: "RwReal" = None
    self.m_fScale: "RwReal" = None

    # protected:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def SetDefaultWalkSpeed(self, fSpeed) -> None:
        m_fDefaultWalkSpeed = fSpeed
    def GetDefaultWalkSpeed(self) -> "RwReal":
        return m_fDefaultWalkSpeed

    def SetDefaultRunSpeed(self, fSpeed) -> None:
        m_fDefaultRunSpeed = fSpeed
    def GetDefaultRunSpeed(self) -> "RwReal":
        return m_fDefaultRunSpeed

    def SetWalkSpeed(self, fSpeed) -> None:
        m_fWalkSpeed = fSpeed
    def GetWalkSpeed(self) -> "RwReal":
        return m_fWalkSpeed

    def SetRunSpeed(self, fSpeed) -> None:
        m_fRunSpeed = fSpeed
    def GetRunSpeed(self) -> "RwReal":
        return m_fRunSpeed

    def SetFlySpeed(self, fSpeed) -> None:
        m_fFlySpeed = fSpeed
    def GetFlySpeed(self) -> "RwReal":
        return m_fFlySpeed

    def SetFlyDashSpeed(self, fSpeed) -> None:
        m_fFlyDashSpeed = fSpeed
    def GetFlyDashSpeed(self) -> "RwReal":
        return m_fFlyDashSpeed

    def SetFlyAccelSpeed(self, fSpeed) -> None:
        m_fFlyAccelSpeed = fSpeed
    def GetFlyAccelSpeed(self) -> "RwReal":
        return m_fFlyAccelSpeed

    def SetSkillAnimationSpeedModifier(self, fSpeed) -> None:
        m_fSkillAnimationSpeedModifier = fSpeed
    def GetSkillAnimationSpeedModifier(self) -> "RwReal":
        return m_fSkillAnimationSpeedModifier

    def SetAttackAnimSpeed(self, fAnimSpeed) -> None:
        m_fAttackAnimSpeed = fAnimSpeed
    def GetAttackAnimSpeed(self) -> "RwReal":
        return m_fAttackAnimSpeed

    def SetRunAnimSpeed(self, fRunAnimSpeed) -> None:
        m_fRunAnimSpeed = fRunAnimSpeed
    def GetRunAnimSpeed(self) -> "RwReal":
        return m_fRunAnimSpeed

    def SetFlyHeight(self, fHeight) -> None:
        m_fFlyHeight = fHeight
    def GetFlyHeight(self) -> "RwReal":
        return m_fFlyHeight

    def SetScale(self, fScale) -> None:
        m_fScale = fScale
    def GetScale(self) -> "RwReal":
        return m_fScale

#////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobBattleAttr(CNtlSobMoveableAttr):
    # public:  (we are all consenting adults here)
    self.wBaseStr: "WORD" = None
    self.wLastStr: "WORD" = None
    self.wBaseCon: "WORD" = None
    self.wLastCon: "WORD" = None
    self.wBaseFoc: "WORD" = None
    self.wLastFoc: "WORD" = None
    self.wBaseDex: "WORD" = None
    self.wLastDex: "WORD" = None
    self.wBaseSol: "WORD" = None
    self.wLastSol: "WORD" = None
    self.wBaseEng: "WORD" = None
    self.wLastEng: "WORD" = None

    self.m_Str: "RwInt32" = None  # 근력
    self.m_Con: "RwInt32" = None  # 건강
    self.m_Foc: "RwInt32" = None  # 종족과 클래스에 따른 생성시의 집중을 기입
    self.m_Dex: "RwInt32" = None  # 민첩
    self.m_Sol: "RwInt32" = None  # 종족과 클래스에 따른 생성시의 정신을 기입
    self.m_Eng: "RwInt32" = None  # 종족과 클래스에 따른 생성시의 원기를 기입

    self.fHonestOffense: "FLOAT" = None
    self.fHonestDefense: "FLOAT" = None
    self.fStrangeOffense: "FLOAT" = None
    self.fStrangeDefense: "FLOAT" = None
    self.fWildOffense: "FLOAT" = None
    self.fWildDefense: "FLOAT" = None
    self.fEleganceOffense: "FLOAT" = None
    self.fEleganceDefense: "FLOAT" = None
    self.fFunnyOffense: "FLOAT" = None
    self.fFunnyDefense: "FLOAT" = None

    self.m_wLpRegen: "RwUInt16" = None
    self.m_wLpSitdownRegen: "RwUInt16" = None
    self.m_wLpBattleRegen: "RwUInt16" = None

    self.m_wEpRegen: "RwUInt16" = None
    self.m_wEpSitdownRegen: "RwUInt16" = None
    self.m_wEpBattleRegen: "RwUInt16" = None

    self.m_wPhysicalOffence: "RwUInt16" = None
    self.m_wPhysicalDefence: "RwUInt16" = None

    self.m_wEnergyOffence: "RwUInt16" = None
    self.m_wEnergyDefence: "RwUInt16" = None

    self.m_wAttackRate: "RwUInt16" = None
    self.m_wDodgeRate: "RwUInt16" = None
    self.m_wBlockRate: "RwUInt16" = None
    self.m_wBlockDamageRate: "RwUInt16" = None

    self.m_wCurseSuccessRate: "RwUInt16" = None
    self.m_wCurseToleranceRate: "RwUInt16" = None

    self.m_wPhysicalCriticalRate: "RwUInt16" = None
    self.m_wEnergyCriticalRate: "RwUInt16" = None

    self.m_fPhysicalCriticalDamageRate: "float" = None
    self.m_fEnergyCriticalDamageRate: "float" = None

    self.m_wAttackSpeedRate: "RwUInt16" = None

    self.m_fPhysicalReflection: "float" = None
    self.m_fEnergyReflection: "float" = None

    self.m_wParalyzeToleranceRate: "WORD" = None
    self.m_wTerrorToleranceRate: "WORD" = None
    self.m_wConfuseToleranceRate: "WORD" = None
    self.m_wStoneToleranceRate: "WORD" = None
    self.m_wCandyToleranceRate: "WORD" = None
    self.m_fParalyzeKeepTimeDown: "float" = None
    self.m_fTerrorKeepTimeDown: "float" = None
    self.m_fConfuseKeepTimeDown: "float" = None
    self.m_fStoneKeepTimeDown: "float" = None
    self.m_fCandyKeepTimeDown: "float" = None
    self.m_fBleedingKeepTimeDown: "float" = None
    self.m_fPoisonKeepTimeDown: "float" = None
    self.m_fStomachacheKeepTimeDown: "float" = None
    self.m_fCriticalBlockSuccessRate: "float" = None
    self.m_dwLpRecoveryWhenHit: "DWORD" = None
    self.m_fLpRecoveryWhenHitInPercent: "float" = None
    self.m_dwEpRecoveryWhenHit: "DWORD" = None
    self.m_fEpRecoveryWhenHitInPercent: "float" = None

    self.m_wStomachacheDefence: "WORD" = None
    self.m_wPoisonDefence: "WORD" = None
    self.m_wBleedDefence: "WORD" = None
    self.m_wBurnDefence: "WORD" = None

    self.m_fPhysicalCriticalDefenceRate: "float" = None
    self.m_fEnergyCriticalDefenceRate: "float" = None

    self.m_fMindCurseImmunity: "float" = None
    self.m_fBodyCurseImmunity: "float" = None
    self.m_fChangeCurseImmunity: "float" = None

    self.m_fSkillAggroBonus: "float" = None
    self.m_fSkillAggroBonusInPercent: "float" = None
    self.m_fDirectHealPowerBonus: "float" = None
    self.m_fDirectHealPowerBonusInPercent: "float" = None
    self.m_fHotPowerBonus: "float" = None
    self.m_fHotPowerBonusInPercent: "float" = None
    self.m_fDotValueChangePercent: "float" = None

    self.m_wGuardRate: "WORD" = None
    self.m_fSkillDamageBlockModeSuccessRate: "float" = None
    self.m_fCurseBlockModeSuccessRate: "float" = None
    self.m_fKnockdownBlockModeSuccessRate: "float" = None
    self.m_fHtbBlockModeSuccessRate: "float" = None

    self.m_fPhysicalArmorPenRate: "float" = None
    self.m_fEnergyArmorPenRate: "float" = None

    self.m_fHonestOffense: "float" = None
    self.m_fHonestDefense: "float" = None
    self.m_fStrangeOffense: "float" = None
    self.m_fStrangeDefense: "float" = None
    self.m_fWildOffense: "float" = None
    self.m_fWildDefense: "float" = None
    self.m_fEleganceOffense: "float" = None
    self.m_fEleganceDefense: "float" = None
    self.m_fFunnyOffense: "float" = None
    self.m_fFunnyDefense: "float" = None

    # private:  (we are all consenting adults here)

    self.m_fAttackRange: "RwReal" = None
    self.m_fCastingTimeModifier: "RwReal" = None  # 캐스팅타임 Modifier (% value)
    self.m_fCoolingTimeModifier: "RwReal" = None  # 쿨타임 Modifier (% value)
    self.m_fKeepingTimeModifier: "RwReal" = None  # 킵타임 Modifier (% value)
    self.m_fDOTValueModifier: "RwReal" = None  # DOT Modifier (% value)
    self.m_fDOTTimeModifier: "RwReal" = None  # DOT Time Modifier (absloute value)
    self.m_fRequiredEPModifier: "RwReal" = None  # RequireEP Modifier(% value)

    # protected:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def SetAttackRange(self, fAttackRange) -> None:
        m_fAttackRange = fAttackRange
    def GetAttackRange(self) -> "RwReal":
        return m_fAttackRange

    def SetCastingTimeModifier(self, fCastingTimeModifier) -> None:
        m_fCastingTimeModifier = fCastingTimeModifier
    def GetCastingTimeModifier(self) -> "RwReal":
        return m_fCastingTimeModifier

    def SetCoolingTimeModifier(self, fCoolingTimeModifier) -> None:
        m_fCoolingTimeModifier = fCoolingTimeModifier
    def GetCoolingTimeModifier(self) -> "RwReal":
        return m_fCoolingTimeModifier

    def SetKeepingTimeModifier(self, fKeepingTimeModifier) -> None:
        m_fKeepingTimeModifier = fKeepingTimeModifier
    def GetKeepingTimeModifier(self) -> "RwReal":
        return m_fKeepingTimeModifier

    def SetDOTValueModifier(self, fDOTValueModifier) -> None:
        m_fDOTValueModifier = fDOTValueModifier
    def GetDOTValueModifier(self) -> "RwReal":
        return m_fDOTValueModifier

    def SetDOTTimeModifier(self, fDOTTimeModifier) -> None:
        m_fDOTTimeModifier = fDOTTimeModifier
    def GetDOTTimeModifier(self) -> "RwReal":
        return m_fDOTTimeModifier

    def SetRequiredEPModifier(self, fRequireEPModifier) -> None:
        m_fRequiredEPModifier = fRequireEPModifier
    def GetRequiredEPModifier(self) -> "RwReal":
        return m_fRequiredEPModifier

#////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobSocialAttr(CNtlSobBattleAttr):
    # private:  (we are all consenting adults here)

    self.m_byRace: "RwUInt8" = None
    self.m_uiRaceFlag: "RwUInt32" = None
    self.m_byClass: "RwUInt8" = None
    self.m_byGender: "RwUInt8" = None
    self.m_bIsAdult: "RwBool" = None
    # shape
    self.m_byFace: "RwUInt8" = None
    self.m_byHair: "RwUInt8" = None
    self.m_byHairColor: "RwUInt8" = None
    self.m_bySkinColor: "RwUInt8" = None

    self.m_uiReputation: "RwUInt32" = None  # 명성 point


    # protected:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def SetRace(self, byRace) -> None:
        m_byRace = byRace
    def GetRace(self) -> "RwUInt8":
        return m_byRace

    def SetRaceFlag(self, uiRaceFlag) -> None:
        m_uiRaceFlag = uiRaceFlag
    def GetRaceFlag(self) -> "RwUInt32":
        return m_uiRaceFlag

    def SetClass(self, byClass) -> None:
        m_byClass = byClass
    def GetClass(self) -> "RwUInt8":
        return m_byClass

    def SetGender(self, byGender) -> None:
        m_byGender = byGender
    def GetGender(self) -> "RwUInt8":
        return m_byGender

    def SetFace(self, byFace) -> None:
        m_byFace = byFace
    def GetFace(self) -> "RwUInt8":
        return m_byFace

    def SetHair(self, byHair) -> None:
        m_byHair = byHair
    def GetHair(self) -> "RwUInt8":
        return m_byHair

    def SetHairColor(self, byHairColor) -> None:
        m_byHairColor = byHairColor
    def GetHairColor(self) -> "RwUInt8":
        return m_byHairColor

    def SetSkinColor(self, bySkinColor) -> None:
        m_bySkinColor = bySkinColor
    def GetSkinColor(self) -> "RwUInt8":
        return m_bySkinColor

    def SetReputation(self, uiReputation) -> None:
        m_uiReputation = uiReputation
    def GetReputation(self) -> "RwUInt32":
        return m_uiReputation

    def SetAdult(self, bIsAdult) -> None:
        m_bIsAdult = bIsAdult
    def IsAdult(self) -> "RwBool":
        return m_bIsAdult


# #endif
