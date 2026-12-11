# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BuffManager.cpp` (1345 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BuffLinkedObject import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from calcs import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from CommonConfigTable import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, pOwnerRef) -> "bool":
    if pOwnerRef == None:
        ERR_LOG(LOG_USER, "pOwnerRef is NULL")
        return False

    m_pOwnerRef = pOwnerRef

    if m_blessBuffList.Create(NTL_MAX_BLESS_BUFF_CHARACTER_HAS, 0):
        if m_curseBuffList.Create(NTL_MAX_CURSE_BUFF_CHARACTER_HAS, 0):
            if m_subBuffList.Create(NTL_MAX_SUB_BUFF_CHARACTER_HAS, 0):
                return True

    Destroy()
    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_pOwnerRef = None
    memset(m_apBuff, None, len(m_apBuff))

    #CLEAR BLESS BUFF
    while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); m_blessBuffList.End() != pos; pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff:
            SAFE_DELETE(pBuff)
            m_blessBuffList.GetAt(pos) = None
    m_blessBuffList.Clear()

    #CLEAR CURSE BUFF
    while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); m_curseBuffList.End() != pos; pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            SAFE_DELETE(pBuff)
            m_curseBuffList.GetAt(pos) = None
    m_curseBuffList.Clear()

    #CLEAR SUB BUFF
    while True:  # was: for(unsigned int pos = m_subBuffList.Begin(); m_subBuffList.End() != pos; pos = m_subBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_subBuffList.GetAt(pos)
        if pBuff:
            SAFE_DELETE(pBuff)
            m_subBuffList.GetAt(pos) = None
    m_subBuffList.Clear()


    while not m_listBuffOrderedByRegisteredTime.IsEmpty():
        pBuff = m_listBuffOrderedByRegisteredTime.PopFront()
        SAFE_DELETE(pBuff)




#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pOwnerRef = None
    memset(m_apBuff, None, len(m_apBuff))


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def TickProcess(self, dwTickDiff) -> None:
    if m_pOwnerRef == None:
        return

    byStateID = m_pOwnerRef.GetCharStateID()
    if byStateID == CHARSTATE_DESPAWNING or byStateID == CHARSTATE_TELEPORTING:
        return

    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            pBuff.TickProcess(dwTickDiff)


def LeaveGame(self) -> None:
    while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
        if CBuff* pBuff = pBuffLink.GetBuffRef():
            if pBuff.GetSourceType() == DBO_OBJECT_SOURCE_SKILL:
                if sSKILL_TBLDAT* pSkill = g_pTableContainer.GetSkillTable().FindData(pBuff.GetSourceTblidx()):
                    if pSkill.bKeep_Effect:
                        #remove CHARSTATE_KEEPING_EFFECT state from caster if no objects anymore left
                        if pBuff.GetCasterHandle() != m_pOwnerRef.GetID():
                            pCaster = g_pObjectManager.GetChar(pBuff.GetCasterHandle())
                            if pCaster and pCaster.GetCharStateID() == CHARSTATE_KEEPING_EFFECT:
                                pCaster.EraseKeepEffectTarget(m_pOwnerRef.GetID())

