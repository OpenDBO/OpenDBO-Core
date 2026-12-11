# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobPlayerAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobPlayerAttr.cpp` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)

# shared
from NtlCharacter import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NtlBattle import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_pPcTbl = None

        m_ucBattleAttr = BATTLE_ATTRIBUTE_NONE
        m_ucBattleAttrArmor = BATTLE_ATTRIBUTE_NONE

        m_bInvisibleTitleNameFlag = False
        m_wszTitleName.clear()

        m_bIsInFreePvpZone = False

        m_bIsInDBSBattle = False
        m_byDBSBallFlag = 0


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobPlayerCreate = pMsg.pData
        pPcTbl = API_GetTableContainer().GetPcTable()

        m_pPcTbl = pPcTbl.FindData(pSobPlayerCreate.pPcBrief.tblidx)

        SetLevel(pSobPlayerCreate.pPcBrief.byLevel)
        SetLp(pSobPlayerCreate.pPcBrief.curLp)
        SetMaxLp(pSobPlayerCreate.pPcBrief.maxLp)
        SetEp(pSobPlayerCreate.pPcBrief.wCurEP)
        SetMaxEp(pSobPlayerCreate.pPcBrief.wMaxEP)
        SetRadius(m_pPcTbl.fRadius)

        SetIsInFreePvpZone(pSobPlayerCreate.pPcBrief.bIsInFreePvpZone)

        SetIsInDBSBattle(pSobPlayerCreate.pPcBrief.bIsScrambleJoinFlag)
        SetDBSBallFlag(pSobPlayerCreate.pPcBrief.byHasBattleDragonBallBitFlag)

        SetAdult(pSobPlayerCreate.pPcBrief.bIsAdult)
        SetModelName(pSobPlayerCreate.pPcBrief.bIsAdult ? m_pPcTbl.szModel_Adult : m_pPcTbl.szModel_Child)

        SetName(pSobPlayerCreate.pPcBrief.awchName)
        SetNameColor(NTL_PLAYER_NAME_COLOR)

        if IsAdult():
            SetDefaultRunSpeed(m_pPcTbl.fAdult_Run_Speed)
            SetRunAnimSpeed(m_pPcTbl.fAdult_Run_Speed / m_pPcTbl.fAdult_Run_Speed_Origin)
        else:
            SetDefaultRunSpeed(m_pPcTbl.fChild_Run_Speed)
            SetRunAnimSpeed(m_pPcTbl.fChild_Run_Speed / m_pPcTbl.fChild_Run_Speed_Origin)

        SetRunSpeed(pSobPlayerCreate.pPcBrief.fLastRunSpeed)
        SetFlySpeed(pSobPlayerCreate.pPcBrief.fLastFlySpeed)
        SetFlyDashSpeed(pSobPlayerCreate.pPcBrief.fLastFlyDashSpeed)
        SetFlyAccelSpeed(pSobPlayerCreate.pPcBrief.fLastFlyAccelSpeed)

        if pSobPlayerCreate.pPcBrief.wAttackSpeedRate > 0:
            SetAttackAnimSpeed(1000./pSobPlayerCreate.pPcBrief.wAttackSpeedRate)

        SetSkillAnimationSpeedModifier(pSobPlayerCreate.pPcBrief.fSkillAnimationSpeedModifier)

        SetAttackRange(m_pPcTbl.fAttack_Range)

        SetRace(m_pPcTbl.byRace)
        SetRaceFlag(m_pPcTbl.dwClass_Bit_Flag)
        SetClass(m_pPcTbl.byClass)
        SetGender(m_pPcTbl.byGender)
        SetFace(pSobPlayerCreate.pPcBrief.sPcShape.byFace)
        SetHair(pSobPlayerCreate.pPcBrief.sPcShape.byHair)
        SetHairColor(pSobPlayerCreate.pPcBrief.sPcShape.byHairColor)
        SetSkinColor(pSobPlayerCreate.pPcBrief.sPcShape.bySkinColor)

        SetMainBattleAttr(pSobPlayerCreate.pPcBrief.sItemBrief[EQUIP_SLOT_TYPE_HAND].byBattleAttribute)
        SetArmorBattleAttr(pSobPlayerCreate.pPcBrief.sItemBrief[EQUIP_SLOT_TYPE_JACKET].byBattleAttribute)
    elif pMsg.Id == g_EventSobConvertClass:
        pSobConvertClass = pMsg.pData

        pPcTbl = API_GetTableContainer().GetPcTable()
        m_pPcTbl = pPcTbl.GetPcTbldat(GetRace(), pSobConvertClass.byClass, GetGender())

        SetRace(m_pPcTbl.byRace)
        SetRaceFlag(m_pPcTbl.dwClass_Bit_Flag)
        SetClass(m_pPcTbl.byClass)
        SetGender(m_pPcTbl.byGender)
    elif pMsg.Id == g_EventSobEquipChange:
        pSobEquipChange = SNtlEventSobEquipChange( pMsg.pData )

        if pSobEquipChange.bySlotIdx == EQUIP_SLOT_TYPE_HAND:
            SetMainBattleAttr(pSobEquipChange.byBattleAttribute)
        elif pSobEquipChange.bySlotIdx == EQUIP_SLOT_TYPE_JACKET:
            SetArmorBattleAttr(pSobEquipChange.byBattleAttribute)
    elif pMsg.Id == g_EventSobChangeAdult:
        pChangeAdult = pMsg.pData
        pPcTbl = API_GetTableContainer().GetPcTable()
        m_pPcTbl = pPcTbl.GetPcTbldat(GetRace(), GetClass(), GetGender())

        SetModelName(pChangeAdult.bAdult ? m_pPcTbl.szModel_Adult : m_pPcTbl.szModel_Child)
        SetAdult(pChangeAdult.bAdult)

        if pChangeAdult.bAdult:
            SetRunAnimSpeed(m_pPcTbl.fAdult_Run_Speed / m_pPcTbl.fAdult_Run_Speed_Origin)
        else:
            SetRunAnimSpeed(m_pPcTbl.fChild_Run_Speed / m_pPcTbl.fChild_Run_Speed_Origin)
    elif pMsg.Id == g_EventChangeCharName:
        pEvent = SNtlEventChangeCharName(pMsg.pData)

        SetName(pEvent.wchCharName)

def SetTitleName(self, pwcTitleName) -> None:
    m_wszTitleName.clear()

    if pwcTitleName:
        m_wszTitleName = pwcTitleName
