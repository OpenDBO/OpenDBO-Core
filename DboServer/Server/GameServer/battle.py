# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/battle.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/battle.cpp` (667 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from battle import *  # noqa: F403 (it is fine)
from calcs import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from FormulaTable import *  # noqa: F403 (it is fine)


def BattleIsCrit(pAttackerAtt, pTargetAtt, bIsPhysical) -> "bool":
    fRate = 0.0
    fVar: "float" = None
    fVar2: "float" = None
    fCritRate: "float" = None

    if bIsPhysical == False:
        fCritRate = pAttackerAtt.GetEnergyCriticalRate()

        if pAttackerAtt.GetFoc() < 170:
            fVar = 37.
        else:
            fVar = 21.


        fVar2 = pAttackerAtt.GetFoc()
    else:
        fCritRate = pAttackerAtt.GetPhysicalCriticalRate()

        if pAttackerAtt.GetDex() < 220:
            fVar = 40.
        else:
            fVar = 28.

        fVar2 = pAttackerAtt.GetDex()

    fRate = fCritRate - (fCritRate * (pTargetAtt.GetCriticalBlockSuccessRate() / 100.)) + fVar2 / fVar

    #if (0.0f >= fCritBlockRate)
    #{
    #	fRate = fCritRate;
    #}
    #else
    #{
    #	fRate = fCritRate - (fCritRate * (fCritBlockRate / 100.f));
    #}

    #NTL_PRINT(PRINT_APP, "fRate = %f, fVar = %f, fVar2 = %f, fCritRate = %f, CritBlockRate = %f", fRate, fVar, fVar2, fCritRate, pTargetAtt->GetCriticalBlockSuccessRate());

    if fRate > 90.0:
        fRate = 90.0

    return Dbo_CheckProbabilityF(fRate)

#--------------------------------------------------------------------------------------//
#		IS DODGED?
#--------------------------------------------------------------------------------------//
def BattleIsDodge(bTargetPC, hitrate, dodge, byAttackerLv, byTargetLv) -> "bool":
    fRate = 100.0 - (CFormulaTable.m_afRate[3700][1] * float(hitrate / MAX(hitrate + dodge, 1)) * float(float(byAttackerLv + 1) / float(byAttackerLv + byTargetLv)) * 100.0)

    if fRate > 90.:
        fRate = 90.0

    #if(bTargetPC)
    #	NTL_PRINT(PRINT_APP, "BattleIsDodge: dodge percent %f, hitrate %u, dodge %u, byAttackerLv %u, byTargetLv %u \n", fRate, hitrate, dodge, byAttackerLv, byTargetLv);

    return Dbo_CheckProbabilityF(fRate)


#--------------------------------------------------------------------------------------//
#		IS RESIST CURSE?
#--------------------------------------------------------------------------------------//
def BattleIsResist(wSuccessRate, wResistRate, byAttackerLv, byTargetLv) -> "bool":
    fRate = 100.0 - (CFormulaTable.m_afRate[3900][1] * float(wSuccessRate / MAX(wSuccessRate + wResistRate, 1)) * float(float(byAttackerLv + 1) / float(byAttackerLv + byTargetLv)) * 100.0)

    if fRate > 90.:
        fRate = 90.

    #NTL_PRINT(PRINT_APP, "BattleIsResist: curse resist percent %f, wSuccessRate %u, wResistRate %u, byAttackerLv %u, byTargetLv %u \n", fRate, wSuccessRate, wResistRate, byAttackerLv, byTargetLv);

    return Dbo_CheckProbabilityF(fRate)

def BattleIsBlock(wDefenceRate, byAttackerLv, byTargetLv) -> "bool":
    #float fRate = ((float)wDefenceRate - ((float)byTargetLv / ((float)byAttackerLv * 0.13f)) + 0.02f) / 3.5f;
    fRate = (wDefenceRate * 2. + (byTargetLv - byAttackerLv)) / 200.
    if fRate > 20.:
        fRate = 20.

    #NTL_PRINT(PRINT_APP, "fRate:%f, wDefenceRate:%u, byAttackerLv:%u, byTargetLv:%u", fRate, wDefenceRate, byAttackerLv, byTargetLv);

    return Dbo_CheckProbabilityF(fRate)