def RegisterBuff(self, rdwKeepTime, effectCode, paBuffParameter, hCaster, buffType, pSkillTbldat, prBuffIndex) -> "bool":
    if m_pOwnerRef.IsFainting():
        return False

    match buffType:
        case BUFF_TYPE_BLESS:
            if m_blessBuffList.GetSize() >= NTL_MAX_BLESS_BUFF_CHARACTER_HAS:
                return False
        break
        case BUFF_TYPE_CURSE:
            if m_curseBuffList.GetSize() >= NTL_MAX_CURSE_BUFF_CHARACTER_HAS:
                return False
        break

        case _:
            ERR_LOG(LOG_GENERAL, "buffType %u not allowed here !!!", buffType)
            return False
            break

    basicSkillTblidx = g_pTableContainer.GetSkillTable().FindBasicSkillTblidx(pSkillTbldat.tblidx)

    #anti cc spam
    if Dbo_IsCcReduction(effectCode[0]) or Dbo_IsCcReduction(effectCode[1]):
        rdwKeepTime -= DWORD(rdwKeepTime * m_pOwnerRef.GetCrowdControlReduction(hCaster, basicSkillTblidx) / 100.0)

    if pSkillTbldat.byBuff_Group == INVALID_BYTE:  # (de)buffs with invalid buff_group can be stacked
        return True

    #check if overwrite buff when same tblidx or group
    pOldBuff = FindBuff(pSkillTbldat.byBuff_Group, DBO_OBJECT_SOURCE_SKILL)

    #printf("dwFunction_Bit_Flag %u, byClass_Type %u, bySkill_Type %u, bySkill_Active_Type %u, byBuff_Group %u, bySlot_Index %u, bySkill_Group %u \n", pSkillTbldat->dwFunction_Bit_Flag, pSkillTbldat->byClass_Type,
    #	pSkillTbldat->bySkill_Type, pSkillTbldat->bySkill_Active_Type, pSkillTbldat->byBuff_Group, pSkillTbldat->bySlot_Index, pSkillTbldat->bySkill_Group);

    if pOldBuff:
        if pOldBuff.GetBuffType() != buffType:  #return true if the old buff type is different from the new buff type to avoid curse buff remove bless buff and vice versa
            return True

        bOverwrite = BIT_FLAG_TEST(SKILL_FUNCTION_FLAG_OVERWRITE_IF_SAME_GROUP, pSkillTbldat.dwFunction_Bit_Flag)
        basicBuffSkillTblidx = g_pTableContainer.GetSkillTable().FindBasicSkillTblidx(pOldBuff.GetSourceTblidx())

        if (bOverwrite and pOldBuff.GetBuffGroup() == pSkillTbldat.byBuff_Group) or basicSkillTblidx == basicBuffSkillTblidx:
            m_pOwnerRef.GetBuffManager().RemoveBuff(pOldBuff.GetBuffIndex(), pOldBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_REPLACED)
        else:
            if buffType == BUFF_TYPE_CURSE:
                if pOldBuff.GetBuffGroup() == pSkillTbldat.byBuff_Group:  #required to renew current stun
                    m_pOwnerRef.GetBuffManager().RemoveBuff(pOldBuff.GetBuffIndex(), pOldBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_REPLACED)
                    return True

            return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	: Register a new Item buff
#		Return	: true/false
#-----------------------------------------------------------------------------------
def RegisterSubBuff(self, pBuffInfo, effectCode, hCaster, byBuffGroup, rwResultCode, abyEffectType) -> "bool":
    if m_subBuffList.GetSize() < NTL_MAX_SUB_BUFF_CHARACTER_HAS:
        if FindSubBuff(byBuffGroup, pBuffInfo.bySourceType):
            rwResultCode = GAME_SKILL_ALREADY_EXIST_SAME_KIND_BUFF
            return False

        rwResultCode = GAME_SUCCESS
        return True

    rwResultCode = GAME_SKILL_SUB_BUFF_IS_FULL
    return False

def EnableDisableBuff(self, byBuffIndex, buffType) -> None:
    pBuffTmp = None

    match buffType:
        case BUFF_TYPE_BLESS:
            while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); pos != m_blessBuffList.End(); pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_blessBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    pBuffTmp = pBuff
                    break
        break
        case BUFF_TYPE_CURSE:
            while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); pos != m_curseBuffList.End(); pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_curseBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    pBuffTmp = pBuff
                    break
        break
        case BUFF_TYPE_SUB:
            while True:  # was: for(unsigned int pos = m_subBuffList.Begin(); pos != m_subBuffList.End(); pos = m_subBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_subBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    pBuffTmp = pBuff
                    break
        break

        case _:
            ERR_LOG(LOG_GENERAL, "buffType % not allowed here \n", buffType)

    if pBuffTmp:
        pBuffTmp.ActivateBuff(pBuffTmp.GetBuffInfo().bActive == False)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveBuff(self, byBuffIndex, buffType, nReason) -> None:
    match buffType:
        case BUFF_TYPE_BLESS:
            while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); pos != m_blessBuffList.End(); pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_blessBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    RemoveBuff_Internal(nReason, m_blessBuffList, pos)
                    return
        break
        case BUFF_TYPE_CURSE:
            while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); pos != m_curseBuffList.End(); pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_curseBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    RemoveBuff_Internal(nReason, m_curseBuffList, pos)
                    return
        break
        case BUFF_TYPE_SUB:
            while True:  # was: for(unsigned int pos = m_subBuffList.Begin(); pos != m_subBuffList.End(); pos = m_subBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_subBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    RemoveBuff_Internal(nReason, m_subBuffList, pos)
                    return
        break

        case _:
            ERR_LOG(LOG_GENERAL, "buffType % not allowed here \n", buffType)

