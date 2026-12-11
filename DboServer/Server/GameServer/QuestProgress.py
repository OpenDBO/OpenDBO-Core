# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/QuestProgress.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/QuestProgress.cpp` (325 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CPlayer.h_..Quest.h__QuestProgress import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from TriggerManager import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)


def __init__(self, pOwner):
    Init()

    m_pOwner = pOwner

def __init__(self, pOwner, tId, tcId, bySlot):
    Init()

    m_pOwner = pOwner

    m_QuestProgressInfo.bySlotId = bySlot
    m_QuestProgressInfo.tId = tId
    m_QuestProgressInfo.uData.sQInfoV0.tgExcCGroup = NTL_TS_MAIN_GROUP_ID
    m_QuestProgressInfo.uData.sQInfoV0.tcQuestInfo = tcId
    m_QuestProgressInfo.uData.sQInfoV0.taQuestInfo = START_CONTAINER_ID
    m_QuestProgressInfo.uData.sQInfoV0.sMainTSP.tcCurId = tcId
    m_QuestProgressInfo.uData.sQInfoV0.sMainTSP.tcPreId = START_CONTAINER_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this




#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def Init(self) -> None:
    for i in range(0, sSTOC_EVT_DB_DATA.eSTOC_EVT_DB_DATA_USER_DATA_MAX):
        m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = 0

    for i in range(0, sEXCEPT_TIMER_SLOT.eTIMER_SLOT_MAX):
        m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].taId = NTL_TS_TA_ID_INVALID
        m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].taId = NTL_TS_TC_ID_INVALID
        m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].uiRemainTime = 0

    memset(m_pQuestTimer, None, len(m_pQuestTimer))

    m_bFailOnDeath = False
    m_bFailOnPlayerLogout = False
    m_dwWpsScript = INVALID_DWORD


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def TickProcess(self, dwTickDiff) -> None:
    if not IsInProgressState():  #only process timer if quest is still active !
        return

    for i in range(0, sEXCEPT_TIMER_SLOT.eTIMER_SLOT_MAX):
        if m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].tcId != NTL_TS_TC_ID_INVALID:
            m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].uiRemainTime = UnsignedSafeDecrease<DWORD>(m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].uiRemainTime, dwTickDiff)

            if m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].uiRemainTime == 0:
                if GetFailOnDeath() == False:  #do not end quest if fail on death is true. This timer is only used so player has to survive X seconds.
                    pTimer = GetTimer(i)
                    if pTimer:
                        #reset time because some quests have to run group for checks etc
                        m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].uiRemainTime = pTimer.GetTime()

                        #run group from timer
                        RunGroup(pTimer.GetTGId())
                    else:
                        pass  # TODO(snake): port the rest of this
                        #	ERR_LOG(LOG_QUEST, "Char %u Could not find CDboTSActETimerS. Quest %u, Timer pos %u, Timer Container ID %u", m_pOwner->GetCharID(), m_QuestProgressInfo.tId, i, m_QuestProgressInfo.uData.sQInfoV0.sETSlot.asExceptTimer[i].tcId);
                        #TODO: Find out !!! Quest 53, timer pos 0, container id = 2


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def IsInProgressState(self) -> "bool":
    return m_QuestProgressInfo.uData.sQInfoV0.wQState == 0
    or m_QuestProgressInfo.uData.sQInfoV0.wQState == eTS_SVR_STATE_ESCORT
    or m_QuestProgressInfo.uData.sQInfoV0.wQState == eTS_SVR_STATE_SVR_EVT_WORLD_RANGE
    or m_QuestProgressInfo.uData.sQInfoV0.wQState == eTS_SVR_STATE_WPS_MODE


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def UpdateQuestObjectItem(self, ItemTblidx, byCount) -> "WORD":
    pTrig = g_pTriggerManager.FindQuestFromTS(m_QuestProgressInfo.tId)
    if pTrig:
        pAct = pTrig.GetGroup(m_QuestProgressInfo.uData.sQInfoV0.tgExcCGroup).GetChildCont(m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId)  #check if create item by stoc event
        if pAct:
            pEntity = pAct.FindChildEntity(m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.taId)
            if pEntity:
                pEvt = pEntity
                evtdata = pEvt.GetEvtData()

                for i in range(0, evtdata.MAX_OBJECT_ITEM):
                    if evtdata.sObjectItemCnt[i].uiItemIdx == ItemTblidx:
                        if m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] >= evtdata.sObjectItemCnt[i].nItemCnt:
                            return GAME_TS_WARNING_ALREADY_VISITED

                        m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] += byCount

                        byCreateCnt = byCount

                        if m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] > evtdata.sObjectItemCnt[i].nItemCnt:
                            byCreateCnt = m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] - evtdata.sObjectItemCnt[i].nItemCnt

                            m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = evtdata.sObjectItemCnt[i].nItemCnt

                        if m_pOwner.GetQuests().CreateQuestItem(ItemTblidx, byCreateCnt):
                            CNtlPacket packet(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                            res = packet.GetPacketData()
                            res.wOpCode = GU_QUEST_SVREVT_UPDATE_NFY
                            res.taId = m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.taId
                            res.tcId = m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId
                            res.tId = m_QuestProgressInfo.tId
                            res.bySlot = i
                            res.bySvrEvtType = eSTOC_EVT_DATA_TYPE_OBJECT_ITEM
                            res.uEvtData.sObjectItemCnt.nCurItemCnt = m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i]
                            packet.SetPacketLen(len(sGU_QUEST_SVREVT_UPDATE_NFY))
                            m_pOwner.SendPacket(packet)

                            return RESULT_SUCCESS
                        else:
                            m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i] = UnsignedSafeDecrease<UINT32>(m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.m_aUserData[i], byCreateCnt)
                            return GAME_TS_WARNING_QUEST_INVENTORY_IS_FULL
        elif m_QuestProgressInfo.uData.sQInfoV0.sSToCEvtData.tcId == NTL_TS_TC_ID_INVALID:  #If we dont create item by stoc event
            if m_pOwner.GetQuests().CreateQuestItem(ItemTblidx, byCount):
                return RESULT_SUCCESS
            else:
                return GAME_TS_WARNING_QUEST_INVENTORY_IS_FULL

    return RESULT_FAIL


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def OnPlayerDied(self) -> None:
    if GetFailOnDeath():
        if not m_QuestProgressInfo.uData.sQInfoV0.wQState:
            m_QuestProgressInfo.uData.sQInfoV0.wQState = eTS_SVR_STATE_FAILED

            CNtlPacket packet(len(sGU_TS_UPDATE_STATE))
            res = packet.GetPacketData()
            res.wOpCode = GU_TS_UPDATE_STATE
            res.tId = m_QuestProgressInfo.tId
            res.byTsType = TS_TYPE_QUEST_CS
            res.byType = eTSSTATE_TYPE_ADD
            res.wTSState = eTS_SVR_STATE_FAILED
            packet.SetPacketLen(len(sGU_TS_UPDATE_STATE))
            m_pOwner.SendPacket(packet)

