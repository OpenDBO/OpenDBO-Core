# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillManagerPc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SkillManagerPc.cpp` (503 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from calcs import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Create(self, pOwnerRef, dwMaxNumberOfSkill) -> "bool":
    if CSkillManager.Create(pOwnerRef, dwMaxNumberOfSkill):
        m_pPlayerRef = pOwnerRef
        return True

    return False


def Destroy(self) -> None:
    m_bCastingFinished = False
    CSkillManager.Destroy()
    m_pPlayerRef = None


def Init(self) -> None:
    m_bCastingFinished = False
    m_pPlayerRef = None


def LearnSkill(self, skillTblidx, rwResultCode, bRequireSP=True*/) -> None:
    rwResultCode = GAME_FAIL

    if GetNumberOfSkill() < GetMaxNumberOfSkill():
        pSkillData = g_pTableContainer.GetSkillTable().FindData(skillTblidx)
        if pSkillData:
            if not bRequireSP or (bRequireSP and pSkillData.bSelfTrain):  #only do self-train check when skill point required (require skill point = player train skill by himself) <ANTI-CHEAT ENGINE HACK TO LEARN PASSIVE>
                if not HasBasicSkillLearned(pSkillData.tblidx):  #check if current skill already learned
                    if m_pPlayerRef.GetLevel() >= pSkillData.byRequire_Train_Level:  #check required lvl
                        if Dbo_CheckClass(m_pPlayerRef.GetClass(), pSkillData.dwPC_Class_Bit_Flag) == True:  #check class
                            if not bRequireSP or (HasRequiredSkillLearned(pSkillData)):  #check if required skill already learned /Only when skill point required (require skill point = player train skill by himself) <ANTI-CHEAT ENGINE HACK TO LEARN SKILLS>
                                if not bRequireSP or (m_pPlayerRef.GetSkillPoints() >= pSkillData.wRequireSP and bRequireSP):
                                    rwResultCode = GAME_SUCCESS

                                    pSkill = CSkillPc

                                    if pSkill.Create(pSkillData, m_pPlayerRef, INVALID_BYTE, 0, 0, DBO_RP_BONUS_TYPE_INVALID, False):
                                        AddSkill(pSkill)
                                    else:
                                        ERR_LOG(LOG_GENERAL, "fail : skill create fail. Player[%u] skill tblidx[%u]", m_pPlayerRef.GetCharID(), pSkillData.tblidx)

                                    if bRequireSP:
                                        m_pPlayerRef.UpdateCharSP(m_pPlayerRef.GetSkillPoints() - pSkillData.wRequireSP)

                                    pSkill.OnLearnSkill()
                                else:
                                    rwResultCode = GAME_SKILL_NOT_ENOUGH_SP_POINT
                            else:
                                rwResultCode = GAME_SKILL_NO_PREREQUISITE_SKILLS_YOU_HAVE
                        else:
                            rwResultCode = GAME_SKILL_TRIED_TO_LEARN_WRONG_CLASS_SKILL
                    else:
                        rwResultCode = GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN
                else:
                    rwResultCode = GAME_SKILL_ALREADY_MASTERED_SKILL
            else:
                rwResultCode = GAME_SKILL_CANT_BE_GAINED_BY_YOURSELF
        else:
            rwResultCode = GAME_SKILL_NOT_EXISTING_SKILL
    else:
        rwResultCode = GAME_SKILL_NO_EMPTY_SKILL_SLOT


