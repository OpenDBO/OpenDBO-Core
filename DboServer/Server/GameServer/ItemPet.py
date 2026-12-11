# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ItemPet.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ItemPet.cpp` (419 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ItemPet import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)



def __init__(self):
    Initialize()

def __del__(self):
    Destroy()


def Initialize(self) -> None:
    pet_tbldat = None
    mascotGradeTbldat = None
    m_pOwner = None
    m_npcTblidx = INVALID_TBLIDX
    m_bySourceType = DBO_OBJECT_SOURCE_ITEM

    memset(m_dwSkillCooldown, None, len(m_dwSkillCooldown))

    m_bCanLoot = False
    m_bCanRemoteSell = False

def Destroy(self) -> None:
    if g_pEventMgr.HasEvent(self, EVENT_MASCOT_VP_REGEN):
        g_pEventMgr.RemoveEvents(self, EVENT_MASCOT_VP_REGEN)


def TickProcess(self, dwTickDiff) -> None:
    for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
        m_dwSkillCooldown[i] = UnsignedSafeDecrease<DWORD>(m_dwSkillCooldown[i], dwTickDiff)


def Summon(self) -> None:
    g_pEventMgr.AddEvent(self, CItemPet.OnEvent_VpRegen, EVENT_MASCOT_VP_REGEN, 10000, 0xFFFFFFFF, 0)


def UnSummon(self) -> None:
    g_pEventMgr.RemoveEvents(self, EVENT_MASCOT_VP_REGEN)


def SetSkillCooldown(self, bySkillindex, dwTime) -> None:
    m_dwSkillCooldown[bySkillindex] = dwTime


def ResetSkillCooldown(self, bySkillindex) -> None:
    m_dwSkillCooldown[bySkillindex] = 0


def IsSkillOnCooldown(self, bySkillindex) -> "bool":
    return m_dwSkillCooldown[bySkillindex] > 0


def OnEvent_VpRegen(self) -> None:
    UpdateVP(1)



def SetPetData(self, pettable, owner, mascotData) -> None:
    pet_tbldat = pettable

    memcpy(m_mascotData, mascotData, len(sMASCOT_DATA_EX))

    mascotGradeTbldat = g_pTableContainer.GetMascotGradeTable().FindData(pettable.byRank)

    m_pOwner = owner

def UpdateExp(self, dwPlusExp) -> None:
    dwGainExp = m_mascotData.dwCurExp + dwPlusExp
    if dwGainExp > mascotGradeTbldat.dwNeedExp:
        dwGainExp = mascotGradeTbldat.dwNeedExp

    m_mascotData.dwCurExp = dwGainExp

    CNtlPacket packet(len(sGU_MASCOT_CHANGE_EXP))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_CHANGE_EXP
    res.dwCurExp = dwGainExp
    packet.SetPacketLen(len(sGU_MASCOT_CHANGE_EXP))
    g_pApp.Send(m_pOwner.GetClientSessionID(), packet)