#-----------------------------------------------------------------------------------------------------------//
#											CALCULATE SKILL DAMAGE
#-----------------------------------------------------------------------------------------------------------//

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def CalcSkillDamage(pCaster, victim, skilltbl, byEffectNr, fBaseSkillDmg, resultvalue, rAttackResult, rfReflectDmg, pLpEpRecover, bIncreaseDmg=False*/, bAttackFromBehindBonus=False*/) -> None:
    cCasterAtt = pCaster.GetCharAtt()
    cVictimAtt = victim.GetCharAtt()

    fFinalDamage = 0.0
    min_damage = 0.0
    max_damage = 0.0
    fAttackerPower = 0.0
    fTargetDefensePower = 0.0
    fCritDefRate = 0.0

    bIsApplyTypeValue = skilltbl.bySkill_Effect_Type[byEffectNr] == SYSTEM_EFFECT_APPLY_TYPE_VALUE
    bIsApplyTypePercent = skilltbl.bySkill_Effect_Type[byEffectNr] == SYSTEM_EFFECT_APPLY_TYPE_PERCENT
    bIsSubWeapon = pCaster.IsPC() and skilltbl.byRequire_Epuip_Slot_Type == EQUIP_SLOT_TYPE_SUB_WEAPON

    bIsSkillPhysical = skilltbl.bySkill_Type == NTL_SKILL_TYPE_PHYSICAL
    bIsSkillEnergy = skilltbl.bySkill_Type == NTL_SKILL_TYPE_ENERGY
    bIsSkillState = skilltbl.bySkill_Type == NTL_SKILL_TYPE_STATE

    fWeaponPhysicalOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponPhysicalOffence() : cCasterAtt.GetPhysicalOffence()
    fWeaponEnergyOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponEnergyOffence() : cCasterAtt.GetEnergyOffence()

    # INFO:
    # - At "value" damage, we do not add weapon offence. See https://youtu.be/cj5E1dOIYfk?t=155 as proof. With weapon offence added we deal much more dmg. Without we deal exact the same damage. State needs to be figured out.
    # - State calculation is / 1.5 instead of 2.0. Watch https://youtu.be/JlBDzAmoNTk?t=317 for more info.

    if bIsApplyTypeValue or bIsApplyTypePercent:
        if bIsSkillPhysical:
            fAttackerPower = bIsApplyTypeValue ? fBaseSkillDmg : fWeaponPhysicalOffence + ((fWeaponPhysicalOffence * fBaseSkillDmg) / 100.)
            fTargetDefensePower = CalcDefensePower(cVictimAtt.GetPhysicalDefence(), cCasterAtt.GetPhysicalArmorPenRate())
            fCritDefRate = cVictimAtt.GetPhysicalCriticalDefenceRate()
        elif bIsSkillEnergy:
            fAttackerPower = bIsApplyTypeValue ? fBaseSkillDmg : fWeaponEnergyOffence + ((fWeaponEnergyOffence * fBaseSkillDmg) / 100.)
            fTargetDefensePower = CalcDefensePower(cVictimAtt.GetEnergyDefence(), cCasterAtt.GetEnergyArmorPenRate())
            fCritDefRate = cVictimAtt.GetEnergyCriticalDefenceRate()
        elif bIsSkillState:
            fDefense = (cVictimAtt.GetPhysicalDefence() + cVictimAtt.GetEnergyOffence()) / 1.5
            fPenRate = (cCasterAtt.GetPhysicalArmorPenRate() + cCasterAtt.GetEnergyArmorPenRate()) / 2.
            fWeaponStateOffence = (fWeaponPhysicalOffence + fWeaponEnergyOffence) / 1.5

            fAttackerPower = bIsApplyTypeValue ? fBaseSkillDmg + fWeaponStateOffence : (fWeaponStateOffence * fBaseSkillDmg) / 100.
            fTargetDefensePower = CalcDefensePower(fDefense, fPenRate)
            fCritDefRate = (cVictimAtt.GetPhysicalCriticalDefenceRate() + cVictimAtt.GetEnergyCriticalDefenceRate()) / 2.

    fAttackerPower = CalcPropBonus(pCaster, victim, fAttackerPower, bIsSubWeapon)

    fDmg0 = fAttackerPower * (1. - (fTargetDefensePower / (fTargetDefensePower + pCaster.GetLevel() * CFormulaTable.m_afRate[3100][1])))
    min_damage = CalcMinDamage(fDmg0, pCaster.GetLevel())
    max_damage = CalcMaxDamage(fDmg0, pCaster.GetLevel())

    fFinalDamage = RandomRangeF(min_damage, max_damage)


    resultvalue = (fFinalDamage <= 1.) ? 1. : fFinalDamage

    resultvalue = CalcCritBonus(resultvalue, cCasterAtt, skilltbl.bySkill_Type, rAttackResult, fCritDefRate, bIncreaseDmg)

    # Reflect Damage
    rfReflectDmg += GetSkillReflectDamage(resultvalue, skilltbl.bySkill_Type, victim.GetCharAtt())

    #---------------//
    if pLpEpRecover:
        # LP Recover
        pLpEpRecover.targetLpRecoveredWhenHit = (cVictimAtt.GetLpRecoveryWhenHit() + (resultvalue * cVictimAtt.GetLpRecoveryWhenHitInPercent() / 100.0))
        pLpEpRecover.bIsLpRecoveredWhenHit = pLpEpRecover.targetLpRecoveredWhenHit > 0

        # EP Recover
        pLpEpRecover.dwTargetEpRecoveredWhenHit = (cVictimAtt.GetEpRecoveryWhenHit() + (resultvalue * cVictimAtt.GetEpRecoveryWhenHitInPercent() / 100.0))
        pLpEpRecover.bIsEpRecoveredWhenHit = pLpEpRecover.dwTargetEpRecoveredWhenHit > 0


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def CalcSpecialSkillDamage(pCaster, victim, skilltbl, byEffectNr, fBaseSkillDmg, resultvalue, rAttackResult, rfReflectDmg, rLpEpRecover) -> None:
    cCasterAtt = pCaster.GetCharAtt()
    cVictimAtt = victim.GetCharAtt()

    fFinalDamage = 0.0
    min_damage = 0.0
    max_damage = 0.0
    fAttackerPower = 0.0
    fTargetDefensePower = 0.0
    fCritDefRate = 0.0
    fCritDmgRate = 0.0

    bIsSubWeapon = pCaster.IsPC() and skilltbl.byRequire_Epuip_Slot_Type == EQUIP_SLOT_TYPE_SUB_WEAPON
    bIsSkillPhysical = skilltbl.bySkill_Type == NTL_SKILL_TYPE_PHYSICAL
    bIsSkillEnergy = skilltbl.bySkill_Type == NTL_SKILL_TYPE_ENERGY
    bIsSkillState = skilltbl.bySkill_Type == NTL_SKILL_TYPE_STATE

    fWeaponPhysicalOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponPhysicalOffence() : cCasterAtt.GetPhysicalOffence()
    fWeaponEnergyOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponEnergyOffence() : cCasterAtt.GetEnergyOffence()

    if bIsSkillPhysical:
        fAttackerPower = (fWeaponPhysicalOffence * (fBaseSkillDmg / 2.)) / 100.
        fTargetDefensePower = CalcDefensePower(cVictimAtt.GetPhysicalDefence(), cCasterAtt.GetPhysicalArmorPenRate())
        fCritDefRate = cVictimAtt.GetPhysicalCriticalDefenceRate()
    elif bIsSkillEnergy:
        fAttackerPower = (fWeaponEnergyOffence * (fBaseSkillDmg / 2.)) / 100.
        fTargetDefensePower = CalcDefensePower(cVictimAtt.GetEnergyDefence(), cCasterAtt.GetEnergyArmorPenRate())
        fCritDefRate = cVictimAtt.GetEnergyCriticalDefenceRate()
    elif bIsSkillState:
        fDefense = (cVictimAtt.GetPhysicalDefence() + cVictimAtt.GetEnergyOffence()) / 2.
        fPenRate = (cCasterAtt.GetPhysicalArmorPenRate() + cCasterAtt.GetEnergyArmorPenRate()) / 2.
        fWeaponStateOffence = (fWeaponPhysicalOffence + fWeaponEnergyOffence) / 2.

        fAttackerPower = (fWeaponStateOffence * fBaseSkillDmg) / 100.
        fTargetDefensePower = CalcDefensePower(fDefense, fPenRate)
        fCritDefRate = (cVictimAtt.GetPhysicalCriticalDefenceRate() + cVictimAtt.GetEnergyCriticalDefenceRate()) / 2.

    fDmg0 = fAttackerPower * (1. - (fTargetDefensePower / (fTargetDefensePower + pCaster.GetLevel() * 15.)))

    min_damage = CalcMinDamage(fDmg0, pCaster.GetLevel())
    max_damage = CalcMaxDamage(fDmg0, pCaster.GetLevel())

    fFinalDamage = RandomRangeF(min_damage, max_damage)

    resultvalue = (fFinalDamage <= 1.) ? 1. : fFinalDamage

    resultvalue = CalcCritBonus(resultvalue, cCasterAtt, skilltbl.bySkill_Type, rAttackResult, fCritDefRate)

    # Reflect Damage
    rfReflectDmg += GetSkillReflectDamage(resultvalue, skilltbl.bySkill_Type, cVictimAtt)

    #---------------//
    # LP Recover
    rLpEpRecover.targetLpRecoveredWhenHit += (cVictimAtt.GetLpRecoveryWhenHit() + (resultvalue * cVictimAtt.GetLpRecoveryWhenHitInPercent() / 100.0))
    rLpEpRecover.bIsLpRecoveredWhenHit = rLpEpRecover.targetLpRecoveredWhenHit > 0

    # EP Recover
    rLpEpRecover.dwTargetEpRecoveredWhenHit += (cVictimAtt.GetEpRecoveryWhenHit() + (resultvalue * cVictimAtt.GetEpRecoveryWhenHitInPercent() / 100.0))
    rLpEpRecover.bIsEpRecoveredWhenHit = rLpEpRecover.dwTargetEpRecoveredWhenHit > 0