def UpdateRpSetting(self, skillIndex, byRpBonusType, bIsRpBonusAuto) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGU_SKILL_RP_BONUS_SETTING_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_RP_BONUS_SETTING_RES
    res.bIsRpBonusAuto = bIsRpBonusAuto
    res.byRpBonusType = byRpBonusType
    res.skillIndex = skillIndex

    pSkill = GetSkillWithSkillIndex(skillIndex)
    if pSkill:
        pSkill.UpdateRpSetting(byRpBonusType, bIsRpBonusAuto, res.wResultCode)
        res.skillId = pSkill.GetSkillId()

        if res.wResultCode == GAME_SUCCESS:
            CNtlPacket pQry(len(sGQ_SKILL_UPDATE_REQ))
            rQry = pQry.GetPacketData()
            rQry.wOpCode = GQ_SKILL_UPDATE_REQ
            rQry.charId = m_pPlayerRef.GetCharID()
            rQry.handle = m_pPlayerRef.GetID()
            rQry.sSkill.bIsRpBonusAuto = bIsRpBonusAuto
            rQry.sSkill.byRpBonusType = byRpBonusType
            rQry.sSkill.skillIndex = skillIndex
            rQry.sSkill.nRemainSec = pSkill.GetCoolTimeRemaining()
            rQry.sSkill.skillId = pSkill.GetSkillId()
            packet.SetPacketLen(len(sGQ_SKILL_UPDATE_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)
    else:
        res.wResultCode = GAME_SKILL_YOU_DONT_HAVE_THE_SKILL


    packet.SetPacketLen(len(sGU_SKILL_RP_BONUS_SETTING_RES))
    m_pPlayerRef.SendPacket(packet)


def UpgradeSkill(self, skillIndex) -> None:
    CNtlPacket packet(len(sGU_SKILL_UPGRADE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_UPGRADE_RES
    res.skillIndex = skillIndex

    pSkill = GetSkillWithSkillIndex(skillIndex)
    if pSkill:
        res.skillId = pSkill.GetOriginalTableData().dwNextSkillTblidx
        if pSkill.UpgradeSkill(res.wResultCode, g_pTableContainer.GetSkillTable().FindData(pSkill.GetSkillId() + 1)):
            app = g_pApp
            #send query packet
            CNtlPacket pQry(len(sGQ_SKILL_UPGRADE_REQ))
            rQry = pQry.GetPacketData()
            rQry.wOpCode = GQ_SKILL_UPGRADE_REQ
            rQry.charId = m_pPlayerRef.GetCharID()
            rQry.bySlot = pSkill.GetSkillIndex()
            rQry.newSkillId = pSkill.GetSkillId()
            rQry.dwSP = m_pPlayerRef.GetSkillPoints()
            pQry.SetPacketLen(len(sGQ_SKILL_UPGRADE_REQ))
            app.SendTo(app.GetQueryServerSession(), pQry)
    else:
        res.wResultCode = GAME_SKILL_YOU_DONT_HAVE_THE_SKILL

    packet.SetPacketLen(len(sGU_SKILL_UPGRADE_RES))
    m_pPlayerRef.SendPacket(packet)


def StartSkillCoolDown(self, skillIndex) -> None:
    pSkill = GetSkillWithSkillIndex(skillIndex)
    if pSkill:
        if BIT_FLAG_TEST(SKILL_FUNCTION_FLAG_SPECIAL_COOL_TIME_RULE, pSkill.GetOriginalTableData().dwFunction_Bit_Flag):
            CNtlPacket packet(len(sGU_SKILL_COOL_TIME_STARTED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_SKILL_COOL_TIME_STARTED_NFY
            res.hSubject = m_pPlayerRef.GetID()
            res.skillTblidx = pSkill.GetSkillId()
            res.byRpBonus = pSkill.GetUsedRpBonus()
            packet.SetPacketLen(len(sGU_SKILL_COOL_TIME_STARTED_NFY))
            m_pPlayerRef.SendPacket(packet)

            fCoolDown = pSkill.GetOriginalTableData().dwCoolTimeInMilliSecs

            fCoolDown += fCoolDown * m_pOwnerRef.GetCharAtt().GetCoolTimeChangePercent() / 100.0

            if pSkill.GetUsedRpBonus() == DBO_RP_BONUS_TYPE_COOL_TIME_MINUS:
                fRpCdr = pSkill.GetOriginalTableData().afRpEffectValue[DBO_RP_BONUS_SLOT_COOL_TIME_MINUS] * 1000.0
                fCoolDown -= fRpCdr

            if fCoolDown < 1.0:
                fCoolDown = 0.0

            pSkill.SetCoolTimeRemaining(fCoolDown)
    else:
        ERR_LOG(LOG_GENERAL, "ERROR Player %u cant find skill index %u to set cooldown.", m_pPlayerRef.GetCharID(), skillIndex)


def HasSkillLearned(self, skillTblidx) -> "bool":
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); ; pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        if pos == m_skillList.End():
            break

        pSkill = m_skillList.GetAt(pos)
        if pSkill and pSkill.GetSkillId() == skillTblidx:
            return True

    return False

def HasBasicSkillLearned(self, skillTblidx) -> "bool":
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); ; pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        if pos == m_skillList.End():
            break

        pSkill = m_skillList.GetAt(pos)
        if pSkill and g_pTableContainer.GetSkillTable().FindBasicSkillTblidx(pSkill.GetSkillId()) == g_pTableContainer.GetSkillTable().FindBasicSkillTblidx(skillTblidx):
            return True

    return False


def HasRequiredSkillLearned(self, pNewSkillTbldat) -> "bool":
    if pNewSkillTbldat.bySkill_Grade > 1:  # If we upgrade the skill, check if previous grade already exist
        if HasSkillLearned(pNewSkillTbldat.tblidx - (pNewSkillTbldat.bySkill_Grade - 1)) == False:
            return False

    if pNewSkillTbldat.uiRequire_Skill_Tblidx_Min_1 == INVALID_TBLIDX and pNewSkillTbldat.uiRequire_Skill_Tblidx_Max_1 == INVALID_TBLIDX:  #skill dont require check
        return True

    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            #check required skill one
            if pSkill.GetSkillId() >= pNewSkillTbldat.uiRequire_Skill_Tblidx_Min_1:
                if pSkill.GetSkillId() <= pNewSkillTbldat.uiRequire_Skill_Tblidx_Max_1:
                    if pNewSkillTbldat.uiRequire_Skill_Tblidx_Min_2 == INVALID_TBLIDX:  #if no second skill required then can return true
                        return True

            #check required skill two (only second class skills require 2 skills)
            if pSkill.GetSkillId() >= pNewSkillTbldat.uiRequire_Skill_Tblidx_Min_2:
                if pSkill.GetSkillId() <= pNewSkillTbldat.uiRequire_Skill_Tblidx_Max_2:
                    return True

    return False

def HasSkillsInCoolDown(self) -> "bool":
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            if pSkill.GetCoolTimeRemaining() > 30000:
                return True

    return False


def InitSkills(self) -> None:
    vecLearnSkills: "list" = None

    while not m_skillList.IsEmpty():
        pos = m_skillList.Begin()

        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            pTbldat = pSkill.GetOriginalTableData()

            basicTblidx = g_pTableContainer.GetSkillTable().FindBasicSkillTblidx(pTbldat.tblidx)
            pBasicTbldat = g_pTableContainer.GetSkillTable().FindData(basicTblidx)

            if pBasicTbldat.wRequireSP == 0:
                vecLearnSkills.push_back(basicTblidx)


            m_ppSkill[pSkill.GetSkillIndex()] = None
            SAFE_DELETE(pSkill)

        m_skillList.Remove(pos)

    wTemp: "WORD" = None
    for d in :vector<TBLIDX>.iterator it = vecLearnSkills.begin(); it != vecLearnSkills.end(); it += 1:
        LearnSkill(*it, wTemp, False)


def CanResetSkill(self, pResetSkill) -> "bool":
    if not pResetSkill.CanResetSkill():
        return False

    pResetSkillTbldat = pResetSkill.GetOriginalTableData()

    if pResetSkillTbldat.uiRequire_Skill_Tblidx_Min_1 == INVALID_TBLIDX and pResetSkillTbldat.uiRequire_Skill_Tblidx_Max_1 == INVALID_TBLIDX:  #skill dont require check
        return True

    #check if other skills requires the skill lvl
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill and pSkill.GetSkillIndex() != pResetSkill.GetSkillIndex():
            pTbldat = pSkill.GetOriginalTableData()

            if pResetSkill.GetSkillId() == pTbldat.uiRequire_Skill_Tblidx_Min_1:  #check if skill is required by another skill
                return False

            elif pResetSkill.GetSkillId() == pTbldat.uiRequire_Skill_Tblidx_Min_2:  #check if skill is required by another skill
                return False

    return True


def CopyToInfo(self, pSkillInfo) -> "int":
    nSize = 0

    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
                nSize += pSkill.CopyToInfo(pSkillInfo[pos])

    return nSize


def CopyToData(self, pSkillData) -> "int":
    nSize = 0

    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
                nSize += pSkill.CopyToData(pSkillData)
                pSkillData += 1

    return nSize


def CopyPassiveAttributesTo(self, pCharAtt) -> None:
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            pSkillTbldat = pSkill.GetOriginalTableData()

            if pSkillTbldat.bySkill_Class == NTL_SKILL_CLASS_PASSIVE:
                for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
                    if pSkillTbldat.skill_Effect[i] != INVALID_TBLIDX:
                        #	printf("pSkill->GetEffectCode(i) %u, pSkillTbldat->bySkill_Effect_Type[i] %u, value %f \n", pSkill->GetEffectCode(i), pSkillTbldat->bySkill_Effect_Type[i], (float)pSkillTbldat->aSkill_Effect_Value[i]);
                        Dbo_SetAvatarAttributeValue(pCharAtt, pSkill.GetEffectCode(i), pSkillTbldat.aSkill_Effect_Value[i], pSkillTbldat.bySkill_Effect_Type[i])


def _SaveSkillData(self) -> None:
    app = g_pApp

    CNtlPacket pQry(len(sGQ_SAVE_SKILL_DATA_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_SAVE_SKILL_DATA_REQ
    rQry.charId = m_pPlayerRef.GetCharID()
    rQry.handle = m_pPlayerRef.GetID()

    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill and pSkill.GetOriginalTableData().bySkill_Class != NTL_SKILL_CLASS_PASSIVE:
            rQry.asSkill[rQry.bySkillCount].bIsRpBonusAuto = pSkill.IsRpBonusAuto()
            rQry.asSkill[rQry.bySkillCount].byRpBonusType = pSkill.GetRpBonusType()
            rQry.asSkill[rQry.bySkillCount].nExp = 0
            rQry.asSkill[rQry.bySkillCount].nRemainSec = pSkill.GetCoolTimeRemaining()
            rQry.asSkill[rQry.bySkillCount].skillId = pSkill.GetSkillId()
            rQry.asSkill[rQry.bySkillCount += 1].skillIndex = pSkill.GetSkillIndex()

    pQry.SetPacketLen(len(sGQ_SAVE_SKILL_DATA_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)


def FinishCasting(self) -> None:
    m_bCastingFinished = True

    CNtlPacket packet(len(sGU_SKILL_TARGET_LIST_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GU_SKILL_TARGET_LIST_REQ
    res.byAvatarType = DBO_AVATAR_TYPE_AVATAR
    packet.SetPacketLen(len(sGU_SKILL_TARGET_LIST_REQ))
    m_pPlayerRef.SendPacket(packet)

def CancelCasting(self) -> None:
    m_bCastingFinished = False
    SetCurSkillTblidx(INVALID_TBLIDX)