def RemoveBuffTS(self, byBuffIndex, buffType, nReason) -> None:
    match buffType:
        case BUFF_TYPE_BLESS:
            while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); pos != m_blessBuffList.End(); pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_blessBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    pBuff.GetBuffInfo().dwTimeRemaining = 0
                    return
        break
        case BUFF_TYPE_CURSE:
            while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); pos != m_curseBuffList.End(); pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_curseBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    pBuff.GetBuffInfo().dwTimeRemaining = 0
                    return
        break
        case BUFF_TYPE_SUB:
            while True:  # was: for(unsigned int pos = m_subBuffList.Begin(); pos != m_subBuffList.End(); pos = m_subBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pBuff = m_subBuffList.GetAt(pos)
                if pBuff and pBuff.GetBuffIndex() == byBuffIndex:
                    pBuff.GetBuffInfo().dwTimeRemaining = 0
                    return
        break

        case _:
            ERR_LOG(LOG_GENERAL, "buffType % not allowed here \n", buffType)

def EndBuff(self, sourceTblidx, nReason) -> None:
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSourceTblidx() == sourceTblidx:
                RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), nReason)
                break

def EndBuffTS(self, sourceTblidx, nReason) -> None:
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSourceTblidx() == sourceTblidx:
                RemoveBuffTS(pBuff.GetBuffIndex(), pBuff.GetBuffType(), nReason)
                break


#-----------------------------------------------------------------------------------
#		Purpose	: sets the buff time to 0
#		Return	:
#-----------------------------------------------------------------------------------
def EndBuff(self, effectcode) -> None:
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
                break

def EndBuffs(self, effectcode) -> None:
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)

def EndBuff(self, byBuffIndex, nReason) -> None:
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetBuffIndex() == byBuffIndex:
                RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), nReason)
                break

def EndBuffTS(self, byBuffIndex, buffType) -> None:
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetBuffIndex() == byBuffIndex and pBuff.GetBuffType() == buffType:
                pBuff.GetBuffInfo().dwTimeRemaining = 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def EndBlessBuff(self, effectcode) -> None:
    while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); pos != m_blessBuffList.End(); pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
                break


#-----------------------------------------------------------------------------------
#		Purpose	: thread safe
#		Return	:
#-----------------------------------------------------------------------------------
def EndBlessBuffTS(self, effectcode) -> None:
    while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); pos != m_blessBuffList.End(); pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                pBuff.GetBuffInfo().dwTimeRemaining = 1
                break


#-----------------------------------------------------------------------------------
#		Purpose	: end sub buff <thread safe>
#		Return	:
#-----------------------------------------------------------------------------------
def EndSubBuff(self, effectcode, effectcode2) -> None:
    while True:  # was: for(unsigned int pos = m_subBuffList.Begin(); pos != m_subBuffList.End(); pos = m_subBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_subBuffList.GetAt(pos)
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode and pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode2:
                pBuff.GetBuffInfo().dwTimeRemaining = 1
                pBuff.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue = 0
                break

def RemoveBlessBuff(self, skillTblidx) -> None:
    while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); pos != m_blessBuffList.End(); pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff:
            if pBuff.GetSourceTblidx() == skillTblidx:
                RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
                break

def RemoveRandomBlessBuff(self) -> None:
    while True:  # was: for(unsigned int pos = m_blessBuffList.Begin(); pos != m_blessBuffList.End(); pos = m_blessBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff and pBuff.IsActive():
            RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
            break


def EndCurseBuff(self, effectcode) -> None:
    while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); pos != m_curseBuffList.End(); pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                RemoveBuff(pBuff.GetBuffIndex(), pBuff.GetBuffType(), CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)
                break

#-----------------------------------------------------------------------------------
#		Purpose	: thread safe
#		Return	:
#-----------------------------------------------------------------------------------
def EndCurseBuffTS(self, effectcode) -> None:
    while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); pos != m_curseBuffList.End(); pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                pBuff.GetBuffInfo().dwTimeRemaining = 1
                break

