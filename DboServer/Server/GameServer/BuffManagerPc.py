# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffManagerPc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BuffManagerPc.cpp` (348 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from BuffPc import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from BuffLinkedObject import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pPlayerRef = None

def __del__(self):
    m_pPlayerRef = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, pOwnerRef) -> "bool":
    if CBuffManager.Create(pOwnerRef):
        m_pPlayerRef = pOwnerRef
        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	: Register buff from database
#		Return	:
#-----------------------------------------------------------------------------------
def RegisterLoadBuff(self, rBuffInfo, byBuffGroup) -> "bool":
    pBuff = CBuffPc

    buffType = BUFF_TYPE_INVALID
    aeEffectCode = [None] * NTL_MAX_EFFECT_IN_SKILL  # was eSYSTEM_EFFECT_CODE[NTL_MAX_EFFECT_IN_SKILL]
    abyEffectType = [None] * NTL_MAX_EFFECT_IN_SKILL  # was BYTE[NTL_MAX_EFFECT_IN_SKILL]

    if rBuffInfo.bySourceType == DBO_OBJECT_SOURCE_SKILL:
        pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(rBuffInfo.sourceTblidx)
        if pSkillTbldat:
            aeEffectCode[0] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pSkillTbldat.skill_Effect[0])
            aeEffectCode[1] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pSkillTbldat.skill_Effect[1])

            if Dbo_IsForBlessBuff(pSkillTbldat.bySkill_Active_Type):
                buffType = BUFF_TYPE_BLESS
            else:
                buffType = BUFF_TYPE_CURSE

            abyEffectType[0] = pSkillTbldat.bySkill_Effect_Type[0]
            abyEffectType[1] = pSkillTbldat.bySkill_Effect_Type[1]
        else:
            ERR_LOG(LOG_GENERAL, "COULD NOT FIND SKILL %u !!!!", rBuffInfo.sourceTblidx)
            return False
    else:
        buffType = BUFF_TYPE_SUB

        pItemTbldat = g_pTableContainer.GetItemTable().FindData(rBuffInfo.sourceTblidx)
        if pItemTbldat:
            pUseItemTbldat = g_pTableContainer.GetUseItemTable().FindData(pItemTbldat.Use_Item_Tblidx)
            if pUseItemTbldat:
                aeEffectCode[0] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pUseItemTbldat.aSystem_Effect[0])
                aeEffectCode[1] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pUseItemTbldat.aSystem_Effect[1])

                abyEffectType[0] = pUseItemTbldat.abySystem_Effect_Type[0]
                abyEffectType[1] = pUseItemTbldat.abySystem_Effect_Type[1]
            else:
                ERR_LOG(LOG_GENERAL, "COULD NOT FIND USE-ITEM %u !!!!", rBuffInfo.sourceTblidx)
                return False
        else:
            ERR_LOG(LOG_GENERAL, "COULD NOT FIND ITEM %u !!!!", rBuffInfo.sourceTblidx)
            return False

    #set parameter type
    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        if aeEffectCode[i] == ACTIVE_HEAL_OVER_TIME or aeEffectCode[i] == ACTIVE_EP_OVER_TIME:
            rBuffInfo.aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_HOT
        elif aeEffectCode[i] >= ACTIVE_BLEED and aeEffectCode[i] <= ACTIVE_BURN:
            rBuffInfo.aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DOT
        elif aeEffectCode[i] == ACTIVE_LP_AUTO_RECOVER or aeEffectCode[i] == ACTIVE_EP_AUTO_RECOVER or aeEffectCode[i] == ACTIVE_MASCOT_VP_AUTO_RECOVERY or aeEffectCode[i] == ACTIVE_MASCOT_EXP_AUTO_PORTION:
            rBuffInfo.aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_AUTO_RECOVER
        elif aeEffectCode[i] == ACTIVE_LP_STEAL_OVER_TIME or aeEffectCode[i] == ACTIVE_EP_STEAL_OVER_TIME:
            rBuffInfo.aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_STEAL_OVER_TIME
        elif aeEffectCode[i] == ACTIVE_EXCITATION_MALE or aeEffectCode[i] == ACTIVE_EXCITATION_FEMALE:
            rBuffInfo.aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DOT
        else:
            rBuffInfo.aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DEFAULT

    if pBuff.Create(m_pPlayerRef, rBuffInfo, aeEffectCode, INVALID_HOBJECT, buffType, byBuffGroup, abyEffectType):
        if not LoadBuff(pBuff):
            SAFE_DELETE(pBuff)
            return False

        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	: Register a new Item buff