def CalcSkillDotDamage(pCaster, victim, skilltbl, byEffectNr, wDefence, fBaseSkillDmg, fBonusDmg, resultvalue, rAttackResult, byEffectCode) -> None:
    cCasterAtt = pCaster.GetCharAtt()
    cVictimAtt = victim.GetCharAtt()

    fFinalDamage = 0.0
    min_damage = 0.0
    max_damage = 0.0
    fAttackerPower = 0.0
    fCritDefRate = 0.0
    fTargetDefensePower = wDefence

    bIsApplyTypeValue = skilltbl.bySkill_Effect_Type[byEffectNr] == SYSTEM_EFFECT_APPLY_TYPE_VALUE
    bIsApplyTypePercent = skilltbl.bySkill_Effect_Type[byEffectNr] == SYSTEM_EFFECT_APPLY_TYPE_PERCENT
    bIsSubWeapon = pCaster.IsPC() and skilltbl.byRequire_Epuip_Slot_Type == EQUIP_SLOT_TYPE_SUB_WEAPON

    bIsSkillPhysical = skilltbl.bySkill_Type == NTL_SKILL_TYPE_PHYSICAL
    bIsSkillEnergy = skilltbl.bySkill_Type == NTL_SKILL_TYPE_ENERGY
    bIsSkillState = skilltbl.bySkill_Type == NTL_SKILL_TYPE_STATE

    fWeaponPhysicalOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponPhysicalOffence() : cCasterAtt.GetPhysicalOffence()
    fWeaponEnergyOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponEnergyOffence() : cCasterAtt.GetEnergyOffence()

    if bIsApplyTypeValue:
        fAttackerPower = fBaseSkillDmg
        fFinalDamage = fAttackerPower * (1. - (fTargetDefensePower / (fTargetDefensePower + pCaster.GetLevel() * 25.)))
    elif bIsApplyTypePercent:
        if bIsSkillPhysical:
            fAttackerPower = (fWeaponPhysicalOffence * fBaseSkillDmg) / 100.

            fTargetDefensePower += cVictimAtt.GetPhysicalDefence()
            fTargetDefensePower = CalcDefensePower(fTargetDefensePower, cCasterAtt.GetPhysicalArmorPenRate())

            # critical dmg def
            fCritDefRate = cVictimAtt.GetPhysicalCriticalDefenceRate()
        elif bIsSkillEnergy:
            fAttackerPower = (fWeaponEnergyOffence * fBaseSkillDmg) / 100.

            fTargetDefensePower += cVictimAtt.GetEnergyDefence()
            fTargetDefensePower = CalcDefensePower(fTargetDefensePower, cCasterAtt.GetEnergyArmorPenRate())

            # critical dmg def
            fCritDefRate = cVictimAtt.GetEnergyCriticalDefenceRate()
        elif bIsSkillState:
            fStateOffence: "float" = None

            fDefense = (cVictimAtt.GetPhysicalDefence() + cVictimAtt.GetEnergyOffence()) / 2.
            fPenRate = (cCasterAtt.GetPhysicalArmorPenRate() + cCasterAtt.GetEnergyArmorPenRate()) / 2.
            fWeaponStateOffence = (fWeaponPhysicalOffence + fWeaponEnergyOffence) / 2.

            fAttackerPower = (fWeaponStateOffence * fBaseSkillDmg) / 100.
            fTargetDefensePower += fDefense
            fTargetDefensePower = CalcDefensePower(fTargetDefensePower, fPenRate)

            # critical dmg def
            fCritDefRate = (cVictimAtt.GetPhysicalCriticalDefenceRate() + cVictimAtt.GetEnergyCriticalDefenceRate()) / 2.

        fFinalDamage = fAttackerPower * (1. - (fTargetDefensePower / (fTargetDefensePower + pCaster.GetLevel() * 35.)))

    fFinalDamage += fBonusDmg

    if victim.IsPC():
        if byEffectCode == ACTIVE_BLEED or byEffectCode == ACTIVE_BURN or wDefence < 1:
            fFinalDamage -= wDefence
        else:
            fFinalDamage -= wDefence / 2.0

    resultvalue = (fFinalDamage <= 1.) ? 1. : fFinalDamage

    resultvalue = CalcCritBonus(resultvalue, pCaster.GetCharAtt(), skilltbl.bySkill_Type, rAttackResult, fCritDefRate)


