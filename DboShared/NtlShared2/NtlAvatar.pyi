# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlAvatar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlAvatar.h` (461 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class eATTRIBUTE_TO_UPDATE(IntEnum):
    ATTRIBUTE_TO_UPDATE_STR_LAST = auto()
    ATTRIBUTE_TO_UPDATE_CON_LAST = auto()
    ATTRIBUTE_TO_UPDATE_FOC_LAST = auto()
    ATTRIBUTE_TO_UPDATE_DEX_LAST = auto()
    ATTRIBUTE_TO_UPDATE_SOL_LAST = auto()
    ATTRIBUTE_TO_UPDATE_ENG_LAST = auto()

    ATTRIBUTE_TO_UPDATE_MAX_LP_LAST = auto()
    ATTRIBUTE_TO_UPDATE_MAX_EP_LAST = auto()
    ATTRIBUTE_TO_UPDATE_MAX_AP_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_MAX_RP_LAST = auto()

    ATTRIBUTE_TO_UPDATE_LP_REGENERATION_LAST = auto()
    ATTRIBUTE_TO_UPDATE_LP_SITDOWN_REGENERATION_LAST = auto()
    ATTRIBUTE_TO_UPDATE_LP_BATTLE_REGENERATION_LAST = auto()

    ATTRIBUTE_TO_UPDATE_EP_REGENERATION_LAST = auto()
    ATTRIBUTE_TO_UPDATE_EP_SITDOWN_REGENERATION_LAST = auto()
    ATTRIBUTE_TO_UPDATE_EP_BATTLE_REGENERATION_LAST = auto()

    ATTRIBUTE_TO_UPDATE_AP_REGENERATION_LAST = auto()
    ATTRIBUTE_TO_UPDATE_AP_SITDOWN_REGENERATION_LAST = auto()
    ATTRIBUTE_TO_UPDATE_AP_DEGEN = auto()

    ATTRIBUTE_TO_UPDATE_RP_CHARGE_SPEED_LAST = auto()
    ATTRIBUTE_TO_UPDATE_RP_DIMIMUTION = auto()

    ATTRIBUTE_TO_UPDATE_PHYSICAL_OFFENCE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_PHYSICAL_DEFENCE_LAST = auto()

    ATTRIBUTE_TO_UPDATE_ENERGY_OFFENCE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_ENERGY_DEFENCE_LAST = auto()

    ATTRIBUTE_TO_UPDATE_ATTACK_RATE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_DODGE_RATE_LAST = auto()

    ATTRIBUTE_TO_UPDATE_BLOCK_RATE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_BLOCK_DAMAGE_RATE_LAST = auto()  #new

    ATTRIBUTE_TO_UPDATE_CURSE_SUCCESS_LAST = auto()
    ATTRIBUTE_TO_UPDATE_CURSE_TOLERANCE_LAST = auto()

    ATTRIBUTE_TO_UPDATE_PHYSICAL_CRITICAL_LAST = auto()
    ATTRIBUTE_TO_UPDATE_ENERGY_CRITICAL_LAST = auto()

    ATTRIBUTE_TO_UPDATE_PHYSICAL_CRITICAL_DAMAGE_RATE_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_ENERGY_CRITICAL_DAMAGE_RATE_LAST = auto()  #new

    ATTRIBUTE_TO_UPDATE_RUN_SPEED_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_FLY_SPEED_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_FLY_DASH_SPEED_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_FLY_ACCEL_SPEED_LAST = auto()  #new

    ATTRIBUTE_TO_UPDATE_ATTACK_SPEED_RATE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_ATTACK_RANGE_LAST = auto()

    ATTRIBUTE_TO_UPDATE_CASTING_TIME_CHANGE_PERCENT = auto()
    ATTRIBUTE_TO_UPDATE_COOL_TIME_CHANGE_PERCENT = auto()
    ATTRIBUTE_TO_UPDATE_KEEP_TIME_CHANGE_PERCENT = auto()
    ATTRIBUTE_TO_UPDATE_DOT_TIME_CHANGE_ABSOLUTE = auto()
    ATTRIBUTE_TO_UPDATE_REQUIRED_EP_CHANGE_PERCENT = auto()

    ATTRIBUTE_TO_UPDATE_PHYSICAL_REFLECTION = auto()  #new
    ATTRIBUTE_TO_UPDATE_ENERGY_REFLECTION = auto()

    ATTRIBUTE_TO_UPDATE_PARALYZE_TOLERANCE_RATE = auto()
    ATTRIBUTE_TO_UPDATE_TERROR_TOLERANCE_RATE = auto()
    ATTRIBUTE_TO_UPDATE_CONFUSE_TOLERANCE_RATE = auto()
    ATTRIBUTE_TO_UPDATE_STONE_TOLERANCE_RATE = auto()
    ATTRIBUTE_TO_UPDATE_CANDY_TOLERANCE_RATE = auto()

    ATTRIBUTE_TO_UPDATE_PARALYZE_KEEP_TIME_DOWN = auto()
    ATTRIBUTE_TO_UPDATE_TERROR_KEEP_TIME_DOWN = auto()
    ATTRIBUTE_TO_UPDATE_CONFUSE_KEEP_TIME_DOWN = auto()
    ATTRIBUTE_TO_UPDATE_STONE_KEEP_TIME_DOWN = auto()
    ATTRIBUTE_TO_UPDATE_CANDY_KEEP_TIME_DOWN = auto()
    ATTRIBUTE_TO_UPDATE_BLEEDING_KEEP_TIME_DOWN = auto()
    ATTRIBUTE_TO_UPDATE_POISON_KEEP_TIME_DOWN = auto()
    ATTRIBUTE_TO_UPDATE_STOMACHACHE_KEEP_TIME_DOWN = auto()

    ATTRIBUTE_TO_UPDATE_CRITICAL_BLOCK_SUCCESS_RATE = auto()

    ATTRIBUTE_TO_UPDATE_LP_RECOVERY_WHEN_HIT = auto()  #new
    ATTRIBUTE_TO_UPDATE_LP_RECOVERY_WHEN_HIT_IN_PERCENT = auto()  #new
    ATTRIBUTE_TO_UPDATE_EP_RECOVERY_WHEN_HIT = auto()  #new
    ATTRIBUTE_TO_UPDATE_EP_RECOVERY_WHEN_HIT_IN_PERCENT = auto()  #new

    ATTRIBUTE_TO_UPDATE_STOMACHACHE_DEFENCE_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_POISON_DEFENCE_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_BLEED_DEFENCE_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_BURN_DEFENCE_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_MIND_CURSE_IMMUNITY_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_BODY_CURSE_IMMUNITY_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_CHANGE_CURSE_IMMUNITY_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_SKILL_ANIMATION_SPEED_MODIFIER_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_WEIGHT_LIMIT_LAST = auto()  #new
    ATTRIBUTE_TO_UPDATE_SKILL_AGGRO_BONUS = auto()  #new
    ATTRIBUTE_TO_UPDATE_SKILL_AGGRO_BONUS_IN_PERCENT = auto()  #new

    ATTRIBUTE_TO_UPDATE_DIRECT_HEAL_POWER_BONUS = auto()  #new
    ATTRIBUTE_TO_UPDATE_DIRECT_HEAL_POWER_BONUS_IN_PERCENT = auto()  #new
    ATTRIBUTE_TO_UPDATE_HOT_POWER_BONUS = auto()  #new
    ATTRIBUTE_TO_UPDATE_HOT_POWER_BONUS_IN_PERCENT = auto()  #new
    ATTRIBUTE_TO_UPDATE_DOT_VALUE_CHANGE_PERCENT = auto()  #new
    ATTRIBUTE_TO_UPDATE_PHYSICAL_CRITICAL_DEFENCE_RATE = auto()  #new
    ATTRIBUTE_TO_UPDATE_ENERGY_CRITICAL_DEFENCE_RATE = auto()  #new

    ATTRIBUTE_TO_UPDATE_GUARD_RATE_LAST = auto()  #new

    ATTRIBUTE_TO_UPDATE_SKILL_DAMAGE_BLOCK_MODE_SUCCESS_RATE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_CURSE_BLOCK_MODE_SUCCESS_RATE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_KNOCKDOWN_BLOCK_MODE_SUCCESS_RATE_LAST = auto()
    ATTRIBUTE_TO_UPDATE_HTB_BLOCK_MODE_SUCCESS_RATE_LAST = auto()

    ATTRIBUTE_TO_UPDATE_ITEM_UPGRADE_RATE_UP = auto()
    ATTRIBUTE_TO_UPDATE_EXP_BOOSTER = auto()
    ATTRIBUTE_TO_UPDATE_QUEST_DROP_UP = auto()

    ATTRIBUTE_TO_UPDATE_PHYSICAL_ARMOR_PEN_RATE = auto()
    ATTRIBUTE_TO_UPDATE_ENERGY_ARMOR_PEN_RATE = auto()

    AVATAR_TO_UPDATE_ATTRIBUTE_HONEST_OFFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_HONEST_DEFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_STRANG_OFFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_STRANG_DEFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_WILD_OFFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_WILD_DEFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_ELEGANCE_OFFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_ELEGANCE_DEFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_FUNNY_OFFENSE = auto()
    AVATAR_TO_UPDATE_ATTRIBUTE_FUNNY_DEFENSE = auto()

    ATTRIBUTE_TO_UPDATE_COUNT = auto()
    ATTRIBUTE_TO_UPDATE_UNKNOWN = 0xFF

    ATTRIBUTE_TO_UPDATE_FIRST = ATTRIBUTE_TO_UPDATE_STR_LAST
    ATTRIBUTE_TO_UPDATE_LAST = ATTRIBUTE_TO_UPDATE_COUNT - 1