def CheckAndApplyOtherStun(self, byEndState, wEffectCodeEnd) -> "bool":
    while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
        if CBuff* pBuff = pBuffLink.GetBuffRef():
            if pBuffLink.IsBuffRemoved() == False:
                if pBuff.GetBuffInfo().dwTimeRemaining > 0:
                    if byEndState == CHARSTATE_STUNNED:
                        if Dbo_IsSystemEffectForStun(wEffectCodeEnd) and (Dbo_IsSystemEffectForStun(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1)) or Dbo_IsSystemEffectForStun(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2))):
                            continue
                    elif byEndState == CHARSTATE_PARALYZED:
                        if Dbo_IsSystemEffectForStun(wEffectCodeEnd) and (Dbo_IsSystemEffectForStun(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1)) or Dbo_IsSystemEffectForStun(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2))):
                            continue

                    if Dbo_IsSystemEffectForBodyCurse(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1)) or Dbo_IsSystemEffectForBodyCurse(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2)):
                        pBuff.OnEffectActive()

                        return True

    return False

def OnLoginApplyBuffs(self) -> None:
    while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
        if CBuff * pBuff = pBuffLink.GetBuffRef():
            if pBuffLink.IsBuffRemoved() == False:
                if pBuff.GetBuffInfo().dwTimeRemaining > 0:
                    pBuff.OnEffectActive(False)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def LoadBuff(self, pBuff) -> "bool":
    if pBuff.IsSubBuff():
        return AddBuff_Internal(pBuff, m_subBuffList, NTL_MAX_SUB_BUFF_CHARACTER_HAS, True, False)
    elif pBuff.IsBlessBuff():
        return AddBuff_Internal(pBuff, m_blessBuffList, NTL_MAX_BLESS_BUFF_CHARACTER_HAS, True, False)
    elif pBuff.IsCurseBuff():
        return AddBuff_Internal(pBuff, m_curseBuffList, NTL_MAX_CURSE_BUFF_CHARACTER_HAS, True, False)

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AddBuff(self, pBuff, bNeedToDisplayMessage) -> "bool":
    if pBuff.IsSubBuff():
        return AddBuff_Internal(pBuff, m_subBuffList, NTL_MAX_SUB_BUFF_CHARACTER_HAS, False, bNeedToDisplayMessage)
    elif pBuff.IsBlessBuff():
        return AddBuff_Internal(pBuff, m_blessBuffList, NTL_MAX_BLESS_BUFF_CHARACTER_HAS, False, bNeedToDisplayMessage)
    elif pBuff.IsCurseBuff():
        return AddBuff_Internal(pBuff, m_curseBuffList, NTL_MAX_CURSE_BUFF_CHARACTER_HAS, False, bNeedToDisplayMessage)

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindBuff(self, byBuffIndex) -> "CBuff":
    if byBuffIndex >= DBO_MAX_BUFF_CHARACTER_HAS:
        return None

    return m_apBuff[byBuffIndex]

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindBuff(self, byBuffGroup, bySourceType) -> "CBuff":
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetBuffGroup() == byBuffGroup and pBuff.GetSourceType() == bySourceType:
                return pBuff

    return None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindBuff(self, sourceTblidx, bySourceType) -> "CBuff":
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSourceTblidx() == sourceTblidx and pBuff.GetSourceType() == bySourceType:
                return pBuff

    return None

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindBuff(self, effectcode, effectcode2=INVALID_SYSTEM_EFFECT_CODE*/) -> "CBuff":
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode and pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode2:
                return pBuff

    return None

def FindAnyBuff(self, effectcode) -> "CBuff":
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                return pBuff

    return None

def FindSubBuff(self, byBuffGroup, bySourceType) -> "CBuff":
    pos = m_subBuffList.Begin()
    while pos != m_subBuffList.End():
        pBuff = m_subBuffList.GetAt(pos)
        if pBuff:
            if pBuff.GetBuffGroup() == byBuffGroup and pBuff.GetSourceType() == bySourceType:
                return pBuff

        pos = m_subBuffList.Next(pos)

    return None

def FindCurse(self, effectcode, dwLeastDuration) -> "CBuff":
    pos = m_curseBuffList.Begin()
    while pos != m_curseBuffList.End():
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff and pBuff.GetBuffInfo().dwTimeRemaining >= dwLeastDuration:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == effectcode or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2) == effectcode:
                return pBuff

        pos = m_curseBuffList.Next(pos)

    return None