def LearnRandomSkill(self, bySlot) -> None:
    app = g_pApp
    resultcode = GAME_SUCCESS

    if bySlot < DBO_MASCOT_MAX_SKILL_COUNT:
        skillTblidx = INVALID_TBLIDX
        list vSkills

        if g_pTableContainer.GetSkillTable().GetMascotSkillsVector().size() == 0:
            ERR_LOG(LOG_SYSTEM, "ERROR. NO MASCOT SKILLS FOUND")
            return

        if m_mascotData.skillTblidx[bySlot] != INVALID_TBLIDX:
            resultcode = GAME_SKILL_NO_EMPTY_SKILL_SLOT
        elif bySlot > m_mascotData.byItemRank:
            resultcode = GAME_SKILL_NO_EMPTY_SKILL_SLOT

        #remove already learned skills from vector
        for d in :vector<sSKILL_TBLDAT*>.iterator it = g_pTableContainer.GetSkillTable().GetMascotSkillsVectorBegin(); it != g_pTableContainer.GetSkillTable().GetMascotSkillsVectorEnd(); it += 1:
            skill = *it
            if skill:
                bFound = False

                for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
                    if m_mascotData.skillTblidx[i] == INVALID_TBLIDX:
                        continue

                    if g_pTableContainer.GetSkillTable().FindBasicSkillTblidx(m_mascotData.skillTblidx[i]) == skill.tblidx:
                        bFound = True
                        continue

                if bFound == False:
                    vSkills.push_back(skill)

        #	printf("LearnRandomSkill: g_pTableContainer->GetSkillTable()->GetMascotSkillsVector().size() %u \n", g_pTableContainer->GetSkillTable()->GetMascotSkillsVector().size());
        #	printf("LearnRandomSkill: vSkills.size() = %u \n", vSkills.size());

        if resultcode == GAME_SUCCESS:
            if vSkills.size() > 0:
                skillTblidx = vSkills[RandomRange(0, vSkills.size() - 1)].tblidx  #get random skill from vector
                m_mascotData.skillTblidx[bySlot] = skillTblidx

                CNtlPacket packetQry(len(sGQ_MASCOT_SKILL_ADD_REQ))
                resQry = packetQry.GetPacketData()
                resQry.wOpCode = GQ_MASCOT_SKILL_ADD_REQ
                resQry.charId = m_pOwner.GetCharID()
                resQry.slotId = bySlot
                resQry.skillTblidx = skillTblidx
                resQry.byMascotIndex = m_mascotData.byIndex
                packetQry.SetPacketLen(len(sGQ_MASCOT_SKILL_ADD_REQ))
                app.SendTo(app.GetQueryServerSession(), packetQry)
            else:
                resultcode = GAME_SKILL_NOT_FOUND


        CNtlPacket packet(len(sGU_MASCOT_SKILL_ADD_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_MASCOT_SKILL_ADD_RES
        res.bySlot = bySlot
        res.wResultCode = resultcode
        res.skillTblidx = skillTblidx
        res.byMascotIndex = m_mascotData.byIndex
        packet.SetPacketLen(len(sGU_MASCOT_SKILL_ADD_RES))
        app.Send(m_pOwner.GetClientSessionID(), packet)
    else:
        ERR_LOG(LOG_SYSTEM, "Player %u hacker. skill slot %u does not exist \n", m_pOwner.GetCharID(), bySlot)

def UpdateSkill(self, bySlot, byItemPlace, byItemPos) -> None:
    resultcode = GAME_SUCCESS

    if bySlot < DBO_MASCOT_MAX_SKILL_COUNT:
        if IsInvenContainer(byItemPlace):
            item = m_pOwner.GetPlayerItemContainer().GetItem(byItemPlace, byItemPos)
            if item and item.IsLocked() == False:
                skillTblidx = INVALID_TBLIDX

                if m_mascotData.skillTblidx[bySlot] == INVALID_TBLIDX:
                    resultcode = GAME_SKILL_NOT_EXISTING_SKILL
                else:
                    list vSkills

                    if g_pTableContainer.GetSkillTable().GetMascotSkillsVector().size() == 0:
                        ERR_LOG(LOG_SYSTEM, "ERROR. NO MASCOT SKILLS FOUND")
                        resultcode = GAME_SKILL_NOT_FOUND
                    else:
                        #remove already learned skills from vector
                        for d in :vector<sSKILL_TBLDAT*>.iterator it = g_pTableContainer.GetSkillTable().GetMascotSkillsVectorBegin(); it != g_pTableContainer.GetSkillTable().GetMascotSkillsVectorEnd(); it += 1:
                            skill = *it
                            if skill:
                                bFound = False

                                for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
                                    if m_mascotData.skillTblidx[i] == INVALID_TBLIDX:
                                        continue

                                    if g_pTableContainer.GetSkillTable().FindBasicSkillTblidx(m_mascotData.skillTblidx[i]) == skill.tblidx:
                                        bFound = True
                                        continue

                                if bFound == False:
                                    vSkills.push_back(skill)

                        #	printf("UpdateSkill: g_pTableContainer->GetSkillTable()->GetMascotSkillsVector().size() %u \n", g_pTableContainer->GetSkillTable()->GetMascotSkillsVector().size());
                        #	printf("UpdateSkill: vSkills.size() = %u \n", vSkills.size());

                        if resultcode == GAME_SUCCESS:
                            if vSkills.size() > 0:
                                skillTblidx = vSkills[RandomRange(0, vSkills.size() - 1)].tblidx  #get random skill from vector
                            else:
                                resultcode = GAME_SKILL_NOT_FOUND

                if resultcode == GAME_SUCCESS:
                    app = g_pApp

                    CNtlPacket packetQry(len(sGQ_MASCOT_SKILL_UPDATE_REQ))
                    resQry = packetQry.GetPacketData()
                    resQry.wOpCode = GQ_MASCOT_SKILL_UPDATE_REQ
                    resQry.charId = m_pOwner.GetCharID()
                    resQry.slotId = bySlot
                    resQry.skillTblidx = skillTblidx
                    resQry.byMascotIndex = m_mascotData.byIndex
                    resQry.byItemCount = item.GetCount() - 1
                    resQry.itemId = item.GetItemID()
                    packetQry.SetPacketLen(len(sGQ_MASCOT_SKILL_UPDATE_REQ))
                    app.SendTo(app.GetQueryServerSession(), packetQry)

                    item.SetCount(item.GetCount() - 1, False, False)
                    m_mascotData.skillTblidx[bySlot] = skillTblidx
                    ResetSkillCooldown(bySlot)  #reset old skill cooldown

                CNtlPacket packet(len(sGU_MASCOT_SKILL_UPDATE_RES))
                res = packet.GetPacketData()
                res.wOpCode = GU_MASCOT_SKILL_UPDATE_RES
                res.bySlot = bySlot
                res.wResultCode = resultcode
                res.skillTblidx = skillTblidx
                res.byMascotIndex = m_mascotData.byIndex
                packet.SetPacketLen(len(sGU_MASCOT_SKILL_UPDATE_RES))
                g_pApp.Send(m_pOwner.GetClientSessionID(), packet)
            else:
                ERR_LOG(LOG_SYSTEM, "Player %u hacker. Item not found \n", m_pOwner.GetCharID())
    else:
        ERR_LOG(LOG_SYSTEM, "Player %u hacker. skill slot %u does not exist \n", m_pOwner.GetCharID(), bySlot)

def UpgradeSkill(self, bySlot, byItemPlace, byItemPos) -> None:
    app = g_pApp
    resultcode = GAME_SUCCESS

    if bySlot < DBO_MASCOT_MAX_SKILL_COUNT:
        if IsInvenContainer(byItemPlace):
            item = m_pOwner.GetPlayerItemContainer().GetItem(byItemPlace, byItemPos)
            if item and item.IsLocked() == False:
                skillTblidx = INVALID_TBLIDX

                if m_mascotData.skillTblidx[bySlot] == INVALID_TBLIDX:
                    resultcode = GAME_SKILL_NOT_EXISTING_SKILL
                else:
                    pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(m_mascotData.skillTblidx[bySlot])
                    if pSkillTbldat:
                        skillTblidx = pSkillTbldat.dwNextSkillTblidx
                        if skillTblidx == INVALID_TBLIDX:
                            resultcode = GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN
                    else:
                        resultcode = GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN

                #	printf("UpgradeSkill res %u %u %u \n", resultcode, skillTblidx, m_mascotData.skillTblidx[bySlot]);

                if resultcode == GAME_SUCCESS:
                    CNtlPacket packetQry(len(sGQ_MASCOT_SKILL_UPGRADE_REQ))
                    resQry = packetQry.GetPacketData()
                    resQry.wOpCode = GQ_MASCOT_SKILL_UPGRADE_REQ
                    resQry.charId = m_pOwner.GetCharID()
                    resQry.slotId = bySlot
                    resQry.skillTblidx = skillTblidx
                    resQry.byMascotIndex = m_mascotData.byIndex
                    resQry.byItemPlace = byItemPlace
                    resQry.byItemPos = byItemPos
                    resQry.itemID = item.GetItemID()
                    packetQry.SetPacketLen(len(sGQ_MASCOT_SKILL_UPGRADE_REQ))
                    app.SendTo(app.GetQueryServerSession(), packetQry)

                    item.SetCount(item.GetCount() - 1, False, False)
                    m_mascotData.skillTblidx[bySlot] = skillTblidx

                CNtlPacket packet(len(sGU_MASCOT_SKILL_UPGRADE_RES))
                res = packet.GetPacketData()
                res.wOpCode = GU_MASCOT_SKILL_UPGRADE_RES
                res.bySlot = bySlot
                res.wResultCode = resultcode
                res.skillTblidx = skillTblidx
                res.byMascotIndex = m_mascotData.byIndex
                packet.SetPacketLen(len(sGU_MASCOT_SKILL_UPGRADE_RES))
                g_pApp.Send(m_pOwner.GetClientSessionID(), packet)
            else:
                ERR_LOG(LOG_SYSTEM, "Player %u hacker. Item not found \n", m_pOwner.GetCharID())
    else:
        ERR_LOG(LOG_SYSTEM, "Player %u hacker. skill slot %u does not exist \n", m_pOwner.GetCharID(), bySlot)

def GetDashEpReduceSkill(self) -> "TBLIDX":
    for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
        if m_mascotData.skillTblidx[i] >= 314061 and m_mascotData.skillTblidx[i] <= 314063:
            return m_mascotData.skillTblidx[i]

    return INVALID_TBLIDX

def LevelUp(self) -> None:
    pet_tbldat = g_pTableContainer.GetMascotStatusTable().FindData(pet_tbldat.nextMascotTblidx)
    mascotGradeTbldat = g_pTableContainer.GetMascotGradeTable().FindData(pet_tbldat.byRank)

    m_mascotData.byItemRank = pet_tbldat.byRank
    m_mascotData.dwCurExp = 0
    m_mascotData.itemTblidx = pet_tbldat.tblidx
    m_mascotData.tblidx = pet_tbldat.tblidx
    m_mascotData.dwMaxVP += RandomRange(pet_tbldat.wVpUpMin, pet_tbldat.wVpUpMax)


def UpdateVP(self, dwVP) -> "WORD":
    if IsVpFull():
        return MASCOT_SP_IS_FULL

    dwNewVP = m_mascotData.dwCurVP + dwVP

    if dwNewVP > m_mascotData.dwMaxVP:
        dwNewVP = m_mascotData.dwMaxVP

    m_mascotData.dwCurVP = dwNewVP

    CNtlPacket packet(len(sGU_MASCOT_CHANGE_VP))
    res = packet.GetPacketData()
    res.wOpCode = GU_MASCOT_CHANGE_VP
    res.dwCurVP = m_mascotData.dwCurVP
    packet.SetPacketLen(len(sGU_MASCOT_CHANGE_VP))
    g_pApp.Send(m_pOwner.GetClientSessionID(), packet)

    return GAME_SUCCESS

def ConsiderVPLow(self, fLowVPFactor) -> "bool":
    return GetCurVP() <= GetMaxVP() * fLowVPFactor / 100.0