# #pragma pack(push, 1)

@dataclass  # was a struct
class sAVATAR_ATTRIBUTE:
    self.Str: "WORD" = None  #absolute
    self.Con: "WORD" = None  #absolute
    self.Foc: "WORD" = None  #absolute
    self.Dex: "WORD" = None  #absolute
    self.Sol: "WORD" = None  #absolute
    self.Eng: "WORD" = None  #absolute

    self.MaxLp: "int" = None  #absolute
    self.wMaxEP: "WORD" = None  #absolute
    self.MaxAp: "int" = None  #absolute
    self.wMaxRP: "WORD" = None  #absolute

    self.wLpRegen: "WORD" = None  #absolute
    self.wLpSitdownRegen: "WORD" = None  #absolute
    self.wLpBattleRegen: "WORD" = None  #absolute

    self.wEpRegen: "WORD" = None  #absolute
    self.wEpSitdownRegen: "WORD" = None  #absolute
    self.wEpBattleRegen: "WORD" = None  #absolute

    self.wApRegen: "WORD" = None  #absolute
    self.wApSitdownRegen: "WORD" = None  #absolute
    self.wApDegen: "WORD" = None  #absolute

    self.wRpRegen: "WORD" = None  #absolute		RP rate increase. (/ Second)
    self.wRpDimimutionRate: "WORD" = None  #RP 감소 속도.(/second)

    self.wPhysicalOffence: "WORD" = None  #absolute
    self.wPhysicalDefence: "WORD" = None  #absolute

    self.wEnergyOffence: "WORD" = None  #absolute
    self.wEnergyDefence: "WORD" = None  #absolute

    self.wAttackRate: "WORD" = None  #percent
    self.wDodgeRate: "WORD" = None  #percent

    self.wBlockRate: "WORD" = None  #percent
    self.wBlockDamageRate: "WORD" = None  #percent

    self.wCurseSuccessRate: "WORD" = None  #percent
    self.wCurseToleranceRate: "WORD" = None  #percent

    self.wPhysicalCriticalRate: "WORD" = None  #percent
    self.wEnergyCriticalRate: "WORD" = None  #percent

    self.fPhysicalCriticalDamageRate: "float" = None  #percent
    self.fEnergyCriticalDamageRate: "float" = None  #percent

    self.fRunSpeed: "float" = None  #absolute
    self.fFlySpeed: "float" = None  #absolute
    self.fFlyDashSpeed: "float" = None  #absolute
    self.fFlyAccelSpeed: "float" = None  #absolute

    self.wAttackSpeedRate: "WORD" = None  #absolute
    self.fAttackRange: "float" = None  #absolute

    self.fCastingTimeChangePercent: "float" = None  #percent
    self.fCoolTimeChangePercent: "float" = None  #percent
    self.fKeepTimeChangePercent: "float" = None  #percent
    self.fDotTimeChangeAbsolute: "float" = None  #absolute
    self.fRequiredEpChangePercent: "float" = None  #percent
    self.fPhysicalReflection: "float" = None  #absolute
    self.fEnergyReflection: "float" = None  #absolute

    self.wParalyzeToleranceRate: "WORD" = None  #percent
    self.wTerrorToleranceRate: "WORD" = None  #percent
    self.wConfuseToleranceRate: "WORD" = None  #percent
    self.wStoneToleranceRate: "WORD" = None  #percent
    self.wCandyToleranceRate: "WORD" = None  #percent
    self.fParalyzeKeepTimeDown: "float" = None  #percent
    self.fTerrorKeepTimeDown: "float" = None  #percent
    self.fConfuseKeepTimeDown: "float" = None  #percent
    self.fStoneKeepTimeDown: "float" = None  #percent
    self.fCandyKeepTimeDown: "float" = None  #percent
    self.fBleedingKeepTimeDown: "float" = None  #percent
    self.fPoisonKeepTimeDown: "float" = None  #percent
    self.fStomachacheKeepTimeDown: "float" = None  #percent
    self.fCriticalBlockSuccessRate: "float" = None  #percent
    self.dwLpRecoveryWhenHit: "DWORD" = None  #absolute
    self.fLpRecoveryWhenHitInPercent: "float" = None  #percent
    self.dwEpRecoveryWhenHit: "DWORD" = None  #absolute
    self.fEpRecoveryWhenHitInPercent: "float" = None  #percent
    self.wStomachacheDefence: "WORD" = None
    self.wPoisonDefence: "WORD" = None
    self.wBleedDefence: "WORD" = None
    self.wBurnDefence: "WORD" = None
    self.fMindCurseImmunity: "float" = None
    self.fBodyCurseImmunity: "float" = None
    self.fChangeCurseImmunity: "float" = None
    self.fSkillAnimationSpeedModifier: "float" = None
    self.dwWeightLimit: "DWORD" = None
    self.fSkillAggroBonus: "float" = None
    self.fSkillAggroBonusInPercent: "float" = None
    self.fDirectHealPowerBonus: "float" = None
    self.fDirectHealPowerBonusInPercent: "float" = None
    self.fHotPowerBonus: "float" = None
    self.fHotPowerBonusInPercent: "float" = None
    self.fDotValueChangePercent: "float" = None
    self.fPhysicalCriticalDefenceRate: "float" = None  # decreases critical dmg bonus
    self.fEnergyCriticalDefenceRate: "float" = None  # decreases critical dmg bonus
    self.wGuardRate: "WORD" = None
    self.fSkillDamageBlockModeSuccessRate: "float" = None
    self.fCurseBlockModeSuccessRate: "float" = None
    self.fKnockdownBlockModeSuccessRate: "float" = None
    self.fHtbBlockModeSuccessRate: "float" = None
    self.fItemUpgradeBonusRate: "float" = None
    self.byExpBooster: "BYTE" = None
    self.byQuestDropRate: "BYTE" = None
    self.fPhysicalArmorPenRate: "float" = None  # Decreases x% of target physical def. Note: stat should never be below 0
    self.fEnergyArmorPenRate: "float" = None  #  Decreases x% of target energy def. Note: stat should never be below 0

    self.fHonestOffense: "float" = None
    self.fHonestDefense: "float" = None
    self.fStrangeOffense: "float" = None
    self.fStrangeDefense: "float" = None
    self.fWildOffense: "float" = None
    self.fWildDefense: "float" = None
    self.fEleganceOffense: "float" = None
    self.fEleganceDefense: "float" = None
    self.fFunnyOffense: "float" = None
    self.fFunnyDefense: "float" = None