def CalcLifeStealDamage(pCaster, victim, skilltbl, byEffectNr, fBaseSkillDmg, resultvalue) -> None:
    cCasterAtt = pCaster.GetCharAtt()
    cVictimAtt = victim.GetCharAtt()

    fFinalDamage = 0.0
    fAttackerPower = 0.0
    fTargetDefensePower = 0.0

    bIsSubWeapon = pCaster.IsPC() and skilltbl.byRequire_Epuip_Slot_Type == EQUIP_SLOT_TYPE_SUB_WEAPON
    bIsSkillEnergy = skilltbl.bySkill_Type == NTL_SKILL_TYPE_ENERGY

    fWeaponPhysicalOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponPhysicalOffence() : cCasterAtt.GetPhysicalOffence()
    fWeaponEnergyOffence = bIsSubWeapon ? cCasterAtt.GetSubWeaponEnergyOffence() : cCasterAtt.GetEnergyOffence()
    fCasterOffence = bIsSkillEnergy ? fWeaponEnergyOffence : fWeaponPhysicalOffence
    fCasterArmorPenRate = bIsSkillEnergy ? cCasterAtt.GetEnergyArmorPenRate() : cCasterAtt.GetPhysicalArmorPenRate()
    fVictimDefence = bIsSkillEnergy ? cVictimAtt.GetEnergyDefence() : cVictimAtt.GetPhysicalDefence()

    fAttackerPower = fBaseSkillDmg + fCasterOffence
    fTargetDefensePower = CalcDefensePower(fVictimDefence, fCasterArmorPenRate)

    fFinalDamage = fAttackerPower * (1. - (fTargetDefensePower / (fTargetDefensePower + pCaster.GetLevel() * 35.)))

    resultvalue = (fFinalDamage <= 1.) ? 1. : fFinalDamage