def HasAirSkillBuff(self) -> "bool":
    for i in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
        pBuff = m_apBuff[i]
        if pBuff:
            if pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == ACTIVE_AIR_MOVE or pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1) == ACTIVE_AIR_MOVE_DASH_ACCEL:
                return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveAllBuff(self) -> None:
    pos = m_curseBuffList.Begin()
    while pos != m_curseBuffList.End():
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_curseBuffList, pos)
        else:
            pos = m_curseBuffList.Next(pos)

    pos = m_blessBuffList.Begin()
    while pos != m_blessBuffList.End():
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff:
            pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_blessBuffList, pos)
        else:
            pos = m_blessBuffList.Next(pos)

    pos = m_subBuffList.Begin()
    while pos != m_subBuffList.End():
        pBuff = m_subBuffList.GetAt(pos)
        if pBuff and pBuff.RemoveSubBuffOnDeath():
            pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_subBuffList, pos)
        else:
            pos = m_subBuffList.Next(pos)

def RemoveAllBuffExceptApplySelf(self) -> None:
    pos = m_curseBuffList.Begin()
    while pos != m_curseBuffList.End():
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_curseBuffList, pos)
        else:
            pos = m_curseBuffList.Next(pos)

    pos = m_blessBuffList.Begin()
    while pos != m_blessBuffList.End():
        pBuff = m_blessBuffList.GetAt(pos)
        if pBuff:
            pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(pBuff.GetBuffInfo().sourceTblidx)

            if pSkillTbldat.byApply_Target == DBO_SKILL_APPLY_TARGET_SELF or pBuff.GetCasterHandle() == m_pOwnerRef.GetID():  #dont need to remove buffs which we register ourselves
                pos = m_blessBuffList.Next(pos)
            else:
                pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_blessBuffList, pos)
        else:
            pos = m_blessBuffList.Next(pos)

    pos = m_subBuffList.Begin()
    while pos != m_subBuffList.End():
        pBuff = m_subBuffList.GetAt(pos)
        if pBuff and pBuff.RemoveSubBuffOnDeath():
            pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_subBuffList, pos)
        else:
            pos = m_subBuffList.Next(pos)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveAllCurseBuff(self) -> None:
    pos = m_curseBuffList.Begin()
    while pos != m_curseBuffList.End():
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_curseBuffList, pos)
        else:
            pos = m_curseBuffList.Next(pos)