@dataclass  # was a struct
class sAVATAR_ATTRIBUTE_LINK:
    self.pStr: "WORD" = None
    self.pCon: "WORD" = None
    self.pFoc: "WORD" = None
    self.pDex: "WORD" = None
    self.pSol: "WORD" = None
    self.pEng: "WORD" = None

    self.pMaxLp: "int" = None
    self.pwMaxEP: "WORD" = None
    self.pMaxAp: "int" = None
    self.pwMaxRP: "WORD" = None

    self.pwLpRegen: "WORD" = None
    self.pwLpSitdownRegen: "WORD" = None
    self.pwLpBattleRegen: "WORD" = None

    self.pwEpRegen: "WORD" = None
    self.pwEpSitdownRegen: "WORD" = None
    self.pwEpBattleRegen: "WORD" = None

    self.pwApRegen: "WORD" = None
    self.pwApSitdownRegen: "WORD" = None
    self.pwApDegen: "WORD" = None

    self.pwRpRegen: "WORD" = None
    self.pwRpDimimutionRate: "WORD" = None

    self.pwPhysicalOffence: "WORD" = None
    self.pwPhysicalDefence: "WORD" = None

    self.pwEnergyOffence: "WORD" = None
    self.pwEnergyDefence: "WORD" = None

    self.pwAttackRate: "WORD" = None
    self.pwDodgeRate: "WORD" = None

    self.pwBlockRate: "WORD" = None
    self.pwBlockDamageRate: "WORD" = None

    self.pwCurseSuccessRate: "WORD" = None
    self.pwCurseToleranceRate: "WORD" = None

    self.pwPhysicalCriticalRate: "WORD" = None
    self.pwEnergyCriticalRate: "WORD" = None

    self.pfPhysicalCriticalDamageRate: "float" = None
    self.pfEnergyCriticalDamageRate: "float" = None

    self.pfRunSpeed: "float" = None
    self.pfFlySpeed: "float" = None
    self.pfFlyDashSpeed: "float" = None
    self.pfFlyAccelSpeed: "float" = None

    self.pwAttackSpeedRate: "WORD" = None
    self.pfAttackRange: "float" = None

    self.pfCastingTimeChangePercent: "float" = None
    self.pfCoolTimeChangePercent: "float" = None
    self.pfKeepTimeChangePercent: "float" = None
    self.pfDotTimeChangeAbsolute: "float" = None
    self.pfRequiredEpChangePercent: "float" = None
    self.pfPhysicalReflection: "float" = None
    self.pfEnergyReflection: "float" = None

    self.pwParalyzeToleranceRate: "WORD" = None
    self.pwTerrorToleranceRate: "WORD" = None
    self.pwConfuseToleranceRate: "WORD" = None
    self.pwStoneToleranceRate: "WORD" = None
    self.pwCandyToleranceRate: "WORD" = None
    self.pfParalyzeKeepTimeDown: "float" = None
    self.pfTerrorKeepTimeDown: "float" = None
    self.pfConfuseKeepTimeDown: "float" = None
    self.pfStoneKeepTimeDown: "float" = None
    self.pfCandyKeepTimeDown: "float" = None
    self.pfBleedingKeepTimeDown: "float" = None
    self.pfPoisonKeepTimeDown: "float" = None
    self.pfStomachacheKeepTimeDown: "float" = None
    self.pfCriticalBlockSuccessRate: "float" = None
    self.pdwLpRecoveryWhenHit: "DWORD" = None
    self.pfLpRecoveryWhenHitInPercent: "float" = None
    self.pdwEpRecoveryWhenHit: "DWORD" = None
    self.pfEpRecoveryWhenHitInPercent: "float" = None
    self.pwStomachacheDefence: "WORD" = None
    self.pwPoisonDefence: "WORD" = None
    self.pwBleedDefence: "WORD" = None
    self.pwBurnDefence: "WORD" = None
    self.pfMindCurseImmunity: "float" = None
    self.pfBodyCurseImmunity: "float" = None
    self.pfChangeCurseImmunity: "float" = None
    self.pfSkillAnimationSpeedModifier: "float" = None
    self.pdwWeightLimit: "DWORD" = None
    self.pfSkillAggroBonus: "float" = None
    self.pfSkillAggroBonusInPercent: "float" = None
    self.pfDirectHealPowerBonus: "float" = None
    self.pfDirectHealPowerBonusInPercent: "float" = None
    self.pfHotPowerBonus: "float" = None
    self.pfHotPowerBonusInPercent: "float" = None
    self.pfDotValueChangePercent: "float" = None
    self.pfPhysicalCriticalDefenceRate: "float" = None
    self.pfEnergyCriticalDefenceRate: "float" = None
    self.pwGuardRate: "WORD" = None
    self.pfSkillDamageBlockModeSuccessRate: "float" = None
    self.pfCurseBlockModeSuccessRate: "float" = None
    self.pfKnockdownBlockModeSuccessRate: "float" = None
    self.pfHtbBlockModeSuccessRate: "float" = None
    self.pfItemUpgradeBonusRate: "float" = None
    self.pbyExpBooster: "BYTE" = None
    self.pbyQuestDropRate: "BYTE" = None
    self.pfPhysicalArmorPenRate: "float" = None
    self.pfEnergyArmorPenRate: "float" = None

    self.pfHonestOffense: "float" = None
    self.pfHonestDefense: "float" = None
    self.pfStrangeOffense: "float" = None
    self.pfStrangeDefense: "float" = None
    self.pfWildOffense: "float" = None
    self.pfWildDefense: "float" = None
    self.pfEleganceOffense: "float" = None
    self.pfEleganceDefense: "float" = None
    self.pfFunnyOffense: "float" = None
    self.pfFunnyDefense: "float" = None

