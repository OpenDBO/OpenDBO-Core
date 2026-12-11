# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobAttr.cpp` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)

#core
from NtlDebug import *  # noqa: F403 (it is fine)

# CNtlSLAttrFactory* CNtlSLAttrFactory::m_pFactory[MAX_SLCLASS] = { NULL, };

def __init__(self):
    m_byLevel = 1
    m_iLp = 0
    m_iMaxLp = 1
    m_iEp = 0
    m_iMaxEp = 1
    m_iMaxRp = 1
    m_fRadius = 0.0

    m_wstrName = L"NONE"
    m_NameColor = RGB(255, 255, 255)
    m_NickNameColor = RGB(255, 255, 255)

    m_bNameCreate = True

#////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_fDefaultWalkSpeed = 7.0
    m_fDefaultRunSpeed = 7.0
    m_fWalkSpeed = 7.0
    m_fRunSpeed = 7.0
    m_fFlySpeed = 7.0
    m_fFlyDashSpeed = 7.0
    m_fFlyAccelSpeed = 7.0
    m_fSkillAnimationSpeedModifier = 100.0
    m_fAttackAnimSpeed = 1.0
    m_fRunAnimSpeed = 1.0
    m_fFlyHeight = 0.0
    m_fScale = 1.0


#////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_Str = 0
    m_Con = 0
    m_Foc = 0
    m_Dex = 0
    m_Sol = 0
    m_Eng = 0

    m_wLpRegen = 0
    m_wLpSitdownRegen = 0
    m_wLpBattleRegen = 0
    m_wEpRegen = 0
    m_wEpSitdownRegen = 0
    m_wEpBattleRegen = 0

    m_wPhysicalOffence = 0
    m_wPhysicalDefence = 0
    m_wEnergyOffence = 0
    m_wEnergyDefence = 0
    m_wAttackRate = 0
    m_wDodgeRate = 0
    m_wBlockRate = 0
    m_wBlockDamageRate = 0
    m_wCurseSuccessRate = 0
    m_wCurseToleranceRate = 0
    m_wPhysicalCriticalRate = 0
    m_wEnergyCriticalRate = 0
    m_fPhysicalCriticalDamageRate = 0
    m_fEnergyCriticalDamageRate = 0
    m_fPhysicalReflection = 0
    m_fEnergyReflection = 0
    m_wParalyzeToleranceRate = 0
    m_wTerrorToleranceRate = 0
    m_wConfuseToleranceRate = 0
    m_wStoneToleranceRate = 0
    m_wCandyToleranceRate = 0
    m_fParalyzeKeepTimeDown = 0
    m_fTerrorKeepTimeDown = 0
    m_fConfuseKeepTimeDown = 0
    m_fStoneKeepTimeDown = 0
    m_fCandyKeepTimeDown = 0
    m_fBleedingKeepTimeDown = 0
    m_fPoisonKeepTimeDown = 0
    m_fStomachacheKeepTimeDown = 0
    m_fCriticalBlockSuccessRate = 0
    m_dwLpRecoveryWhenHit = 0
    m_fLpRecoveryWhenHitInPercent = 0
    m_dwEpRecoveryWhenHit = 0
    m_fEpRecoveryWhenHitInPercent = 0
    m_wStomachacheDefence = 0
    m_wPoisonDefence = 0
    m_wBleedDefence = 0
    m_wBurnDefence = 0
    m_fMindCurseImmunity = 0
    m_fBodyCurseImmunity = 0
    m_fChangeCurseImmunity = 0

    m_fSkillAggroBonus = 0
    m_fSkillAggroBonusInPercent = 0
    m_fDirectHealPowerBonus = 0
    m_fDirectHealPowerBonusInPercent = 0
    m_fHotPowerBonus = 0
    m_fHotPowerBonusInPercent = 0
    m_fDotValueChangePercent = 0
    m_wGuardRate = 0
    m_fSkillDamageBlockModeSuccessRate = 0
    m_fCurseBlockModeSuccessRate = 0
    m_fKnockdownBlockModeSuccessRate = 0
    m_fHtbBlockModeSuccessRate = 0

    m_wAttackSpeedRate = 0

    m_fPhysicalArmorPenRate = 0.0
    m_fEnergyArmorPenRate = 0.0

    m_fPhysicalCriticalDefenceRate = 0.0
    m_fEnergyCriticalDefenceRate = 0.0

#////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_byRace = 0
    m_uiRaceFlag = 0
    m_byGender = 0
    m_byClass = 0
    m_byGender = 0
    m_bIsAdult = False

    m_byFace = 0
    m_byHair = 0
    m_byHairColor = 0
    m_bySkinColor = 0

    m_uiReputation = 0