def OnWpsFailed(self) -> None:
    if m_QuestProgressInfo.uData.sQInfoV0.wQState != eTS_SVR_STATE_FAILED:
        m_QuestProgressInfo.uData.sQInfoV0.wQState = eTS_SVR_STATE_FAILED

        CNtlPacket packet(len(sGU_TS_UPDATE_STATE))
        res = packet.GetPacketData()
        res.wOpCode = GU_TS_UPDATE_STATE
        res.tId = m_QuestProgressInfo.tId
        res.byTsType = TS_TYPE_QUEST_CS
        res.byType = eTSSTATE_TYPE_ADD
        res.wTSState = eTS_SVR_STATE_FAILED
        packet.SetPacketLen(len(sGU_TS_UPDATE_STATE))
        m_pOwner.SendPacket(packet)

        SetWpsScriptID(INVALID_DWORD)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RunGroup(self, gId) -> None:
    pTrig = g_pTriggerManager.FindQuestFromTS(m_QuestProgressInfo.tId)
    if pTrig:
        group = pTrig.GetGroup(gId)
        if group == None:
            return

        tcId = START_CONTAINER_ID

        for x in range(0, group.GetNumOfChildCont()):
            pCurCont = group.GetChildCont(tcId)
            if pCurCont:
                match pCurCont.GetEntityType():
                    case DBO_CONT_TYPE_ID_CONT_GCOND:
                        pCond = pCurCont
                        tcId = pCond.GetYesLinkID()

                        for i in range(0, pCond.GetNumOfChildEntity()):
                            if m_pOwner.GetQuests().ProgressTsEntity(pCond.GetChildEntity(i), m_QuestProgressInfo.tId, self):
                                tcId = pCond.GetNoLinkID()
                                break
                    break

                    case DBO_CONT_TYPE_ID_CONT_START:
                        pStart = pCurCont

                        tcId = pStart.GetYesLinkID()

                        for i in range(0, pStart.GetNumOfChildEntity()):
                            if m_pOwner.GetQuests().ProgressTsEntity(pStart.GetChildEntity(i), m_QuestProgressInfo.tId, self):
                                tcId = pStart.GetNoLinkID()
                                break
                    break

                    case DBO_CONT_TYPE_ID_CONT_GACT:
                        pAct = pCurCont

                        tcId = pAct.GetNextLinkID()

                        for i in range(0, pAct.GetNumOfChildEntity()):
                            m_pOwner.GetQuests().ProgressTsEntity(pAct.GetChildEntity(i), m_QuestProgressInfo.tId, self)
                    break

                    case DBO_CONT_TYPE_ID_CONT_END:
                        pEnd = pCurCont

                        #	printf("CQuestProgress::RunGroup(%u): end type %u, tcId %u \n", gId, pEnd->GetEndType(), tcId);
                    break

                    case _:
                        ERR_LOG(LOG_USER, "PLAYER %u PROCESS QUEST %u container id %u group %u FAILED. Cant find pCurCont->GetEntityType() %s", m_pOwner.GetCharID(), m_QuestProgressInfo.tId, tcId, group.GetID(), pCurCont.GetClassName())
                    break
            else:
                if tcId != NTL_TS_TC_ID_INVALID:
                    ERR_LOG(LOG_USER, "Container not found. quest id %d group id %d container id %d player %u", m_QuestProgressInfo.tId, gId, tcId, m_pOwner.GetCharID())

                break
