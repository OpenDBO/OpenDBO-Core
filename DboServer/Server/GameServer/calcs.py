# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/calcs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/calcs.cpp` (260 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from calcs import *  # noqa: F403 (it is fine)
from CharacterAtt import *  # noqa: F403 (it is fine)



def Dbo_SetAvatarAttributeValue(pCharAtt, effectcode, effectvalue, byApplyType) -> None:
    avt = pCharAtt.GetAvatarAttribute()
    #NTL_PRINT(PRINT_APP,"code: %u, effect: %f, byApplyType: %u", effectcode, effectvalue, byApplyType);
    match effectcode:
        #passive
        case PASSIVE_MAX_LP_UP:
            pCharAtt.CalculateMaxLP(effectvalue, byApplyType, True)
            break
        case PASSIVE_MAX_EP_UP:
            pCharAtt.CalculateMaxEP(effectvalue, byApplyType, True)
            break
        case PASSIVE_MAX_RP_DOWN:
            pCharAtt.CalculateMaxRP(effectvalue, byApplyType, False)
            break
        case PASSIVE_PHYSICAL_OFFENCE_UP:
            pCharAtt.CalculatePhysicalOffence(effectvalue, byApplyType, True)
            break
        case PASSIVE_ENERGY_OFFENCE_UP:
            pCharAtt.CalculateEnergyOffence(effectvalue, byApplyType, True)
            break
        case PASSIVE_PHYSICAL_DEFENCE_UP:
            pCharAtt.CalculatePhysicalDefence(effectvalue, byApplyType, True)
            break
        case PASSIVE_ENERGY_DEFENCE_UP:
            pCharAtt.CalculateEnergyDefence(effectvalue, byApplyType, True)
            break
        case PASSIVE_STR_UP:
            pCharAtt.CalculateStr(effectvalue, byApplyType, True)
            break
        case PASSIVE_CON_UP:
            pCharAtt.CalculateCon(effectvalue, byApplyType, True)
            break
        case PASSIVE_FOC_UP:
            pCharAtt.CalculateFoc(effectvalue, byApplyType, True)
            break
        case PASSIVE_DEX_UP:
            pCharAtt.CalculateDex(effectvalue, byApplyType, True)
            break
        case PASSIVE_SOL_UP:
            pCharAtt.CalculateSol(effectvalue, byApplyType, True)
            break
        case PASSIVE_ENG_UP:
            pCharAtt.CalculateEng(effectvalue, byApplyType, True)
            break
        case PASSIVE_LP_REGENERATION:
            pCharAtt.CalculateLpRegen(effectvalue, byApplyType, True)
            break
        case PASSIVE_EP_REGENERATION:
            pCharAtt.CalculateEpRegen(effectvalue, byApplyType, True)
            break
        case PASSIVE_ATTACK_RATE_UP:
            pCharAtt.CalculateAttackRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_DODGE_RATE_UP:
            pCharAtt.CalculateDodgeRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_BLOCK_RATE_UP:
            pCharAtt.CalculateBlockRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_CURSE_SUCCESS_UP:
            pCharAtt.CalculateCurseSuccessRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_CURSE_TOLERANCE_UP:
            pCharAtt.CalculateCurseToleranceRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_PHYSICAL_CRITICAL_UP:
            pCharAtt.CalculatePhysicalCriticalRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_ENERGY_CRITICAL_UP:
            pCharAtt.CalculateEnergyCriticalRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_RP_CHARGE_SPEED:
            pCharAtt.CalculateRpRegen(effectvalue, byApplyType, True)
            break
        case PASSIVE_MOVE_SPEED:
            pCharAtt.CalculateRunSpeed(effectvalue, byApplyType, True)
            break
        case PASSIVE_ATTACK_SPEED_UP:
            pCharAtt.CalculateAttackSpeedRate(effectvalue, byApplyType, False)
            break
        case PASSIVE_SKILL_CASTING_TIME_DOWN:
            pCharAtt.CalculateCastingTimeChangePercent(effectvalue, byApplyType, False)
            break
        case PASSIVE_SKILL_COOL_TIME_DOWN:
            pCharAtt.CalculateCoolTimeChangePercent(effectvalue * 0.7, byApplyType, False)
            break
        case PASSIVE_BLOCK_MODE:
            pCharAtt.CalculateGuardRate(effectvalue, byApplyType, True)
            break
        case PASSIVE_DOT_VALUE_UP_ALL:
            pCharAtt.CalculateDotValueChangePercent(effectvalue, byApplyType, True)
            break
        case PASSIVE_DOT_TIME_UP_ALL:
            pCharAtt.CalculateDotTimeChangeAbsolute(effectvalue, byApplyType, True)
            break
        case PASSIVE_SKILL_KEEP_TIME_UP:
            pCharAtt.CalculateKeepTimeChangePercent(effectvalue, byApplyType, True)
            break
        case PASSIVE_REQUIRE_EP_DOWN:
            pCharAtt.CalculateRequiredEpChangePercent(effectvalue, byApplyType, False)
            break

        #bless
        case ACTIVE_MAX_LP_UP:
            pCharAtt.CalculateMaxLP(effectvalue, byApplyType, True)
            break
        case ACTIVE_MAX_EP_UP:
            pCharAtt.CalculateMaxEP(effectvalue, byApplyType, True)
            break
        case ACTIVE_MAX_RP_UP:
            pCharAtt.CalculateMaxRP(effectvalue, byApplyType, True)
            break
        case ACTIVE_PHYSICAL_OFFENCE_UP:
            pCharAtt.CalculatePhysicalOffence(effectvalue, byApplyType, True)
        case ACTIVE_ENERGY_OFFENCE_UP:
            pCharAtt.CalculateEnergyOffence(effectvalue, byApplyType, True)
        case ACTIVE_PHYSICAL_DEFENCE_UP:
            pCharAtt.CalculatePhysicalDefence(effectvalue, byApplyType, True)
        case ACTIVE_ENERGY_DEFENCE_UP:
            pCharAtt.CalculateEnergyDefence(effectvalue, byApplyType, True)
        case ACTIVE_STR_UP:
            pCharAtt.CalculateStr(effectvalue, byApplyType, True)
            break
        case ACTIVE_CON_UP:
            pCharAtt.CalculateCon(effectvalue, byApplyType, True)
            break
        case ACTIVE_FOC_UP:
            pCharAtt.CalculateFoc(effectvalue, byApplyType, True)
            break
        case ACTIVE_DEX_UP:
            pCharAtt.CalculateDex(effectvalue, byApplyType, True)
            break
        case ACTIVE_SOL_UP:
            pCharAtt.CalculateSol(effectvalue, byApplyType, True)
            break
        case ACTIVE_ENG_UP:
            pCharAtt.CalculateEng(effectvalue, byApplyType, True)
            break
        case ACTIVE_MOVE_SPEED_UP:
            pCharAtt.CalculateRunSpeed(effectvalue, byApplyType, True)
            break
        case ACTIVE_ATTACK_SPEED_UP:
            pCharAtt.CalculateAttackSpeedRate(effectvalue, byApplyType, False)
            break
        case ACTIVE_ATTACK_RATE_UP:
            pCharAtt.CalculateAttackRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_DODGE_RATE_UP:
            pCharAtt.CalculateDodgeRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_BLOCK_RATE_UP:
            pCharAtt.CalculateBlockRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_ENERGY_REFLECTION:
            pCharAtt.CalculateEnergyReflection(effectvalue, byApplyType, True)
            break
        case ACTIVE_LP_REGENERATION:
            pCharAtt.CalculateLpRegen(effectvalue, byApplyType, True)
            break
        case ACTIVE_EP_REGENERATION:
            pCharAtt.CalculateEpRegen(effectvalue, byApplyType, True)
            break
        case ACTIVE_RP_CHARGE_SPEED:
            pCharAtt.CalculateRpRegen(effectvalue, byApplyType, True)
            break
        case ACTIVE_CURSE_SUCCESS:
            pCharAtt.CalculateCurseSuccessRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_CURSE_TOLERANCE:
            pCharAtt.CalculateCurseToleranceRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_PHYSICAL_CRITICAL:
            pCharAtt.CalculatePhysicalCriticalRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_ENERGY_CRITICAL:
            pCharAtt.CalculateEnergyCriticalRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_SKILL_CASTING_TIME_DOWN:
            pCharAtt.CalculateCastingTimeChangePercent(effectvalue, byApplyType, False)
            break
        case ACTIVE_SKILL_COOL_TIME_DOWN:
            pCharAtt.CalculateCoolTimeChangePercent(effectvalue * 0.7, byApplyType, False)
            break
        case ACTIVE_PARALYZE_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateParalyzeToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_TERROR_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateTerrorToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CONFUSE_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateConfuseToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_STONE_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateStoneToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CANDY_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateCandyToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_PARALYZE_KEEPTIME_DOWN:
            pCharAtt.CalculateParalyzeKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_TERROR_KEEPTIME_DOWN:
            pCharAtt.CalculateTerrorKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CONFUSE_KEEPTIME_DOWN:
            pCharAtt.CalculateConfuseKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_STONE_KEEPTIME_DOWN:
            pCharAtt.CalculateStoneKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CANDY_KEEPTIME_DOWN:
            pCharAtt.CalculateCandyKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_BLEEDING_KEEPTIME_DOWN:
            pCharAtt.CalculateBleedingKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_POISON_KEEPTIME_DOWN:
            pCharAtt.CalculatePoisonKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_STOMACHACHE_KEEPTIME_DOWN:
            pCharAtt.CalculateStomachacheKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CRITICAL_BLOCK_UP:
            pCharAtt.CalculateCriticalBlockSuccessRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_NORMAL_SKILL_BLOCK_UP:
            pCharAtt.CalculateSkillDamageBlockModeSuccessRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_CURSE_SKILL_BLOCK_UP:
            pCharAtt.CalculateCurseBlockModeSuccessRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_KNOCKDOWN_ATTACK_BLOCK_UP:
            pCharAtt.CalculateKnockdownBlockModeSuccessRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_HTB_SKILL_BLOCK_UP:
            pCharAtt.CalculateHtbBlockModeSuccessRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_SIT_DOWN_LP_REGENERATION_UP:
            pCharAtt.CalculateLpSitdownRegen(effectvalue, byApplyType, True)
            break
        case ACTIVE_SIT_DOWN_EP_REGENERATION_UP:
            pCharAtt.CalculateEpSitdownRegen(effectvalue, byApplyType, True)
            break
        case ACTIVE_PHYSICAL_CRITICAL_DAMAGE_UP:
            pCharAtt.CalculatePhysicalCriticalDamageRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_ENERGY_CRITICAL_DAMAGE_UP:
            pCharAtt.CalculateEnergyCriticalDamageRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_ATTACK_RANGE_UP:
            pCharAtt.CalculateAttackRange(effectvalue, byApplyType, True)
            break

        case ACTIVE_PHYSICAL_REFLECTION:
            pCharAtt.CalculatePhysicalReflection(effectvalue, byApplyType, True)
            break
        case ACTIVE_LP_RECOVERY:
            pCharAtt.CalculateLpRecoveryWhenHit(effectvalue, byApplyType, True)
            break
        case ACTIVE_EP_RECOVERY:
            pCharAtt.CalculateEpRecoveryWhenHit(effectvalue, byApplyType, True)
            break
        case ACTIVE_LP_RECOVERY_IN_PERCENT:
            pCharAtt.CalculateLpRecoveryWhenHitInPercent(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_EP_RECOVERY_IN_PERCENT:
            pCharAtt.CalculateEpRecoveryWhenHitInPercent(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_BATTLE_LP_UP:
            pCharAtt.CalculateLpBattleRegen(effectvalue, byApplyType, True)
            break
        case ACTIVE_BATTLE_EP_UP:
            pCharAtt.CalculateEpBattleRegen(effectvalue, byApplyType, True)
            break
        case ACTIVE_ALL_OFFENCE_UP:
            pCharAtt.CalculatePhysicalOffence(effectvalue, byApplyType, True)
            pCharAtt.CalculateEnergyOffence(effectvalue, byApplyType, True)
            break
        case ACTIVE_ALL_DEFENCE_UP:
            pCharAtt.CalculatePhysicalDefence(effectvalue, byApplyType, True)
            pCharAtt.CalculateEnergyDefence(effectvalue, byApplyType, True)
            break

        case ACTIVE_MIND_IMMUNITY:
            pCharAtt.CalculateMindCurseImmunity(effectvalue, byApplyType, True)
            break
        case ACTIVE_BODY_IMMUNITY:
            pCharAtt.CalculateBodyCurseImmunity(effectvalue, byApplyType, True)
            break
        case ACTIVE_CHANGE_IMMUNITY:
            pCharAtt.CalculateChangeCurseImmunity(effectvalue, byApplyType, True)
            break
        case ACTIVE_SKILL_AGGRO_UP:
            pCharAtt.CalculateSkillAggroBonus(effectvalue, byApplyType, True)
            break
        case ACTIVE_DH_POWER_UP:
            pCharAtt.CalculateDirectHealPowerBonus(effectvalue, byApplyType, True)
            break
        case ACTIVE_HOT_POWER_UP:
            pCharAtt.CalculateHotPowerBonus(effectvalue, byApplyType, True)
            break
        case ACTIVE_SKILL_AGGRO_UP_IN_PERCENT:
            pCharAtt.CalculateSkillAggroBonusInPercent(effectvalue, byApplyType, True)
            break
        case ACTIVE_DH_POWER_UP_IN_PERCENT:
            pCharAtt.CalculateDirectHealPowerBonusInPercent(effectvalue, byApplyType, True)
            break
        case ACTIVE_HOT_POWER_UP_IN_PERCENT:
            pCharAtt.CalculateHotPowerBonusInPercent(effectvalue, byApplyType, True)
            break
        case ACTIVE_MAX_AP_UP:
            pCharAtt.CalculateMaxAP(effectvalue, byApplyType, True)
            break
        case ACTIVE_AP_REGENERATION:
            pCharAtt.CalculateApRegen(effectvalue * 1000, byApplyType, True)
            break
        case ACTIVE_STOMACHACHE_DEFENCE:
            pCharAtt.CalculateStomachacheDefence(effectvalue, byApplyType, True)
            break
        case ACTIVE_POISON_DEFENCE:
            pCharAtt.CalculatePoisonDefence(effectvalue, byApplyType, True)
            break
        case ACTIVE_BLEED_DEFENCE:
            pCharAtt.CalculateBleedDefence(effectvalue, byApplyType, True)
            break
        case ACTIVE_BURN_DEFENCE:
            pCharAtt.CalculateBurnDefence(effectvalue, byApplyType, True)
            break

        case ACTIVE_VIABILITY:
            pCharAtt.CalculateBlockRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_WEIGHT_LIMIT_UP:
            pCharAtt.CalculateWeightLimit(effectvalue, byApplyType, True)
            break

        #curse
        case ACTIVE_SKILL_AGGRO_DOWN:
            pCharAtt.CalculateSkillAggroBonus(effectvalue, byApplyType, False)
        case ACTIVE_SKILL_AGGRO_DOWN_IN_PERCENT:
            pCharAtt.CalculateSkillAggroBonusInPercent(effectvalue, byApplyType, False)
        case ACTIVE_MAX_LP_DOWN:
            pCharAtt.CalculateMaxLP(effectvalue, byApplyType, False)
        case ACTIVE_MAX_EP_DOWN:
            pCharAtt.CalculateMaxEP(effectvalue, byApplyType, False)
        case ACTIVE_MAX_RP_DOWN:
            pCharAtt.CalculateMaxRP(effectvalue, byApplyType, False)
        case ACTIVE_PHYSICAL_OFFENCE_DOWN:
            pCharAtt.CalculatePhysicalOffence(effectvalue, byApplyType, False)
        case ACTIVE_ENERGY_OFFENCE_DOWN:
            pCharAtt.CalculateEnergyOffence(effectvalue, byApplyType, False)
        case ACTIVE_PHYSICAL_DEFENCE_DOWN:
            pCharAtt.CalculatePhysicalDefence(effectvalue, byApplyType, False)
        case ACTIVE_ENERGY_DEFENCE_DOWN:
            pCharAtt.CalculateEnergyDefence(effectvalue, byApplyType, False)
        case ACTIVE_STR_DOWN:
            pCharAtt.CalculateStr(effectvalue, byApplyType, False)
            break
        case ACTIVE_CON_DOWN:
            pCharAtt.CalculateCon(effectvalue, byApplyType, False)
            break
        case ACTIVE_FOC_DOWN:
            pCharAtt.CalculateFoc(effectvalue, byApplyType, False)
            break
        case ACTIVE_DEX_DOWN:
            pCharAtt.CalculateDex(effectvalue, byApplyType, False)
            break
        case ACTIVE_SOL_DOWN:
            pCharAtt.CalculateSol(effectvalue, byApplyType, False)
            break
        case ACTIVE_ENG_DOWN:
            pCharAtt.CalculateEng(effectvalue, byApplyType, False)
            break
        case ACTIVE_MOVE_SPEED_DOWN:
            pCharAtt.CalculateRunSpeed(effectvalue, byApplyType, False)
        case ACTIVE_ATTACK_SPEED_DOWN:
            pCharAtt.CalculateAttackSpeedRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_ATTACK_RATE_DOWN:
            pCharAtt.CalculateAttackRate(effectvalue, byApplyType, False)
        case ACTIVE_DODGE_RATE_DOWN:
            pCharAtt.CalculateDodgeRate(effectvalue, byApplyType, False)
        case ACTIVE_BLOCK_RATE_DOWN:
            pCharAtt.CalculateBlockRate(effectvalue, byApplyType, False)
        case ACTIVE_SKILL_CASTING_TIME_UP:
            pCharAtt.CalculateCastingTimeChangePercent(effectvalue, byApplyType, True)
        case ACTIVE_SKILL_COOL_TIME_UP:
            pCharAtt.CalculateCoolTimeChangePercent(effectvalue * 0.7, byApplyType, True)
        case ACTIVE_ATTACK_RANGE_DOWN:
            pCharAtt.CalculateAttackRange(effectvalue, byApplyType, False)
        case ACTIVE_WEIGHT_LIMIT_DOWN:
            pCharAtt.CalculateWeightLimit(effectvalue, byApplyType, False)
            break

        case ACTIVE_ALL_OFFENCE_DOWN:
            pCharAtt.CalculatePhysicalOffence(effectvalue, byApplyType, False)
            pCharAtt.CalculateEnergyOffence(effectvalue, byApplyType, False)
            break
        case ACTIVE_ALL_DEFENCE_DOWN:
            pCharAtt.CalculatePhysicalDefence(effectvalue, byApplyType, False)
            pCharAtt.CalculateEnergyDefence(effectvalue, byApplyType, False)
            break

        case ACTIVE_EXP_BOOSTER:
            pCharAtt.CalculateExpBooster(effectvalue, byApplyType, True)
            break

        case ACTIVE_PHYSICAL_ARMOR_PEN_UP:
            pCharAtt.CalculatePhysicalArmorPen(effectvalue, byApplyType, True)
            break
        case ACTIVE_ENERGY_ARMOR_PEN_UP:
            pCharAtt.CalculateEnergyArmorPen(effectvalue, byApplyType, True)
            break
        case ACTIVE_ARMOR_PEN_UP:
            pCharAtt.CalculatePhysicalArmorPen(effectvalue, byApplyType, True)
        pCharAtt.CalculateEnergyArmorPen(effectvalue, byApplyType, True); break
        case ACTIVE_CRITICAL_DEFENSE_UP:
            pCharAtt.CalculatePhysicalCriticalDefenceRate(effectvalue, byApplyType, True)
        pCharAtt.CalculateEnergyCriticalDefenceRate(effectvalue, byApplyType, True); break
        case ACTIVE_CRITICAL_DEFENSE_DOWN:
            pCharAtt.CalculatePhysicalCriticalDefenceRate(effectvalue, byApplyType, False)
        pCharAtt.CalculateEnergyCriticalDefenceRate(effectvalue, byApplyType, False); break

        case ACTIVE_PHYSICAL_CRITICAL_DEFENSE_UP:
            pCharAtt.CalculatePhysicalCriticalDefenceRate(effectvalue, byApplyType, True)
            break
        case ACTIVE_ENERGY_CRITICAL_DEFENSE_UP:
            pCharAtt.CalculateEnergyCriticalDefenceRate(effectvalue, byApplyType, True)
            break

        case _:
            /*print("code %u missing effect %f \n", effectcode, effectvalue)
            */break





def Dbo_SetRandomOptionValues(pCharAtt, effectcode, effectvalue) -> None:
    avt = pCharAtt.GetAvatarAttribute()
    #NTL_PRINT(PRINT_APP, "code %u effect %f \n", effectcode, effectvalue);
    match effectcode:
        case ACTIVE_MAX_LP_UP:
            pCharAtt.CalculateMaxLP(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_MAX_EP_UP:
            pCharAtt.CalculateMaxEP(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_MAX_RP_UP:
            pCharAtt.CalculateMaxRP(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_PHYSICAL_OFFENCE_UP:
            pCharAtt.CalculatePhysicalOffence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
        case ACTIVE_ENERGY_OFFENCE_UP:
            pCharAtt.CalculateEnergyOffence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
        case ACTIVE_PHYSICAL_DEFENCE_UP:
            pCharAtt.CalculatePhysicalDefence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
        case ACTIVE_ENERGY_DEFENCE_UP:
            pCharAtt.CalculateEnergyDefence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
        case ACTIVE_STR_UP:
            pCharAtt.CalculateStr(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CON_UP:
            pCharAtt.CalculateCon(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_FOC_UP:
            pCharAtt.CalculateFoc(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_DEX_UP:
            pCharAtt.CalculateDex(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_SOL_UP:
            pCharAtt.CalculateSol(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_ENG_UP:
            pCharAtt.CalculateEng(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_MOVE_SPEED_UP:
            pCharAtt.CalculateRunSpeed(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_PERCENT, True)
            break
        case ACTIVE_ATTACK_SPEED_UP:
            pCharAtt.CalculateAttackSpeedRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_PERCENT, False)
        case ACTIVE_ATTACK_RATE_UP:
            pCharAtt.CalculateAttackRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_DODGE_RATE_UP:
            pCharAtt.CalculateDodgeRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_BLOCK_RATE_UP:
            pCharAtt.CalculateBlockRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_ENERGY_REFLECTION:
            pCharAtt.CalculateEnergyReflection(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_LP_REGENERATION:
            pCharAtt.CalculateLpRegen(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_EP_REGENERATION:
            pCharAtt.CalculateEpRegen(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_RP_CHARGE_SPEED:
            pCharAtt.CalculateRpRegen(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CURSE_SUCCESS:
            pCharAtt.CalculateCurseSuccessRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CURSE_TOLERANCE:
            pCharAtt.CalculateCurseToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_PHYSICAL_CRITICAL:
            pCharAtt.CalculatePhysicalCriticalRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_ENERGY_CRITICAL:
            pCharAtt.CalculateEnergyCriticalRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_SKILL_COOL_TIME_DOWN:
            pCharAtt.CalculateCoolTimeChangePercent(effectvalue * 0.7, SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)
            break
        case ACTIVE_PARALYZE_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateParalyzeToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_TERROR_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateTerrorToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CONFUSE_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateConfuseToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_STONE_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateStoneToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CANDY_TOLERANCE_UP:  #add value because the value is "increase by X%. But we have 0 so it wont increase in any way"
            pCharAtt.CalculateCandyToleranceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_PARALYZE_KEEPTIME_DOWN:
            pCharAtt.CalculateParalyzeKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_TERROR_KEEPTIME_DOWN:
            pCharAtt.CalculateTerrorKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CONFUSE_KEEPTIME_DOWN:
            pCharAtt.CalculateConfuseKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_STONE_KEEPTIME_DOWN:
            pCharAtt.CalculateStoneKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CANDY_KEEPTIME_DOWN:
            pCharAtt.CalculateCandyKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_BLEEDING_KEEPTIME_DOWN:
            pCharAtt.CalculateBleedingKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_POISON_KEEPTIME_DOWN:
            pCharAtt.CalculatePoisonKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_STOMACHACHE_KEEPTIME_DOWN:
            pCharAtt.CalculateStomachacheKeepTimeDown(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CRITICAL_BLOCK_UP:
            pCharAtt.CalculateCriticalBlockSuccessRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_CURSE_SKILL_BLOCK_UP:
            pCharAtt.CalculateCurseBlockModeSuccessRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_PHYSICAL_CRITICAL_DAMAGE_UP:
            pCharAtt.CalculatePhysicalCriticalDamageRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_ENERGY_CRITICAL_DAMAGE_UP:
            pCharAtt.CalculateEnergyCriticalDamageRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break

        case ACTIVE_PHYSICAL_REFLECTION:
            pCharAtt.CalculatePhysicalReflection(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_LP_RECOVERY:
            pCharAtt.CalculateLpRecoveryWhenHit(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_EP_RECOVERY:
            pCharAtt.CalculateEpRecoveryWhenHit(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_LP_RECOVERY_IN_PERCENT:
            pCharAtt.CalculateLpRecoveryWhenHitInPercent(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_EP_RECOVERY_IN_PERCENT:
            pCharAtt.CalculateEpRecoveryWhenHitInPercent(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_STOMACHACHE_DEFENCE:
            pCharAtt.CalculateStomachacheDefence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_POISON_DEFENCE:
            pCharAtt.CalculatePoisonDefence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_BLEED_DEFENCE:
            pCharAtt.CalculateBleedDefence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_BURN_DEFENCE:
            pCharAtt.CalculateBurnDefence(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break

        case ACTIVE_VIABILITY:
            pCharAtt.CalculateBlockRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break

        case ACTIVE_MAX_RP_DOWN:
            pCharAtt.CalculateMaxRP(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)
            break

        case ACTIVE_PHYSICAL_ARMOR_PEN_UP:
            pCharAtt.CalculatePhysicalArmorPen(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_ENERGY_ARMOR_PEN_UP:
            pCharAtt.CalculateEnergyArmorPen(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_ARMOR_PEN_UP:
            pCharAtt.CalculatePhysicalArmorPen(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
        pCharAtt.CalculateEnergyArmorPen(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True); break
        case ACTIVE_CRITICAL_DEFENSE_UP:
            pCharAtt.CalculatePhysicalCriticalDefenceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
        pCharAtt.CalculateEnergyCriticalDefenceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True); break

        case ACTIVE_PHYSICAL_CRITICAL_DEFENSE_UP:
            pCharAtt.CalculatePhysicalCriticalDefenceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break
        case ACTIVE_ENERGY_CRITICAL_DEFENSE_UP:
            pCharAtt.CalculateEnergyCriticalDefenceRate(effectvalue, SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
            break

        case _:
            ERR_LOG(LOG_GENERAL, "Dbo_SetRandomOptionValues: effectcode %u not set yet \n", effectcode)
            break