#--------------------------------------------------------------------------------------//
#		CALCULATE NORMAL ATTACK DAMAGE
#--------------------------------------------------------------------------------------//
def CalcMeleeDamage(pkAttacker, pkVictim) -> "float":
    cCasterAtt = pkAttacker.GetCharAtt()
    cVictimAtt = pkVictim.GetCharAtt()

    fFinalDamage = 0.0
    min_damage = 0.0
    max_damage = 0.0
    fAttackerPower = 0.0
    fTargetDefensePower = 0.0

    bIsAttackEnergy = pkAttacker.GetAttackType() == BATTLE_ATTACK_TYPE_ENERGY

    fCasterOffence = bIsAttackEnergy ? cCasterAtt.GetEnergyOffence() : cCasterAtt.GetPhysicalOffence()
    fCasterArmorPenRate = bIsAttackEnergy ? cCasterAtt.GetEnergyArmorPenRate() : cCasterAtt.GetPhysicalArmorPenRate()
    fVictimDefence = bIsAttackEnergy ? cVictimAtt.GetEnergyDefence() : cVictimAtt.GetPhysicalDefence()

    fAttackerPower = fCasterOffence
    fTargetDefensePower = CalcDefensePower(fVictimDefence, fCasterArmorPenRate)

    fAttackerPower = CalcPropBonus(pkAttacker, pkVictim, fAttackerPower)

    fDmg0 = fAttackerPower * (1. - (fTargetDefensePower / (fTargetDefensePower + pkAttacker.GetLevel() * CFormulaTable.m_afRate[3100][1])))

    min_damage = CalcMinDamage(fDmg0, pkAttacker.GetLevel())
    max_damage = CalcMaxDamage(fDmg0, pkAttacker.GetLevel())

    fFinalDamage = RandomRangeF(min_damage, max_damage)

    return (fFinalDamage <= 1.) ? 1. : fFinalDamage