#		Return	: true/false
#-----------------------------------------------------------------------------------
def RegisterSubBuff(self, pBuffInfo, effectCode, hCaster, byBuffGroup, rwResultCode, abyEffectType) -> "bool":
    if CBuffManager.RegisterSubBuff(pBuffInfo, effectCode, hCaster, byBuffGroup, rwResultCode, abyEffectType):
        pBuff = CBuffPc
        if pBuff.Create(m_pPlayerRef, pBuffInfo, effectCode, hCaster, BUFF_TYPE_SUB, byBuffGroup, abyEffectType):
            if not AddBuff(pBuff, True):
                rwResultCode = GAME_FAIL
                SAFE_DELETE(pBuff)
                return False
        else:
            rwResultCode = GAME_FAIL
            SAFE_DELETE(pBuff)
            return False

        return True

    return False

def RegisterBuff(self, rdwKeepTime, effectCode, paBuffParameter, hCaster, buffType, pSkillTbldat, prBuffIndex) -> "bool":
    if CBuffManager.RegisterBuff(rdwKeepTime, effectCode, paBuffParameter, hCaster, buffType, pSkillTbldat, prBuffIndex):
        if rdwKeepTime > 0:
            pBuff = CBuffPc

            buffInfo: "sBUFF_INFO" = None
            buffInfo.buffIndex = INVALID_BYTE
            buffInfo.sourceTblidx = pSkillTbldat.tblidx
            buffInfo.dwTimeRemaining = rdwKeepTime
            buffInfo.dwInitialDuration = rdwKeepTime
            buffInfo.bySourceType = DBO_OBJECT_SOURCE_SKILL
            memcpy(buffInfo.aBuffParameter[0], paBuffParameter[0], len(sDBO_BUFF_PARAMETER))
            memcpy(buffInfo.aBuffParameter[1], paBuffParameter[1], len(sDBO_BUFF_PARAMETER))

            if pBuff.Create(m_pPlayerRef, buffInfo, effectCode, hCaster, buffType, pSkillTbldat.byBuff_Group, pSkillTbldat.bySkill_Effect_Type):
                if not AddBuff(pBuff, True):
                    SAFE_DELETE(pBuff)
                    return False

                if buffType == BUFF_TYPE_CURSE and hCaster != INVALID_HOBJECT:
                    m_pPlayerRef.UpdateBattleCombatMode(True)  #Start/Reset combat event

                if prBuffIndex:
                    *prBuffIndex = pBuff.GetBuffIndex()
            else:
                SAFE_DELETE(pBuff)
                return False

        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	: Register a new Item buff
