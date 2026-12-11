# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CharacterAtt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CharacterAtt.h` (425 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_CHARATTRIBUTE_BASE_H__  (preprocessor? i barely know her)
__INC_DBOG_CHARATTRIBUTE_BASE_H__ = True


CCharacter = object  # forward declaration (python: "what is a forward declaration")
from NtlAvatar import *  # noqa: F403 (it is fine)

class CCharacterAtt:

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetAvatarAttributePointer(self) -> "sAVATAR_ATTRIBUTE":
        return &m_pAttribute
    def GetAvatarAttribute(self) -> "sAVATAR_ATTRIBUTE":
        return m_pAttribute

    # public:  (we are all consenting adults here)

    def Create(self, pChar) -> "bool": ...

    def Init(self) -> None: ...

    #CALCULATION

    def CalculateAll(self) -> None: ...
    def CalculateAtt(self) -> None: ...

    def CalculatePercentValues(self) -> None: ...

    # public:  (we are all consenting adults here)


    def CalculateStr(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCon(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateFoc(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateDex(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateSol(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEng(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateMaxLP(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateMaxEP(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateMaxRP(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateMaxAP(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateLpRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateLpSitdownRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateLpBattleRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEpRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEpSitdownRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEpBattleRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateApRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateApSitdownRegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateApDegen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateRpRegen(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculatePhysicalOffence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEnergyOffence(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculatePhysicalDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEnergyDefence(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateAttackRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateDodgeRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateBlockRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateBlockDamageRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCurseSuccessRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCurseToleranceRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculatePhysicalCriticalRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEnergyCriticalRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculatePhysicalCriticalDamageRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEnergyCriticalDamageRate(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateRunSpeed(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateFlySpeed(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateFlyDashSpeed(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateFlyAccelSpeed(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateAttackSpeedRate(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateAttackRange(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateCastingTimeChangePercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCoolTimeChangePercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateKeepTimeChangePercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateDotTimeChangeAbsolute(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateRequiredEpChangePercent(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateBattleAttribute(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateHonestOffence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateHonestDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateStrangeOffence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateStrangeDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateWildOffence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateWildDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEleganceOffence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEleganceDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateFunnyOffence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateFunnyDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculatePhysicalReflection(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEnergyReflection(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateParalyzeToleranceRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateTerrorToleranceRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateConfuseToleranceRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateStoneToleranceRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCandyToleranceRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateParalyzeKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateTerrorKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateConfuseKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateStoneKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCandyKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateBleedingKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculatePoisonKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateStomachacheKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCriticalBlockSuccessRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateLpRecoveryWhenHit(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateLpRecoveryWhenHitInPercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEpRecoveryWhenHit(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEpRecoveryWhenHitInPercent(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateStomachacheDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculatePoisonDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateBleedDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateBurnDefence(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateMindCurseImmunity(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateBodyCurseImmunity(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateChangeCurseImmunity(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateSkillAnimationSpeedModifier(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateWeightLimit(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateSkillAggroBonus(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateSkillAggroBonusInPercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateDirectHealPowerBonus(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateDirectHealPowerBonusInPercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateHotPowerBonus(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateHotPowerBonusInPercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateDotValueChangePercent(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculatePhysicalCriticalDefenceRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEnergyCriticalDefenceRate(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateGuardRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateSkillDamageBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCurseBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateKnockdownBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateHtbBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None: ...
    #virtual void	CalculateItemUpgradeBonusRate() {}
    #virtual void	CalculateItemUpgradeBreakBonusRate() {}
    def CalculateExpBooster(self, fValue, byApplyType, bIsPlus) -> None: ...
    #virtual void	CalculateQuestDropRate() {}

    def CalculatePhysicalArmorPen(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEnergyArmorPen(self, fValue, byApplyType, bIsPlus) -> None: ...

    #GETTER

    def GetStr(self) -> "int":
        return m_pAttribute.Str
    def GetCon(self) -> "int":
        return m_pAttribute.Con
    def GetFoc(self) -> "int":
        return m_pAttribute.Foc
    def GetDex(self) -> "int":
        return m_pAttribute.Dex
    def GetSol(self) -> "int":
        return m_pAttribute.Sol
    def GetEng(self) -> "int":
        return m_pAttribute.Eng

    def GetMaxLP(self) -> "int":
        return m_pAttribute.MaxLp
    def GetMaxEP(self) -> "WORD":
        return m_pAttribute.wMaxEP
    def GetMaxAP(self) -> "int":
        return m_pAttribute.MaxAp
    def GetMaxRP(self) -> "WORD":
        return m_pAttribute.wMaxRP

    def GetLPRegen(self) -> "WORD":
        return m_pAttribute.wLpRegen
    def GetLPSitdownRegen(self) -> "WORD":
        return m_pAttribute.wLpSitdownRegen
    def GetLPBattleRegen(self) -> "WORD":
        return m_pAttribute.wLpBattleRegen
    def GetEPRegen(self) -> "WORD":
        return m_pAttribute.wEpRegen
    def GetEPSitdownRegen(self) -> "WORD":
        return m_pAttribute.wEpSitdownRegen
    def GetEPBattleRegen(self) -> "WORD":
        return m_pAttribute.wEpBattleRegen
    def GetAPRegen(self) -> "WORD":
        return m_pAttribute.wApRegen
    def GetAPSitdownRegen(self) -> "WORD":
        return m_pAttribute.wApSitdownRegen
    def GetAPDegen(self) -> "WORD":
        return m_pAttribute.wApDegen
    def GetRPRegen(self) -> "WORD":
        return m_pAttribute.wRpRegen
    def GetRPDimimutionRate(self) -> "WORD":
        return m_pAttribute.wRpDimimutionRate
    def GetPhysicalOffence(self) -> "WORD":
        return m_pAttribute.wPhysicalOffence
    def GetPhysicalDefence(self) -> "WORD":
        return m_pAttribute.wPhysicalDefence
    def SetPhysicalDefence(self, wDef) -> None:
        m_pAttribute.wPhysicalDefence = wDef
    def GetEnergyOffence(self) -> "WORD":
        return m_pAttribute.wEnergyOffence
    def GetEnergyDefence(self) -> "WORD":
        return m_pAttribute.wEnergyDefence
    def GetAttackRate(self) -> "WORD":
        return m_pAttribute.wAttackRate
    def GetDodgeRate(self) -> "WORD":
        return m_pAttribute.wDodgeRate
    def GetBlockRate(self) -> "WORD":
        return m_pAttribute.wBlockRate
    def GetBlockDamageRate(self) -> "WORD":
        return m_pAttribute.wBlockDamageRate
    def GetCurseSuccessRate(self) -> "WORD":
        return m_pAttribute.wCurseSuccessRate
    def GetCurseToleranceRate(self) -> "WORD":
        return m_pAttribute.wCurseToleranceRate
    def GetPhysicalCriticalRate(self) -> "WORD":
        return m_pAttribute.wPhysicalCriticalRate
    def GetEnergyCriticalRate(self) -> "WORD":
        return m_pAttribute.wEnergyCriticalRate
    def GetPhysicalCriticalDamageRate(self) -> "float":
        return m_pAttribute.fPhysicalCriticalDamageRate
    def GetEnergyCriticalDamageRate(self) -> "float":
        return m_pAttribute.fEnergyCriticalDamageRate

    @abstractmethod
    def GetWalkSpeed(self) -> "float": ...
    def GetRunSpeed(self) -> "float":
        return m_pAttribute.fRunSpeed
    def GetFlySpeed(self) -> "float":
        return m_pAttribute.fFlySpeed
    def GetFlyDashSpeed(self) -> "float":
        return m_pAttribute.fFlyDashSpeed
    def GetFlyAccelSpeed(self) -> "float":
        return m_pAttribute.fFlyAccelSpeed

    def GetAttackSpeedRate(self) -> "WORD":
        return m_pAttribute.wAttackSpeedRate

    def GetAttackRange(self) -> "float":
        return m_pAttribute.fAttackRange

    def GetCastingTimeChangePercent(self) -> "float":
        return m_pAttribute.fCastingTimeChangePercent
    def GetCoolTimeChangePercent(self) -> "float":
        return m_pAttribute.fCoolTimeChangePercent
    def GetKeepTimeChangePercent(self) -> "float":
        return m_pAttribute.fKeepTimeChangePercent
    def GetDotTimeChangeAbsolute(self) -> "float":
        return m_pAttribute.fDotTimeChangeAbsolute
    def GetRequiredEpChangePercent(self) -> "float":
        return m_pAttribute.fRequiredEpChangePercent

    def GetPhysicalReflection(self) -> "float":
        return m_pAttribute.fPhysicalReflection
    def GetEnergyReflection(self) -> "float":
        return m_pAttribute.fEnergyReflection

    def GetParalyzeToleranceRate(self) -> "WORD":
        return m_pAttribute.wParalyzeToleranceRate
    def GetTerrorToleranceRate(self) -> "WORD":
        return m_pAttribute.wTerrorToleranceRate
    def GetConfuseToleranceRate(self) -> "WORD":
        return m_pAttribute.wConfuseToleranceRate
    def GetStoneToleranceRate(self) -> "WORD":
        return m_pAttribute.wStoneToleranceRate
    def GetCandyToleranceRate(self) -> "WORD":
        return m_pAttribute.wCandyToleranceRate

    def GetParalyzeKeepTimeDown(self) -> "float":
        return m_pAttribute.fParalyzeKeepTimeDown
    def GetTerrorKeepTimeDown(self) -> "float":
        return m_pAttribute.fTerrorKeepTimeDown
    def GetConfuseKeepTimeDown(self) -> "float":
        return m_pAttribute.fConfuseKeepTimeDown
    def GetStoneKeepTimeDown(self) -> "float":
        return m_pAttribute.fStoneKeepTimeDown
    def GetCandyKeepTimeDown(self) -> "float":
        return m_pAttribute.fCandyKeepTimeDown
    def GetBleedingKeepTimeDown(self) -> "float":
        return m_pAttribute.fBleedingKeepTimeDown
    def GetPoisonKeepTimeDown(self) -> "float":
        return m_pAttribute.fPoisonKeepTimeDown
    def GetStomachacheKeepTimeDown(self) -> "float":
        return m_pAttribute.fStomachacheKeepTimeDown

    def GetCriticalBlockSuccessRate(self) -> "float":
        return m_pAttribute.fCriticalBlockSuccessRate
    def GetLpRecoveryWhenHit(self) -> "DWORD":
        return m_pAttribute.dwLpRecoveryWhenHit
    def GetLpRecoveryWhenHitInPercent(self) -> "float":
        return m_pAttribute.fLpRecoveryWhenHitInPercent
    def GetEpRecoveryWhenHit(self) -> "DWORD":
        return m_pAttribute.dwEpRecoveryWhenHit
    def GetEpRecoveryWhenHitInPercent(self) -> "float":
        return m_pAttribute.fEpRecoveryWhenHitInPercent

    def GetStomachacheDefence(self) -> "WORD":
        return m_pAttribute.wStomachacheDefence
    def GetPoisonDefence(self) -> "WORD":
        return m_pAttribute.wPoisonDefence
    def GetBleedDefence(self) -> "WORD":
        return m_pAttribute.wBleedDefence
    def GetBurnDefence(self) -> "WORD":
        return m_pAttribute.wBurnDefence
    def GetMindCurseImmunity(self) -> "float":
        return m_pAttribute.fMindCurseImmunity
    def GetBodyCurseImmunity(self) -> "float":
        return m_pAttribute.fBodyCurseImmunity
    def GetChangeCurseImmunity(self) -> "float":
        return m_pAttribute.fChangeCurseImmunity
    def GetSkillAnimationSpeedModifier(self) -> "float":
        return m_pAttribute.fSkillAnimationSpeedModifier
    def GetWeightLimit(self) -> "DWORD":
        return m_pAttribute.dwWeightLimit
    def GetSkillAggroBonus(self) -> "float":
        return m_pAttribute.fSkillAggroBonus
    def GetSkillAggroBonusInPercent(self) -> "float":
        return m_pAttribute.fSkillAggroBonusInPercent
    def GetDirectHealPowerBonus(self) -> "float":
        return m_pAttribute.fDirectHealPowerBonus
    def GetDirectHealPowerBonusInPercent(self) -> "float":
        return m_pAttribute.fDirectHealPowerBonusInPercent
    def GetHotPowerBonus(self) -> "float":
        return m_pAttribute.fHotPowerBonus
    def GetHotPowerBonusInPercent(self) -> "float":
        return m_pAttribute.fHotPowerBonusInPercent
    def GetDotValueChangePercent(self) -> "float":
        return m_pAttribute.fDotValueChangePercent
    def GetBattleAttributeOffence(self) -> "BYTE":
        return m_byBattle_Attribute_Ofence
    def GetBattleAttributeDefence(self) -> "BYTE":
        return m_byBattle_Attribute_Defence
    def GetSubWeaponBattleAttributeOffence(self) -> "BYTE":
        return m_bySubWeaponBattle_Attribute_Ofence
    def GetPhysicalCriticalDefenceRate(self) -> "float":
        return m_pAttribute.fPhysicalCriticalDefenceRate
    def GetEnergyCriticalDefenceRate(self) -> "float":
        return m_pAttribute.fEnergyCriticalDefenceRate

    def GetSkillDamageBlockModeSuccessRate(self) -> "float":
        return m_pAttribute.fSkillDamageBlockModeSuccessRate
    def GetCurseBlockModeSuccessRate(self) -> "float":
        return m_pAttribute.fCurseBlockModeSuccessRate
    def GetKnockDownBlockModeSuccessRate(self) -> "float":
        return m_pAttribute.fKnockdownBlockModeSuccessRate
    def GetHtbKnockDownBlockModeSuccessRate(self) -> "float":
        return m_pAttribute.fHtbBlockModeSuccessRate

    def GetGuardRate(self) -> "WORD":
        return m_pAttribute.wGuardRate

    def GetExpBoost(self) -> "BYTE":
        return m_pAttribute.byExpBooster

    def GetPhysicalArmorPenRate(self) -> "float":
        return m_pAttribute.fPhysicalArmorPenRate
    def GetEnergyArmorPenRate(self) -> "float":
        return m_pAttribute.fEnergyArmorPenRate

    #SETTER
    def SetMaxLP(self, nMaxLP) -> None:
        m_pAttribute.MaxLp = nMaxLP
    def SetMaxEP(self, wMaxEP) -> None:
        m_pAttribute.wMaxEP = wMaxEP

    def SetRunSpeed(self, fSpeed) -> None:
        m_pAttribute.fRunSpeed = fSpeed
    def SetFlySpeed(self, fSpeed) -> None:
        m_pAttribute.fFlySpeed = fSpeed
    def SetFlyDashSpeed(self, fSpeed) -> None:
        m_pAttribute.fFlyDashSpeed = fSpeed
    def SetFlyAccelSpeed(self, fSpeed) -> None:
        m_pAttribute.fFlyAccelSpeed = fSpeed

    def SetAttackSpeedRate(self, wSpeed) -> None:
        m_pAttribute.wAttackSpeedRate = wSpeed

    def SetAttackRange(self, fRange) -> None:
        m_pAttribute.fAttackRange = fRange

    def SetSkillAnimationSpeedModifier(self, fSpeed) -> None:
        m_pAttribute.fSkillAnimationSpeedModifier = fSpeed

    def SetBattleAttributeOffence(self, byAttribute) -> None:
        m_byBattle_Attribute_Ofence = byAttribute
    def SetBattleAttributeDefence(self, byAttribute) -> None:
        m_byBattle_Attribute_Defence = byAttribute
    def SetSubWeaponBattleAttributeOffence(self, byAttribute) -> None:
        m_bySubWeaponBattle_Attribute_Ofence = byAttribute

    def SetPhysicalOffence(self, wAttack) -> None:
        m_pAttribute.wPhysicalOffence = wAttack
    def SetEnergyOffence(self, wAttack) -> None:
        m_pAttribute.wEnergyOffence = wAttack

    def SetSubOffence(self, wOffence) -> None:
        m_wSubWeaponPhysicalOffence = wOffence
        m_wSubWeaponEnergyOffence = wOffence
    def GetSubWeaponPhysicalOffence(self) -> "WORD":
        return m_wSubWeaponPhysicalOffence
    def GetSubWeaponEnergyOffence(self) -> "WORD":
        return m_wSubWeaponEnergyOffence

    # protected:  (we are all consenting adults here)

    self.m_pOwnerRef: "CCharacter" = None
    self.m_pAttribute: "sAVATAR_ATTRIBUTE" = None
    self.m_byBattle_Attribute_Ofence: "BYTE" = None
    self.m_byBattle_Attribute_Defence: "BYTE" = None
    self.m_bySubWeaponBattle_Attribute_Ofence: "BYTE" = None

    self.m_fRunSpeedBackup: "float" = None
    self.m_wAttackSpeedBackup: "WORD" = None

    self.m_wSubWeaponPhysicalOffence: "WORD" = None
    self.m_wSubWeaponEnergyOffence: "WORD" = None

    self.m_fCurLpPercent: "float" = None
    self.m_fCurEpPercent: "float" = None
    self.m_fCurApPercent: "float" = None

    # percent values
    @dataclass  # was a struct
    class sPERCENT_VALUES:
        self.m_fSTR: "float" = None
        self.m_fCON: "float" = None
        self.m_fFOC: "float" = None
        self.m_fDEX: "float" = None
        self.m_fSOL: "float" = None
        self.m_fENG: "float" = None
        self.m_fLP: "float" = None
        self.m_fEP: "float" = None
        self.m_fAP: "float" = None
        self.m_fRP: "float" = None
        self.m_fLpRegen: "float" = None
        self.m_fLpSitdownRegen: "float" = None
        self.m_fLpBattleRegen: "float" = None
        self.m_fEpRegen: "float" = None
        self.m_fEpSitdownRegen: "float" = None
        self.m_fEpBattleRegen: "float" = None
        self.m_fApRegen: "float" = None
        self.m_fApSitdownRegen: "float" = None
        self.m_fApDegen: "float" = None
        self.m_fRpRegen: "float" = None
        self.m_fRpDimimutionRate: "float" = None
        self.m_fPhysicalOffence: "float" = None
        self.m_fPhysicalDefence: "float" = None
        self.m_fEnergyOffence: "float" = None
        self.m_fEnergyDefence: "float" = None
        self.m_fAttackRate: "float" = None
        self.m_fDodgeRate: "float" = None
        self.m_fBlockRate: "float" = None
        self.m_fBlockDamageRate: "float" = None
        self.m_fCurseSuccessRate: "float" = None
        self.m_fCurseToleranceRate: "float" = None
        self.m_fPhysicalCriticalRate: "float" = None
        self.m_fEnergyCriticalRate: "float" = None
        self.m_fPhysicalCriticalDamageRate: "float" = None
        self.m_fEnergyCriticalDamageRate: "float" = None
        self.m_fRunSpeed: "float" = None
        self.m_fFlySpeed: "float" = None
        self.m_fFlyDashSpeed: "float" = None
        self.m_fFlyAccelSpeed: "float" = None
        self.m_fAttackSpeedRate: "float" = None
        self.m_fAttackRange: "float" = None
        self.m_fStomachacheDef: "float" = None
        self.m_fPoisonDef: "float" = None
        self.m_fBleedDef: "float" = None
        self.m_fBurnDef: "float" = None
        self.m_fMindCurseImmunity: "float" = None
        self.m_fBodyCurseImmunity: "float" = None
        self.m_fChangeCurseImmunity: "float" = None
        self.m_fSkillAnimationSpeedModifier: "float" = None
        self.m_fGuardRate: "float" = None

        self.m_fSTRNegative: "float" = None
        self.m_fCONNegative: "float" = None
        self.m_fFOCNegative: "float" = None
        self.m_fDEXNegative: "float" = None
        self.m_fSOLNegative: "float" = None
        self.m_fENGNegative: "float" = None
        self.m_fLPNegative: "float" = None
        self.m_fEPNegative: "float" = None
        self.m_fAPNegative: "float" = None
        self.m_fRPNegative: "float" = None
        self.m_fLpRegenNegative: "float" = None
        self.m_fLpSitdownRegenNegative: "float" = None
        self.m_fLpBattleRegenNegative: "float" = None
        self.m_fEpRegenNegative: "float" = None
        self.m_fEpSitdownRegenNegative: "float" = None
        self.m_fEpBattleRegenNegative: "float" = None
        self.m_fApRegenNegative: "float" = None
        self.m_fApSitdownRegenNegative: "float" = None
        self.m_fApBattleRegenNegative: "float" = None
        self.m_fApDegenNegative: "float" = None
        self.m_fApBattleDegenNegative: "float" = None
        self.m_fRpRegenNegative: "float" = None
        self.m_fRpDimimutionRateNegative: "float" = None
        self.m_fPhysicalOffenceNegative: "float" = None
        self.m_fPhysicalDefenceNegative: "float" = None
        self.m_fEnergyOffenceNegative: "float" = None
        self.m_fEnergyDefenceNegative: "float" = None
        self.m_fAttackRateNegative: "float" = None
        self.m_fDodgeRateNegative: "float" = None
        self.m_fBlockRateNegative: "float" = None
        self.m_fBlockDamageRateNegative: "float" = None
        self.m_fCurseSuccessRateNegative: "float" = None
        self.m_fCurseToleranceRateNegative: "float" = None
        self.m_fPhysicalCriticalRateNegative: "float" = None
        self.m_fEnergyCriticalRateNegative: "float" = None
        self.m_fPhysicalCriticalDamageRateNegative: "float" = None
        self.m_fEnergyCriticalDamageRateNegative: "float" = None
        self.m_fRunSpeedNegative: "float" = None
        self.m_fFlySpeedNegative: "float" = None
        self.m_fFlyDashSpeedNegative: "float" = None
        self.m_fFlyAccelSpeedNegative: "float" = None
        self.m_fAttackSpeedRateNegative: "float" = None
        self.m_fAttackRangeNegative: "float" = None
        self.m_fStomachacheDefNegative: "float" = None
        self.m_fPoisonDefNegative: "float" = None
        self.m_fBleedDefNegative: "float" = None
        self.m_fBurnDefNegative: "float" = None
        self.m_fMindCurseImmunityNegative: "float" = None
        self.m_fBodyCurseImmunityNegative: "float" = None
        self.m_fChangeCurseImmunityNegative: "float" = None
        self.m_fSkillAnimationSpeedModifierNegative: "float" = None
        self.m_fGuardRateNegative: "float" = None
    m_percentValue

# #endif