def CalcDirectHeal(pCaster, skilltbl, byEffectNr, resultvalue) -> None:
    resultvalue = skilltbl.aSkill_Effect_Value[byEffectNr]

    if pCaster.IsPC() and skilltbl.byRequire_Epuip_Slot_Type == EQUIP_SLOT_TYPE_SUB_WEAPON:
        #add weapon offence to healing power
        resultvalue += pCaster.GetCharAtt().GetSubWeaponEnergyOffence()

        # Add % heal bonus (offence * %)
        resultvalue += pCaster.GetCharAtt().GetSubWeaponEnergyOffence() * pCaster.GetCharAtt().GetDirectHealPowerBonusInPercent() / 100.
    else:
        #add weapon offence to healing power
        resultvalue += pCaster.GetCharAtt().GetEnergyOffence()

        # Add % heal bonus (offence * %)
        resultvalue += pCaster.GetCharAtt().GetEnergyOffence() * pCaster.GetCharAtt().GetDirectHealPowerBonusInPercent() / 100.

    # Add Static Bonus
    resultvalue += pCaster.GetCharAtt().GetDirectHealPowerBonus()

    #NTL_PRINT(PRINT_APP,"resultvalue %f, GetSubWeaponEnergyOffence %u, GetEnergyOffence %u, GetDirectHealPowerBonusInPercent %f, GetDirectHealPowerBonus %f \n",
    #	resultvalue, pCaster->GetCharAtt()->GetSubWeaponEnergyOffence(), pCaster->GetCharAtt()->GetEnergyOffence(), pCaster->GetCharAtt()->GetDirectHealPowerBonusInPercent(), pCaster->GetCharAtt()->GetDirectHealPowerBonus());


def CalcHealOverTime(pCaster, skilltbl, byEffectNr, resultvalue) -> None:
    resultvalue = skilltbl.aSkill_Effect_Value[byEffectNr]

    if pCaster.IsPC() and skilltbl.byRequire_Epuip_Slot_Type == EQUIP_SLOT_TYPE_SUB_WEAPON:
        # Add % heal bonus (offence * %)
        resultvalue += pCaster.GetCharAtt().GetSubWeaponEnergyOffence() * pCaster.GetCharAtt().GetHotPowerBonusInPercent() / 100.
    else:
        # Add % heal bonus (offence * %)
        resultvalue += pCaster.GetCharAtt().GetEnergyOffence() * pCaster.GetCharAtt().GetHotPowerBonusInPercent() / 100.

    # Add Static Bonus
    resultvalue += pCaster.GetCharAtt().GetHotPowerBonus()


