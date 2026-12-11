# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CharacterAtt.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/CharacterAtt.cpp` (1836 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)

from calcs import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pChar) -> "bool":
    m_pOwnerRef = pChar
    return True


def Init(self) -> None:
    m_pOwnerRef = None
    memset(m_pAttribute, 0, len(sAVATAR_ATTRIBUTE))
    m_byBattle_Attribute_Ofence = BATTLE_ATTRIBUTE_NONE
    m_byBattle_Attribute_Defence = BATTLE_ATTRIBUTE_NONE
    m_bySubWeaponBattle_Attribute_Ofence = BATTLE_ATTRIBUTE_NONE

    m_wSubWeaponPhysicalOffence = 0
    m_wSubWeaponEnergyOffence = 0

def CalculateAll(self) -> None:
    #set backup
    m_fRunSpeedBackup = m_pAttribute.fRunSpeed
    m_wAttackSpeedBackup = m_pAttribute.wAttackSpeedRate
    m_fCurLpPercent = m_pOwnerRef.GetCurLpInPercent()
    m_fCurEpPercent = m_pOwnerRef.GetCurEpInPercent()
    m_fCurApPercent = m_pOwnerRef.GetCurApInPercent()

    #set to zero to avoid bug that stats keep increasing instead
    memset(m_percentValue, 0, len(m_percentValue))

    #set to zero to avoid bug that stats keep increasing instead
    memset(m_pAttribute, 0, len(sAVATAR_ATTRIBUTE))

    #calculate the stats
    CalculateAtt()


    #check if our LP changed
    if m_fCurLpPercent > 0.0 and m_fCurLpPercent < 101.0 and m_fCurLpPercent != m_pOwnerRef.GetCurLpInPercent():
        m_pOwnerRef.SetCurLP(int(m_pAttribute.MaxLp * m_fCurLpPercent / 100.))

        CNtlPacket packet(len(sGU_UPDATE_CHAR_LP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_LP
        res.handle = m_pOwnerRef.GetID()
        res.dwLpEpEventId = INVALID_DWORD
        res.curLp = m_pOwnerRef.GetCurLP()
        res.maxLp = m_pAttribute.MaxLp
        m_pOwnerRef.Broadcast(packet)

    #check if our EP changed
    if m_fCurEpPercent > 0.0 and m_fCurEpPercent < 101.0 and m_fCurEpPercent != m_pOwnerRef.GetCurEpInPercent():
        m_pOwnerRef.SetCurEP(WORD(m_pAttribute.wMaxEP * m_fCurEpPercent / 100.))

        CNtlPacket packet(len(sGU_UPDATE_CHAR_EP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_EP
        res.handle = m_pOwnerRef.GetID()
        res.dwLpEpEventId = INVALID_DWORD
        res.wCurEP = m_pOwnerRef.GetCurEP()
        res.wMaxEP = m_pAttribute.wMaxEP
        m_pOwnerRef.Broadcast(packet)

    #check if our AP changed
    if m_fCurApPercent > 0.0 and m_fCurApPercent < 101.0 and m_fCurApPercent != m_pOwnerRef.GetCurApInPercent():
        m_pOwnerRef.SetCurAP(int(m_pAttribute.MaxAp * m_fCurApPercent / 100.))

        CNtlPacket packet(len(sGU_UPDATE_CHAR_AP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_AP
        res.handle = m_pOwnerRef.GetID()
        res.curAP = m_pOwnerRef.GetCurAP()
        res.maxAP = m_pAttribute.MaxAp
        m_pOwnerRef.SendPacket(packet)

def CalculateAtt(self) -> None:
    if m_pOwnerRef.IsPC():
        newavt = CNtlAvatar.GetInstance().ConvertAVATAR_ATTRIBUTE(m_pAttribute)  # returned by value (no non-const reference to a temporary)
        flagMgr: "CNtlBitFlagManager" = None

        if False == flagMgr.Create(m_pAttribute, ATTRIBUTE_TO_UPDATE_COUNT):
            ERR_LOG(LOG_USER, "CalculateAtt: flagMgr.Create == FALSE.")
            return

        for dwIndex in range(ATTRIBUTE_TO_UPDATE_FIRST, ATTRIBUTE_TO_UPDATE_COUNT):
            flagMgr.Set(dwIndex)

        datasize = 0

        CNtlPacket packet(len(sGU_AVATAR_ATTRIBUTE_UPDATE))
        res = packet.GetPacketData()
        res.wOpCode = GU_AVATAR_ATTRIBUTE_UPDATE
        res.hHandle = m_pOwnerRef.GetID()
        res.byAttributeTotalCount = ATTRIBUTE_TO_UPDATE_COUNT
        res.byBattle_Attribute_Defence = m_byBattle_Attribute_Defence
        res.byBattle_Attribute_Ofence = m_byBattle_Attribute_Ofence

        if CNtlAvatar.GetInstance().SaveAvatarAttribute(flagMgr, newavt, res.abyFlexibleField, datasize) == False:
            ERR_LOG(LOG_USER, "CalculateAtt: save avatar attribute failed ")
            return

        packet.SetPacketLen(len(sGU_AVATAR_ATTRIBUTE_UPDATE))
        m_pOwnerRef.Broadcast(packet)

    if m_fRunSpeedBackup != m_pAttribute.fRunSpeed:
        m_pOwnerRef.UpdateMoveSpeed(GetWalkSpeed(), m_pAttribute.fRunSpeed)

        if m_pAttribute.fRunSpeed <= 0.0:
            if m_pOwnerRef.GetCharStateID() == CHARSTATE_DASH_PASSIVE:
                m_pOwnerRef.SendCharStateStanding()
            elif m_pOwnerRef.GetCharStateID() == CHARSTATE_SKILL_AFFECTING and m_pOwnerRef.GetMoveFlag() == NTL_MOVE_FLAG_DASH:
                m_pOwnerRef.SendCharStateStanding()

    if m_wAttackSpeedBackup != m_pAttribute.wAttackSpeedRate:
        m_pOwnerRef.UpdateAttackSpeed(m_pAttribute.wAttackSpeedRate)

def CalculatePercentValues(self) -> None:
    if m_percentValue.m_fSTR != 0.:
        CalculateStr(NtlRound(m_pAttribute.Str * m_percentValue.m_fSTR / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fSTRNegative != 0.:
        CalculateStr(NtlRound(fabs(m_pAttribute.Str * m_percentValue.m_fSTRNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fCON != 0.:
        CalculateCon(NtlRound(m_pAttribute.Con * m_percentValue.m_fCON / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fCONNegative != 0.:
        CalculateCon(NtlRound(fabs(m_pAttribute.Con * m_percentValue.m_fCONNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fFOC != 0.:
        CalculateFoc(NtlRound(m_pAttribute.Foc * m_percentValue.m_fFOC / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fFOCNegative != 0.:
        CalculateFoc(NtlRound(fabs(m_pAttribute.Foc * m_percentValue.m_fFOCNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fDEX != 0.:
        CalculateDex(NtlRound(m_pAttribute.Dex * m_percentValue.m_fDEX / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fDEXNegative != 0.:
        CalculateDex(NtlRound(fabs(m_pAttribute.Dex * m_percentValue.m_fDEXNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fSOL != 0.:
        CalculateSol(NtlRound(m_pAttribute.Sol * m_percentValue.m_fSOL / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fSOLNegative != 0.:
        CalculateSol(NtlRound(fabs(m_pAttribute.Sol * m_percentValue.m_fSOLNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fENG != 0.:
        CalculateEng(NtlRound(m_pAttribute.Eng * m_percentValue.m_fENG / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fENGNegative != 0.:
        CalculateEng(NtlRound(fabs(m_pAttribute.Eng * m_percentValue.m_fENGNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fLP != 0.:
        CalculateMaxLP(NtlRound(m_pAttribute.MaxLp * m_percentValue.m_fLP / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fLPNegative != 0.:
        CalculateMaxLP(NtlRound(fabs(m_pAttribute.MaxLp * m_percentValue.m_fLPNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEP != 0.:
        CalculateMaxEP(NtlRound(m_pAttribute.wMaxEP * m_percentValue.m_fEP / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEPNegative != 0.:
        CalculateMaxEP(NtlRound(fabs(m_pAttribute.wMaxEP * m_percentValue.m_fEPNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fAP != 0.:
        CalculateMaxAP(NtlRound(m_pAttribute.MaxAp * m_percentValue.m_fAP / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fAPNegative != 0.:
        CalculateMaxAP(NtlRound(fabs(m_pAttribute.MaxAp * m_percentValue.m_fAPNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fRP != 0.:
        CalculateMaxRP(NtlRound(m_pAttribute.wMaxRP * m_percentValue.m_fRP / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fRPNegative != 0.:
        CalculateMaxRP(NtlRound(fabs(m_pAttribute.wMaxRP * m_percentValue.m_fRPNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fLpRegen != 0.:
        CalculateLpRegen(NtlRound(m_pAttribute.wLpRegen * m_percentValue.m_fLpRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fLpRegenNegative != 0.:
        CalculateLpRegen(NtlRound(fabs(m_pAttribute.wLpRegen * m_percentValue.m_fLpRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fLpSitdownRegen != 0.:
        CalculateLpSitdownRegen(NtlRound(m_pAttribute.wLpSitdownRegen * m_percentValue.m_fLpSitdownRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fLpSitdownRegenNegative != 0.:
        CalculateLpSitdownRegen(NtlRound(fabs(m_pAttribute.wLpSitdownRegen * m_percentValue.m_fLpSitdownRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fLpBattleRegen != 0.:
        CalculateLpBattleRegen(NtlRound(m_pAttribute.wLpBattleRegen * m_percentValue.m_fLpBattleRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fLpBattleRegenNegative != 0.:
        CalculateLpBattleRegen(NtlRound(fabs(m_pAttribute.wLpBattleRegen * m_percentValue.m_fLpBattleRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEpRegen != 0.:
        CalculateEpRegen(NtlRound(m_pAttribute.wEpRegen * m_percentValue.m_fEpRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEpRegenNegative != 0.:
        CalculateEpRegen(NtlRound(fabs(m_pAttribute.wEpRegen * m_percentValue.m_fEpRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEpSitdownRegen != 0.:
        CalculateEpSitdownRegen(NtlRound(m_pAttribute.wEpSitdownRegen * m_percentValue.m_fEpSitdownRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEpSitdownRegenNegative != 0.:
        CalculateEpSitdownRegen(NtlRound(fabs(m_pAttribute.wEpSitdownRegen * m_percentValue.m_fEpSitdownRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEpBattleRegen != 0.:
        CalculateEpBattleRegen(NtlRound(m_pAttribute.wEpBattleRegen * m_percentValue.m_fEpBattleRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEpBattleRegenNegative != 0.:
        CalculateEpBattleRegen(NtlRound(fabs(m_pAttribute.wEpBattleRegen * m_percentValue.m_fEpBattleRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fApRegen != 0.:
        CalculateApRegen(NtlRound(m_pAttribute.wApRegen * m_percentValue.m_fApRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fApRegenNegative != 0.:
        CalculateApRegen(NtlRound(fabs(m_pAttribute.wApRegen * m_percentValue.m_fApRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fApSitdownRegen != 0.:
        CalculateApSitdownRegen(NtlRound(m_pAttribute.wApSitdownRegen * m_percentValue.m_fApSitdownRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fApSitdownRegenNegative != 0.:
        CalculateApSitdownRegen(NtlRound(fabs(m_pAttribute.wApSitdownRegen * m_percentValue.m_fApSitdownRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fApDegen != 0.:
        CalculateApDegen(NtlRound(m_pAttribute.wApDegen * m_percentValue.m_fApDegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fApDegenNegative != 0.:
        CalculateApDegen(NtlRound(fabs(m_pAttribute.wApDegen * m_percentValue.m_fApDegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fRpRegen != 0.:
        CalculateRpRegen(NtlRound(m_pAttribute.wRpRegen * m_percentValue.m_fRpRegen / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fRpRegenNegative != 0.:
        CalculateRpRegen(NtlRound(fabs(m_pAttribute.wRpRegen * m_percentValue.m_fRpRegenNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    #if (m_percentValue.m_fRpDimimutionRate != 0.f)
    #	Calculaterpdim((float)m_pAttribute.wRpDimimutionRate * m_percentValue.m_fRpDimimutionRate / 100.f, SYSTEM_EFFECT_APPLY_TYPE_VALUE, true);

    if m_percentValue.m_fPhysicalOffence != 0.:
        CalculatePhysicalOffence(NtlRound(m_pAttribute.wPhysicalOffence * m_percentValue.m_fPhysicalOffence / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fPhysicalOffenceNegative != 0.:
        CalculatePhysicalOffence(NtlRound(fabs(m_pAttribute.wPhysicalOffence * m_percentValue.m_fPhysicalOffenceNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fPhysicalDefence != 0.:
        CalculatePhysicalDefence(NtlRound(m_pAttribute.wPhysicalDefence * m_percentValue.m_fPhysicalDefence / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fPhysicalDefenceNegative != 0.:
        CalculatePhysicalDefence(NtlRound(fabs(m_pAttribute.wPhysicalDefence * m_percentValue.m_fPhysicalDefenceNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEnergyOffence != 0.:
        CalculateEnergyOffence(NtlRound(m_pAttribute.wEnergyOffence * m_percentValue.m_fEnergyOffence / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEnergyOffenceNegative != 0.:
        CalculateEnergyOffence(NtlRound(fabs(m_pAttribute.wEnergyOffence * m_percentValue.m_fEnergyOffenceNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEnergyDefence != 0.:
        CalculateEnergyDefence(NtlRound(m_pAttribute.wEnergyDefence * m_percentValue.m_fEnergyDefence / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEnergyDefenceNegative != 0.:
        CalculateEnergyDefence(NtlRound(fabs(m_pAttribute.wEnergyDefence * m_percentValue.m_fEnergyDefenceNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fAttackRate != 0.:
        CalculateAttackRate(NtlRound(m_pAttribute.wAttackRate * m_percentValue.m_fAttackRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fAttackRateNegative != 0.:
        CalculateAttackRate(NtlRound(fabs(m_pAttribute.wAttackRate * m_percentValue.m_fAttackRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fDodgeRate != 0.:
        CalculateDodgeRate(NtlRound(m_pAttribute.wDodgeRate * m_percentValue.m_fDodgeRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fDodgeRateNegative != 0.:
        CalculateDodgeRate(NtlRound(fabs(m_pAttribute.wDodgeRate * m_percentValue.m_fDodgeRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fBlockRate != 0.:
        CalculateBlockRate(NtlRound(m_pAttribute.wBlockRate * m_percentValue.m_fBlockRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fBlockRateNegative != 0.:
        CalculateBlockRate(NtlRound(fabs(m_pAttribute.wBlockRate * m_percentValue.m_fBlockRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fBlockDamageRate != 0.:
        CalculateBlockDamageRate(NtlRound(m_pAttribute.wBlockDamageRate * m_percentValue.m_fBlockDamageRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fBlockDamageRateNegative != 0.:
        CalculateBlockDamageRate(NtlRound(fabs(m_pAttribute.wBlockDamageRate * m_percentValue.m_fBlockDamageRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fCurseSuccessRate != 0.:
        CalculateCurseSuccessRate(NtlRound(m_pAttribute.wCurseSuccessRate * m_percentValue.m_fCurseSuccessRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fCurseSuccessRateNegative != 0.:
        CalculateCurseSuccessRate(NtlRound(fabs(m_pAttribute.wCurseSuccessRate * m_percentValue.m_fCurseSuccessRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fCurseToleranceRate != 0.:
        CalculateCurseToleranceRate(NtlRound(m_pAttribute.wCurseToleranceRate * m_percentValue.m_fCurseToleranceRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fCurseToleranceRateNegative != 0.:
        CalculateCurseToleranceRate(NtlRound(fabs(m_pAttribute.wCurseToleranceRate * m_percentValue.m_fCurseToleranceRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fPhysicalCriticalRate != 0.:
        CalculatePhysicalCriticalRate(NtlRound(m_pAttribute.wPhysicalCriticalRate * m_percentValue.m_fPhysicalCriticalRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fPhysicalCriticalRateNegative != 0.:
        CalculatePhysicalCriticalRate(NtlRound(fabs(m_pAttribute.wPhysicalCriticalRate * m_percentValue.m_fPhysicalCriticalRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEnergyCriticalRate != 0.:
        CalculateEnergyCriticalRate(NtlRound(m_pAttribute.wEnergyCriticalRate * m_percentValue.m_fEnergyCriticalRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEnergyCriticalRateNegative != 0.:
        CalculateEnergyCriticalRate(NtlRound(fabs(m_pAttribute.wEnergyCriticalRate * m_percentValue.m_fEnergyCriticalRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fPhysicalCriticalDamageRate != 0.:
        CalculatePhysicalCriticalDamageRate(NtlRound(m_pAttribute.fPhysicalCriticalDamageRate * m_percentValue.m_fPhysicalCriticalDamageRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fPhysicalCriticalDamageRateNegative != 0.:
        CalculatePhysicalCriticalDamageRate(NtlRound(fabs(m_pAttribute.fPhysicalCriticalDamageRate * m_percentValue.m_fPhysicalCriticalDamageRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fEnergyCriticalDamageRate != 0.:
        CalculateEnergyCriticalDamageRate(NtlRound(m_pAttribute.fEnergyCriticalDamageRate * m_percentValue.m_fEnergyCriticalDamageRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fEnergyCriticalDamageRateNegative != 0.:
        CalculateEnergyCriticalDamageRate(NtlRound(fabs(m_pAttribute.fEnergyCriticalDamageRate * m_percentValue.m_fEnergyCriticalDamageRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)


    m_pAttribute.fFlySpeed += m_pAttribute.fFlySpeed * m_percentValue.m_fFlySpeed / 100.
    m_pAttribute.fFlyDashSpeed += m_pAttribute.fFlyDashSpeed * m_percentValue.m_fFlyDashSpeed / 100.
    m_pAttribute.fFlyAccelSpeed += m_pAttribute.fFlyAccelSpeed * m_percentValue.m_fFlyAccelSpeed / 100.

    if m_percentValue.m_fAttackSpeedRate != 0.:
        CalculateAttackSpeedRate(NtlRound(m_pAttribute.wAttackSpeedRate * m_percentValue.m_fAttackSpeedRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fAttackSpeedRateNegative != 0.:
        CalculateAttackSpeedRate(NtlRound(fabs(m_pAttribute.wAttackSpeedRate * m_percentValue.m_fAttackSpeedRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fAttackRange != 0.:
        CalculateAttackRange(NtlRound(m_pAttribute.fAttackRange * m_percentValue.m_fAttackRange / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fAttackRangeNegative != 0.:
        CalculateAttackRange(NtlRound(fabs(m_pAttribute.fAttackRange * m_percentValue.m_fAttackRangeNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fStomachacheDef != 0.:
        CalculateStomachacheDefence(NtlRound(m_pAttribute.wStomachacheDefence * m_percentValue.m_fStomachacheDef / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fStomachacheDefNegative != 0.:
        CalculateStomachacheDefence(NtlRound(fabs(m_pAttribute.wStomachacheDefence * m_percentValue.m_fStomachacheDefNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fPoisonDef != 0.:
        CalculatePoisonDefence(NtlRound(m_pAttribute.wPoisonDefence * m_percentValue.m_fPoisonDef / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fPoisonDefNegative != 0.:
        CalculatePoisonDefence(NtlRound(fabs(m_pAttribute.wPoisonDefence * m_percentValue.m_fPoisonDefNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fBleedDef != 0.:
        CalculateBleedDefence(NtlRound(m_pAttribute.wBleedDefence * m_percentValue.m_fBleedDef / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fBleedDefNegative != 0.:
        CalculateBleedDefence(NtlRound(fabs(m_pAttribute.wBleedDefence * m_percentValue.m_fBleedDefNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    if m_percentValue.m_fBurnDef != 0.:
        CalculateBurnDefence(NtlRound(m_pAttribute.wBurnDefence * m_percentValue.m_fBurnDef / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fBurnDefNegative != 0.:
        CalculateBurnDefence(NtlRound(fabs(m_pAttribute.wBurnDefence * m_percentValue.m_fBurnDefNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)

    m_pAttribute.fMindCurseImmunity += m_pAttribute.fMindCurseImmunity * m_percentValue.m_fMindCurseImmunity / 100.
    m_pAttribute.fBodyCurseImmunity += m_pAttribute.fBodyCurseImmunity * m_percentValue.m_fBodyCurseImmunity / 100.
    m_pAttribute.fChangeCurseImmunity += m_pAttribute.fChangeCurseImmunity * m_percentValue.m_fChangeCurseImmunity / 100.
    m_pAttribute.fSkillAnimationSpeedModifier += m_pAttribute.fSkillAnimationSpeedModifier * m_percentValue.m_fSkillAnimationSpeedModifier / 100.

    if m_percentValue.m_fGuardRate != 0.:
        CalcAttributeW(m_pAttribute.wGuardRate, NtlRound(m_pAttribute.wGuardRate * m_percentValue.m_fGuardRate / 100.), SYSTEM_EFFECT_APPLY_TYPE_VALUE, True)
    if m_percentValue.m_fGuardRateNegative != 0.:
        CalcAttributeW(m_pAttribute.wGuardRate, NtlRound(fabs(m_pAttribute.wGuardRate * m_percentValue.m_fGuardRateNegative / 100.)), SYSTEM_EFFECT_APPLY_TYPE_VALUE, False)



def CalculateStr(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.Str, fValue, byApplyType, bIsPlus)

def CalculateCon(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.Con, fValue, byApplyType, bIsPlus)

def CalculateFoc(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.Foc, fValue, byApplyType, bIsPlus)

def CalculateDex(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.Dex, fValue, byApplyType, bIsPlus)

def CalculateSol(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.Sol, fValue, byApplyType, bIsPlus)

def CalculateEng(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.Eng, fValue, byApplyType, bIsPlus)

def CalculateMaxLP(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.MaxLp += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLP += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.MaxLp -= fValue

            if m_pAttribute.MaxLp < 0:
                m_pAttribute.MaxLp = 0
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLPNegative -= fValue


def CalculateMaxEP(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wMaxEP = UnsignedSafeIncrease<WORD>(m_pAttribute.wMaxEP, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEP += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wMaxEP = UnsignedSafeDecrease<WORD>(m_pAttribute.wMaxEP, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEPNegative -= fValue


def CalculateMaxRP(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wMaxRP = UnsignedSafeIncrease<WORD>(m_pAttribute.wMaxRP, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fRP += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wMaxRP = UnsignedSafeDecrease<WORD>(m_pAttribute.wMaxRP, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fRPNegative -= fValue


def CalculateMaxAP(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.MaxAp += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAP += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.MaxAp -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAPNegative -= fValue


def CalculateLpRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wLpRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wLpRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLpRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wLpRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wLpRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLpRegenNegative -= fValue


def CalculateLpSitdownRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wLpSitdownRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wLpSitdownRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLpSitdownRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wLpSitdownRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wLpSitdownRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLpSitdownRegenNegative -= fValue


def CalculateLpBattleRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wLpBattleRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wLpBattleRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLpBattleRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wLpBattleRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wLpBattleRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fLpBattleRegenNegative -= fValue


def CalculateEpRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEpRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wEpRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEpRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEpRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wEpRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEpRegenNegative -= fValue


def CalculateEpSitdownRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEpSitdownRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wEpSitdownRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEpSitdownRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEpSitdownRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wEpSitdownRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEpSitdownRegenNegative -= fValue


def CalculateEpBattleRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEpBattleRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wEpBattleRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEpBattleRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEpBattleRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wEpBattleRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEpBattleRegenNegative -= fValue


def CalculateApRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wApRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wApRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fApRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wApRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wApRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fApRegenNegative -= fValue


def CalculateApSitdownRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wApSitdownRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wApSitdownRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fApSitdownRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wApSitdownRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wApSitdownRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fApSitdownRegenNegative -= fValue

def CalculateApDegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wApDegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wApDegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fApDegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wApDegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wApDegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fApDegenNegative -= fValue

def CalculateRpRegen(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wRpRegen = UnsignedSafeIncrease<WORD>(m_pAttribute.wRpRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fRpRegen += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wRpRegen = UnsignedSafeDecrease<WORD>(m_pAttribute.wRpRegen, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fRpRegenNegative -= fValue

def CalculatePhysicalOffence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPhysicalOffence = UnsignedSafeIncrease<WORD>(m_pAttribute.wPhysicalOffence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalOffence += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPhysicalOffence = UnsignedSafeDecrease<WORD>(m_pAttribute.wPhysicalOffence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalOffenceNegative -= fValue

def CalculateEnergyOffence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEnergyOffence = UnsignedSafeIncrease<WORD>(m_pAttribute.wEnergyOffence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyOffence += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEnergyOffence = UnsignedSafeDecrease<WORD>(m_pAttribute.wEnergyOffence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyOffenceNegative -= fValue

def CalculatePhysicalDefence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPhysicalDefence = UnsignedSafeIncrease<WORD>(m_pAttribute.wPhysicalDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalDefence += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPhysicalDefence = UnsignedSafeDecrease<WORD>(m_pAttribute.wPhysicalDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalDefenceNegative -= fValue

def CalculateEnergyDefence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEnergyDefence = UnsignedSafeIncrease<WORD>(m_pAttribute.wEnergyDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyDefence += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEnergyDefence = UnsignedSafeDecrease<WORD>(m_pAttribute.wEnergyDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyDefenceNegative -= fValue

def CalculateAttackRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wAttackRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wAttackRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAttackRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wAttackRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wAttackRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAttackRateNegative -= fValue

def CalculateDodgeRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wDodgeRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wDodgeRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fDodgeRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wDodgeRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wDodgeRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fDodgeRateNegative -= fValue

def CalculateBlockRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBlockRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wBlockRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBlockRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBlockRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wBlockRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBlockRateNegative -= fValue

def CalculateBlockDamageRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBlockDamageRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wBlockDamageRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBlockDamageRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBlockDamageRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wBlockDamageRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBlockDamageRateNegative -= fValue

def CalculateCurseSuccessRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wCurseSuccessRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wCurseSuccessRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fCurseSuccessRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wCurseSuccessRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wCurseSuccessRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fCurseSuccessRateNegative -= fValue

def CalculateCurseToleranceRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wCurseToleranceRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wCurseToleranceRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fCurseToleranceRate += fValue

            if m_percentValue.m_fCurseToleranceRate > 60.:
                m_percentValue.m_fCurseToleranceRate = 60.
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wCurseToleranceRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wCurseToleranceRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fCurseToleranceRateNegative -= fValue

def CalculatePhysicalCriticalRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPhysicalCriticalRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wPhysicalCriticalRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalCriticalRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPhysicalCriticalRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wPhysicalCriticalRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalCriticalRateNegative -= fValue

def CalculateEnergyCriticalRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEnergyCriticalRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wEnergyCriticalRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyCriticalRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wEnergyCriticalRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wEnergyCriticalRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyCriticalRateNegative -= fValue

def CalculatePhysicalCriticalDamageRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fPhysicalCriticalDamageRate += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalCriticalDamageRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fPhysicalCriticalDamageRate -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPhysicalCriticalDamageRateNegative -= fValue

def CalculateEnergyCriticalDamageRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fEnergyCriticalDamageRate += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyCriticalDamageRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fEnergyCriticalDamageRate -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fEnergyCriticalDamageRateNegative -= fValue

def CalculateRunSpeed(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fRunSpeed += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_pAttribute.fRunSpeed += m_pAttribute.fRunSpeed * fValue / 100.
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fRunSpeed -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_pAttribute.fRunSpeed -= m_pAttribute.fRunSpeed * fValue / 100.

        if m_pAttribute.fRunSpeed < 0.:
            m_pAttribute.fRunSpeed = 0.

def CalculateFlySpeed(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fFlySpeed += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fFlySpeed += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fFlySpeed -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fFlySpeedNegative -= fValue

def CalculateFlyDashSpeed(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fFlyDashSpeed += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fFlyDashSpeed += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fFlyDashSpeed -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fFlyDashSpeedNegative -= fValue

def CalculateFlyAccelSpeed(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fFlyAccelSpeed += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fFlyAccelSpeed += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fFlyAccelSpeed -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fFlyAccelSpeedNegative -= fValue

def CalculateAttackSpeedRate(self, fValue, byApplyType, bIsPlus) -> None:
    #
    # Increase = slower
    # Decrease = faster

    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wAttackSpeedRate = UnsignedSafeIncrease<WORD>(m_pAttribute.wAttackSpeedRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAttackSpeedRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wAttackSpeedRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wAttackSpeedRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAttackSpeedRateNegative -= fValue

        if m_pAttribute.wAttackSpeedRate < 80:
            m_pAttribute.wAttackSpeedRate = 80

def CalculateAttackRange(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fAttackRange += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAttackRange += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fAttackRange -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fAttackRangeNegative -= fValue

def CalculateCastingTimeChangePercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fCastingTimeChangePercent, fValue, byApplyType, bIsPlus)

def CalculateCoolTimeChangePercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fCoolTimeChangePercent, fValue, byApplyType, bIsPlus, -50.)

def CalculateKeepTimeChangePercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fKeepTimeChangePercent, fValue, byApplyType, bIsPlus)

def CalculateDotTimeChangeAbsolute(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fDotTimeChangeAbsolute, fValue, byApplyType, bIsPlus)

def CalculateRequiredEpChangePercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fRequiredEpChangePercent, fValue, byApplyType, bIsPlus)

def CalculateBattleAttribute(self, fValue, byApplyType, bIsPlus) -> None:
    CalculateHonestOffence(fValue, byApplyType, bIsPlus)
    CalculateStrangeOffence(fValue, byApplyType, bIsPlus)
    CalculateWildOffence(fValue, byApplyType, bIsPlus)
    CalculateEleganceOffence(fValue, byApplyType, bIsPlus)
    CalculateFunnyOffence(fValue, byApplyType, bIsPlus)
    CalculateHonestDefence(fValue, byApplyType, bIsPlus)
    CalculateStrangeDefence(fValue, byApplyType, bIsPlus)
    CalculateWildDefence(fValue, byApplyType, bIsPlus)
    CalculateEleganceDefence(fValue, byApplyType, bIsPlus)
    CalculateFunnyDefence(fValue, byApplyType, bIsPlus)

def CalculateHonestOffence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fHonestOffense, fValue, byApplyType, bIsPlus)

def CalculateHonestDefence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fHonestDefense, fValue, byApplyType, bIsPlus)

def CalculateStrangeOffence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fStrangeOffense, fValue, byApplyType, bIsPlus)

def CalculateStrangeDefence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fStrangeDefense, fValue, byApplyType, bIsPlus)

def CalculateWildOffence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fWildOffense, fValue, byApplyType, bIsPlus)

def CalculateWildDefence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fWildDefense, fValue, byApplyType, bIsPlus)

def CalculateEleganceOffence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fEleganceOffense, fValue, byApplyType, bIsPlus)

def CalculateEleganceDefence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fEleganceDefense, fValue, byApplyType, bIsPlus)

def CalculateFunnyOffence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fFunnyOffense, fValue, byApplyType, bIsPlus)

def CalculateFunnyDefence(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fFunnyDefense, fValue, byApplyType, bIsPlus)

def CalculatePhysicalReflection(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fPhysicalReflection, fValue, byApplyType, bIsPlus)

def CalculateEnergyReflection(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fEnergyReflection, fValue, byApplyType, bIsPlus)

def CalculateParalyzeToleranceRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.wParalyzeToleranceRate, fValue, byApplyType, bIsPlus)

def CalculateTerrorToleranceRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.wTerrorToleranceRate, fValue, byApplyType, bIsPlus)

def CalculateConfuseToleranceRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.wConfuseToleranceRate, fValue, byApplyType, bIsPlus)

def CalculateStoneToleranceRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.wStoneToleranceRate, fValue, byApplyType, bIsPlus)

def CalculateCandyToleranceRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeW(m_pAttribute.wCandyToleranceRate, fValue, byApplyType, bIsPlus)

def CalculateParalyzeKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fParalyzeKeepTimeDown, fValue, byApplyType, bIsPlus, 99.9)

def CalculateTerrorKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fTerrorKeepTimeDown, fValue, byApplyType, bIsPlus, 99.9)

def CalculateConfuseKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fConfuseKeepTimeDown, fValue, byApplyType, bIsPlus, 99.9)

def CalculateStoneKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fStoneKeepTimeDown, fValue, byApplyType, bIsPlus, 99.9)

def CalculateCandyKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fCandyKeepTimeDown, fValue, byApplyType, bIsPlus, 99.9)

def CalculateBleedingKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fBleedingKeepTimeDown, fValue, byApplyType, bIsPlus)

def CalculatePoisonKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fPoisonKeepTimeDown, fValue, byApplyType, bIsPlus)

def CalculateStomachacheKeepTimeDown(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fStomachacheKeepTimeDown, fValue, byApplyType, bIsPlus)

def CalculateCriticalBlockSuccessRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fCriticalBlockSuccessRate, fValue, byApplyType, bIsPlus, DBO_MAX_CRITICAL_BLOCK_SUCCESS_RATE)

def CalculateLpRecoveryWhenHit(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeDW(m_pAttribute.dwLpRecoveryWhenHit, fValue, byApplyType, bIsPlus)

def CalculateLpRecoveryWhenHitInPercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fLpRecoveryWhenHitInPercent, fValue, byApplyType, bIsPlus, m_pOwnerRef.IsPC() == True ? 60. : INVALID_FLOAT)

def CalculateEpRecoveryWhenHit(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeDW(m_pAttribute.dwEpRecoveryWhenHit, fValue, byApplyType, bIsPlus)

def CalculateEpRecoveryWhenHitInPercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fEpRecoveryWhenHitInPercent, fValue, byApplyType, bIsPlus, m_pOwnerRef.IsPC() == True ? 60. : INVALID_FLOAT)

def CalculateStomachacheDefence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wStomachacheDefence = UnsignedSafeIncrease<WORD>(m_pAttribute.wStomachacheDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fStomachacheDef += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wStomachacheDefence = UnsignedSafeDecrease<WORD>(m_pAttribute.wStomachacheDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fStomachacheDefNegative -= fValue

def CalculatePoisonDefence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPoisonDefence = UnsignedSafeIncrease<WORD>(m_pAttribute.wPoisonDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPoisonDef += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wPoisonDefence = UnsignedSafeDecrease<WORD>(m_pAttribute.wPoisonDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fPoisonDefNegative -= fValue

def CalculateBleedDefence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBleedDefence = UnsignedSafeIncrease<WORD>(m_pAttribute.wBleedDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBleedDef += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBleedDefence = UnsignedSafeDecrease<WORD>(m_pAttribute.wBleedDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBleedDefNegative -= fValue

def CalculateBurnDefence(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBurnDefence = UnsignedSafeIncrease<WORD>(m_pAttribute.wBurnDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBurnDef += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wBurnDefence = UnsignedSafeDecrease<WORD>(m_pAttribute.wBurnDefence, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBurnDefNegative -= fValue

def CalculateMindCurseImmunity(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fMindCurseImmunity += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fMindCurseImmunity += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fMindCurseImmunity -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fMindCurseImmunityNegative -= fValue

def CalculateBodyCurseImmunity(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fBodyCurseImmunity += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBodyCurseImmunity += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fBodyCurseImmunity -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fBodyCurseImmunityNegative -= fValue

def CalculateChangeCurseImmunity(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fChangeCurseImmunity += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fChangeCurseImmunity += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fChangeCurseImmunity -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fChangeCurseImmunityNegative -= fValue

def CalculateSkillAnimationSpeedModifier(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fSkillAnimationSpeedModifier += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fSkillAnimationSpeedModifier += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.fSkillAnimationSpeedModifier -= fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fSkillAnimationSpeedModifierNegative -= fValue

def CalculateSkillAggroBonus(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fSkillAggroBonus, fValue, byApplyType, bIsPlus)

def CalculateSkillAggroBonusInPercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fSkillAggroBonusInPercent, fValue, byApplyType, bIsPlus)

def CalculateDirectHealPowerBonus(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fDirectHealPowerBonus, fValue, byApplyType, bIsPlus)

def CalculateDirectHealPowerBonusInPercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fDirectHealPowerBonusInPercent, fValue, byApplyType, bIsPlus)

def CalculateHotPowerBonus(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fHotPowerBonus, fValue, byApplyType, bIsPlus)

def CalculateHotPowerBonusInPercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fHotPowerBonusInPercent, fValue, byApplyType, bIsPlus)

def CalculateDotValueChangePercent(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fDotValueChangePercent, fValue, byApplyType, bIsPlus)

def CalculatePhysicalCriticalDefenceRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fPhysicalCriticalDefenceRate, fValue, byApplyType, bIsPlus)

def CalculateEnergyCriticalDefenceRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fEnergyCriticalDefenceRate, fValue, byApplyType, bIsPlus)

def CalculateGuardRate(self, fValue, byApplyType, bIsPlus) -> None:
    if bIsPlus == True:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wGuardRate += fValue
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fGuardRate += fValue
    else:
        if byApplyType == SYSTEM_EFFECT_APPLY_TYPE_VALUE:
            m_pAttribute.wGuardRate = UnsignedSafeDecrease<WORD>(m_pAttribute.wGuardRate, fValue)
        elif byApplyType == SYSTEM_EFFECT_APPLY_TYPE_PERCENT:
            m_percentValue.m_fGuardRateNegative -= fValue

def CalculateSkillDamageBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fSkillDamageBlockModeSuccessRate, fValue, byApplyType, bIsPlus)

def CalculateCurseBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fCurseBlockModeSuccessRate, fValue, byApplyType, bIsPlus)

def CalculateKnockdownBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fKnockdownBlockModeSuccessRate, fValue, byApplyType, bIsPlus)

def CalculateHtbBlockModeSuccessRate(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fHtbBlockModeSuccessRate, fValue, byApplyType, bIsPlus)

def CalculateWeightLimit(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeDW(m_pAttribute.dwWeightLimit, fValue, byApplyType, bIsPlus)

def CalculateExpBooster(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeBYTE(m_pAttribute.byExpBooster, fValue, byApplyType, bIsPlus)

def CalculatePhysicalArmorPen(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fPhysicalArmorPenRate, fValue, byApplyType, bIsPlus)

def CalculateEnergyArmorPen(self, fValue, byApplyType, bIsPlus) -> None:
    CalcAttributeF(m_pAttribute.fEnergyArmorPenRate, fValue, byApplyType, bIsPlus)
