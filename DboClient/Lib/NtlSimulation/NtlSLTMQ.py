# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLTMQ.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLTMQ.cpp` (251 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)

# share
from TimeQuestTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from ntlCameraController import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlTMQ::Create")

    NtlSLCommunityAgent.Create(COMMUNITY_AGENT_PARTY)

    ClearBoardInfo()
    ClearRunningInfo()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlTMQ::Destroy")

    ClearBoardInfo()
    ClearRunningInfo()

    NTL_RETURNVOID()

def ClearBoardInfo(self) -> "VOID":
    m_WaitInfo.pTMQTable = None
    m_WaitInfo.fRemainTime = 0.
    m_WaitInfo.bTeleport = False
    m_WaitInfo.hNPCHandle = INVALID_SERIAL_ID

def ClearRunningInfo(self) -> "VOID":
    m_RunningInfo.pTMQTable = None
    m_RunningInfo.eTimeQuestMode = INVALID_TIMEQUEST_MODE
    m_RunningInfo.byDifficultyFlag = INVALID_TIMEQUEST_DIFFICULTY

    m_RunningInfo.byStage = (dINVALID_STAGE)
    m_RunningInfo.fLimitedTime = 0.
    m_RunningInfo.bUpdateTime = False

    m_RunningInfo.fLastDayRecord = 0.
    m_RunningInfo.uiClearTime = 0
    m_RunningInfo.uiBonusTime = 0
    m_RunningInfo.bDayRecord = False
    m_RunningInfo.bBestRecord = False

    Clear()

def Update(self, fElapsed) -> "VOID":
    if m_WaitInfo.fRemainTime > 0.:
        m_WaitInfo.fRemainTime -= fElapsed

        if m_WaitInfo.fRemainTime < 0.:
            m_WaitInfo.fRemainTime = 0.

    if m_RunningInfo.fLimitedTime > 0. and m_RunningInfo.bUpdateTime:
        m_RunningInfo.fLimitedTime -= fElapsed

        if m_RunningInfo.fLimitedTime < 0.:
            m_RunningInfo.fLimitedTime = 0.