def RemoveAllStun(self) -> None:
    pos = m_curseBuffList.Begin()
    while pos != m_curseBuffList.End():
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            if Dbo_IsSystemEffectForBodyCurse(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1)) or Dbo_IsSystemEffectForBodyCurse(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2)):
                pos = RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_ETC, m_curseBuffList, pos)
                continue

        pos = m_curseBuffList.Next(pos)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveOldestCurseBuff(self) -> "bool":
    while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
        pBuff = pBuffLink.GetBuffRef()
        if pBuff.IsCurseBuff():
            while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); m_curseBuffList.End() != pos; pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
                pOldest = m_curseBuffList.GetAt(pos)
                if pOldest:
                    if pBuff.GetBuffIndex() == pOldest.GetBuffIndex():
                        RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_BY_ITSELF, m_curseBuffList, pos)
                        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveRandomCurseBuff(self, bDontRemoveBodyCurse=False*/) -> "bool":
    if m_curseBuffList.GetSize() == 0:
        return False

    list vecTemp

    while True:  # was: for(unsigned int pos = m_curseBuffList.Begin(); m_curseBuffList.End() != pos; pos = m_curseBuffList.Next(pos))  TODO(snake): figure out what this loop does
        pBuff = m_curseBuffList.GetAt(pos)
        if pBuff:
            if bDontRemoveBodyCurse == False or (Dbo_IsSystemEffectForBodyCurse(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_1)) == False and Dbo_IsSystemEffectForBodyCurse(pBuff.GetSystemEffectCode(NTL_SYSTEM_EFFECT_2)) == False and pBuff.GetBuffInfo().aBuffParameter[0].byBuffParameterType == DBO_BUFF_PARAMETER_TYPE_DEFAULT and pBuff.GetBuffInfo().aBuffParameter[1].byBuffParameterType == DBO_BUFF_PARAMETER_TYPE_DEFAULT):
                vecTemp.push_back(pos)

    if vecTemp.size() == 0:
        return False

    rand = vecTemp[RandomRangeU(0, vecTemp.size() - 1)]

    RemoveBuff_Internal(CBuff.BUFF_REMOVAL_REASON_BY_ITSELF, m_curseBuffList, rand)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CopyBuffAttributesTo(self, pCharAtt) -> None:
    rAvatarAttribute = pCharAtt.GetAvatarAttribute()

    while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
        pBuff = pBuffLink.GetBuffRef()
        if pBuff:
            buffinfo = pBuff.GetBuffInfo()

            if buffinfo.dwTimeRemaining > 0 and buffinfo.bActive:
                byEffectType = [None] * NTL_MAX_EFFECT_IN_ITEM  # was BYTE[NTL_MAX_EFFECT_IN_ITEM]
                byEffectType[0] = INVALID_BYTE
                byEffectType[1] = INVALID_BYTE

                if buffinfo.bySourceType == DBO_OBJECT_SOURCE_SKILL:
                    skillinfo = g_pTableContainer.GetSkillTable().FindData(buffinfo.sourceTblidx)
                    if skillinfo:
                        byEffectType[0] = skillinfo.bySkill_Effect_Type[0]
                        byEffectType[1] = skillinfo.bySkill_Effect_Type[1]
                    else:
                        ERR_LOG(LOG_SYSTEM, "Could not find skill from buff. buffinfo->sourceTblidx %u", buffinfo.sourceTblidx)
                else:
                    item = g_pTableContainer.GetItemTable().FindData(buffinfo.sourceTblidx)
                    if item:
                        useitem = g_pTableContainer.GetUseItemTable().FindData(item.Use_Item_Tblidx)
                        if useitem:
                            byEffectType[0] = useitem.abySystem_Effect_Type[0]
                            byEffectType[1] = useitem.abySystem_Effect_Type[1]
                        else:
                            ERR_LOG(LOG_SYSTEM, "Could not find useitem. item->Use_Item_Tblidx %u", item.Use_Item_Tblidx)
                    else:
                        ERR_LOG(LOG_SYSTEM, "Could not find item. buffinfo->sourcetblidx %u", buffinfo.sourceTblidx)


                for j in range(0, NTL_MAX_EFFECT_IN_SKILL):
                    if byEffectType[j] != INVALID_BYTE:
                        effectcode = pBuff.GetSystemEffectCode(j)
                        if effectcode != INVALID_SYSTEM_EFFECT_CODE:
                            if effectcode == ACTIVE_RABIES:
                                commonConfig = g_pTableContainer.GetCommonConfigTable().FindCommonConfig(buffinfo.aBuffParameter[j].buffParameter.commonConfigTblidx)
                                if commonConfig:
                                    pCharAtt.CalculateAttackSpeedRate(commonConfig.adwValue[0], SYSTEM_EFFECT_APPLY_TYPE_PERCENT, False)
                                    rAvatarAttribute.wPhysicalOffence += WORD(rAvatarAttribute.wPhysicalOffence * (commonConfig.adwValue[1]) / 100.)
                                    rAvatarAttribute.fRunSpeed += rAvatarAttribute.fRunSpeed * (commonConfig.adwValue[2]) / 100.
                                    rAvatarAttribute.fMindCurseImmunity += 100.
                                    break
                            elif effectcode == ACTIVE_DRUNK:
                                commonConfig = g_pTableContainer.GetCommonConfigTable().FindCommonConfig(buffinfo.aBuffParameter[j].buffParameter.commonConfigTblidx)
                                if commonConfig:
                                    pCharAtt.CalculateAttackSpeedRate(commonConfig.adwValue[0], SYSTEM_EFFECT_APPLY_TYPE_PERCENT, True)
                                    rAvatarAttribute.fSkillAnimationSpeedModifier -= rAvatarAttribute.fSkillAnimationSpeedModifier * (commonConfig.adwValue[1]) / 100.
                                    rAvatarAttribute.wDodgeRate += WORD(rAvatarAttribute.wDodgeRate * (commonConfig.adwValue[2]) / 100.)

                                    break
                            elif effectcode == ACTIVE_EXCITATION_MALE:
                                commonConfig = g_pTableContainer.GetCommonConfigTable().FindCommonConfig(buffinfo.aBuffParameter[j].buffParameter.commonConfigTblidx)
                                if commonConfig:
                                    pCharAtt.CalculateAttackSpeedRate(commonConfig.adwValue[0], SYSTEM_EFFECT_APPLY_TYPE_PERCENT, False)
                                    rAvatarAttribute.fRunSpeed += rAvatarAttribute.fRunSpeed * (commonConfig.adwValue[1]) / 100
                                    break
                            elif effectcode == ACTIVE_EXCITATION_FEMALE:
                                commonConfig = g_pTableContainer.GetCommonConfigTable().FindCommonConfig(buffinfo.aBuffParameter[j].buffParameter.commonConfigTblidx)
                                if commonConfig:
                                    rAvatarAttribute.wPhysicalDefence += WORD(rAvatarAttribute.wPhysicalDefence * (commonConfig.adwValue[0]) / 100.)
                                    rAvatarAttribute.wEnergyDefence += WORD(rAvatarAttribute.wEnergyDefence * (commonConfig.adwValue[0]) / 100.)
                                    break
                            else:
                                Dbo_SetAvatarAttributeValue(pCharAtt, effectcode, buffinfo.aBuffParameter[j].buffParameter.fParameter, byEffectType[j])


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SendBuffInfo(self, pPlayer) -> None:
    CNtlPacket packet(len(sGU_BUFF_REFRESH_ALL))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUFF_REFRESH_ALL
    res.hHandle = m_pOwnerRef.GetID()

    while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
        pBuff = pBuffLink.GetBuffRef()
        if pBuff:
            pBuffInfo = pBuff.GetBuffInfo()

            memcpy(res.aBuffInfo[res.byCount], pBuffInfo, len(sBUFF_INFO))

            res.byCount += 1

    if res.byCount > 0:
        pPlayer.SendPacket(packet)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AddBuff_Internal(self, pBuff, rlistBuff, nMaxBuffCount, bIsLoadedBuff, bNeedToDisplayMessage) -> "bool":
    if nMaxBuffCount <= rlistBuff.GetSize():
        return False

    byBuffIndex = pBuff.GetBuffIndex()
    finalBuffIndex = INVALID_BYTE

    if byBuffIndex == INVALID_BYTE:
        for j in range(0, DBO_MAX_BUFF_CHARACTER_HAS):
            if not m_apBuff[j]:
                finalBuffIndex = j
                break
    else:
        if byBuffIndex >= DBO_MAX_BUFF_CHARACTER_HAS:
            return False

        if m_apBuff[byBuffIndex]:
            return False

        finalBuffIndex = byBuffIndex

    if finalBuffIndex == INVALID_BYTE:
        return False
    else:
        m_apBuff[finalBuffIndex] = pBuff

        if rlistBuff.End() == rlistBuff.Insert(pBuff):
            m_apBuff[finalBuffIndex] = None
            return False

        if byBuffIndex == INVALID_BYTE:
            pBuff.SetBuffIndex(finalBuffIndex)

        pBuffLinker = CBuffLinkedObject(pBuff)
        if pBuffLinker:
            m_listBuffOrderedByRegisteredTime.Append(pBuffLinker)
        else:
            ERR_LOG(LOG_SYSTEM, "new CBuffLinkedObject(pBuff) failed.")

        return pBuff.OnRegistered(bIsLoadedBuff, bNeedToDisplayMessage)

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveBuff_Internal(self, nReason, plistBuff, iterBuff) -> "int":
    pBuff = plistBuff.GetAt(iterBuff)
    if pBuff:
        byBuffIndex = pBuff.GetBuffIndex()

        while True:  # was: for(CBuffLinkedObject* pBuffLink = (CBuffLinkedObject*)m_listBuffOrderedByRegisteredTime.GetFirst(); pBuffLink; pBuffLink = (CBuffLinkedObject*)pBuffLink->GetNext())  TODO(snake): figure out what this loop does
            if pBuff == pBuffLink.GetBuffRef():
                pBuffLink.SetBuffRemoved()
                m_listBuffOrderedByRegisteredTime.Remove(pBuffLink)
                SAFE_DELETE(pBuffLink)
                break

        nPos = plistBuff.Remove(iterBuff)

        if byBuffIndex < DBO_MAX_BUFF_CHARACTER_HAS:
            m_apBuff[byBuffIndex] = None
        else:
            ERR_LOG(LOG_SYSTEM, "buffIndex has a wrong value., buffIndex = %u", byBuffIndex)

        pBuff.OnRemoved(nReason)

        SAFE_DELETE(pBuff)

        return nPos

    return plistBuff.End()