#		Return	: true/false
#-----------------------------------------------------------------------------------
def _SaveBuffCooldowns(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGQ_SAVE_BUFF_DATA_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_SAVE_BUFF_DATA_REQ
    res.handle = m_pPlayerRef.GetID()
    res.charId = m_pPlayerRef.GetCharID()
    res.byBuffCount = 0

    while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
        pBuff = pBuffLink.GetBuffRef()
        if pBuff:
            bStore = True

            if pBuff.GetSourceType() == DBO_OBJECT_SOURCE_SKILL:
                if sSKILL_TBLDAT* pSkill = g_pTableContainer.GetSkillTable().FindData(pBuff.GetSourceTblidx()):
                    if pSkill.bKeep_Effect:  #dont store buffs which keep effect like "playful doll" in db
                        bStore = False

            if bStore:
                info = pBuff.GetBuffInfo()

                res.asBuff[res.byBuffCount].sourceTblidx = pBuff.GetSourceTblidx()
                res.asBuff[res.byBuffCount].buffIndex = pBuff.GetBuffIndex()
                res.asBuff[res.byBuffCount].bySourceType = pBuff.GetSourceType()
                res.asBuff[res.byBuffCount].dwInitialDuration = info.dwInitialDuration
                res.asBuff[res.byBuffCount].dwTimeRemaining = info.dwTimeRemaining
                res.asBuff[res.byBuffCount].anArgument1[0] = info.aBuffParameter[0].buffParameter.commonConfigTblidx
                res.asBuff[res.byBuffCount].anArgument2[0] = info.aBuffParameter[1].buffParameter.commonConfigTblidx
                res.asBuff[res.byBuffCount].anArgument1[1] = pBuff.GetRemainTime(0)
                res.asBuff[res.byBuffCount].anArgument2[1] = pBuff.GetRemainTime(1)
                res.asBuff[res.byBuffCount].anArgument1[2] = info.aBuffParameter[0].buffParameter.dwRemainValue
                res.asBuff[res.byBuffCount].anArgument2[2] = info.aBuffParameter[1].buffParameter.dwRemainValue
                res.asBuff[res.byBuffCount].effectValue1 = info.aBuffParameter[0].buffParameter.fParameter
                res.asBuff[res.byBuffCount].effectValue1 = info.aBuffParameter[1].buffParameter.fParameter
                res.asBuff[res.byBuffCount].byBuffGroup = pBuff.GetBuffGroup()
                res.asBuff[res.byBuffCount += 1].bIsDBUpdateFiltering = False

    if res.byBuffCount > 0:
        packet.SetPacketLen(len(sGQ_SAVE_BUFF_DATA_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)

def CheckSubBuffs(self, byWorldRuleType) -> None:
    pos = m_subBuffList.Begin()
    while pos != m_subBuffList.End():
        pBuff = m_subBuffList.GetAt(pos)
        if pBuff:
            pItemTbldat = g_pTableContainer.GetItemTable().FindData(pBuff.GetSourceTblidx())
            if pItemTbldat:
                pUseItemTbldat = g_pTableContainer.GetUseItemTable().FindData(pItemTbldat.Use_Item_Tblidx)
                if pUseItemTbldat:
                    if pBuff.GetBuffInfo().bActive:  #check if buff is active
                        if byWorldRuleType == GAMERULE_CCBATTLEDUNGEON and BIT_FLAG_TEST(pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag, MAKE_BIT_FLAG(GAMERULE_NORMAL)) == False:
                            pBuff.ActivateBuff(False)
                        elif pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag > 0 and BIT_FLAG_TEST(pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag, MAKE_BIT_FLAG(byWorldRuleType)):  #check if buff has to be disabled
                            pBuff.ActivateBuff(False)
                    elif pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) != ACTIVE_LP_AUTO_RECOVER and pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) != ACTIVE_EP_AUTO_RECOVER:

                        if pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag == 0 or BIT_FLAG_TEST(pUseItemTbldat.dwUse_Restriction_Rule_Bit_Flag, MAKE_BIT_FLAG(byWorldRuleType) == False):  #check if buff has to be activated
                            pBuff.ActivateBuff(True)

        pos = m_subBuffList.Next(pos)

def RemoveBlessBuffsFromCaster(self, hCaster) -> None:
    nRemoveCount = 0

    pos = m_blessBuffList.Begin()
    while pos != m_blessBuffList.End():
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff and pBuff.GetCasterHandle() == hCaster:
            pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_blessBuffList, pos)

            nRemoveCount += 1
        else:
            pos = m_blessBuffList.Next(pos)

    if nRemoveCount > 0:
        m_pPlayerRef.GetCharAtt().CalculateAll()