#--------------------------------------------------------------------------------------//
#		INCREASES THE AGGRO FROM MONSTER WHICH ARE ATTACKING pTARGET (USED WHEN PCASTER HEAL PTARGET)
#--------------------------------------------------------------------------------------//
def IncreaseTargetEnemyAggro(pCaster, pTarget, dwDefaultAggro) -> None:
    nAgro = (dwDefaultAggro + pCaster.GetCharAtt().GetSkillAggroBonus())
    nAgro += (nAgro * pCaster.GetCharAtt().GetSkillAggroBonusInPercent() / 100.)

    it = pTarget.GetTargetListManager().AggroBegin()
    itEnd = pTarget.GetTargetListManager().AggroEnd()

    nLoopCount = 0

    while it != itEnd:
        nLoopCount += 1
        if nLoopCount > 5000:
            ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

        pAttacker = g_pObjectManager.GetChar(it.first)
        if pAttacker and pAttacker.IsInitialized():
            if pAttacker.IsNPC() or pAttacker.IsMonster():
                pAttacker.ChangeAggro(pCaster.GetID(), DBO_AGGRO_CHANGE_TYPE_INCREASE, nAgro)

        it += 1

def GetReflectDamage(fDmg, byAttackType, pVictimAtt) -> "float":
    #
    # We need to sum + 1 to convert enum types
    #
    # NTL_SKILL_TYPE_PHYSICAL = BATTLE_ATTACK_TYPE_PHYSICAL + 1
    # NTL_SKILL_TYPE_ENERGY = BATTLE_ATTACK_TYPE_ENERGY + 1

    return GetSkillReflectDamage(fDmg, byAttackType + 1, pVictimAtt)

def GetSkillReflectDamage(fDmg, bySkillType, pVictimAtt) -> "float":
    bIsSkillPhysical = bySkillType == NTL_SKILL_TYPE_PHYSICAL
    bIsSkillEnergy = bySkillType == NTL_SKILL_TYPE_ENERGY
    fReflectedValue = 0.0

    if bIsSkillPhysical or bIsSkillEnergy:
        fReflection = bIsSkillPhysical ? pVictimAtt.GetPhysicalReflection() : pVictimAtt.GetEnergyReflection()

        fReflectedValue = fDmg * fReflection / 100.0

    return fReflectedValue


def GetAttributeBonusRate(bIsPc, bSubWeapon, byOffence, byDefence, bySubOffence, sOffenceAttribute, sDefenceAttribute) -> "float":
    fAttributeBonusRate = 0.0
    # sub weapon skills use the sub weapon battle attribute instead of the main weapon one
    byAttrOffence = bSubWeapon ? bySubOffence : byOffence

    fAttributeBonusRate = NtlGetBattleAttributeBonusRate(byAttrOffence, byDefence)

    if IsValidAttribute(byAttrOffence):
        fAttributeBonusRate += GetOffenceAttribute(byAttrOffence, sOffenceAttribute) - GetDefenceAttribute(byAttrOffence, sDefenceAttribute)
    elif IsValidAttribute(byDefence):
        fAttributeBonusRate -= GetDefenceAttribute(byDefence, sDefenceAttribute)

    # Increase cap if attacker is a mob
    if not bIsPc and fAttributeBonusRate <= -70.0:
        fAttributeBonusRate = -70.0

    return fAttributeBonusRate

#//////////////////////////////////////////////
#  Helper Methods
#///////////////////////////////////////////////

def CalcPropBonus(pCaster, pVictim, fAttackerPower, bSubWeapon=False*/) -> "float":
    cCasterAtt = pCaster.GetCharAtt()
    cVictimAtt = pVictim.GetCharAtt()

    fFinalProp = GetAttributeBonusRate(pCaster.IsPC(), bSubWeapon, cCasterAtt.GetBattleAttributeOffence(), cVictimAtt.GetBattleAttributeDefence(), cCasterAtt.GetSubWeaponBattleAttributeOffence(), cCasterAtt.GetAvatarAttribute(), cVictimAtt.GetAvatarAttribute())
    fPropsValue = 0

    if fFinalProp == 0:
        return fAttackerPower

    fPropsValue = (fAttackerPower * fFinalProp / 100.)

    return fAttackerPower + fPropsValue

