# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUTMQ.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUTMQ.cpp` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUTMQ.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		: Time Machine Quest 관련 패킷 핸들
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
from NtlWorldConceptTMQ import *  # noqa: F403 (it is fine)

# dbo
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)

from DirectionLinkTable import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)



def PacketHandler_GUTimeQuest_Enter_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_TIMEQUEST_ENTER_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TIMEQUEST_ENTER_RES"), True)
        return

    # Event
    CNtlSLEventGenerator.SLTMQEnterRes()

def PacketHandler_GUTimeQuest_EnterDirection_Nfy(pPacket) -> None:
    pResult = pPacket

    # play direction
    pTIMEQUEST_TBLDAT = sTIMEQUEST_TBLDAT(API_GetTableContainer().GetTimeQuestTable().FindData(pResult.tmqTblidx))
    if pTIMEQUEST_TBLDAT == None:
        return

    pLinkTbl = API_GetTableContainer().GetDirectionLinkTable()
    if pLinkTbl == None:
        return

    pLinkTblData = sDIRECTION_LINK_TBLDAT(pLinkTbl.FindData(pTIMEQUEST_TBLDAT.startCharacterDirection))
    if pLinkTblData == None:
        return

    DBO_WARNING_MESSAGE("pTIMEQUEST_TBLDAT->startCharacterDirection: " << pTIMEQUEST_TBLDAT.startCharacterDirection)
    DBO_WARNING_MESSAGE("pLinkTblData->szNote: " << pLinkTblData.szNote)

    strFunc = pLinkTblData.szFunctionName
    strFunc += "()"
    DBO_WARNING_MESSAGE("FUNC: " << strFunc.c_str())
    pLuaState = GetLuaState()
    pLuaState.RunString(strFunc.c_str())

def PacketHandler_GUTimeQuest_Start_Nfy(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TIMEQUEST_START_NFY"), True)
        return

def PacketHandler_GUTimeQuest_Start_Exception_Nfy(pPacket) -> None:
    pResult = pPacket

    GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TIMEQUEST_START_EXCEPTION_NFY"), True)

def PacketHandler_GUTimeQuest_Leave_Nfy(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode == GAME_SUCCESS:
        return

    if pResult.handle == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TIMEQUEST_LEAVE_NFY"), True)
    else:
        pTMQ = GetNtlSLGlobal().GetSobAvatar().GetTMQ()
        NTL_ASSERT(pTMQ.GetTMQMode() == GAMERULE_TIMEQUEST, "PacketHandler_GUTimeQuest_Leave_Nfy, wrong world rule type : " << pTMQ.GetTMQMode())
        pSM_Member = sPartyMember( pTMQ.GetMemberbyKey(pResult.handle) )
        NTL_ASSERT(pSM_Member, "PacketHandler_GUTimeQuest_Leave_Nfy, not exist member of handle : " << pResult.handle)

        if pSM_Member:
            GetAlarmManager().FormattedAlarmMessage("DST_TMQ_BALLOON_LEAVE_MEMVER", False, None, pSM_Member.wszMemberName)

def PacketHandler_GUTimeQuest_Reward_Nfy(pPacket) -> None:
    pResult = pPacket

    # TMQ 정보 갱신
    CNtlSLEventGenerator.SLTMQEvent(TET_DAY_RECORD, INVALID_SERIAL_ID, pResult.bIsDayRecord)
    CNtlSLEventGenerator.SLTMQEvent(TET_IS_BEST_RECORD, INVALID_SERIAL_ID, pResult.bIsBestRecord)

    CNtlSLEventGenerator.SLTMQNotify(TET_TIME_UNTIL_TELEPORT_TO_MAINWORLD, pResult.dwWaitTime)

    # 트리거 실행
    match pResult.byTriggerType:
        case TS_TYPE_QUEST_CS:
            pQuestAgency = GetNtlSLGlobal().GetSobAvatar().GetQuestAgency()
            if pQuestAgency:
                pQuestAgency.GU_TS_Update_Event_Nfy( pResult.teid )
        break

        case TS_TYPE_PC_TRIGGER_CS:
            pTriggerAgency = GetNtlSLGlobal().GetSobAvatar().GetPCTriggerAgency()
            if pTriggerAgency:
                pTriggerAgency.GU_TS_Update_Event_Nfy( pResult.teid )
        break

        case _:
            NTL_ASSERTFAIL( "Not supported trigger type" )

def PacketHandler_GUTimeQuest_Infomation_Nfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.SLTMQNotify(TET_INFOMATION_NFY, pResult.byInfoType)

def PacketHandler_GUTimeQuest_Countdown_Nfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.SLTMQEvent(TBT_COUNTDOWN, INVALID_SERIAL_ID, pResult.bCountDown)

def PacketHandler_GUTimeQuest_GameState(pPacket) -> None:
    pResult = pPacket

    pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
    NTL_ASSERT(pWorldConcept, "PacketHandler_GUTimeQuest_GameState, Wrong first grade world concept")

    if pWorldConcept.GetConceptType() == WORLD_PLAY_TIME_MACHINE:
        pTMQ = GetNtlSLGlobal().GetSobAvatar().GetTMQ()
        pTMQConcept = CNtlWorldConceptTMQ(pWorldConcept)

        pTMQ.SetStage(pResult.sTimeQuestState.sTimeQuestStage.byStageNumber)
        pTMQConcept.SetTMQState(pResult.sTimeQuestState.byGameState)
    elif pWorldConcept.GetConceptType() == WORLD_PLAY_TUTORIAL:
        pTutorialConcept = CNtlWorldConceptTutorial(pWorldConcept)

        pTutorialConcept.SetTMQState(pResult.sTimeQuestState.byGameState)
    else:
        NTL_ASSERT(False, "PacketHandler_GUTimeQuest_GameState, wrong world concept : " << pWorldConcept.GetConceptType())

def PacketHandler_GUTimeQuest_CouponCount(pPacket) -> None:
    # TMQ 쿠폰 정보
    pResult = pPacket

    CNtlSLEventGenerator.SLTMQEvent(TET_COUPON_COUNT, INVALID_SERIAL_ID, pResult.byCouponCount)

def PacketHandler_GUTimeQuest_TMQPoint(pPacket) -> None:
    # TMQ 포인트
    pResult = pPacket

    CNtlSLEventGenerator.SLTMQEvent(TET_TMQ_POINT, INVALID_SERIAL_ID, pResult.wTmqPoint)

def PacketHandler_GUTimeQuest_GameTime(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.SLTMQEvent(TET_GAME_TIME, INVALID_SERIAL_ID, pResult.dwBonusTime)