def GetNearDifficult(self, tmqTblidx) -> "RwUInt8":
    pTIMEQUEST_TBLDAT = sTIMEQUEST_TBLDAT( API_GetTableContainer().GetTimeQuestTable().FindData(tmqTblidx) )
    if not pTIMEQUEST_TBLDAT:
        DBO_FAIL("Not exist tmq table of index : " << tmqTblidx)
        return INVALID_TIMEQUEST_DIFFICULTY

    pDATASET_EASY = &pTIMEQUEST_TBLDAT.sTimeQuestDataset[TIMEQUEST_DIFFICULTY_EASY]
    pDATASET_NORMAL = &pTIMEQUEST_TBLDAT.sTimeQuestDataset[TIMEQUEST_DIFFICULTY_NORMAL]
    pDATASET_HARD = &pTIMEQUEST_TBLDAT.sTimeQuestDataset[TIMEQUEST_DIFFICULTY_HARD]
    @dataclass  # was a struct
    class sLeastLevel:
        self.byLeasyLevel: "RwUInt8" = None
        self.byDifficult: "RwUInt8" = None
    dict mapDifficult

    mapDifficult[pDATASET_EASY.byMinMemberLevel] = TIMEQUEST_DIFFICULTY_EASY
    mapDifficult[pDATASET_EASY.byMaxMemberLevel] = TIMEQUEST_DIFFICULTY_EASY
    mapDifficult[pDATASET_NORMAL.byMinMemberLevel] = TIMEQUEST_DIFFICULTY_NORMAL
    mapDifficult[pDATASET_NORMAL.byMaxMemberLevel] = TIMEQUEST_DIFFICULTY_NORMAL
    mapDifficult[pDATASET_HARD.byMinMemberLevel] = TIMEQUEST_DIFFICULTY_HARD
    mapDifficult[pDATASET_HARD.byMaxMemberLevel] = TIMEQUEST_DIFFICULTY_HARD

    byLevelGap: "RwUInt8" = None
    leastDifficult: "sLeastLevel" = None
    pAvatarAttr = CNtlSobAvatarAttr(GetNtlSLGlobal().GetSobAvatar().GetSobAttr())
    byAvatarLevel = pAvatarAttr.GetLevel()
    dict.iterator it = mapDifficult.begin()

    leastDifficult.byLeasyLevel = 255
    leastDifficult.byDifficult = INVALID_TIMEQUEST_DIFFICULTY

    while True:  # was: for(; it != mapDifficult.end() ; ++it)  TODO(snake): figure out what this loop does
        byLevelGap = ( abs(it.first - byAvatarLevel) )
        if byLevelGap < leastDifficult.byLeasyLevel:
            leastDifficult.byLeasyLevel = byLevelGap
            leastDifficult.byDifficult = it.second

    return leastDifficult.byDifficult

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CNtlTMQ::HandleEvents")

    if pMsg.Id == g_EventTMQ:
        pEvent = SNtlEventTMQ( pMsg.pData )

        match pEvent.uiEventType:
            case TET_REWARD:
                CNtlSLEventGenerator.SLTMQNotify(TET_REWARD, pEvent.uiValue)
                break
            case TBT_COUNTDOWN:
                m_RunningInfo.bUpdateTime = pEvent.uiValue
                CNtlSLEventGenerator.SLTMQNotify(TBT_COUNTDOWN, pEvent.uiValue)
                break
            case TET_COUPON_COUNT:
                CNtlSLEventGenerator.SLTMQNotify(TET_COUPON_COUNT, pEvent.uiValue)
                break
            case TET_TMQ_POINT:
                CNtlSLEventGenerator.SLTMQNotify(TET_TMQ_POINT, pEvent.uiValue)
                break
            case TET_GAME_TIME:
                CNtlSLEventGenerator.SLTMQNotify(TET_GAME_TIME, pEvent.uiValue)
                break
            case TET_CLEAR_TIME:
                m_RunningInfo.uiClearTime = pEvent.uiValue/1000
                break
            case TET_BONUS_TIME:
                m_RunningInfo.uiBonusTime = pEvent.uiValue/1000
                break
            case TET_DAY_RECORD:
                m_RunningInfo.bDayRecord = pEvent.uiValue
                break
            case TET_IS_BEST_RECORD:
                m_RunningInfo.bBestRecord = pEvent.uiValue
                break
    elif pMsg.Id == g_EventTMQCleintState:
        pEvent = SNtlEventTMQServerState( pMsg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TIME_MACHINE:
            NTL_RETURNVOID()

        if pEvent.uiState == WORLD_STATE_TMQ_WAIT or pEvent.uiState == WORLD_STATE_TMQ_TERRAIN_READY:
            rGameRuleInfo = GetNtlSLGlobal().GetAvatarInfo().sWorldInfo.sRuleInfo

            if GAMERULE_TIMEQUEST != rGameRuleInfo.byRuleType:
                DBO_FAIL("wrong world rule type : " << rGameRuleInfo.byRuleType)
                NTL_RETURNVOID()

            rTimeQuestRuleInfo = rGameRuleInfo.sTimeQuestRuleInfo

            m_RunningInfo.pTMQTable = sTIMEQUEST_TBLDAT( API_GetTableContainer().GetTimeQuestTable().FindData(rTimeQuestRuleInfo.timeQuestTblidx) )
            m_RunningInfo.eTimeQuestMode = rTimeQuestRuleInfo.byTimeQuestMode
            m_RunningInfo.byDifficultyFlag = rTimeQuestRuleInfo.byDifficulty
            m_RunningInfo.fLastDayRecord = 0.  # (RwReal)rTimeQuestRuleInfo.dwDayRecord / 1000.f;//밀리세컨드 단위로 온다 //by daneos
            m_RunningInfo.fLimitedTime = 0.  # (RwReal)rTimeQuestRuleInfo.dwLimitTime; //by daneos
            m_RunningInfo.bUpdateTime = rTimeQuestRuleInfo.bCountDown

            # 서버쪽에서 기록이 매일 갱신된다
            #by daneos
            #if( rTimeQuestRuleInfo.dwDayRecord == INVALID_SERIAL_ID )
            #	m_RunningInfo.fLastDayRecord = 0.f;

            SetAgentType(NONE_COMMUNITY_AGENT)
    elif pMsg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( pMsg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TIME_MACHINE:
            NTL_RETURNVOID()

        if pEvent.uiState != WORLD_STATE_EXIT:
            NTL_RETURNVOID()

        ClearRunningInfo()

    NTL_RETURNVOID()