def CalcDefensePower(fDefence, fArmorPenRate) -> "float":
    return fDefence - (fArmorPenRate * fDefence / 100.0)

def CalcCritBonus(fResultValue, pCasterAtt, bySkill_Type, byAttackResult, fCritDefRate, bIncreaseDmg) -> "float":
    bIsSkillPhysical = bySkill_Type == NTL_SKILL_TYPE_PHYSICAL
    bIsSkillEnergy = bySkill_Type == NTL_SKILL_TYPE_ENERGY
    bIsSkillState = bySkill_Type == NTL_SKILL_TYPE_STATE
    fCritDmgRate = 0.0
    fCritDmgBonus = 0.0

    if byAttackResult == BATTLE_ATTACK_RESULT_CRITICAL_HIT:
        if bIsSkillPhysical:
            fCritDmgRate = pCasterAtt.GetPhysicalCriticalDamageRate()
        elif bIsSkillEnergy:
            fCritDmgRate = pCasterAtt.GetEnergyCriticalDamageRate()
        elif bIsSkillState:
            fCritDmgRate = (pCasterAtt.GetPhysicalCriticalDamageRate() + pCasterAtt.GetEnergyCriticalDamageRate()) / 2.

        fCritDmgBonus = ((fResultValue * fCritDmgRate) / 100.)
        fCritDmgBonus = bIncreaseDmg ? fCritDmgBonus * (DBO_BATTLE_OFFENCE_BONUS_RATE_BY_CRITICAL / 100.) : fCritDmgBonus
        fCritDmgBonus -= fCritDmgBonus * fCritDefRate / 100.

    return fResultValue + fCritDmgBonus

def CalcMinDamage(fDamage, fLevel) -> "float":
    return fDamage * (CFormulaTable.m_afRate[3500][1] + (fLevel * CFormulaTable.m_afRate[3500][2]))

def CalcMaxDamage(fDamage, fLevel) -> "float":
    return fDamage * (CFormulaTable.m_afRate[3500][3] - (fLevel * CFormulaTable.m_afRate[3500][4]))

def IsValidAttribute(byAttr) -> "bool":
    return byAttr == BATTLE_ATTRIBUTE_HONEST or
    byAttr == BATTLE_ATTRIBUTE_STRANGE or
    byAttr == BATTLE_ATTRIBUTE_WILD or
    byAttr == BATTLE_ATTRIBUTE_ELEGANCE or
    byAttr == BATTLE_ATTRIBUTE_FUNNY

def GetOffenceAttribute(byAttr, sOffenceAttribute) -> "float":
    match byAttr:
        case BATTLE_ATTRIBUTE_HONEST:
            return sOffenceAttribute.fHonestOffense
        case BATTLE_ATTRIBUTE_STRANGE:
            return sOffenceAttribute.fStrangeOffense
        case BATTLE_ATTRIBUTE_WILD:
            return sOffenceAttribute.fWildOffense
        case BATTLE_ATTRIBUTE_ELEGANCE:
            return sOffenceAttribute.fEleganceOffense
        case BATTLE_ATTRIBUTE_FUNNY:
            return sOffenceAttribute.fFunnyOffense
        case _:
            return 0.0

def GetDefenceAttribute(byAttr, sDefenceAttribute) -> "float":
    match byAttr:
        case BATTLE_ATTRIBUTE_HONEST:
            return sDefenceAttribute.fHonestDefense
        case BATTLE_ATTRIBUTE_STRANGE:
            return sDefenceAttribute.fStrangeDefense
        case BATTLE_ATTRIBUTE_WILD:
            return sDefenceAttribute.fWildDefense
        case BATTLE_ATTRIBUTE_ELEGANCE:
            return sDefenceAttribute.fEleganceDefense
        case BATTLE_ATTRIBUTE_FUNNY:
            return sDefenceAttribute.fFunnyDefense
        case _:
            return 0.0