# #pragma pack(pop)

CNtlBitFlagManager = object  # forward declaration (python: "what is a forward declaration")

class CNtlAvatar:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sATTRIBUTE_LOGIC:
        self.dwFieldOffset: "DWORD" = None
        def DWORD(self, pvBuffer, pvValue): ...

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    def InitializeAttributeLink(self) -> None: ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlAvatar": ...

    # public:  (we are all consenting adults here)

    # Updates sAVATAR_ATTRIBUTE structure with using raw data in a packet.(This function will be used mainly on client-side.)
    # (Packet -> Meta data + sAVATAR_ATTRIBUTE)
    def UpdateAvatarAttribute(self, byAttributeTotalCount, pvRawData, pAttributeData) -> "bool": ...

    # Generates raw data in a packet with using attribute data.(This function will be used mainly on server-side.)
    # (Meta data + Attribute data -> Packet)
    def SaveAvatarAttribute(self, pChangedFlag, pAttributeDataLink, pvBuffer, pwdDataSize) -> "bool": ...
    def SaveAvatarAttribute(self, pChangedFlag, pAttributeData, pvBuffer, pwdDataSize) -> "bool": ...

    # Copies attribute data into sAVATAR_ATTRIBUTE structure.(This function will be used mainly on server-side.)
    # (Attribute data -> sAVATAR_ATTRIBUTE)
    def FillAvatarAttribute(self, pAttributeDataLink, pAttributeData) -> "bool": ...


    #NEW SELFMADE! ABOVE NOT USED
    # convert from sAVATAR_ATTRIBUTE to sAVATAR_ATTRIBUTE_LINK
    def FillAvatarAttributeNew(self, pAttributeData, pAttributeDataLink) -> "bool": ...
    # Very bad way to convert sAVATAR_ATTRIBUTE to sAVATAR_ATTRIBUTE_LINK
    def ConvertAVATAR_ATTRIBUTE(self, avt) -> "sAVATAR_ATTRIBUTE_LINK": ...

    # public:  (we are all consenting adults here)
    self.m_attributeLogic = [None] * ATTRIBUTE_TO_UPDATE_COUNT  # was sATTRIBUTE_LOGIC[ATTRIBUTE_TO_UPDATE_COUNT]

    # needed to convert from sAVATAR_ATTRIBUTE to sAVATAR_ATTRIBUTE_LINK
    self.m_attributeLogicNew = [None] * ATTRIBUTE_TO_UPDATE_COUNT  # was sATTRIBUTE_LOGIC[ATTRIBUTE_TO_UPDATE_COUNT]

    def CopyValueByType_BYTE(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByType_WORD(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByType_float(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByType_DWORD(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByType_int(self, pvValue, pvBuffer) -> "DWORD": ...

    def CopyValueByTypeNew_BYTE(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByTypeNew_WORD(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByTypeNew_float(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByTypeNew_DWORD(self, pvValue, pvBuffer) -> "DWORD": ...
    def CopyValueByTypeNew_int(self, pvValue, pvBuffer) -> "DWORD": ...
