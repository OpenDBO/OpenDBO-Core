# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BudokaiManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BudokaiManager.cpp` (7308 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from BudokaiManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)


@dataclass  # was a struct
class sprelim_sorting:
    def __operator___(self, a, b) -> "bool":
        return (a.second.fPoint > b.second.fPoint)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def StartSoloAdultBudokai(self) -> None:
    app = g_pApp
    m_bAdultBudokaiBegan = True

    CreateBudokai(BUDOKAI_TYPE_ADULT, BUDOKAI_MATCH_TYPE_INDIVIDIAUL, app.GetTime(), m_pTableInfo)

def StartSoloJuniorBudokai(self) -> None:
    app = g_pApp
    m_bJuniorBudokaiBegan = True

    CreateBudokai(BUDOKAI_TYPE_JUNIOR, BUDOKAI_MATCH_TYPE_INDIVIDIAUL, app.GetTime(), m_pTableInfo)

def StartPartyAdultBudokai(self) -> None:
    app = g_pApp
    m_bPartyAdultBudokaiBegan = True

    CreateBudokai(BUDOKAI_TYPE_ADULT, BUDOKAI_MATCH_TYPE_TEAM, app.GetTime(), m_pTableInfo)

def StartPartyJuniorBudokai(self) -> None:
    app = g_pApp
    m_bPartyJuniorBudokaiBegan = True

    CreateBudokai(BUDOKAI_TYPE_JUNIOR, BUDOKAI_MATCH_TYPE_TEAM, app.GetTime(), m_pTableInfo)


def __del__(self):
    app = g_pApp

    if m_pWorld:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Destroy Prelim-World ID %u \n", m_pWorld.GetID())
        app.GetGameMain().GetWorldManager().DestroyWorld(m_pWorld)


def __del__(self):
    app = g_pApp

    if m_pWorld:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Destroy Tournament-World ID %u \n", m_pWorld.GetID())
        app.GetGameMain().GetWorldManager().DestroyWorld(m_pWorld)


def Init(self) -> None:
    app = g_pApp

    curTime = app.GetTime()

    m_dwTick = 0

    m_bAdultBudokaiBegan = False
    m_bJuniorBudokaiBegan = False
    m_bPartyAdultBudokaiBegan = False
    m_bPartyJuniorBudokaiBegan = False

    memset(m_stateInfo, None, len(m_stateInfo))

    m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState = INVALID_BUDOKAI_MATCHSTATE
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmNextStepTime = 0
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmRemainTime = 0
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState = INVALID_BUDOKAI_MATCHSTATE
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].tmNextStepTime = 0
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].tmRemainTime = 0

    m_matchType = INVALID_BUDOKAI_MATCH_TYPE

    m_type = INVALID_BUDOKAI_TYPE

    m_pTableInfo = g_pTableContainer.GetBudokaiTable().GetBudokaiTblInfo()

    # printf("m_pTableInfo->byOpenTerm %u, m_pTableInfo->byOpenDayOfWeek %u, m_pTableInfo->byOpenHour %u, m_pTableInfo->byOpenMinute %u \n",
    # m_pTableInfo->byOpenTerm, m_pTableInfo->byOpenDayOfWeek, m_pTableInfo->byOpenHour, m_pTableInfo->byOpenMinute);
    #
    # printf("m_pTableInfo->byJiniorOpenTerm %u, m_pTableInfo->byJiniorOpenDayOfWeek %u, m_pTableInfo->byJiniorOpenHour %u, m_pTableInfo->byJiniorOpenMinute %u \n", m_pTableInfo->byJiniorOpenTerm, m_pTableInfo->byJiniorOpenDayOfWeek, m_pTableInfo->byJiniorOpenHour, m_pTableInfo->byJiniorOpenMinute);

    m_startAdultBudokaiTime = INVALID_BUDOKAITIME  # CalcBudokaiNextStartTime(curTime, m_pTableInfo->byOpenTerm, m_pTableInfo->byOpenDayOfWeek, m_pTableInfo->byOpenHour, m_pTableInfo->byOpenMinute);
    m_startJuniorBudokaiTime = INVALID_BUDOKAITIME  # CalcBudokaiNextStartTime(curTime, m_pTableInfo->byOpenTerm, m_pTableInfo->byOpenDayOfWeek, m_pTableInfo->byOpenHour, m_pTableInfo->byOpenMinute);
    m_startPartyAdultBudokaiTime = INVALID_BUDOKAITIME  # CalcBudokaiNextStartTime(curTime, m_pTableInfo->byJiniorOpenTerm, m_pTableInfo->byJiniorOpenDayOfWeek, m_pTableInfo->byJiniorOpenHour, m_pTableInfo->byJiniorOpenMinute);
    m_startPartyJuniorBudokaiTime = INVALID_BUDOKAITIME  # CalcBudokaiNextStartTime(curTime, m_pTableInfo->byJiniorOpenTerm, m_pTableInfo->byJiniorOpenDayOfWeek - 1, m_pTableInfo->byJiniorOpenHour, m_pTableInfo->byJiniorOpenMinute);
    #printf("curtime %u, m_startJuniorBudokaiTime %u, m_startPartyAdultBudokaiTime %u, m_startPartyJuniorBudokaiTime %u \n", curTime, m_startJuniorBudokaiTime, m_startPartyAdultBudokaiTime, m_startPartyJuniorBudokaiTime);

    m_byDojoRecommenders = 0
    m_eMatchDepth = INVALID_BUDOKAI_MATCH_DEPTH

def Destroy(self) -> None:
    if m_bAdultBudokaiBegan:
        m_bAdultBudokaiBegan = False

    if m_bJuniorBudokaiBegan:
        m_bJuniorBudokaiBegan = False

    if m_bPartyAdultBudokaiBegan:
        m_bPartyAdultBudokaiBegan = False

    if m_bPartyJuniorBudokaiBegan:
        m_bPartyJuniorBudokaiBegan = False

def RecvInitInfo(self, wSeasonCount, tmDefaultOpenTime) -> None:
    m_stateInfo.wSeasonCount = wSeasonCount
    m_tmDefaultOpenTime = tmDefaultOpenTime

def TickProcess(self, dwTickDiff) -> None:
    app = g_pApp

    curTime = app.GetTime()

    if m_stateInfo.byState != BUDOKAI_STATE_JUNIOR_CLOSE or m_stateInfo.byState != BUDOKAI_STATE_CLOSE:
        m_dwTick += dwTickDiff

        if m_dwTick >= 1000:
            UnsignedSafeDecrease<DWORD>(m_stateInfo.tmRemainTime, 1)
            UnsignedSafeDecrease<DWORD>(m_matchStateInfo[m_matchType].tmRemainTime, 1)

            m_dwTick = 0

    timeStruct = []
    localtime_s(timeStruct, curTime)

    # -- ADULT SOLO BUDOKAI
    if m_bAdultBudokaiBegan == False:
        if (timeStruct.tm_wday == 6 and timeStruct.tm_hour == 18) or (timeStruct.tm_wday == 4 and timeStruct.tm_hour == 23):
            #start adult solo budokai
            m_bAdultBudokaiBegan = True

            CreateBudokai(BUDOKAI_TYPE_ADULT, BUDOKAI_MATCH_TYPE_INDIVIDIAUL, curTime, m_pTableInfo)
    else:
        if TickProcessBudokai(dwTickDiff, curTime) == True:  #if true, then end the budokai
            #end budokai
            ERR_LOG(LOG_GENERAL, "BUDOKAI: End Adult-Solo Budokai")
            m_bAdultBudokaiBegan = False


    # -- JUNIOR SOLO BUDOKAI
    if m_bJuniorBudokaiBegan == False:
        if timeStruct.tm_wday == 2 and timeStruct.tm_hour == 14:  #check if its tuesday 14 o clock
            #start junior solo budokai
            m_bJuniorBudokaiBegan = True

            CreateBudokai(BUDOKAI_TYPE_JUNIOR, BUDOKAI_MATCH_TYPE_INDIVIDIAUL, curTime, m_pTableInfo)
    else:
        if TickProcessBudokai(dwTickDiff, curTime) == True:  #if true, then end the budokai
            #end budokai
            ERR_LOG(LOG_GENERAL, "BUDOKAI: End Junior-Solo Budokai")
            m_bJuniorBudokaiBegan = False

    # -- ADULT PARTY BUDOKAI
    if m_bPartyAdultBudokaiBegan == False:
        if timeStruct.tm_wday == 0 and timeStruct.tm_hour == 13:  #check if its sunday 13 o clock
            #start adult party budokai
            m_bPartyAdultBudokaiBegan = True
            CreateBudokai(BUDOKAI_TYPE_ADULT, BUDOKAI_MATCH_TYPE_TEAM, curTime, m_pTableInfo)
    else:
        if TickProcessBudokai(dwTickDiff, curTime) == True:  #if true, then end the budokai
            #end budokai
            ERR_LOG(LOG_GENERAL, "BUDOKAI: End Adult-Party Budokai")
            m_bPartyAdultBudokaiBegan = False

    # -- JUNIOR PARTY BUDOKAI
    if m_bPartyJuniorBudokaiBegan == False:
        if timeStruct.tm_wday == 5 and timeStruct.tm_hour == 17:  #check if its friday 17 o clock
            #start junior party budokai
            m_bPartyJuniorBudokaiBegan = True
            CreateBudokai(BUDOKAI_TYPE_JUNIOR, BUDOKAI_MATCH_TYPE_TEAM, curTime, m_pTableInfo)
    else:
        if TickProcessBudokai(dwTickDiff, curTime) == True:  #if true, then end the budokai
            #end budokai
            ERR_LOG(LOG_GENERAL, "BUDOKAI: End Junior-Party Budokai")
            m_bPartyJuniorBudokaiBegan = False

def UpdateChannelStateInfo(self, tmDefaultOpenTime, bRankbattleAllow, sStateInfo, aMatchStateInfo) -> None:
    app = g_pApp

    if app.m_config.byChannel == DOJO_CHANNEL_INDEX:
        pass  # TODO(snake): port the rest of this

    else:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Receive Budokai began Info")

        m_tmDefaultOpenTime = tmDefaultOpenTime
        m_bRankbattleAllow = bRankbattleAllow

        memcpy(m_stateInfo, sStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
        memcpy(m_matchStateInfo, aMatchStateInfo, len(m_matchStateInfo))

        m_type = GetBudokaiType(sStateInfo.byState)

        if aMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmNextStepTime == INVALID_BUDOKAITIME:  #only the budokai we started has INVALID_BUDOKAITIME. All others are 0
            m_matchType = BUDOKAI_MATCH_TYPE_INDIVIDIAUL

            if m_type == BUDOKAI_TYPE_JUNIOR:
                m_bJuniorBudokaiBegan = True
            else:
                m_bAdultBudokaiBegan = True
        else:
            m_matchType = BUDOKAI_MATCH_TYPE_TEAM

            if m_type == BUDOKAI_TYPE_JUNIOR:
                m_bPartyJuniorBudokaiBegan = True
            else:
                m_bPartyAdultBudokaiBegan = True

        #send budokai state. It will create an icon
        CNtlPacket packet(len(sGU_BUDOKAI_STATE_INFO_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_BUDOKAI_STATE_INFO_NFY
        res.tmDefaultOpenTime = tmDefaultOpenTime
        res.bRankbattleAllow = bRankbattleAllow
        memcpy(res.sStateInfo, sStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
        memcpy(res.aMatchStateInfo, aMatchStateInfo, len(res.aMatchStateInfo))

        #set these invalid because we just started budokai.. When player login, then we will set these data correctly.
        res.sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
        res.sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
        res.sJoinInfo.byMatchType = INVALID_BUDOKAI_MATCH_TYPE

        packet.SetPacketLen(len(sGU_BUDOKAI_STATE_INFO_NFY))
        g_pObjectManager.SendPacketToAll(packet)


        #send announcement that budokai started
        CNtlPacket packet2(len(sGU_BUDOKAI_PROGRESS_MESSAGE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_BUDOKAI_PROGRESS_MESSAGE_NFY
        res2.byMsgId = BUDOKAI_PROGRESS_MESSAGE_START
        packet2.SetPacketLen(len(sGU_BUDOKAI_PROGRESS_MESSAGE_NFY))
        g_pObjectManager.SendPacketToAll(packet2)

def UpdateChannelState(self, tmDefaultOpenTime, bRankbattleAllow, sStateInfo) -> None:
    app = g_pApp

    # TODO: decide what we do with tmDefaultOpenTime

    if app.m_config.byChannel == DOJO_CHANNEL_INDEX:
        pass  # TODO(snake): port the rest of this

    else:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Receive channel state update. byState = %u, tmNextStepTime = %u, tmRemainTime = %u, wSeasonCount = %u", sStateInfo.byState, sStateInfo.tmNextStepTime, sStateInfo.tmRemainTime, sStateInfo.wSeasonCount)

        m_tmDefaultOpenTime = tmDefaultOpenTime
        m_bRankbattleAllow = bRankbattleAllow
        memcpy(m_stateInfo, sStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))

        CNtlPacket packet(len(sGU_BUDOKAI_UPDATE_STATE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_BUDOKAI_UPDATE_STATE_NFY
        res.bRankbattleAllow = bRankbattleAllow
        memcpy(res.sStateInfo, sStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
        packet.SetPacketLen(len(sGU_BUDOKAI_UPDATE_STATE_NFY))
        g_pObjectManager.SendPacketToAll(packet)

def UpdateMatchState(self, byMatchType, sStateInfo) -> None:
    app = g_pApp

    if app.m_config.byChannel == DOJO_CHANNEL_INDEX:
        pass  # TODO(snake): port the rest of this

    else:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Receive match state update. byMatchType = %u, byState = %u, tmNextStepTime = %u, tmRemainTime = %u", byMatchType, sStateInfo.byState, sStateInfo.tmNextStepTime, sStateInfo.tmRemainTime)

        memcpy(m_matchStateInfo[byMatchType], sStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO))

        CNtlPacket packet(len(sGU_BUDOKAI_UPDATE_MATCH_STATE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_BUDOKAI_UPDATE_MATCH_STATE_NFY
        res.byMatchType = byMatchType
        memcpy(res.sStateInfo, sStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO))
        packet.SetPacketLen(len(sGU_BUDOKAI_UPDATE_MATCH_STATE_NFY))
        g_pObjectManager.SendPacketToAll(packet)

def SendTournamentIndividualListToChat(self, charId, byReceivedListCount, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGT_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES
    res.wResultCode = CHAT_SUCCESS
    res.charId = charId
    res.byMatchDataCount = 0
    res.bSetEntryTeam = False
    memset(res.aEntryTeam, 0, len(res.aEntryTeam))
    memset(res.aMatchData, 0, len(res.aMatchData))

    # INFO: If byReceivedListCount == 255 open for the first time.
    bySkipCount = byReceivedListCount

    if IsBudokaiOpen(m_stateInfo.byState):
        if byReceivedListCount == INVALID_BYTE:
            for it in range(m_mapIndividualTournament.begin(), m_mapIndividualTournament.end()):
                res.aEntryTeam[it.second.byMinorMatch_MatchIndex].wJoinId = it.first
                res.aEntryTeam[it.second.byMinorMatch_MatchIndex].bDojoRecommender = it.second.bDojoRecommender
                NTL_SAFE_WCSCPY(res.aEntryTeam[it.second.byMinorMatch_MatchIndex].wszTeamName, it.second.wszCharName)

            res.bSetEntryTeam = True
            bySkipCount = 0

        if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            while True:  # was: for(BYTE i = MAX_BUDOKAI_MATCH_DEPTH_INDIVIDUAL; i != INVALID_BUDOKAI_MATCH_DEPTH; i--)  TODO(snake): figure out what this loop does
                for it in range(m_aTournamentMatch[i].m_mapTournament.begin(), m_aTournamentMatch[i].m_mapTournament.end()):
                    pMatch = it.second
                    memcpy(res.aMatchData[res.byMatchDataCount], pMatch.data, len(pMatch.data))

                    res.byMatchDataCount += 1
    else:
        res.wResultCode = COMMUNITY_FAIL

    packet.SetPacketLen(len(sGT_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES))
    app.Send(hSession, packet)

def SendTournamentIndividualInfoToChat(self, charId, awJoinId, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGT_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES
    res.wResultCode = CHAT_SUCCESS
    res.charId = charId
    memset(res.asEntryData, 0, len(res.asEntryData))

    if IsBudokaiOpen(m_stateInfo.byState):
        it = m_mapIndividualTournament.find(awJoinId[MATCH_TEAM_TYPE_TEAM1])
        if it != m_mapIndividualTournament.end():
            memcpy(res.asEntryData[MATCH_TEAM_TYPE_TEAM1], it.second, len(sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA))

        it2 = m_mapIndividualTournament.find(awJoinId[MATCH_TEAM_TYPE_TEAM2])
        if it2 != m_mapIndividualTournament.end():
            memcpy(res.asEntryData[MATCH_TEAM_TYPE_TEAM2], it2.second, len(sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA))
    else:
        res.wResultCode = COMMUNITY_FAIL

    packet.SetPacketLen(len(sGT_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES))
    app.Send(hSession, packet)

def SendTournamentTeamListToChat(self, charId, byReceivedListCount, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGT_BUDOKAI_TOURNAMENT_TEAM_LIST_RES))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_TOURNAMENT_TEAM_LIST_RES
    res.wResultCode = CHAT_SUCCESS
    res.charId = charId
    res.byMatchDataCount = 0
    res.bSetEntryTeam = False
    memset(res.aEntryTeam, 0, len(res.aEntryTeam))
    memset(res.aMatchData, 0, len(res.aMatchData))

    # INFO: If byReceivedListCount == 255 open for the first time.
    bySkipCount = byReceivedListCount

    if IsBudokaiOpen(m_stateInfo.byState):
        if byReceivedListCount == INVALID_BYTE:
            for it in range(m_mapTeamTournament.begin(), m_mapTeamTournament.end()):
                res.aEntryTeam[it.second.byMinorMatch_MatchIndex].wJoinId = it.first
                res.aEntryTeam[it.second.byMinorMatch_MatchIndex].bDojoRecommender = False
                NTL_SAFE_WCSCPY(res.aEntryTeam[it.second.byMinorMatch_MatchIndex].wszTeamName, it.second.wszTeamName)

            res.bSetEntryTeam = True
            bySkipCount = 0

        if m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
            while True:  # was: for(BYTE i = MAX_BUDOKAI_MATCH_DEPTH_TEAM; i != INVALID_BUDOKAI_MATCH_DEPTH; i--)  TODO(snake): figure out what this loop does
                for it in range(m_aTournamentMatch[i].m_mapTournament.begin(), m_aTournamentMatch[i].m_mapTournament.end()):
                    pMatch = it.second
                    memcpy(res.aMatchData[res.byMatchDataCount], pMatch.data, len(pMatch.data))

                    res.byMatchDataCount += 1
    else:
        res.wResultCode = COMMUNITY_FAIL

    packet.SetPacketLen(len(sGT_BUDOKAI_TOURNAMENT_TEAM_LIST_RES))
    app.Send(hSession, packet)

def SendTournamentTeamInfoToChat(self, charId, awJoinId, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGT_BUDOKAI_TOURNAMENT_TEAM_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_TOURNAMENT_TEAM_INFO_RES
    res.wResultCode = CHAT_SUCCESS
    res.charId = charId
    memset(res.asEntryData, 0, len(res.asEntryData))

    if IsBudokaiOpen(m_stateInfo.byState):
        it = m_mapTeamTournament.find(awJoinId[MATCH_TEAM_TYPE_TEAM1])
        if it != m_mapTeamTournament.end():
            memcpy(res.asEntryData[MATCH_TEAM_TYPE_TEAM1], it.second, len(sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA))

        it2 = m_mapTeamTournament.find(awJoinId[MATCH_TEAM_TYPE_TEAM2])
        if it2 != m_mapTeamTournament.end():
            memcpy(res.asEntryData[MATCH_TEAM_TYPE_TEAM2], it2.second, len(sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA))
    else:
        res.wResultCode = COMMUNITY_FAIL

    packet.SetPacketLen(len(sGT_BUDOKAI_TOURNAMENT_TEAM_INFO_RES))
    app.Send(hSession, packet)

def CreateBudokai(self, type, matchType, curTime, pTblInfo) -> None:
    ERR_LOG(LOG_GENERAL, "BUDOKAI: Create Budokai. m_type = %u, matchType = %u, curTime = %u", type, matchType, curTime)

    m_type = type
    m_matchType = matchType

    if type == BUDOKAI_TYPE_JUNIOR:
        m_stateInfo.byState = BUDOKAI_STATE_JUNIOR_OPEN_NOTICE
    else:
        m_stateInfo.byState = BUDOKAI_STATE_OPEN_NOTICE

    m_stateInfo.tmNextStepTime = curTime + pTblInfo.dwOpenNoticeTime
    m_stateInfo.tmRemainTime = pTblInfo.dwOpenNoticeTime

    m_matchStateInfo[m_matchType].byState = INVALID_BUDOKAI_MATCHSTATE
    m_matchStateInfo[m_matchType].tmNextStepTime = INVALID_BUDOKAITIME
    m_matchStateInfo[m_matchType].tmRemainTime = INVALID_BUDOKAITIME

    m_pTableInfo = pTblInfo

    m_tmDefaultOpenTime = curTime
    m_bRankbattleAllow = True

    app = g_pApp

    #broadcast that budokai began
    CNtlPacket packet(len(sGT_BUDOKAI_CHANNEL_STATE_INFO_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_CHANNEL_STATE_INFO_NFY
    res.tmDefaultOpenTime = m_tmDefaultOpenTime
    res.bRankbattleAllow = m_bRankbattleAllow
    memcpy(res.sStateInfo, m_stateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
    res.aMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState = INVALID_BUDOKAI_MATCHSTATE
    res.aMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState = INVALID_BUDOKAI_MATCHSTATE
    memcpy(res.aMatchStateInfo[m_matchType], m_matchStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO))
    packet.SetPacketLen(len(sGT_BUDOKAI_CHANNEL_STATE_INFO_NFY))
    app.SendTo(app.GetChatServerSession(), packet)

def CloseBudokai(self) -> None:
    ERR_LOG(LOG_GENERAL, "BUDOKAI: Close Budokai. m_type = %u, m_matchType = %u, m_byDojoRecommenders = %u, m_eMatchDepth = %u", m_type, m_matchType, m_byDojoRecommenders, m_eMatchDepth)

    for i in range(0, BUDOKAI_MATCH_DEPTH_COUNT):
        while True:  # was: for(auto it = m_aTournamentMatch[i].m_mapTournament.begin(); it != m_aTournamentMatch[i].m_mapTournament.end();)  TODO(snake): figure out what this loop does
            match = it.second
            del match
            it = m_aTournamentMatch[i].m_mapTournament.erase(it)

    while True:  # was: for(auto it = m_mapIndividualTournament.begin(); it != m_mapIndividualTournament.end();)  TODO(snake): figure out what this loop does
        entry = it.second
        del entry
        it = m_mapIndividualTournament.erase(it)
    m_mapIndividualTournament.clear()

    while True:  # was: for(auto it = m_mapTeamTournament.begin(); it != m_mapTeamTournament.end();)  TODO(snake): figure out what this loop does
        entry = it.second
        del entry
        it = m_mapTeamTournament.erase(it)
    m_mapTeamTournament.clear()

    m_mapPrelimWinners.clear()

    m_eMatchDepth = INVALID_BUDOKAI_MATCH_DEPTH

    while True:  # was: for(auto it = m_mapPrelims.begin(); it != m_mapPrelims.end();)  TODO(snake): figure out what this loop does
        prelim = it.second
        del prelim
        it = m_mapPrelims.erase(it)
    m_mapPrelims.clear()

    m_byDojoRecommenders = 0
    m_mapJoinInfo.clear()


    for it in range(m_mapIndividual.begin(), m_mapIndividual.end()):
        pPlayer = g_pObjectManager.FindByChar(it.second.charId)
        if pPlayer:
            pPlayer.InitBudokai()
    m_mapIndividual.clear()

    for it in range(m_mapTeam.begin(), m_mapTeam.end()):
        for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
            if it.second.aMembers[i] == INVALID_CHARACTERID or it.second.aMembers[i] == 0:
                break

            pPlayer = g_pObjectManager.FindByChar(it.second.aMembers[i])
            if pPlayer:
                pPlayer.InitBudokai()
    m_mapTeam.clear()



    memset(m_stateInfo, None, len(m_stateInfo))

    m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState = INVALID_BUDOKAI_MATCHSTATE
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmNextStepTime = 0
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].tmRemainTime = 0
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState = INVALID_BUDOKAI_MATCHSTATE
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].tmNextStepTime = 0
    m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].tmRemainTime = 0

    m_matchType = INVALID_BUDOKAI_MATCH_TYPE

    m_type = INVALID_BUDOKAI_TYPE

    m_mapTeamType.clear()
    m_mapMatchIndex.clear()

def TickProcessBudokai(self, dwTickDiff, curTime) -> "bool":
    match m_stateInfo.byState:  #budokai state
        case BUDOKAI_STATE_JUNIOR_CLOSE:
            case BUDOKAI_STATE_CLOSE:  #this state is the last one. //When this is received by client then information "all battle have ended" appear. So it seems like this is called in the end of budokai.
                app = g_pApp

                CNtlPacket packet(len(sGQ_BUDOKAI_HISTORY_WRITE_REQ))
                res = packet.GetPacketData()
                res.wOpCode = GQ_BUDOKAI_HISTORY_WRITE_REQ
                res.byBudokaiType = m_type
                res.byMatchType = m_matchType
                packet.SetPacketLen(len(sGQ_BUDOKAI_HISTORY_WRITE_REQ))
                app.SendTo(app.GetQueryServerSession(), packet)

                CloseBudokai()

                return True
        break
        case BUDOKAI_STATE_JUNIOR_OPEN_NOTICE:
            if m_stateInfo.tmNextStepTime <= curTime:
                m_stateInfo.byState = BUDOKAI_STATE_JUNIOR_DOJO_RECOMMEND
                m_stateInfo.tmNextStepTime = curTime + m_pTableInfo.dwDojoRecommendTime
                m_stateInfo.tmRemainTime = m_pTableInfo.dwDojoRecommendTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_JUNIOR_OPEN_NOTICE -> BUDOKAI_STATE_JUNIOR_DOJO_RECOMMEND, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()
        break
        case BUDOKAI_STATE_OPEN_NOTICE:
            if m_stateInfo.tmNextStepTime <= curTime:
                m_stateInfo.byState = BUDOKAI_STATE_DOJO_RECOMMEND
                m_stateInfo.tmNextStepTime = curTime + m_pTableInfo.dwDojoRecommendTime
                m_stateInfo.tmRemainTime = m_pTableInfo.dwDojoRecommendTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_OPEN_NOTICE -> BUDOKAI_STATE_DOJO_RECOMMEND, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()
        break
        case BUDOKAI_STATE_JUNIOR_DOJO_RECOMMEND:
            if m_stateInfo.tmNextStepTime <= curTime:
                m_stateInfo.byState = BUDOKAI_STATE_JUNIOR_OPEN
                m_stateInfo.tmNextStepTime = curTime + m_pTableInfo.dwBudokaiEndTime
                m_stateInfo.tmRemainTime = m_pTableInfo.dwBudokaiEndTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_JUNIOR_DOJO_RECOMMEND -> BUDOKAI_STATE_JUNIOR_OPEN, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()

                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_REGISTER
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwRegisterTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwRegisterTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update MatchType %u State %u, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, BUDOKAI_MATCHSTATE_REGISTER, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break
        case BUDOKAI_STATE_DOJO_RECOMMEND:
            if m_stateInfo.tmNextStepTime <= curTime:
                m_stateInfo.byState = BUDOKAI_STATE_OPEN
                m_stateInfo.tmNextStepTime = curTime + m_pTableInfo.dwBudokaiEndTime
                m_stateInfo.tmRemainTime = m_pTableInfo.dwBudokaiEndTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_DOJO_RECOMMEND -> BUDOKAI_STATE_OPEN, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()

                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_REGISTER
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwRegisterTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwRegisterTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update MatchType %u State %u, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, BUDOKAI_MATCHSTATE_REGISTER, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break
        case BUDOKAI_STATE_JUNIOR_OPEN:
            #progress match
            TickProcessMatch(dwTickDiff, curTime)

            if m_stateInfo.tmNextStepTime <= curTime:
                #change budokai to clear state.
                m_stateInfo.byState = BUDOKAI_STATE_JUNIOR_CLEAR
                m_stateInfo.tmNextStepTime = curTime + 0
                m_stateInfo.tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_JUNIOR_OPEN -> BUDOKAI_STATE_JUNIOR_CLEAR, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()
        break
        case BUDOKAI_STATE_OPEN:
            #progress match
            TickProcessMatch(dwTickDiff, curTime)

            if m_stateInfo.tmNextStepTime <= curTime:
                #change budokai to clear state.
                m_stateInfo.byState = BUDOKAI_STATE_CLEAR
                m_stateInfo.tmNextStepTime = curTime + 0
                m_stateInfo.tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_OPEN -> BUDOKAI_STATE_CLEAR, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()
        break
        case BUDOKAI_STATE_JUNIOR_CLEAR:
            if m_stateInfo.tmNextStepTime <= curTime:
                #change to close state
                m_stateInfo.byState = BUDOKAI_STATE_JUNIOR_CLOSE
                m_stateInfo.tmNextStepTime = curTime
                m_stateInfo.tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_JUNIOR_CLEAR -> BUDOKAI_STATE_JUNIOR_CLOSE, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()
        break
        case BUDOKAI_STATE_CLEAR:
            if m_stateInfo.tmNextStepTime <= curTime:
                #change to close state
                m_stateInfo.byState = BUDOKAI_STATE_CLOSE
                m_stateInfo.tmNextStepTime = curTime
                m_stateInfo.tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update State BUDOKAI_STATE_CLEAR -> BUDOKAI_STATE_CLOSE, tmNextStepTime = %u, tmRemainTime = %u", m_stateInfo.tmNextStepTime, m_stateInfo.tmRemainTime)

                SendBudokaiState()
        break

        case _:
            ERR_LOG(LOG_SYSTEM, "Unknown budokai-state %u", m_stateInfo.byState)
            break

    return False

def TickProcessMatch(self, dwTickDif, curTime) -> None:
    match m_matchStateInfo[m_matchType].byState:
        case BUDOKAI_MATCHSTATE_REGISTER:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwMinorMatch_WaitTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwMinorMatch_WaitTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_REGISTER -> BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break

        case BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_MINOR_MATCH
                m_matchStateInfo[m_matchType].tmNextStepTime = INVALID_BUDOKAITIME
                m_matchStateInfo[m_matchType].tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH -> BUDOKAI_MATCHSTATE_MINOR_MATCH, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()

                #start prelim
                StartPrelim()
        break

        case BUDOKAI_MATCHSTATE_MINOR_MATCH:
            #progress prelim
            TickProcessPrelim(dwTickDif, curTime)

            if m_mapPrelims.size() == 0:  #check if all prelims done
                EndPrelim()

                if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                    m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_32
                else:
                    m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16

                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwMajorMatch_WaitTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwMajorMatch_WaitTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_MINOR_MATCH -> BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_32, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break

        case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_32:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_MAJORMATCH_32
                m_matchStateInfo[m_matchType].tmNextStepTime = INVALID_BUDOKAITIME
                m_matchStateInfo[m_matchType].tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_32 -> BUDOKAI_MATCHSTATE_MAJORMATCH_32, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()

                StartMajorMatchTeleport()
        break

        case BUDOKAI_MATCHSTATE_MAJORMATCH_32:
            #progress depth 32
            TickProcessMajorMatch(dwTickDif, curTime)

            if m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_32].byMatchCount == m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_32].byMatchCountEnd:  #check if all 32th done
                EndMatchDepth(BUDOKAI_MATCH_DEPTH_32)

                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwMajorMatch_WaitTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwMajorMatch_WaitTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_MAJORMATCH_32 -> BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break

        case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_MAJORMATCH_16
                m_matchStateInfo[m_matchType].tmNextStepTime = INVALID_BUDOKAITIME
                m_matchStateInfo[m_matchType].tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16 -> BUDOKAI_MATCHSTATE_MAJORMATCH_16, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()

                StartMajorMatchTeleport()
        break

        case BUDOKAI_MATCHSTATE_MAJORMATCH_16:
            #progress depth 16
            TickProcessMajorMatch(dwTickDif, curTime)

            if m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_16].byMatchCount == m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_16].byMatchCountEnd:  #check if all 16th done
                EndMatchDepth(BUDOKAI_MATCH_DEPTH_16)

                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwMajorMatch_WaitTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwMajorMatch_WaitTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_MAJORMATCH_16 -> BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break

        case BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_MAJORMATCH_08
                m_matchStateInfo[m_matchType].tmNextStepTime = INVALID_BUDOKAITIME
                m_matchStateInfo[m_matchType].tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08 -> BUDOKAI_MATCHSTATE_MAJORMATCH_08, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()

                StartMajorMatchTeleport()
        break

        case BUDOKAI_MATCHSTATE_MAJORMATCH_08:
            #progress depth 8
            TickProcessMajorMatch(dwTickDif, curTime)

            if m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_8].byMatchCount == m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_8].byMatchCountEnd:  #check if all 8th done
                EndMatchDepth(BUDOKAI_MATCH_DEPTH_8)

                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwFinalMatch_WaitTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwFinalMatch_WaitTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_MAJORMATCH_08 -> BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break

        case BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH
                m_matchStateInfo[m_matchType].tmNextStepTime = INVALID_BUDOKAITIME
                m_matchStateInfo[m_matchType].tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH -> BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()

                StartFinalMatchTeleport()
        break

        case BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH:
            #progress semi finals
            TickProcessFinalMatch(dwTickDif, curTime)

            if m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_4].byMatchCount == m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_4].byMatchCountEnd:  #check if all semi final done
                EndMatchDepth(BUDOKAI_MATCH_DEPTH_4)

                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwFinalMatch_WaitTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwFinalMatch_WaitTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH -> BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break

        case BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_FINAL_MATCH
                m_matchStateInfo[m_matchType].tmNextStepTime = INVALID_BUDOKAITIME
                m_matchStateInfo[m_matchType].tmRemainTime = 0

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH -> BUDOKAI_MATCHSTATE_FINAL_MATCH, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()

                StartFinalMatchTeleport()
        break

        case BUDOKAI_MATCHSTATE_FINAL_MATCH:
            TickProcessFinalMatch(dwTickDif, curTime)

            if m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_2].byMatchCount == m_aTournamentMatch[BUDOKAI_MATCH_DEPTH_2].byMatchCountEnd:  #check if all final done
                m_matchStateInfo[m_matchType].byState = BUDOKAI_MATCHSTATE_MATCH_END
                m_matchStateInfo[m_matchType].tmNextStepTime = curTime + m_pTableInfo.dwEndingWaitTime
                m_matchStateInfo[m_matchType].tmRemainTime = m_pTableInfo.dwEndingWaitTime

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Match-State. Type %u, byState BUDOKAI_MATCHSTATE_FINAL_MATCH -> BUDOKAI_MATCHSTATE_MATCH_END, tmNextStepTime = %u, tmRemainTime = %u", m_matchType, m_matchStateInfo[m_matchType].tmNextStepTime, m_matchStateInfo[m_matchType].tmRemainTime)

                SendMatchState()
        break

        case BUDOKAI_MATCHSTATE_MATCH_END:
            if m_matchStateInfo[m_matchType].tmNextStepTime <= curTime:
                m_stateInfo.tmNextStepTime = 0
        break

        case _:
            ERR_LOG(LOG_SYSTEM, "Invalid budokai match state %u", m_matchStateInfo[m_matchType].byState)
            break


def SendBudokaiState(self) -> None:
    app = g_pApp

    #send to query server
    CNtlPacket packet2(len(sGQ_BUDOKAI_UPDATE_STATE_REQ))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GQ_BUDOKAI_UPDATE_STATE_REQ
    res2.sStateData.byState = m_stateInfo.byState
    res2.sStateData.tmNextStepTime = m_stateInfo.tmNextStepTime
    packet2.SetPacketLen(len(sGQ_BUDOKAI_UPDATE_STATE_REQ))
    app.SendTo(app.GetQueryServerSession(), packet2)

    CNtlPacket packet(len(sGT_BUDOKAI_CHANNEL_UPDATE_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_CHANNEL_UPDATE_STATE
    res.tmDefaultOpenTime = m_tmDefaultOpenTime
    res.bRankbattleAllow = m_bRankbattleAllow
    memcpy(res.sStateInfo, m_stateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
    packet.SetPacketLen(len(sGT_BUDOKAI_CHANNEL_UPDATE_STATE))
    app.SendTo(app.GetChatServerSession(), packet)

def SendMatchState(self) -> None:
    app = g_pApp

    #send to query server
    CNtlPacket packet2(len(sGQ_BUDOKAI_UPDATE_MATCH_STATE_REQ))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GQ_BUDOKAI_UPDATE_MATCH_STATE_REQ
    res2.byMatchType = m_matchType
    res2.sStateData.byState = m_matchStateInfo[m_matchType].byState
    res2.sStateData.tmNextStepTime = m_matchStateInfo[m_matchType].tmNextStepTime
    packet2.SetPacketLen(len(sGQ_BUDOKAI_UPDATE_MATCH_STATE_REQ))
    app.SendTo(app.GetQueryServerSession(), packet2)

    CNtlPacket packet(len(sGT_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE
    res.byMatchType = m_matchType
    memcpy(res.sStateInfo, m_matchStateInfo[m_matchType], len(sBUDOKAI_UPDATE_MATCH_STATE_INFO))
    packet.SetPacketLen(len(sGT_BUDOKAI_CHANNEL_UPDATE_MATCH_STATE))
    app.SendTo(app.GetChatServerSession(), packet)


def StartPrelim(self) -> None:
    app = g_pApp

    #send announcement that players can enter prelims
    CNtlPacket packet2(len(sGU_BUDOKAI_PROGRESS_MESSAGE_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_BUDOKAI_PROGRESS_MESSAGE_NFY
    res2.byMsgId = BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_ENTERING
    packet2.SetPacketLen(len(sGU_BUDOKAI_PROGRESS_MESSAGE_NFY))
    g_pObjectManager.SendPacketToAll(packet2)

    byIndex = 0
    byMaxPrelims = (m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL) ? BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT - m_byDojoRecommenders : BUDOKAI_MAX_TEAM_MATCH_COUNT
    nMaxTotalCount = (m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL) ? byMaxPrelims * BUDOKAI_MINOR_MATCH_INDIVIDUAL_COUNT : BUDOKAI_MAX_TEAM_MATCH_COUNT * BUDOKAI_MINOR_MATCH_TEAM_COUNT
    nTotalCount = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Start create Individual Prelims. m_byDojoRecommenders = %u, byMaxPrelims = %u, RegistrarCount %u", m_byDojoRecommenders, byMaxPrelims, m_mapIndividual.size())

        CNtlPacket packet(len(sGT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY
        res.byServerChannelId = DOJO_CHANNEL_INDEX
        res.byServerIndex = 0
        memset(res.aTeleportData, 0, len(res.aTeleportData))

        # --- 1. LOOP -> ALL DOJO RECOMMENDERS
        for it in range(m_mapIndividual.begin(), m_mapIndividual.end()):
            if it.second.bDojoRecommender:
                pWorld = app.GetGameMain().GetWorldManager().CreateWorld(g_pTableContainer.GetWorldTable().FindData(m_pTableInfo.sIndividualWorldTblidx.minorMatch))
                if pWorld:
                    res.aTeleportData[byIndex].worldTblidx = m_pTableInfo.sIndividualWorldTblidx.minorMatch
                    res.aTeleportData[byIndex].byPlayerCount = 1
                    res.aTeleportData[byIndex].aPlayers[0] = it.second.charId

                    it.second.byMinorMatch_MatchIndex = byIndex

                    #set join result
                    SetJoinResult(it.first, BUDOKAI_JOIN_RESULT_MINORMATCH)

                    res.aTeleportData[byIndex].worldId = pWorld.GetID()

                    prelim = sPRELIM_HEAD
                    prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_WAIT
                    prelim.m_dwMatchTickCount = 2 * 60 * 1000  #2 minutes
                    prelim.m_byTotalCount = 1
                    prelim.m_byCount = 0
                    prelim.m_pWorld = pWorld
                    m_mapPrelims.insert(

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Created Individual Prelim. Index = %u, WorldID = %u, m_byTotalPlayerCount = %u ", byIndex, pWorld.GetID(), 1)

                    byIndex += 1
                else:
                    ERR_LOG(LOG_GENERAL, "Could not create world with tblidx %u", m_pTableInfo.sIndividualWorldTblidx.minorMatch)

        byNonDojoIndex = byIndex

        list> elems(m_mapIndividual.begin(), m_mapIndividual.end())

        std.sort(elems.begin(), elems.end(), sprelim_sorting())

        # --- 2. LOOP -> ALL NON-DOJO RECOMMENDERS
        for it in range(elems.begin(), elems.end()):
            #	printf("it->first: %u, charId:%u, fPoint %f \n", it->first, it->second.charId, it->second.fPoint);
            if it.second.bDojoRecommender == False:
                realIt = m_mapIndividual.find(it.first)
                if realIt != m_mapIndividual.end():
                    res.aTeleportData[byNonDojoIndex].worldTblidx = m_pTableInfo.sIndividualWorldTblidx.minorMatch
                    res.aTeleportData[byNonDojoIndex].aPlayers[res.aTeleportData[byNonDojoIndex].byPlayerCount += 1] = realIt.second.charId

                    realIt.second.byMinorMatch_MatchIndex = byNonDojoIndex

                    #set join result
                    SetJoinResult(realIt.first, BUDOKAI_JOIN_RESULT_MINORMATCH)

                    pWorld = None

                    if res.aTeleportData[byNonDojoIndex].byPlayerCount == 1:  #if we set first player, then create prelim
                        pWorld = app.GetGameMain().GetWorldManager().CreateWorld(g_pTableContainer.GetWorldTable().FindData(m_pTableInfo.sIndividualWorldTblidx.minorMatch))

                        res.aTeleportData[byNonDojoIndex].worldId = pWorld.GetID()

                        prelim = sPRELIM_HEAD
                        prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_WAIT
                        prelim.m_dwMatchTickCount = 2 * 60 * 1000  #2 minutes
                        prelim.m_byTotalCount = 1
                        prelim.m_byCount = 0
                        prelim.m_pWorld = pWorld
                        m_mapPrelims.insert(

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Created Individual Prelim. Index = %u, WorldID = %u", byNonDojoIndex, pWorld.GetID())
                    else:
                        itPrelim = m_mapPrelims.find(byNonDojoIndex)
                        if itPrelim != m_mapPrelims.end():
                            itPrelim.second.m_byTotalCount += 1

                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Add Player to Individual Prelim. Index = %u, WorldID = %u, m_byTotalPlayerCount = %u", byNonDojoIndex, itPrelim.second.m_pWorld.GetID(), itPrelim.second.m_byTotalCount)
                        else:
                            ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND PRELIM INDEX %u", byNonDojoIndex)

                    byNonDojoIndex += 1

                    nTotalCount += 1

                    if nTotalCount >= nMaxTotalCount:
                        break

                    if byNonDojoIndex == BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT:
                        byNonDojoIndex = byIndex
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find realit.. joinid: %u, tempsize %u, map size %u", it.first, elems.size(), m_mapIndividual.size())


        ERR_LOG(LOG_GENERAL, "BUDOKAI: Individual Prelims %u out of max %u created. Players = %u", byNonDojoIndex, byMaxPrelims, nTotalCount + m_byDojoRecommenders)

        packet.SetPacketLen(len(sGT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
        app.SendTo(app.GetChatServerSession(), packet)
    else:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Start create Party Prelims. byMaxPrelims = %u, RegistrarCount %u", byMaxPrelims, m_mapIndividual.size())

        CNtlPacket packet(len(sGT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY
        res.byServerChannelId = DOJO_CHANNEL_INDEX
        res.byServerIndex = 0
        memset(res.aTeleportData, 0, len(res.aTeleportData))

        byNonDojoIndex = byIndex

        # --- 1. LOOP
        for it in range(m_mapTeam.begin(), m_mapTeam.end()):
            res.aTeleportData[byNonDojoIndex].worldTblidx = m_pTableInfo.sTeamWorldTblidx.minorMatch

            for memberCount in range(0, NTL_MAX_MEMBER_IN_PARTY):
                res.aTeleportData[byNonDojoIndex].aTeamList[res.aTeleportData[byNonDojoIndex].byTeamCount].charId[memberCount] = it.second.aMembers[memberCount]
                res.aTeleportData[byNonDojoIndex].aTeamList[res.aTeleportData[byNonDojoIndex].byTeamCount].byCount += 1

            res.aTeleportData[byNonDojoIndex].byTeamCount += 1

            it.second.byMinorMatch_MatchIndex = byNonDojoIndex

            #set join result
            SetJoinResult(it.first, BUDOKAI_JOIN_RESULT_MINORMATCH)

            pWorld = None

            if res.aTeleportData[byNonDojoIndex].byTeamCount == 1:  #if we set first player, then create prelim
                pWorld = app.GetGameMain().GetWorldManager().CreateWorld(g_pTableContainer.GetWorldTable().FindData(m_pTableInfo.sTeamWorldTblidx.minorMatch))

                res.aTeleportData[byNonDojoIndex].worldId = pWorld.GetID()

                prelim = sPRELIM_HEAD
                prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_WAIT
                prelim.m_dwMatchTickCount = 2 * 60 * 1000  #2 minutes
                prelim.m_byTotalCount = 5
                prelim.m_byCount = 0
                prelim.m_pWorld = pWorld
                m_mapPrelims.insert(

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Created Party Prelim. Index = %u, WorldID = %u", byNonDojoIndex, pWorld.GetID())
            else:
                itPrelim = m_mapPrelims.find(byNonDojoIndex)
                if itPrelim != m_mapPrelims.end():
                    itPrelim.second.m_byTotalCount += 5

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Add Team to Party Prelim. Index = %u, WorldID = %u, m_byTotalTeamCount = %u", byNonDojoIndex, itPrelim.second.m_pWorld.GetID(), itPrelim.second.m_byTotalCount)
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND PRELIM INDEX %u", byNonDojoIndex)

            byNonDojoIndex += 1

            nTotalCount += 1

            if nTotalCount >= nMaxTotalCount:
                break

            if byNonDojoIndex == BUDOKAI_MAX_TEAM_MATCH_COUNT:
                byNonDojoIndex = byIndex


        ERR_LOG(LOG_GENERAL, "BUDOKAI: Party Prelims %u out of max %u created. Players = %u", byNonDojoIndex, byMaxPrelims, nTotalCount)

        packet.SetPacketLen(len(sGT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
        app.SendTo(app.GetChatServerSession(), packet)

def EndPrelim(self) -> None:
    app = g_pApp

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        m_eMatchDepth = MAX_BUDOKAI_MATCH_DEPTH_INDIVIDUAL

        ERR_LOG(LOG_GENERAL, "BUDOKAI: Individual Prelim End! Set m_eMatchDepth = %u. Start Creating tournament matches", m_eMatchDepth)

        while True:  # was: for(BYTE depth = MAX_BUDOKAI_MATCH_DEPTH_INDIVIDUAL; depth != INVALID_BUDOKAI_MATCH_DEPTH; depth--)  TODO(snake): figure out what this loop does
            m_aTournamentMatch[depth].byMatchCount = 0
            m_aTournamentMatch[depth].byMatchCountEnd = 0

            byCreateCount = std.pow(2, depth)

            for i in range(0, byCreateCount):
                tournament = sTOURNAMENT_MATCH
                tournament.data.byDepth = depth
                tournament.data.byMatchNumber = i

                if depth == MAX_BUDOKAI_MATCH_DEPTH_INDIVIDUAL:  #add prelim winners
                    while True:  # was: for(auto it = m_mapPrelimWinners.begin(); it != m_mapPrelimWinners.end();)  TODO(snake): figure out what this loop does
                        if BYTE(it.first / 2) == i:  #set player into the 32th slot same as prelim index. Do prelim index / 2. Because 0 and 1 = match index 0. 2 and 3 = match index 1...
                            SetMatchIndex(it.second.first, i)

                            if tournament.data.wJoinId1 == INVALID_JOINID:
                                tournament.m_byTotalCount += 1
                                tournament.data.wJoinId1 = it.second.first
                                SetIndividualTeamType(it.second.second, MATCH_TEAM_TYPE_TEAM1)

                                ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim End. Match Index %u, Add JoinID1 %u to 32th", i, it.second.first)

                                it = m_mapPrelimWinners.erase(it)
                                continue
                            else:
                                tournament.m_byTotalCount += 1
                                tournament.data.wJoinId2 = it.second.first
                                SetIndividualTeamType(it.second.second, MATCH_TEAM_TYPE_TEAM2)

                                ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim End. Match Index %u, Add JoinID2 %u to 32th", i, it.second.first)

                                it = m_mapPrelimWinners.erase(it)
                                break
                        else:
                            it += 1

                #create world
                if depth <= BUDOKAI_MATCH_DEPTH_4:
                    tournament.m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(g_pTableContainer.GetWorldTable().FindData(m_pTableInfo.sIndividualWorldTblidx.finalMatch))
                else:
                    tournament.m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(g_pTableContainer.GetWorldTable().FindData(m_pTableInfo.sIndividualWorldTblidx.majorMatch))

                if tournament.m_byTotalCount > 0:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Created Match %u, depth %u, Created WorldID = %u, Players %u", i, depth, tournament.m_pWorld.GetID(), tournament.m_byTotalCount)

                m_aTournamentMatch[depth].byMatchCount += 1
                m_aTournamentMatch[depth].m_mapTournament.insert(
    else:
        m_eMatchDepth = MAX_BUDOKAI_MATCH_DEPTH_TEAM

        ERR_LOG(LOG_GENERAL, "BUDOKAI: Party Prelim End! Set m_eMatchDepth = %u. Start Creating tournament matches", m_eMatchDepth)

        while True:  # was: for(BYTE depth = MAX_BUDOKAI_MATCH_DEPTH_TEAM; depth != INVALID_BUDOKAI_MATCH_DEPTH; depth--)  TODO(snake): figure out what this loop does
            m_aTournamentMatch[depth].byMatchCount = 0
            m_aTournamentMatch[depth].byMatchCountEnd = 0

            byCreateCount = std.pow(2, depth)

            for i in range(0, byCreateCount):
                tournament = sTOURNAMENT_MATCH
                tournament.data.byDepth = depth
                tournament.data.byMatchNumber = i

                if depth == MAX_BUDOKAI_MATCH_DEPTH_TEAM:  # add prelim winners
                    while True:  # was: for(auto it = m_mapPrelimWinners.begin(); it != m_mapPrelimWinners.end();)  TODO(snake): figure out what this loop does
                        if BYTE(it.first / 2) == i:  #set party into the 16th slot same as prelim index. Do prelim index / 2. Because 0 and 1 = match index 0. 2 and 3 = match index 1...
                            SetMatchIndex(it.second.first, i)

                            if tournament.data.wJoinId1 == INVALID_JOINID:
                                tournament.m_byTotalCount += 5
                                tournament.data.wJoinId1 = it.second.first
                                SetIndividualTeamType(it.second.second, MATCH_TEAM_TYPE_TEAM1)

                                ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim End. Match Index %u, Add JoinID1 %u to 16th", i, it.second.first)

                                it = m_mapPrelimWinners.erase(it)
                                continue
                            else:
                                tournament.m_byTotalCount += 5
                                tournament.data.wJoinId2 = it.second.first
                                SetIndividualTeamType(it.second.second, MATCH_TEAM_TYPE_TEAM2)

                                ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim End. Match Index %u, Add JoinID2 %u to 16th", i, it.second.first)

                                it = m_mapPrelimWinners.erase(it)
                                break
                        else:
                            it += 1

                #create world
                if depth <= BUDOKAI_MATCH_DEPTH_4:
                    tournament.m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(g_pTableContainer.GetWorldTable().FindData(m_pTableInfo.sTeamWorldTblidx.finalMatch))
                else:
                    tournament.m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(g_pTableContainer.GetWorldTable().FindData(m_pTableInfo.sTeamWorldTblidx.majorMatch))

                if tournament.m_byTotalCount > 0:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Created Match %u, depth %u, Created WorldID = %u, Teams %u", i, depth, tournament.m_pWorld.GetID(), tournament.m_byTotalCount)

                m_aTournamentMatch[depth].byMatchCount += 1
                m_aTournamentMatch[depth].m_mapTournament.insert(

    ERR_LOG(LOG_GENERAL, "BUDOKAI: Finished Creating Tournament Matches")

def TickProcessPrelim(self, dwTickDif, curTime) -> None:
    while True:  # was: for(auto it = m_mapPrelims.begin(); it != m_mapPrelims.end();)  TODO(snake): figure out what this loop does
        prelim = it.second

        prelim.m_dwMatchTickCount = UnsignedSafeDecrease<DWORD>(prelim.m_dwMatchTickCount, dwTickDif)

        match prelim.m_byMatchState:
            case BUDOKAI_MINORMATCH_STATE_NONE:
                pass  # TODO(snake): port the rest of this
            break
            case BUDOKAI_MINORMATCH_STATE_WAIT_MINORMATCH:
                pass  # TODO(snake): port the rest of this
            break
            case BUDOKAI_MINORMATCH_STATE_WAIT:
                if prelim.m_dwMatchTickCount == 0 or prelim.m_byCount >= prelim.m_byTotalCount:
                    if prelim.m_byCount == 0 or prelim.m_byTotalCount == 0:  #if none inside, then end directly //if none inside, then end directly
                        prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_END
                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u no players connected. Go to end..", it.first)
                    else:  #normal prelim begin
                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u Started. PlayerCount %u, TotalPlayer %u", it.first, prelim.m_byCount, prelim.m_byTotalCount)

                        prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_MATCH_READY
                        prelim.m_dwMatchTickCount = 5000

                        CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_MINORMATCH_STATE_MATCH_READY
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = prelim.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                        prelim.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MINORMATCH_STATE_DIRECTION:
                pass  # TODO(snake): port the rest of this
            break
            case BUDOKAI_MINORMATCH_STATE_MATCH_READY:
                if prelim.m_dwMatchTickCount == 0:
                    #send player info
                    SendMinorMatchTeamInfo(it.first, prelim)

                    #send player state
                    MinorMatchUpdatePlayersState(prelim, it.first, MATCH_MEMBER_STATE_NORMAL)

                    bDefaultWin = False

                    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL and prelim.m_byTotalCount == 1:
                        bDefaultWin = True
                    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM and prelim.m_byTotalCount == 5:
                        bDefaultWin = True

                    if bDefaultWin:  # if only 1 in prelim, then finish
                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Only one player/team in prelim.. Add as default winner", it.first)

                        if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                            prelim.m_mapSelection.insert(
                        else:
                            prelim.m_mapSelection.insert(

                        prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_FINISH
                        prelim.m_dwMatchTickCount = 3000

                        CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_FINISH
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = prelim.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                        prelim.m_pWorld.Broadcast(packet2)
                    else:
                        prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_READY
                        prelim.m_dwMatchTickCount = 5000

                        #this packet will show "READY"
                        CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_READY
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = prelim.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                        prelim.m_pWorld.Broadcast(packet2)

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Update State %u -> %u. m_dwMatchTickCount = %u", it.first, BUDOKAI_MINORMATCH_STATE_MATCH_READY, prelim.m_byMatchState, prelim.m_dwMatchTickCount)
            break
            case BUDOKAI_MINORMATCH_STATE_STAGE_READY:
                if prelim.m_dwMatchTickCount == 0:
                    prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_RUN
                    prelim.m_dwMatchTickCount = m_pTableInfo.dwMatchIntervalTime * 1000

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Update State %u -> %u. m_dwMatchTickCount = %u", it.first, BUDOKAI_MINORMATCH_STATE_STAGE_READY, prelim.m_byMatchState, prelim.m_dwMatchTickCount)

                    #this packet will show "START"
                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_RUN
                    res2.bIsEnter = True
                    res2.byStage = 0
                    res2.dwRemainTime = prelim.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    prelim.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MINORMATCH_STATE_STAGE_RUN:
                #progress fight
                ProcessMinorMatch(prelim, it.first, dwTickDif)

                if prelim.m_dwMatchTickCount == 0:
                    prelim.m_dwMatchTickCount = 5000

                    DecidePrelimWinner(prelim, it.first)

                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = prelim.m_byMatchState  #in "DecidePrelimWinner" we decide the next state
                    res2.bIsEnter = True
                    res2.byStage = 0
                    res2.dwRemainTime = prelim.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    prelim.m_pWorld.Broadcast(packet2)

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Update State %u -> %u. m_dwMatchTickCount = %u", it.first, BUDOKAI_MINORMATCH_STATE_STAGE_RUN, prelim.m_byMatchState, prelim.m_dwMatchTickCount)
            break
            case BUDOKAI_MINORMATCH_STATE_STAGE_SELECTION:
                if prelim.m_dwMatchTickCount == 0:
                    MinorMatchSelection(prelim, it.first)

                    prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_MATCH_FINISH
                    prelim.m_dwMatchTickCount = 3000

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Update State %u -> %u. m_dwMatchTickCount = %u", it.first, BUDOKAI_MINORMATCH_STATE_STAGE_SELECTION, prelim.m_byMatchState, prelim.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MINORMATCH_STATE_MATCH_FINISH
                    res2.bIsEnter = True
                    res2.byStage = 0
                    res2.dwRemainTime = prelim.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    prelim.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
                if prelim.m_dwMatchTickCount == 0:
                    MinorMatchStageFinish(prelim, it.first)

                    prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_MATCH_FINISH
                    prelim.m_dwMatchTickCount = 1000

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Update State %u -> %u. m_dwMatchTickCount = %u", it.first, BUDOKAI_MINORMATCH_STATE_STAGE_FINISH, prelim.m_byMatchState, prelim.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MINORMATCH_STATE_MATCH_FINISH
                    res2.bIsEnter = True
                    res2.byStage = 0
                    res2.dwRemainTime = prelim.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    prelim.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MINORMATCH_STATE_MATCH_FINISH:
                if prelim.m_dwMatchTickCount == 0:
                    MinorMatchMatchFinish(prelim, it.first)

                    prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_END
                    prelim.m_dwMatchTickCount = 15000

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Update State %u -> %u. m_dwMatchTickCount = %u", it.first, BUDOKAI_MINORMATCH_STATE_MATCH_FINISH, prelim.m_byMatchState, prelim.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MINORMATCH_STATE_END
                    res2.bIsEnter = True
                    res2.byStage = 0
                    res2.dwRemainTime = prelim.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    prelim.m_pWorld.Broadcast(packet2)
            break

            case BUDOKAI_MINORMATCH_STATE_END:
                if prelim.m_dwMatchTickCount == 0:
                    MinorMatchEnd(prelim, it.first)

                    del prelim
                    it = m_mapPrelims.erase(it)
                    continue
            break

            case _:
                ERR_LOG(LOG_GENERAL, "Unknown match state %u", prelim.m_byMatchState)

        it += 1


def SendMinorMatchTeamInfo(self, byMatchIndex, prelim) -> None:
    sData: "sVARIABLE_DATA" = None
    sData.Init(2000)

    i = 0
    wTeamInfo_var = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        info = [None] * BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_COUNT  # was sMATCH_MINORMATCH_TEAM_INFO_VAR[BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_COUNT]

        for it in range(prelim.m_mapIndividualPrelim.begin(), prelim.m_mapIndividualPrelim.end()):
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer and pPlayer.GetMatchIndex() == byMatchIndex:
                it2 = m_mapIndividual.find(pPlayer.GetJoinID())
                if it2 != m_mapIndividual.end():
                    info[i].wTeamType = MAX_MATCH_TEAM_TYPE_COUNT + i

                    pPlayer.SetBudokaiTeamType(info[i].wTeamType)

                    info[i].wTeamName_var = 0
                    info[i].bDojoRecommender = it2.second.bDojoRecommender
                    info[i].byMemberCount = 1

                    m_wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
                    m_wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

                    NTL_SAFE_WCSCPY(m_wszCharName, pPlayer.GetCharName())
                    NTL_SAFE_WCSCPY(m_wszGuildName, pPlayer.GetGuildName())

                    memberInfo = [None] * 1  # was sMATCH_MEMBER_STATE_INFO[1]
                    memberInfo[0].handle = pPlayer.GetID()
                    memberInfo[0].byState = pPlayer.GetBudokaiPcState()
                    memberInfo[0].byLevel = pPlayer.GetLevel()
                    memberInfo[0].byClass = pPlayer.GetClass()
                    memberInfo[0].wGuildName = sData.Write(len(m_wszGuildName), m_wszGuildName)
                    memberInfo[0].wWinCount = pPlayer.GetRankBattleScoreInfo().dwWin
                    memberInfo[0].wDrawCount = pPlayer.GetRankBattleScoreInfo().dwDraw
                    memberInfo[0].wLoseCount = pPlayer.GetRankBattleScoreInfo().dwLose
                    memberInfo[0].wCharName = sData.Write(len(m_wszCharName), m_wszCharName)

                    info[i].wTeamName_var = sData.Write(len(m_wszCharName), m_wszCharName)
                    info[i].wMembers_var = sData.Write(len(memberInfo), memberInfo)

                    i += 1

                    if prelim.m_byTotalCount > 1:
                        MinorMatchSpawnPlayerRandomPlace(pPlayer, False)

        wTeamInfo_var = sData.Write(i * len(sMATCH_MINORMATCH_TEAM_INFO_VAR), info)
    else:
        info = [None] * BUDOKAI_MINOR_MATCH_TEAM_COUNT  # was sMATCH_MINORMATCH_TEAM_INFO_VAR[BUDOKAI_MINOR_MATCH_TEAM_COUNT]
        charName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
        partyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]

        for d in :map<JOINID, sPARTY_INFO>.iterator it = prelim.m_mapTeamPrelim.begin(); it != prelim.m_mapTeamPrelim.end(); it += 1:
            partyInfo = &it.second

            memberInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sMATCH_MEMBER_STATE_INFO[NTL_MAX_MEMBER_IN_PARTY]
            memset(memberInfo, -1, len(memberInfo))

            info[i].wTeamType = MAX_MATCH_TEAM_TYPE_COUNT + i

            partyInfo.teamType = info[i].wTeamType

            info[i].wTeamName_var = 0
            info[i].bDojoRecommender = False
            info[i].byMemberCount = 0

            NTL_SAFE_WCSCPY(partyName, partyInfo.m_wszTeamName)
            info[i].wTeamName_var = sData.Write(len(partyName), partyName)

            for memberCnt in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[memberCnt])
                if pPlayer and pPlayer.GetCharID() == partyInfo.charId[memberCnt]:
                    NTL_SAFE_WCSCPY(charName, pPlayer.GetCharName())

                    pPlayer.SetBudokaiTeamType(info[i].wTeamType)

                    memberInfo[info[i].byMemberCount].handle = pPlayer.GetID()
                    memberInfo[info[i].byMemberCount].byState = pPlayer.GetBudokaiPcState()
                    memberInfo[info[i].byMemberCount].byLevel = pPlayer.GetLevel()
                    memberInfo[info[i].byMemberCount].byClass = pPlayer.GetClass()
                    memberInfo[info[i].byMemberCount].wGuildName = INVALID_WORD
                    memberInfo[info[i].byMemberCount].wWinCount = pPlayer.GetRankBattleScoreInfo().dwWin
                    memberInfo[info[i].byMemberCount].wDrawCount = pPlayer.GetRankBattleScoreInfo().dwDraw
                    memberInfo[info[i].byMemberCount].wLoseCount = pPlayer.GetRankBattleScoreInfo().dwLose
                    memberInfo[info[i].byMemberCount += 1].wCharName = sData.Write(len(charName), charName)

                    if prelim.m_byTotalCount > 5:
                        MinorMatchSpawnPlayerRandomPlace(pPlayer, False)

            info[i].wMembers_var = sData.Write(info[i].byMemberCount * len(sMATCH_MEMBER_STATE_INFO), memberInfo)

            i += 1

        wTeamInfo_var = sData.Write(i * len(sMATCH_MINORMATCH_TEAM_INFO_VAR), info)

    wPacketSize = sData.GetPacketSize(len(sGU_MATCH_MINORMATCH_TEAM_INFO_NFY))

    CNtlPacket packet(wPacketSize)
    res = packet.GetPacketData()
    res.wOpCode = GU_MATCH_MINORMATCH_TEAM_INFO_NFY
    res.byMatchIndex = byMatchIndex
    res.byTeamCount = i
    res.wTeamInfo_var = wTeamInfo_var
    sData.CopyTo(res.sData, sData.GetDataSize())
    prelim.m_pWorld.Broadcast(packet)

    ERR_LOG(LOG_GENERAL, "BUDOKAI: wPacketSize %u, wTeamInfo_var %u, GetDataSize() %u, GetTotalSize %u, byTeamCount %u", wPacketSize, wTeamInfo_var, sData.GetDataSize(), sData.GetTotalSize(), i)

def MinorMatchUpdatePlayersState(self, prelim, byMatchIndex, byState) -> None:
    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Update all players state to %u", byMatchIndex, byState)

    for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = prelim.m_mapIndividualPrelim.begin(); it != prelim.m_mapIndividualPrelim.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second.charId:
                if pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.SetBudokaiPcState(byState)

                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_PLAYER_STATE_NFY
                    res2.hPc = it.first
                    res2.byPcState = byState
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                    prelim.m_pWorld.Broadcast(packet2)
                else:
                    ERR_LOG(LOG_GENERAL, "Player has different match index %u != %u", pPlayer.GetMatchIndex(), byMatchIndex)
            else:
                ERR_LOG(LOG_GENERAL, "Player has different char id %u != %u", pPlayer.GetCharID(), it.second.charId)
        else:
            ERR_LOG(LOG_GENERAL, "Could not find player")

def ProcessMinorMatch(self, prelim, byMatchIndex, dwTickDif) -> None:
    for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = prelim.m_mapIndividualPrelim.begin(); it != prelim.m_mapIndividualPrelim.end(); it += 1:
        info = it.second

        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == info.charId:
                if pPlayer.GetMatchIndex() == byMatchIndex:
                    if info.dwTick == 0 and pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL:
                        if IsInsideArena(pPlayer.GetCurLoc(), pPlayer.GetCurWorld()) == False:
                            info.dwTick = 9000

                            pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_OUTOFAREA)

                            CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = GU_MATCH_MINORMATCH_PLAYER_STATE_NFY
                            res2.hPc = pPlayer.GetID()
                            res2.byPcState = MATCH_MEMBER_STATE_OUTOFAREA
                            packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                            prelim.m_pWorld.Broadcast(packet2)
                    elif info.dwTick > 0:
                        info.dwTick = UnsignedSafeDecrease<DWORD>(info.dwTick, dwTickDif)

                        if info.dwTick == 0:
                            MinorMatchSpawnPlayerRandomPlace(pPlayer, True)

def DecidePrelimWinner(self, prelim, byMatchIndex) -> None:
    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Time Out. Decide Winner !", byMatchIndex)

    byCount = 0
    dict mapKills
    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = prelim.m_mapIndividualPrelim.begin(); it != prelim.m_mapIndividualPrelim.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == it.second.charId:
                    if pPlayer.GetMatchIndex() == byMatchIndex:
                        mapKills.insert(

                        #update players state to normal
                        pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_NONE)
                        CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MINORMATCH_PLAYER_STATE_NFY
                        res2.hPc = it.first
                        res2.byPcState = MATCH_MEMBER_STATE_NONE
                        packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                        prelim.m_pWorld.Broadcast(packet2)

        # -- Check if there are people with same amount of kills
        x = std.max_element(mapKills.begin(), mapKills.end(), [](const std.pair<HOBJECT, BYTE>& p1, const std.pair<HOBJECT, BYTE>& p2)

        prelim.m_mapSelection.insert(

        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Player %u has the most kills %u", byMatchIndex, x.first, x.second)

        #check if some other have the same amount of kills... Then add to selection
        for d in :map<HOBJECT, BYTE>.iterator it = mapKills.begin(); it != mapKills.end(); it += 1:
            if it.first != x.first and it.second == x.second:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Player %u has the same amount of kills %u as the leader %u", byMatchIndex, it.first, x.second, x.first)
                prelim.m_mapSelection.insert(
    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
        dict mapMemberCount

        for d in :map<JOINID, sPARTY_INFO>.iterator it = prelim.m_mapTeamPrelim.begin(); it != prelim.m_mapTeamPrelim.end(); it += 1:
            partyInfo = &it.second

            mapKills.insert(
            mapMemberCount.insert(

            for i in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[i])
                if pPlayer:
                    if pPlayer.GetCharID() == partyInfo.charId[i]:
                        if pPlayer.GetMatchIndex() == byMatchIndex:
                            #update players state to normal
                            pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_NONE)

                            CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = GU_MATCH_MINORMATCH_PLAYER_STATE_NFY
                            res2.hPc = it.first
                            res2.byPcState = MATCH_MEMBER_STATE_NONE
                            packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
                            prelim.m_pWorld.Broadcast(packet2)

        # -- Check if there are people with same amount of kills
        x = std.max_element(mapKills.begin(), mapKills.end(), [](const std.pair<unsigned int, BYTE>& p1, const std.pair<unsigned int, BYTE>& p2)

        prelim.m_mapSelection.insert(

        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Party %u has the most kills %u", byMatchIndex, x.first, x.second)

        #check if some other have the same amount of kills... Then add to selection
        for d in :map<unsigned int, BYTE>.iterator it = mapKills.begin(); it != mapKills.end(); it += 1:
            if it.first != x.first and it.second == x.second:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Party %u has the same amount of kills %u as the leader %u", byMatchIndex, it.first, x.second, x.first)
                prelim.m_mapSelection.insert(

        if prelim.m_mapSelection.size() > 1 and x.second == 0:  # if multiple team inside and everyone has 0 kills then filter m_mapSelection with who have the most members
            prelim.m_mapSelection.clear()

            # -- Get team with most members
            y = std.max_element(mapMemberCount.begin(), mapMemberCount.end(), [](const std.pair<unsigned int, BYTE>& p1, const std.pair<unsigned int, BYTE>& p2)

            prelim.m_mapSelection.insert(

            #check if some other have the same amount of members... Then add to selection
            for d in :map<unsigned int, BYTE>.iterator it = mapMemberCount.begin(); it != mapMemberCount.end(); it += 1:
                if it.first != y.first and it.second == y.second:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Party %u has the same amount of members %u as the leader %u", byMatchIndex, it.first, y.second, y.first)
                    prelim.m_mapSelection.insert(
    else:
        pass  # TODO(snake): port the rest of this
        # DEBUG

    # -- Decide if we go selection or nah
    if prelim.m_mapSelection.size() == 1:
        prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_FINISH
    else:
        prelim.m_byMatchState = BUDOKAI_MINORMATCH_STATE_STAGE_SELECTION

def MinorMatchSelection(self, prelim, byMatchIndex) -> None:
    CNtlPacket packet(len(sGU_MATCH_MINORMATCH_SELECTION_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_MATCH_MINORMATCH_SELECTION_NFY
    res.byTeamCount = 0
    res.teamWinner = INVALID_TEAMTYPE

    #dice manager
    dice: "CDiceManager" = None

    dict.iterator winner = prelim.m_mapSelection.begin()

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<unsigned int, BYTE>.iterator it = winner; it != prelim.m_mapSelection.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetMatchIndex() == byMatchIndex:
                    it.second = dice.RollDice()

                    if it.second >= winner.second:
                        winner = it
                        res.teamWinner = pPlayer.GetBudokaiTeamType()
                        prelim.wPrelimWinner = pPlayer.GetJoinID()

                    res.aSelection[res.byTeamCount].teamType = pPlayer.GetBudokaiTeamType()
                    res.aSelection[res.byTeamCount += 1].byNumber = it.second

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Selection: Player %u, dice %u", byMatchIndex, it.first, it.second)

        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Selection Winner: Player = %u, dice = %u, byTeamCount = %u", byMatchIndex, winner.first, winner.second, res.byTeamCount)
    else:
        for d in :map<unsigned int, BYTE>.iterator it = winner; it != prelim.m_mapSelection.end(); it += 1:
            dict.iterator it2 = prelim.m_mapTeamPrelim.find(it.first)
            if it2 != prelim.m_mapTeamPrelim.end():
                partyInfo = &it2.second

                it.second = dice.RollDice()

                if it.second >= winner.second:
                    winner = it
                    res.teamWinner = partyInfo.teamType
                    prelim.wPrelimWinner = partyInfo.joinId

                res.aSelection[res.byTeamCount].teamType = partyInfo.teamType
                res.aSelection[res.byTeamCount += 1].byNumber = it.second

                ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Selection: Player %u, dice %u", byMatchIndex, it.first, it.second)

        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Selection Winner: Party = %u, dice = %u, byTeamCount = %u", byMatchIndex, winner.first, winner.second, res.byTeamCount)

    packet.SetPacketLen(len(sGU_MATCH_MINORMATCH_SELECTION_NFY))
    prelim.m_pWorld.Broadcast(packet)


def MinorMatchStageFinish(self, prelim, byMatchIndex) -> None:
    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STAGE_FINISH_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_MATCH_MINORMATCH_STAGE_FINISH_NFY
    res2.wStageWinner = INVALID_TEAMTYPE
    res2.byStageResult = INVALID_MATCH_RESULT

    dict.iterator winner = prelim.m_mapSelection.begin()

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        pPlayer = g_pObjectManager.GetPC(winner.first)
        if pPlayer:
            if pPlayer.GetMatchIndex() == byMatchIndex:
                res2.wStageWinner = pPlayer.GetBudokaiTeamType()
                res2.byStageResult = MATCH_RESULT_WIN

                prelim.wPrelimWinner = pPlayer.GetJoinID()
    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
        dict.iterator it2 = prelim.m_mapTeamPrelim.find(winner.first)
        if it2 != prelim.m_mapTeamPrelim.end():
            partyInfo = &it2.second

            res2.wStageWinner = partyInfo.teamType
            res2.byStageResult = MATCH_RESULT_WIN

            prelim.wPrelimWinner = partyInfo.joinId
    else:
        pass  # TODO(snake): port the rest of this
        # debug

    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Winner = %u, TeamType = %u", byMatchIndex, prelim.wPrelimWinner, res2.wStageWinner)

    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STAGE_FINISH_NFY))
    prelim.m_pWorld.Broadcast(packet2)

def MinorMatchMatchFinish(self, prelim, byMatchIndex) -> None:
    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_MATCH_FINISH_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_MATCH_MINORMATCH_MATCH_FINISH_NFY
    res2.wMatchWinner = INVALID_MATCH_TEAM_TYPE
    res2.byMatchResult = INVALID_MATCH_RESULT
    res2.byKillCount = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        it2 = m_mapIndividual.find(prelim.wPrelimWinner)
        if it2 != m_mapIndividual.end():
            pPlayer = g_pObjectManager.FindByChar(it2.second.charId)
            if pPlayer:
                if pPlayer.GetMatchIndex() == byMatchIndex:
                    res2.wMatchWinner = pPlayer.GetBudokaiTeamType()

                    #Add prelim winner to tournament
                    data = sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA
                    data.bDojoRecommender = it2.second.bDojoRecommender
                    data.byClass = pPlayer.GetClass()
                    data.byLevel = pPlayer.GetLevel()
                    data.byMinorMatch_MatchIndex = it2.second.byMinorMatch_MatchIndex
                    data.charId = pPlayer.GetCharID()
                    data.fRankPoint = it2.second.fPoint
                    data.wJoinId = it2.first
                    data.wRankBattleDrawCount = pPlayer.GetRankBattleScoreInfo().dwDraw
                    data.wRankBattleLoseCount = pPlayer.GetRankBattleScoreInfo().dwLose
                    data.wRankBattleWinCount = pPlayer.GetRankBattleScoreInfo().dwWin
                    NTL_SAFE_WCSCPY(data.wszCharName, pPlayer.GetCharName())
                    NTL_SAFE_WCSCPY(data.wszGuildName, pPlayer.GetGuildName())

                    m_mapIndividualTournament.insert(

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Add Player to Tournament. CharID = %u, bDojoRecommender = %u, fRankPoint = %f, wJoinId = %u", byMatchIndex, data.charId, data.bDojoRecommender, data.fRankPoint, data.wJoinId)

                    dict.iterator it = prelim.m_mapIndividualPrelim.find(pPlayer.GetID())
                    if it != prelim.m_mapIndividualPrelim.end():
                        res2.byMatchResult = MATCH_RESULT_WIN
                        res2.byKillCount = it.second.byKills
    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
        it2 = m_mapTeam.find(prelim.wPrelimWinner)
        if it2 != m_mapTeam.end():
            pJoinInfo = &m_mapJoinInfo.find(prelim.wPrelimWinner).second

            #Add prelim winner to tournament
            data = sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA
            data.byMinorMatch_MatchIndex = it2.second.byMinorMatch_MatchIndex
            data.wJoinId = it2.second.wJoinId
            NTL_SAFE_WCSCPY(data.wszTeamName, it2.second.wszTeamName)
            data.byMemberCount = 0

            for byMemberCount in range(0, NTL_MAX_MEMBER_IN_PARTY):
                if it2.second.aMembers[byMemberCount] == INVALID_CHARACTERID or it2.second.aMembers[byMemberCount] == 0:
                    break

                data.aMembers[data.byMemberCount].charId = it2.second.aMembers[byMemberCount]
                data.aMembers[data.byMemberCount].byClass = pJoinInfo.sTeamInfo.aMemberInfo[byMemberCount].byClass
                data.aMembers[data.byMemberCount].byLevel = pJoinInfo.sTeamInfo.aMemberInfo[byMemberCount].byLevel
                data.aMembers[data.byMemberCount].fRankPoint = pJoinInfo.sTeamInfo.aMemberInfo[byMemberCount].fPoint
                NTL_SAFE_WCSCPY(data.aMembers[data.byMemberCount].wszCharName, pJoinInfo.sTeamInfo.aMemberInfo[byMemberCount].wszName)

                data += 1.byMemberCount

            m_mapTeamTournament.insert(

            ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Add Party to Tournament. wJoinId = %u", byMatchIndex, data.wJoinId)

            dict.iterator it = prelim.m_mapTeamPrelim.find(prelim.wPrelimWinner)
            if it != prelim.m_mapTeamPrelim.end():
                res2.byMatchResult = MATCH_RESULT_WIN
                res2.byKillCount = it.second.byKills
                res2.wMatchWinner = it.second.teamType
    else:
        pass  # TODO(snake): port the rest of this
        # debug

    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_MATCH_FINISH_NFY))
    prelim.m_pWorld.Broadcast(packet2)


    # -- Give Winner Reward
    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = prelim.m_mapIndividualPrelim.begin(); it != prelim.m_mapIndividualPrelim.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetMatchIndex() == byMatchIndex:
                    dwMudosaPoints = 0
                    itemIdx = INVALID_TBLIDX
                    byItemCount = 0

                    if pPlayer.GetJoinID() == prelim.wPrelimWinner:  #prelim winner receives different reward
                        m_mapPrelimWinners.insert(

                        if m_type == BUDOKAI_TYPE_JUNIOR:
                            dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.sMinorMatch.dwBaseMudosaPoint + m_pTableInfo.sJuniorIndividualReward.sMinorMatch.dwWinnerMudosaPoint + (m_pTableInfo.sJuniorIndividualReward.sMinorMatch.dwKillCountPoint * info.byKills)
                            itemIdx = m_pTableInfo.sJuniorIndividualReward.sMinorMatch.winnerItem
                            byItemCount = m_pTableInfo.sJuniorIndividualReward.sMinorMatch.byWinerItemStackCount
                        else:
                            dwMudosaPoints = m_pTableInfo.sIndividualReward.sMinorMatch.dwBaseMudosaPoint + m_pTableInfo.sIndividualReward.sMinorMatch.dwWinnerMudosaPoint + (m_pTableInfo.sIndividualReward.sMinorMatch.dwKillCountPoint * info.byKills)
                            itemIdx = m_pTableInfo.sIndividualReward.sMinorMatch.winnerItem
                            byItemCount = m_pTableInfo.sIndividualReward.sMinorMatch.byWinerItemStackCount
                    else:
                        if m_type == BUDOKAI_TYPE_JUNIOR:
                            dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.sMinorMatch.dwBaseMudosaPoint + (m_pTableInfo.sJuniorIndividualReward.sMinorMatch.dwKillCountPoint * info.byKills)
                            itemIdx = m_pTableInfo.sJuniorIndividualReward.sMinorMatch.loserItem
                            byItemCount = m_pTableInfo.sJuniorIndividualReward.sMinorMatch.byLoserItemStackCount
                        else:
                            dwMudosaPoints = m_pTableInfo.sIndividualReward.sMinorMatch.dwBaseMudosaPoint + (m_pTableInfo.sIndividualReward.sMinorMatch.dwKillCountPoint * info.byKills)
                            itemIdx = m_pTableInfo.sIndividualReward.sMinorMatch.loserItem
                            byItemCount = m_pTableInfo.sIndividualReward.sMinorMatch.byLoserItemStackCount

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. CharID %u Receive Prelim Reward. dwMudosaPoints = %u, itemIdx = %u, byItemCount = %u, byKills = %u", byMatchIndex, pPlayer.GetCharID(), dwMudosaPoints, itemIdx, byItemCount, info.byKills)

                    pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                    if itemIdx != INVALID_TBLIDX:
                        g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)
    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = prelim.m_mapTeamPrelim.begin(); it != prelim.m_mapTeamPrelim.end(); it += 1:
            partyInfo = &it.second

            dwMudosaPoints = 0
            itemIdx = INVALID_TBLIDX
            byItemCount = 0

            if partyInfo.joinId == prelim.wPrelimWinner:  #prelim winner receives different reward
                m_mapPrelimWinners.insert(

                if m_type == BUDOKAI_TYPE_JUNIOR:
                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwBaseMudosaPoint + m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwWinnerMudosaPoint + (m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sJuniorTeamReward.sMinorMatch.winnerItem
                    byItemCount = m_pTableInfo.sJuniorTeamReward.sMinorMatch.byWinerItemStackCount
                else:
                    dwMudosaPoints = m_pTableInfo.sTeamReward.sMinorMatch.dwBaseMudosaPoint + m_pTableInfo.sTeamReward.sMinorMatch.dwWinnerMudosaPoint + (m_pTableInfo.sTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sTeamReward.sMinorMatch.winnerItem
                    byItemCount = m_pTableInfo.sTeamReward.sMinorMatch.byWinerItemStackCount
            else:
                if m_type == BUDOKAI_TYPE_JUNIOR:
                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwBaseMudosaPoint + (m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sJuniorTeamReward.sMinorMatch.loserItem
                    byItemCount = m_pTableInfo.sJuniorTeamReward.sMinorMatch.byLoserItemStackCount
                else:
                    dwMudosaPoints = m_pTableInfo.sTeamReward.sMinorMatch.dwBaseMudosaPoint + (m_pTableInfo.sTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sTeamReward.sMinorMatch.loserItem
                    byItemCount = m_pTableInfo.sTeamReward.sMinorMatch.byLoserItemStackCount

            ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Party %u Receive Prelim Reward. dwMudosaPoints = %u, itemIdx = %u, byItemCount = %u, byKills = %u", byMatchIndex, partyInfo.joinId, dwMudosaPoints, itemIdx, byItemCount, it.second)

            for byMemberCount in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID() and pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                    if itemIdx != INVALID_TBLIDX:
                        g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)
    else:
        pass  # TODO(snake): port the rest of this
        # debug

def MinorMatchEnd(self, prelim, byMatchIndex) -> None:
    app = g_pApp

    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. End. ", byMatchIndex)

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = prelim.m_mapIndividualPrelim.begin(); it != prelim.m_mapIndividualPrelim.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetMatchIndex() == byMatchIndex:
                    CNtlPacket packet(len(sGQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ))
                    res = packet.GetPacketData()
                    res.wOpCode = GQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ
                    res.wJoinId = pPlayer.GetJoinID()
                    res.byMatchIndex = byMatchIndex
                    res.byWinnerJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                    if pPlayer.GetJoinID() == prelim.wPrelimWinner:  #prelim winner will stay in budokai channel and add to torunament
                        dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
                        if it != m_mapJoinInfo.end():
                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Player %u JoinID %u. Set JoinResult = BUDOKAI_JOIN_RESULT_ENTER_32 ", byMatchIndex, pPlayer.GetCharID(), prelim.wPrelimWinner)

                            it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_32
                            res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_32
                        else:
                            ERR_LOG(LOG_GENERAL, "Could not find prelim winner in m_mapJoinInfo")
                    else:
                        dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
                        if it != m_mapJoinInfo.end():
                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Player %u. Set byJoinState = BUDOKAI_JOIN_STATE_DROPOUT, JoinResult = INVALID_BUDOKAI_JOIN_RESULT ", byMatchIndex, pPlayer.GetCharID())

                            it.second.byJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                            it.second.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                            res.byLoserJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                            res.byLoserResultCondition = INVALID_BUDOKAI_JOIN_RESULT
                        else:
                            ERR_LOG(LOG_GENERAL, "Could not find player in m_mapJoinInfo")

                    packet.SetPacketLen(len(sGQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet)

                    pPlayer.TeleportAnotherServer(prelim.m_pWorld.GetTbldat().outWorldLoc, pPlayer.GetCurDir(), prelim.m_pWorld.GetTbldat().outWorldTblidx, prelim.m_pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_BUDOKAI, pPlayer.GetPrevChannelID(), 0, False)
    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = prelim.m_mapTeamPrelim.begin(); it != prelim.m_mapTeamPrelim.end(); it += 1:
            partyInfo = &it.second

            CNtlPacket packet(len(sGQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ))
            res = packet.GetPacketData()
            res.wOpCode = GQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ
            res.wJoinId = partyInfo.joinId
            res.byMatchIndex = byMatchIndex
            res.byWinnerJoinResult = INVALID_BUDOKAI_JOIN_RESULT

            if partyInfo.joinId == prelim.wPrelimWinner:  #prelim winner will stay in budokai channel and add to torunament
                dict.iterator it = m_mapJoinInfo.find(partyInfo.joinId)
                if it != m_mapJoinInfo.end():
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Party %u Handle %u. Set JoinResult = BUDOKAI_JOIN_RESULT_ENTER_32 ", byMatchIndex, partyInfo.joinId, prelim.wPrelimWinner)

                    it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_32
                    res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_32
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find prelim winner in m_mapJoinInfo")
            else:
                dict.iterator it = m_mapJoinInfo.find(partyInfo.joinId)
                if it != m_mapJoinInfo.end():
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Party %u. Set byJoinState = BUDOKAI_JOIN_STATE_DROPOUT, JoinResult = INVALID_BUDOKAI_JOIN_RESULT ", byMatchIndex, partyInfo.joinId)

                    it.second.byJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                    it.second.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                    res.byLoserJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                    res.byLoserResultCondition = INVALID_BUDOKAI_JOIN_RESULT
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find player in m_mapJoinInfo")

            packet.SetPacketLen(len(sGQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)


            for byMemberCount in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID() and pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.TeleportAnotherServer(prelim.m_pWorld.GetTbldat().outWorldLoc, pPlayer.GetCurDir(), prelim.m_pWorld.GetTbldat().outWorldTblidx, prelim.m_pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_BUDOKAI, pPlayer.GetPrevChannelID(), 0, False)
    else:
        pass  # TODO(snake): port the rest of this
        # debug


def MinorMatchSpawnPlayerRandomPlace(self, pPlayer, bSpawnFromFaint) -> None:
    if pPlayer.GetCurWorld():
        pPlayer.ChangeAttackProgress(False)
        pPlayer.SetAttackTarget(INVALID_HOBJECT)

        #remove buffs
        pPlayer.GetBuffManager().RemoveAllBuff()

        #if transformed then cancel transformation
        if pPlayer.GetTransformationTbldat():
            pPlayer.CancelTransformation()

        if pPlayer.GetStateManager().GetConditionState() > 0:
            pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

        #re-calculate all stats
        pPlayer.GetCharAtt().CalculateAll()

        #restore lp/rp/rp/rp balls
        pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
        pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
        pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
        pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

        #remove target
        pPlayer.ChangeTarget(INVALID_HOBJECT)

        #clear cc reduction
        pPlayer.ClearCrowdControlReduction()


        CNtlVector vRandLoc(pPlayer.GetCurLoc())
        vRandLoc.x = RandomRangeF(pPlayer.GetCurWorld().GetTbldat().vBattleStartLoc.x, pPlayer.GetCurWorld().GetTbldat().vBattleEndLoc.x)
        vRandLoc.z = RandomRangeF(pPlayer.GetCurWorld().GetTbldat().vBattleStartLoc.z, pPlayer.GetCurWorld().GetTbldat().vBattleEndLoc.z)

        if bSpawnFromFaint:
            pPlayer.SetIsReviving(True)

            pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_RESCUE)

            CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_MATCH_MINORMATCH_PLAYER_STATE_NFY
            res2.hPc = pPlayer.GetID()
            res2.byPcState = pPlayer.GetBudokaiPcState()
            packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
            pPlayer.GetCurWorld().Broadcast(packet2)

            pPlayer.StartTeleport(vRandLoc, pPlayer.GetCurDir(), pPlayer.GetWorldID(), TELEPORT_TYPE_MINORMATCH)
        else:
            pPlayer.SetCurLoc(vRandLoc)
            pPlayer.SendCharStateSpawning(TELEPORT_TYPE_MINORMATCH, True, False)

            pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_NORMAL)

def TickProcessMajorMatch(self, dwTickDif, curTime) -> None:
    for d in :map<BYTE, sTOURNAMENT_MATCH*>.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.begin(); it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end(); it += 1:
        match = it.second

        if match.bEnd == True:
            continue

        match.m_dwMatchTickCount = UnsignedSafeDecrease<DWORD>(match.m_dwMatchTickCount, dwTickDif)

        match match.m_byMatchState:
            case BUDOKAI_MAJORMATCH_STATE_NONE:
                if match.m_dwMatchTickCount == 0:
                    match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_NONE -> BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH
                    res2.bIsEnter = False  #false = the score picture goes away
                    res2.byStage = match.byStage
                    res2.dwRemainTime = match.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MAJORMATCH_STATE_WAIT:
                if match.m_dwMatchTickCount == 0 or match.m_byCount >= match.m_byTotalCount:
                    if match.m_byCount == 0 or match.m_byTotalCount == 0:  #if none inside, then end directly
                        match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_END

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_WAIT -> BUDOKAI_MAJORMATCH_STATE_END, m_dwMatchTickCount = %u, m_byCount = %u, m_byTotalCount = %u", it.first, match.m_dwMatchTickCount, match.m_byCount, match.m_byTotalCount)
                    else:  #begin
                        match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_MATCH_READY
                        match.m_dwMatchTickCount = 5000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_WAIT -> BUDOKAI_MAJORMATCH_STATE_MATCH_READY, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        #send player info
                        SendMajorMatchTeamInfo(it.first, match)

                        #reset player shit
                        ResetPlayerMajorMatch(match, it.first, False)

                        CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_MATCH_READY
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MAJORMATCH_STATE_DIRECTION:
                if match.m_dwMatchTickCount == 0:
                    if MajorMatchCheckPlayerCount(match, it.first) == True:
                        match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_READY
                        match.m_dwMatchTickCount = 5000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_DIRECTION -> BUDOKAI_MAJORMATCH_STATE_STAGE_READY, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_READY
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MAJORMATCH_STATE_MATCH_READY:
                if match.m_dwMatchTickCount == 0:
                    match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_DIRECTION
                    match.m_dwMatchTickCount = 25000

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_MATCH_READY -> BUDOKAI_MAJORMATCH_STATE_DIRECTION, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_DIRECTION
                    res2.bIsEnter = True
                    res2.byStage = match.byStage
                    res2.dwRemainTime = match.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MAJORMATCH_STATE_STAGE_READY:
                if match.m_dwMatchTickCount == 0:
                    match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_RUN

                    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                        match.m_dwMatchTickCount = 3 * 60 * 1000  # 3 minutes
                    else:
                        match.m_dwMatchTickCount = 4 * 60 * 1000  # 4 minutes


                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_STAGE_READY -> BUDOKAI_MAJORMATCH_STATE_STAGE_RUN, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                    #update players state to normal
                    MajorMatchUpdatePlayersState(match, it.first, MATCH_MEMBER_STATE_NORMAL)

                    #this packet will show "START"
                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_RUN
                    res2.bIsEnter = True
                    res2.byStage = match.byStage
                    res2.dwRemainTime = match.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
                if MajorMatchCheckPlayerCount(match, it.first) == True:
                    #progress fight
                    if ProcessMajorMatch(match, it.first, dwTickDif) == True:
                        if match.m_dwMatchTickCount == 0:
                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_STAGE_RUN -> BUDOKAI_MAJORMATCH_STATE_NONE, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                            MajorMatchTimeEnd(match, it.first)
            break
            case BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
                if match.m_dwMatchTickCount == 0:
                    ResetPlayerMajorMatch(match, it.first, True)

                    #check if match done. Otherwise continue
                    if match.bFinishMatch == False:
                        match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_READY
                        match.m_dwMatchTickCount = 3000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH -> BUDOKAI_MAJORMATCH_STATE_STAGE_READY, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_STAGE_READY
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
                    else:
                        match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH -> BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH:
                if match.m_dwMatchTickCount == 0:
                    match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_END
                    match.m_dwMatchTickCount = 15000

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u, byState BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH -> BUDOKAI_MAJORMATCH_STATE_END, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_END
                    res2.bIsEnter = True
                    res2.byStage = match.byStage
                    res2.dwRemainTime = match.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                    match.m_pWorld.Broadcast(packet2)

                    MajorMatchMatchFinish(match, it.first)

                    AddIndividualToNextRound(match, it.first, match.data.wWinnerTeam)
            break

            case BUDOKAI_MAJORMATCH_STATE_END:
                if match.m_dwMatchTickCount == 0:
                    match.bEnd = True
                    MajorMatchEnd(match, it.first)

                    m_aTournamentMatch[m_eMatchDepth].byMatchCountEnd += 1
            break

            case _:
                ERR_LOG(LOG_GENERAL, "Unknown match state %u", match.m_byMatchState)

def StartMajorMatchTeleport(self) -> None:
    app = g_pApp

    ERR_LOG(LOG_GENERAL, "BUDOKAI: StartMajorMatchTeleport: m_eMatchDepth = %u", m_eMatchDepth)

    i = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        CNtlPacket packet(len(sGT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY
        res.byServerChannelId = DOJO_CHANNEL_INDEX
        res.byServerIndex = 0
        memset(res.aTeleportData, 0, len(res.aTeleportData))

        for d in :map<BYTE, sTOURNAMENT_MATCH*>.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.begin(); it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end(); it += 1:
            dict.iterator it2 = m_mapIndividualTournament.find(it.second.data.wJoinId1)
            if it2 != m_mapIndividualTournament.end():
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Success StartMajorMatchTeleport: i = %u, WorldTblix = %u, CharID = %u, WorldId = %u, JoinID1 = %u", i, m_pTableInfo.sIndividualWorldTblidx.majorMatch, it2.second.charId, it.second.m_pWorld.GetID(), it.second.data.wJoinId1)

                res.aTeleportData[i].worldTblidx = m_pTableInfo.sIndividualWorldTblidx.majorMatch
                res.aTeleportData[i].byPlayerCount = 1
                res.aTeleportData[i].aPlayers[0] = it2.second.charId
                res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartMajorMatchTeleport: i = %u, WorldTblix = %u, JoinID1 = %u", i, m_pTableInfo.sIndividualWorldTblidx.majorMatch, it.second.data.wJoinId1)

            if it.second.data.wJoinId2 != INVALID_TEAMTYPE:
                dict.iterator it3 = m_mapIndividualTournament.find(it.second.data.wJoinId2)
                if it3 != m_mapIndividualTournament.end():
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Success StartMajorMatchTeleport: i = %u, WorldTblix = %u, CharID = %u, WorldId = %u, JoinID2 = %u", i, m_pTableInfo.sIndividualWorldTblidx.majorMatch, it3.second.charId, it.second.m_pWorld.GetID(), it.second.data.wJoinId2)

                    res.aTeleportData[i].worldTblidx = m_pTableInfo.sIndividualWorldTblidx.majorMatch
                    res.aTeleportData[i].byPlayerCount = 1
                    res.aTeleportData[i].aPlayers[0] = it3.second.charId
                    res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartMajorMatchTeleport: i = %u, WorldTblix = %u, JoinID2 = %u", i, m_pTableInfo.sIndividualWorldTblidx.majorMatch, it.second.data.wJoinId2)

            if i == BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT:
                break

        packet.SetPacketLen(len(sGT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
        app.SendTo(app.GetChatServerSession(), packet)
    else:
        CNtlPacket packet(len(sGT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY
        res.byServerChannelId = DOJO_CHANNEL_INDEX
        res.byServerIndex = 0
        memset(res.aTeleportData, 0, len(res.aTeleportData))

        for d in :map<BYTE, sTOURNAMENT_MATCH*>.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.begin(); it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end(); it += 1:
            dict.iterator it2 = m_mapTeamTournament.find(it.second.data.wJoinId1)
            if it2 != m_mapTeamTournament.end():
                res.aTeleportData[i].worldTblidx = m_pTableInfo.sTeamWorldTblidx.majorMatch
                res.aTeleportData[i].byTeamCount = 1

                for memberCnt in range(0, it2.second.byMemberCount):
                    res.aTeleportData[i].aTeamList[0].charId[res.aTeleportData[i].aTeamList[0].byCount] = it2.second.aMembers[memberCnt].charId
                    res.aTeleportData[i].aTeamList[0].byCount += 1

                res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartMajorMatchTeleport: i = %u, WorldTblix = %u, JoinID1 = %u", i, m_pTableInfo.sTeamWorldTblidx.majorMatch, it.second.data.wJoinId1)

            if it.second.data.wJoinId2 != INVALID_TEAMTYPE:
                dict.iterator it3 = m_mapTeamTournament.find(it.second.data.wJoinId2)
                if it3 != m_mapTeamTournament.end():
                    res.aTeleportData[i].worldTblidx = m_pTableInfo.sTeamWorldTblidx.majorMatch
                    res.aTeleportData[i].byTeamCount = 1

                    for memberCnt in range(0, it3.second.byMemberCount):
                        res.aTeleportData[i].aTeamList[0].charId[res.aTeleportData[i].aTeamList[0].byCount] = it3.second.aMembers[memberCnt].charId
                        res.aTeleportData[i].aTeamList[0].byCount += 1

                    res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartMajorMatchTeleport: i = %u, WorldTblix = %u, JoinID2 = %u", i, m_pTableInfo.sTeamWorldTblidx.majorMatch, it.second.data.wJoinId2)

            if i == BUDOKAI_MAX_TEAM_MATCH_COUNT:
                break

        packet.SetPacketLen(len(sGT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
        app.SendTo(app.GetChatServerSession(), packet)

def SendMajorMatchTeamInfo(self, byMatchIndex, match) -> None:
    sData: "sVARIABLE_DATA" = None
    sData.Init(1024)

    i = 0
    wTeamInfo_var = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        info = [None] * 2  # was sMATCH_MINORMATCH_TEAM_INFO_VAR[2]

        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer and pPlayer.GetMatchIndex() == byMatchIndex:
                it2 = m_mapIndividual.find(pPlayer.GetJoinID())
                if it2 != m_mapIndividual.end():
                    info[i].wTeamType = GetIndividualTeamType(it2.second.charId)

                    pPlayer.SetBudokaiTeamType(info[i].wTeamType)

                    if info[i].wTeamType == MATCH_TEAM_TYPE_TEAM1:
                        match.m_byTeam1PlayerCount += 1
                    elif info[i].wTeamType == MATCH_TEAM_TYPE_TEAM2:
                        match.m_byTeam2PlayerCount += 1

                    info[i].wTeamName_var = 0
                    info[i].bDojoRecommender = it2.second.bDojoRecommender
                    info[i].byMemberCount = 1

                    m_wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
                    m_wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

                    NTL_SAFE_WCSCPY(m_wszCharName, pPlayer.GetCharName())
                    NTL_SAFE_WCSCPY(m_wszGuildName, pPlayer.GetGuildName())

                    memberInfo = [None] * 1  # was sMATCH_MEMBER_STATE_INFO[1]
                    memberInfo[0].handle = pPlayer.GetID()
                    memberInfo[0].byState = pPlayer.GetBudokaiPcState()
                    memberInfo[0].byLevel = pPlayer.GetLevel()
                    memberInfo[0].byClass = pPlayer.GetClass()
                    memberInfo[0].wGuildName = sData.Write(len(m_wszGuildName), m_wszGuildName)
                    memberInfo[0].wWinCount = pPlayer.GetRankBattleScoreInfo().dwWin
                    memberInfo[0].wDrawCount = pPlayer.GetRankBattleScoreInfo().dwDraw
                    memberInfo[0].wLoseCount = pPlayer.GetRankBattleScoreInfo().dwLose
                    memberInfo[0].wCharName = sData.Write(len(m_wszCharName), m_wszCharName)

                    info[i].wTeamName_var = sData.Write(len(m_wszCharName), m_wszCharName)
                    info[i].wMembers_var = sData.Write(len(memberInfo), memberInfo)

                    i += 1

        wTeamInfo_var = sData.Write(len(info), info)
    else:
        info = [None] * 2  # was sMATCH_MINORMATCH_TEAM_INFO_VAR[2]
        charName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
        partyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]

        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            memberInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sMATCH_MEMBER_STATE_INFO[NTL_MAX_MEMBER_IN_PARTY]
            memset(memberInfo, -1, len(memberInfo))

            info[i].wTeamType = GetIndividualTeamType(it.first)

            partyInfo.teamType = info[i].wTeamType

            info[i].wTeamName_var = 0
            info[i].bDojoRecommender = False
            info[i].byMemberCount = 0

            NTL_SAFE_WCSCPY(partyName, partyInfo.m_wszTeamName)
            info[i].wTeamName_var = sData.Write(len(partyName), partyName)

            for memberCnt in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[memberCnt])
                if pPlayer and pPlayer.GetCharID() == partyInfo.charId[memberCnt]:
                    NTL_SAFE_WCSCPY(charName, pPlayer.GetCharName())

                    pPlayer.SetBudokaiTeamType(info[i].wTeamType)

                    if info[i].wTeamType == MATCH_TEAM_TYPE_TEAM1:
                        match.m_byTeam1PlayerCount += 1
                    elif info[i].wTeamType == MATCH_TEAM_TYPE_TEAM2:
                        match.m_byTeam2PlayerCount += 1

                    memberInfo[info[i].byMemberCount].handle = pPlayer.GetID()
                    memberInfo[info[i].byMemberCount].byState = pPlayer.GetBudokaiPcState()
                    memberInfo[info[i].byMemberCount].byLevel = pPlayer.GetLevel()
                    memberInfo[info[i].byMemberCount].byClass = pPlayer.GetClass()
                    memberInfo[info[i].byMemberCount].wGuildName = INVALID_WORD
                    memberInfo[info[i].byMemberCount].wWinCount = pPlayer.GetRankBattleScoreInfo().dwWin
                    memberInfo[info[i].byMemberCount].wDrawCount = pPlayer.GetRankBattleScoreInfo().dwDraw
                    memberInfo[info[i].byMemberCount].wLoseCount = pPlayer.GetRankBattleScoreInfo().dwLose
                    memberInfo[info[i].byMemberCount += 1].wCharName = sData.Write(len(charName), charName)

            info[i].wMembers_var = sData.Write(len(memberInfo), memberInfo)

            i += 1

        wTeamInfo_var = sData.Write(len(info), info)

    wPacketSize = sData.GetPacketSize(len(sGU_MATCH_MAJORMATCH_TEAM_INFO_NFY))

    CNtlPacket packet(wPacketSize)
    res = packet.GetPacketData()
    res.wOpCode = GU_MATCH_MAJORMATCH_TEAM_INFO_NFY
    res.byMatchIndex = byMatchIndex
    res.byMatchDepth = m_eMatchDepth
    res.byTeamCount = i
    res.wTeamInfo_var = wTeamInfo_var
    sData.CopyTo(res.sData, sData.GetDataSize())
    match.m_pWorld.Broadcast(packet)

    ERR_LOG(LOG_GENERAL,"Budokai: wPacketSize %u, sData.GetDataSize() %u, byTeamCount %u \n", wPacketSize, sData.GetDataSize(), res.byTeamCount)

def MajorMatchUpdatePlayersState(self, match, byMatchIndex, byState) -> None:
    for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
        pPlayer = g_pObjectManager.GetPC(it.first)
        if pPlayer:
            if pPlayer.GetCharID() == it.second.charId:
                if pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.SetBudokaiPcState(byState)

                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
                    res2.hPc = it.first
                    res2.byPcState = byState
                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                    match.m_pWorld.Broadcast(packet2)
                else:
                    ERR_LOG(LOG_GENERAL, "Player has different match index %u != %u", pPlayer.GetMatchIndex(), byMatchIndex)
            else:
                ERR_LOG(LOG_GENERAL, "Player has different char id %u != %u", pPlayer.GetCharID(), it.second.charId)
        else:
            ERR_LOG(LOG_GENERAL, "Could not find player")

def ProcessMajorMatch(self, match, byMatchIndex, dwTickDif) -> "bool":
    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == info.charId:
                    if pPlayer.GetMatchIndex() == byMatchIndex:
                        if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL:
                            if IsInsideArena(pPlayer.GetCurLoc(), pPlayer.GetCurWorld()) == False:
                                pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_OUTOFAREA)

                                CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                                res2 = packet2.GetPacketData()
                                res2.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
                                res2.hPc = pPlayer.GetID()
                                res2.byPcState = MATCH_MEMBER_STATE_OUTOFAREA
                                packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                                match.m_pWorld.Broadcast(packet2)

                                # --- Lose Round
                                wMatchWinner = (pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1) ? MATCH_TEAM_TYPE_TEAM2 : MATCH_TEAM_TYPE_TEAM1

                                UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, wMatchWinner)

                                return False
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            for i in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[i])
                if pPlayer:
                    if pPlayer.GetCharID() == partyInfo.charId[i]:
                        if pPlayer.GetMatchIndex() == byMatchIndex:
                            if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL:
                                if IsInsideArena(pPlayer.GetCurLoc(), pPlayer.GetCurWorld()) == False:
                                    pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_OUTOFAREA)

                                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                                    res2 = packet2.GetPacketData()
                                    res2.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
                                    res2.hPc = pPlayer.GetID()
                                    res2.byPcState = MATCH_MEMBER_STATE_OUTOFAREA
                                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                                    match.m_pWorld.Broadcast(packet2)

                                    if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                                        match.m_byTeam1UnavailablePlayerCount += 1

                                        if match.m_byTeam1UnavailablePlayerCount >= match.m_byTeam1PlayerCount:
                                            UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM2)
                                            return False
                                    elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                                        match.m_byTeam2UnavailablePlayerCount += 1

                                        if match.m_byTeam2UnavailablePlayerCount >= match.m_byTeam2PlayerCount:
                                            UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM1)
                                            return False

    return True

def UpdateMajorMatchScore(self, match, byMatchIndex, byMatchResult, wMatchWinner, byWins=1*/) -> None:
    if wMatchWinner == MATCH_TEAM_TYPE_TEAM1:
        match.data.byScore1 += byWins
        if match.data.byScore1 > 2:
            match.data.byScore1 = 2
    else:
        match.data.byScore2 += byWins
        if match.data.byScore2 > 2:
            match.data.byScore2 = 2

    CNtlPacket packet(len(sGU_MATCH_MAJORMATCH_STAGE_FINISH_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_MATCH_MAJORMATCH_STAGE_FINISH_NFY
    res.sMatchScore.byTeam1 = match.data.byScore1
    res.sMatchScore.byTeam2 = match.data.byScore2
    res.byStageResult = byMatchResult
    res.wStageWinner = wMatchWinner
    res.bIsObserver = False
    res.nGetPoint = False
    packet.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STAGE_FINISH_NFY))
    match.m_pWorld.Broadcast(packet)

    match.byStage += byWins

    #update players state to none
    MajorMatchUpdatePlayersState(match, byMatchIndex, MATCH_MEMBER_STATE_NONE)

    #check if match finish
    if match.data.byScore1 >= 2 or match.data.byScore2 >= 2:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u. Winner-Team = %u. Score1 = %u, Score2 = %u, byMatchResult = %u ", byMatchIndex, wMatchWinner, match.data.byScore1, match.data.byScore2, byMatchResult)

        match.bFinishMatch = True

    match.m_byMatchState = BUDOKAI_MAJORMATCH_STATE_NONE
    match.m_dwMatchTickCount = 5000

    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
    res2.byMatchState = BUDOKAI_MAJORMATCH_STATE_NONE
    res2.bIsEnter = True
    res2.byStage = match.byStage
    res2.dwRemainTime = match.m_dwMatchTickCount
    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
    match.m_pWorld.Broadcast(packet2)


def ResetPlayerMajorMatch(self, match, byMatchIndex, bSpawn) -> None:
    match.m_byTeam1UnavailablePlayerCount = 0
    match.m_byTeam2UnavailablePlayerCount = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == info.charId:
                    if pPlayer.GetMatchIndex() == byMatchIndex:
                        pPlayer.ChangeAttackProgress(False)
                        pPlayer.SetAttackTarget(INVALID_HOBJECT)

                        #remove buffs
                        pPlayer.GetBuffManager().RemoveAllBuff()

                        #if transformed then cancel transformation
                        if pPlayer.GetTransformationTbldat():
                            pPlayer.CancelTransformation()

                        if pPlayer.GetStateManager().GetConditionState() > 0:
                            pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

                        #re-calculate all stats
                        pPlayer.GetCharAtt().CalculateAll()

                        vNewLoc: "CNtlVector" = None

                        if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                            vNewLoc = m_pTableInfo.aMajorLoc[0].vLoc
                            pPlayer.SetCurDir(m_pTableInfo.aMajorLoc[0].vDir)
                        elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                            vNewLoc = m_pTableInfo.aMajorLoc[5].vLoc
                            pPlayer.SetCurDir(m_pTableInfo.aMajorLoc[5].vDir)
                        pPlayer.SetIsReviving(False)

                        #restore lp/rp/rp/rp balls
                        pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
                        pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
                        pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
                        pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

                        #remove target
                        pPlayer.ChangeTarget(INVALID_HOBJECT)

                        #clear cc reduction
                        pPlayer.ClearCrowdControlReduction()

                        if bSpawn:
                            pPlayer.StartTeleport(vNewLoc, pPlayer.GetCurDir(), match.m_pWorld.GetID(), TELEPORT_TYPE_MAJORMATCH)
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            for i in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[i])
                if pPlayer:
                    if pPlayer.GetCharID() == partyInfo.charId[i]:
                        if pPlayer.GetMatchIndex() == byMatchIndex:
                            pPlayer.ChangeAttackProgress(False)
                            pPlayer.SetAttackTarget(INVALID_HOBJECT)

                            #remove buffs
                            pPlayer.GetBuffManager().RemoveAllBuff()

                            #if transformed then cancel transformation
                            if pPlayer.GetTransformationTbldat():
                                pPlayer.CancelTransformation()

                            if pPlayer.GetStateManager().GetConditionState() > 0:
                                pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

                            #re-calculate all stats
                            pPlayer.GetCharAtt().CalculateAll()

                            vNewLoc: "CNtlVector" = None

                            if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                                vNewLoc = m_pTableInfo.aMajorLoc[i].vLoc
                                pPlayer.SetCurDir(m_pTableInfo.aMajorLoc[i].vDir)
                            elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                                vNewLoc = m_pTableInfo.aMajorLoc[i + 5].vLoc
                                pPlayer.SetCurDir(m_pTableInfo.aMajorLoc[i + 5].vDir)

                            pPlayer.SetIsReviving(False)

                            #restore lp/rp/rp/rp balls
                            pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
                            pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
                            pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
                            pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

                            #remove target
                            pPlayer.ChangeTarget(INVALID_HOBJECT)

                            #clear cc reduction
                            pPlayer.ClearCrowdControlReduction()

                            if bSpawn:
                                pPlayer.StartTeleport(vNewLoc, pPlayer.GetCurDir(), match.m_pWorld.GetID(), TELEPORT_TYPE_MAJORMATCH)

def MajorMatchMatchFinish(self, match, byMatchIndex) -> None:
    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_MATCH_FINISH_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_MATCH_MAJORMATCH_MATCH_FINISH_NFY
    res2.byMatchResult = MATCH_RESULT_WIN
    res2.sMatchScore.byTeam1 = match.data.byScore1
    res2.sMatchScore.byTeam2 = match.data.byScore2

    if match.data.byScore1 > match.data.byScore2:
        match.data.wWinnerTeam = match.data.wJoinId1
        res2.wMatchWinner = MATCH_TEAM_TYPE_TEAM1
    else:
        match.data.wWinnerTeam = match.data.wJoinId2
        res2.wMatchWinner = MATCH_TEAM_TYPE_TEAM2

    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_MATCH_FINISH_NFY))
    match.m_pWorld.Broadcast(packet2)

    # -- Give Winner Reward
    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_NORMAL)

                CNtlPacket packet3(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                res3 = packet3.GetPacketData()
                res3.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
                res3.hPc = it.first
                res3.byPcState = MATCH_MEMBER_STATE_NORMAL
                packet3.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                pPlayer.SendPacket(packet3)

                if pPlayer.GetCharID() == it.second.charId and pPlayer.GetMatchIndex() == byMatchIndex:
                    dwMudosaPoints = 0
                    itemIdx = INVALID_TBLIDX
                    byItemCount = 0

                    if pPlayer.GetJoinID() == match.data.wWinnerTeam:
                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Tournament Major Match Depth %u, Index %u Finish. Add Winner CharID = %u, JoinId = %u, WinnerTeam = %u", m_eMatchDepth, byMatchIndex, pPlayer.GetCharID(), pPlayer.GetJoinID(), match.data.wWinnerTeam)

                        match.data.byMatchResult = MATCH_RESULT_WIN

                        if m_type == BUDOKAI_TYPE_JUNIOR:
                            dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint + m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].dwWinnerMudosaPoint
                            itemIdx = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].winnerItem
                            byItemCount = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].byWinerItemStackCount
                        else:
                            dwMudosaPoints = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint + m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].dwWinnerMudosaPoint
                            itemIdx = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].winnerItem
                            byItemCount = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].byWinerItemStackCount
                    else:
                        if m_type == BUDOKAI_TYPE_JUNIOR:
                            dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint
                            itemIdx = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].loserItem
                            byItemCount = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].byLoserItemStackCount
                        else:
                            dwMudosaPoints = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint
                            itemIdx = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].loserItem
                            byItemCount = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].byLoserItemStackCount

                    ERR_LOG(LOG_GENERAL, "Budokai Major match reward: CharID = %u, Item Idx = %u, Item Count = %u, Mudosa Points = %u", pPlayer.GetCharID(), itemIdx, byItemCount, dwMudosaPoints)

                    pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                    if itemIdx != INVALID_TBLIDX:
                        g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)
    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            dwMudosaPoints = 0
            itemIdx = INVALID_TBLIDX
            byItemCount = 0

            if partyInfo.joinId == match.data.wWinnerTeam:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Tournament Major Match Depth %u, Index %u Finish. Add Winner JoinId = %u, WinnerTeam = %u", m_eMatchDepth, byMatchIndex, partyInfo.joinId, match.data.wWinnerTeam)

                match.data.byMatchResult = MATCH_RESULT_WIN

                if m_type == BUDOKAI_TYPE_JUNIOR:
                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint + m_pTableInfo.sJuniorTeamReward.aMajorMatch[m_eMatchDepth].dwWinnerMudosaPoint
                    itemIdx = m_pTableInfo.sJuniorTeamReward.aMajorMatch[m_eMatchDepth].winnerItem
                    byItemCount = m_pTableInfo.sJuniorTeamReward.aMajorMatch[m_eMatchDepth].byWinerItemStackCount
                else:
                    dwMudosaPoints = m_pTableInfo.sTeamReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint + m_pTableInfo.sTeamReward.aMajorMatch[m_eMatchDepth].dwWinnerMudosaPoint
                    itemIdx = m_pTableInfo.sTeamReward.aMajorMatch[m_eMatchDepth].winnerItem
                    byItemCount = m_pTableInfo.sTeamReward.aMajorMatch[m_eMatchDepth].byWinerItemStackCount
            else:
                if m_type == BUDOKAI_TYPE_JUNIOR:
                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint
                    itemIdx = m_pTableInfo.sJuniorTeamReward.aMajorMatch[m_eMatchDepth].loserItem
                    byItemCount = m_pTableInfo.sJuniorTeamReward.aMajorMatch[m_eMatchDepth].byLoserItemStackCount
                else:
                    dwMudosaPoints = m_pTableInfo.sTeamReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint
                    itemIdx = m_pTableInfo.sTeamReward.aMajorMatch[m_eMatchDepth].loserItem
                    byItemCount = m_pTableInfo.sTeamReward.aMajorMatch[m_eMatchDepth].byLoserItemStackCount

            for byMemberCount in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID() and pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_NORMAL)

                    CNtlPacket packet3(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                    res3 = packet3.GetPacketData()
                    res3.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
                    res3.hPc = it.first
                    res3.byPcState = MATCH_MEMBER_STATE_NORMAL
                    packet3.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                    pPlayer.SendPacket(packet3)

                    pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                    if itemIdx != INVALID_TBLIDX:
                        g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)
    else:
        pass  # TODO(snake): port the rest of this
        # debug

def MajorMatchEnd(self, match, byMatchIndex) -> None:
    app = g_pApp

    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Major Match. Index %u END", byMatchIndex)

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetMatchIndex() == byMatchIndex and pPlayer.GetCharID() == info.charId:
                    CNtlPacket packet(len(sGQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ))
                    res = packet.GetPacketData()
                    res.wOpCode = GQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ
                    res.wJoinId = pPlayer.GetJoinID()
                    res.byMatchIndex = byMatchIndex
                    res.byWinnerJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                    if pPlayer.GetJoinID() == match.data.wWinnerTeam:  #check if winner
                        dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
                        if it != m_mapJoinInfo.end():
                            if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_32:
                                it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_16
                                res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_16
                            elif m_eMatchDepth == BUDOKAI_MATCH_DEPTH_16:
                                it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_8
                                res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_8
                            elif m_eMatchDepth == BUDOKAI_MATCH_DEPTH_8:
                                it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_4
                                res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_4

                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Match-Depth = %u, Update CharID = %u, JoinResult = %u", m_eMatchDepth, pPlayer.GetCharID(), it.second.byJoinResult)
                        else:
                            ERR_LOG(LOG_GENERAL, "Could not find prelim winner in m_mapJoinInfo")
                    else:
                        dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
                        if it != m_mapJoinInfo.end():
                            it.second.byJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                            it.second.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                            res.byLoserJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                            res.byLoserResultCondition = INVALID_BUDOKAI_JOIN_RESULT

                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Match-Depth = %u, Update CharID = %u, JoinResult = %u, byJoinState = %u", m_eMatchDepth, pPlayer.GetCharID(), it.second.byJoinResult, it.second.byJoinState)
                        else:
                            ERR_LOG(LOG_GENERAL, "Could not find player in m_mapJoinInfo")

                    packet.SetPacketLen(len(sGQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet)

                    pPlayer.TeleportAnotherServer(match.m_pWorld.GetTbldat().outWorldLoc, pPlayer.GetCurDir(), match.m_pWorld.GetTbldat().outWorldTblidx, match.m_pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_BUDOKAI, pPlayer.GetPrevChannelID(), 0, False)
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            CNtlPacket packet(len(sGQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ))
            res = packet.GetPacketData()
            res.wOpCode = GQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ
            res.wJoinId = partyInfo.joinId
            res.byMatchIndex = byMatchIndex
            res.byWinnerJoinResult = INVALID_BUDOKAI_JOIN_RESULT

            if partyInfo.joinId == match.data.wWinnerTeam:
                dict.iterator it = m_mapJoinInfo.find(partyInfo.joinId)
                if it != m_mapJoinInfo.end():
                    if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_16:
                        it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_8
                        res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_8
                    elif m_eMatchDepth == BUDOKAI_MATCH_DEPTH_8:
                        it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_4
                        res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_4
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find winner in m_mapJoinInfo")
            else:
                dict.iterator it = m_mapJoinInfo.find(partyInfo.joinId)
                if it != m_mapJoinInfo.end():
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. Party %u. Set byJoinState = BUDOKAI_JOIN_STATE_DROPOUT, JoinResult = INVALID_BUDOKAI_JOIN_RESULT ", byMatchIndex, partyInfo.joinId)

                    it.second.byJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                    it.second.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                    res.byLoserJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                    res.byLoserResultCondition = INVALID_BUDOKAI_JOIN_RESULT
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find player in m_mapJoinInfo")

            packet.SetPacketLen(len(sGQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)


            for byMemberCount in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID() and pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.TeleportAnotherServer(match.m_pWorld.GetTbldat().outWorldLoc, pPlayer.GetCurDir(), match.m_pWorld.GetTbldat().outWorldTblidx, match.m_pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_BUDOKAI, pPlayer.GetPrevChannelID(), 0, False)

def EndMatchDepth(self, matchDepth) -> None:
    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        if matchDepth == BUDOKAI_MATCH_DEPTH_32:
            m_eMatchDepth = BUDOKAI_MATCH_DEPTH_16
        elif matchDepth == BUDOKAI_MATCH_DEPTH_16:
            m_eMatchDepth = BUDOKAI_MATCH_DEPTH_8
        elif matchDepth == BUDOKAI_MATCH_DEPTH_8:
            m_eMatchDepth = BUDOKAI_MATCH_DEPTH_4
        elif matchDepth == BUDOKAI_MATCH_DEPTH_4:
            m_eMatchDepth = BUDOKAI_MATCH_DEPTH_2
    else:
        if matchDepth == BUDOKAI_MATCH_DEPTH_16:
            m_eMatchDepth = BUDOKAI_MATCH_DEPTH_8
        elif matchDepth == BUDOKAI_MATCH_DEPTH_8:
            m_eMatchDepth = BUDOKAI_MATCH_DEPTH_4
        elif matchDepth == BUDOKAI_MATCH_DEPTH_4:
            m_eMatchDepth = BUDOKAI_MATCH_DEPTH_2

def MajorMatchTimeEnd(self, match, byMatchIndex) -> None:
    #if (m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL)
    if True:  # scoped block (python does not have those, so here is an if)
        fTotalLifePercentOwner = 0.0
        fTotalLifePercentChallenger = 0.0

        pPlayerOwner = None
        pPlayerChallenger = None

        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer and pPlayer.IsInitialized() and pPlayer.GetMatchIndex() == byMatchIndex:
                if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL:
                    if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                        fTotalLifePercentOwner += pPlayer.GetCurLpInPercent()
                        pPlayerOwner = pPlayer
                    elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                        fTotalLifePercentChallenger += pPlayer.GetCurLpInPercent()
                        pPlayerChallenger = pPlayer

        ERR_LOG(LOG_GENERAL, "fTotalLifePercentOwner %f, fTotalLifePercentChallenger %f", fTotalLifePercentOwner, fTotalLifePercentChallenger)

        if fTotalLifePercentOwner > fTotalLifePercentChallenger:
            UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerOwner.GetBudokaiTeamType())
        elif fTotalLifePercentChallenger > fTotalLifePercentOwner:
            UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerChallenger.GetBudokaiTeamType())
        else:
            #dice manager
            dice: "CDiceManager" = None

            fTotalLifePercentOwner = dice.RollDice()
            fTotalLifePercentChallenger = dice.RollDice()

            if pPlayerOwner:
                CNtlPacket packet2(len(sGU_DICE_ROLLED_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_DICE_ROLLED_NFY
                res2.hSubject = pPlayerOwner.GetID()
                res2.wDiceResult = fTotalLifePercentOwner
                packet2.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                pPlayerOwner.Broadcast(packet2)

            if pPlayerChallenger:
                CNtlPacket packet4(len(sGU_DICE_ROLLED_NFY))
                res4 = packet4.GetPacketData()
                res4.wOpCode = GU_DICE_ROLLED_NFY
                res4.hSubject = pPlayerChallenger.GetID()
                res4.wDiceResult = fTotalLifePercentChallenger
                packet4.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                pPlayerChallenger.Broadcast(packet4)

            if pPlayerOwner and pPlayerChallenger == None:
                UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerOwner.GetBudokaiTeamType())

                return
            elif pPlayerChallenger and pPlayerOwner == None:
                UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerChallenger.GetBudokaiTeamType())

                return

            if pPlayerOwner and fTotalLifePercentOwner >= fTotalLifePercentChallenger:
                UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerOwner.GetBudokaiTeamType())
            elif pPlayerChallenger and fTotalLifePercentChallenger > fTotalLifePercentOwner:
                UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerChallenger.GetBudokaiTeamType())

def MajorMatchCheckPlayerCount(self, match, byMatchIndex) -> "bool":
    if match.m_byTeam1PlayerCount == 0:
        UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM2, 2)  #give instant 2 wins
        return False

    if match.m_byTeam2PlayerCount == 0:
        UpdateMajorMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM1, 2)  #give instant 2 wins
        return False

    return True

def TickProcessFinalMatch(self, dwTickDif, curTime) -> None:
    for d in :map<BYTE, sTOURNAMENT_MATCH*>.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.begin(); it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end(); it += 1:
        match = it.second

        if match.bEnd == True:
            continue

        match.m_dwMatchTickCount = UnsignedSafeDecrease<DWORD>(match.m_dwMatchTickCount, dwTickDif)

        match match.m_byMatchState:
            case BUDOKAI_FINALMATCH_STATE_NONE:
                if match.m_dwMatchTickCount == 0:
                    match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_FINISH

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_NONE -> BUDOKAI_FINALMATCH_STATE_STAGE_FINISH, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_FINISH
                    res2.bIsEnter = False  #false = the score picture goes away
                    res2.byStage = match.byStage
                    res2.dwRemainTime = match.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                    match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_FINALMATCH_STATE_WAIT:
                if match.m_dwMatchTickCount == 0 or match.m_byCount >= match.m_byTotalCount:
                    if match.m_byCount == 0 or match.m_byTotalCount == 0:  #if none inside, then end directly //if none inside, then end directly
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_END

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_WAIT -> BUDOKAI_FINALMATCH_STATE_END, m_dwMatchTickCount = %u, m_byCount = %u, m_byTotalCount = %u", it.first, match.m_dwMatchTickCount, match.m_byCount, match.m_byTotalCount)
                    else:  #begin
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_MATCH_READY
                        match.m_dwMatchTickCount = 5000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_WAIT -> BUDOKAI_FINALMATCH_STATE_MATCH_READY, m_dwMatchTickCount = %u, m_byCount = %u, m_byTotalCount = %u", it.first, match.m_dwMatchTickCount, match.m_byCount, match.m_byTotalCount)

                        #send player info
                        SendFinalMatchTeamInfo(it.first, match)

                        #reset player shit
                        ResetPlayerFinalMatch(match, it.first, False)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_MATCH_READY
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_FINALMATCH_STATE_DIRECTION:  # only used in semi final
                if match.m_dwMatchTickCount == 0:
                    if FinalMatchCheckPlayerCount(match, it.first) == True:
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_READY
                        match.m_dwMatchTickCount = 5000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_DIRECTION -> BUDOKAI_FINALMATCH_STATE_STAGE_READY, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_READY
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_FINALMATCH_STATE_MATCH_READY:
                if match.m_dwMatchTickCount == 0:
                    if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_2:  #if final
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_FINALDIRECTION
                        match.m_dwMatchTickCount = m_pTableInfo.dwFinalMatchDirectionTime * 1000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_MATCH_READY -> BUDOKAI_FINALMATCH_STATE_FINALDIRECTION, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_FINALDIRECTION
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
                    else:
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_DIRECTION
                        match.m_dwMatchTickCount = 25000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_MATCH_READY -> BUDOKAI_FINALMATCH_STATE_DIRECTION, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_DIRECTION
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_FINALMATCH_STATE_STAGE_READY:
                if match.m_dwMatchTickCount == 0:
                    match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_RUN

                    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                        match.m_dwMatchTickCount = 3 * 60 * 1000  # 3 minutes
                    else:
                        match.m_dwMatchTickCount = 4 * 60 * 1000  # 4 minutes

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_STAGE_READY -> BUDOKAI_FINALMATCH_STATE_STAGE_RUN, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                    #update players state to normal
                    FinalMatchUpdatePlayersState(match, it.first, MATCH_MEMBER_STATE_NORMAL)

                    #this packet will show "START"
                    CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_RUN
                    res2.bIsEnter = True
                    res2.byStage = match.byStage
                    res2.dwRemainTime = match.m_dwMatchTickCount
                    match.m_pWorld.Broadcast(packet2)
            break
            case BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
                if FinalMatchCheckPlayerCount(match, it.first) == True:
                    #progress fight
                    if ProcessFinalMatch(match, it.first, dwTickDif) == True:
                        if match.m_dwMatchTickCount == 0:
                            FinalMatchTimeEnd(match, it.first)
            break
            case BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
                if match.m_dwMatchTickCount == 0:
                    ResetPlayerFinalMatch(match, it.first, True)

                    #check if match done. Otherwise continue
                    if match.bFinishMatch == False:
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_READY
                        match.m_dwMatchTickCount = 3000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_STAGE_FINISH -> BUDOKAI_FINALMATCH_STATE_STAGE_READY, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_READY
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
                    else:
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_MATCH_FINISH
                        match.m_dwMatchTickCount = 15000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_STAGE_FINISH -> BUDOKAI_FINALMATCH_STATE_MATCH_FINISH, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_MATCH_FINISH
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)

                        #send shit that finish..And show winners
                        FinalMatchMatchFinish(match, it.first)
            break
            case BUDOKAI_FINALMATCH_STATE_MATCH_FINISH:
                if match.m_dwMatchTickCount == 0:
                    if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_2:
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_AWARDING
                        match.m_dwMatchTickCount = m_pTableInfo.dwAwardingTime * 1000

                        FinalMatchFinalDirection(match)

                        FinalMatchAwarding(match)

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_MATCH_FINISH -> BUDOKAI_FINALMATCH_STATE_AWARDING, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_AWARDING
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
                    else:
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_END
                        match.m_dwMatchTickCount = 0

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_MATCH_FINISH -> BUDOKAI_FINALMATCH_STATE_END, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_END
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)

                        AddIndividualToNextRound(match, it.first, match.data.wWinnerTeam, match.wLoserJoinID)
            break

            case BUDOKAI_FINALMATCH_STATE_FINALDIRECTION:  #direction for finals. Used only in final match
                if match.m_dwMatchTickCount == 0:
                    if FinalMatchCheckPlayerCount(match, it.first) == True:
                        match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_READY
                        match.m_dwMatchTickCount = 5000

                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_FINALDIRECTION -> BUDOKAI_FINALMATCH_STATE_STAGE_READY, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = BUDOKAI_FINALMATCH_STATE_STAGE_READY
                        res2.bIsEnter = True
                        res2.byStage = match.byStage
                        res2.dwRemainTime = match.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        match.m_pWorld.Broadcast(packet2)
            break

            case BUDOKAI_FINALMATCH_STATE_AWARDING:
                if match.m_dwMatchTickCount == 0:
                    match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_END
                    match.m_dwMatchTickCount = 0

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u, byState BUDOKAI_FINALMATCH_STATE_AWARDING -> BUDOKAI_FINALMATCH_STATE_END, m_dwMatchTickCount = %u", it.first, match.m_dwMatchTickCount)

                    CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = BUDOKAI_FINALMATCH_STATE_END
                    res2.bIsEnter = True
                    res2.byStage = match.byStage
                    res2.dwRemainTime = match.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                    match.m_pWorld.Broadcast(packet2)
            break

            case BUDOKAI_FINALMATCH_STATE_END:
                if match.m_dwMatchTickCount == 0:
                    match.bEnd = True
                    FinalMatchEnd(match, it.first)

                    m_aTournamentMatch[m_eMatchDepth].byMatchCountEnd += 1
            break

            case _:
                ERR_LOG(LOG_GENERAL, "Unknown match state %u", match.m_byMatchState)

def StartFinalMatchTeleport(self) -> None:
    app = g_pApp

    ERR_LOG(LOG_GENERAL, "BUDOKAI: StartFinalMatchTeleport: m_eMatchDepth = %u", m_eMatchDepth)

    i = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        CNtlPacket packet(len(sGT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY
        res.byServerChannelId = DOJO_CHANNEL_INDEX
        res.byServerIndex = 0
        memset(res.aTeleportData, 0, len(res.aTeleportData))

        for d in :map<BYTE, sTOURNAMENT_MATCH*>.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.begin(); it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end(); it += 1:
            dict.iterator it2 = m_mapIndividualTournament.find(it.second.data.wJoinId1)
            if it2 != m_mapIndividualTournament.end():
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Success StartFinalMatchTeleport: i = %u, WorldTblix = %u, CharID = %u, WorldId = %u, JoinID1 = %u", i, m_pTableInfo.sIndividualWorldTblidx.finalMatch, it2.second.charId, it.second.m_pWorld.GetID(), it.second.data.wJoinId1)

                res.aTeleportData[i].worldTblidx = m_pTableInfo.sIndividualWorldTblidx.finalMatch
                res.aTeleportData[i].byPlayerCount = 1
                res.aTeleportData[i].aPlayers[0] = it2.second.charId
                res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartFinalMatchTeleport: i = %u, WorldTblix = %u, JoinID1 = %u", i, m_pTableInfo.sIndividualWorldTblidx.finalMatch, it.second.data.wJoinId1)

            dict.iterator it3 = m_mapIndividualTournament.find(it.second.data.wJoinId2)
            if it3 != m_mapIndividualTournament.end():
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Success StartFinalMatchTeleport: i = %u, WorldTblix = %u, CharID = %u, WorldId = %u, JoinID2 = %u", i, m_pTableInfo.sIndividualWorldTblidx.finalMatch, it3.second.charId, it.second.m_pWorld.GetID(), it.second.data.wJoinId2)

                res.aTeleportData[i].worldTblidx = m_pTableInfo.sIndividualWorldTblidx.finalMatch
                res.aTeleportData[i].byPlayerCount = 1
                res.aTeleportData[i].aPlayers[0] = it3.second.charId
                res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartFinalMatchTeleport: i = %u, WorldTblix = %u, JoinID2 = %u", i, m_pTableInfo.sIndividualWorldTblidx.finalMatch, it.second.data.wJoinId2)

            #add spectators
            for d in :set<JOINID>.iterator it4 = it.second.m_setSpectator.begin(); it4 != it.second.m_setSpectator.end(); it4 += 1:
                dict.iterator it5 = m_mapIndividualTournament.find(*it4)
                if it5 != m_mapIndividualTournament.end():
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Success StartFinalMatchTeleport <ADD SPECTATOR>: i = %u, WorldTblix = %u, CharID = %u, WorldId = %u, JoinID = %u", i, m_pTableInfo.sIndividualWorldTblidx.finalMatch, it5.second.charId, it.second.m_pWorld.GetID(), *it4)

                    res.aTeleportData[i].worldTblidx = m_pTableInfo.sIndividualWorldTblidx.finalMatch
                    res.aTeleportData[i].byPlayerCount = 1
                    res.aTeleportData[i].aPlayers[0] = it5.second.charId
                    res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()

        packet.SetPacketLen(len(sGT_BUDOKAI_MINOR_MATCH_INDIVIDUAL_LIST_NFY))
        app.SendTo(app.GetChatServerSession(), packet)
    else:
        CNtlPacket packet(len(sGT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY
        res.byServerChannelId = DOJO_CHANNEL_INDEX
        res.byServerIndex = 0
        memset(res.aTeleportData, 0, len(res.aTeleportData))

        for d in :map<BYTE, sTOURNAMENT_MATCH*>.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.begin(); it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end(); it += 1:
            dict.iterator it2 = m_mapTeamTournament.find(it.second.data.wJoinId1)
            if it2 != m_mapTeamTournament.end():
                res.aTeleportData[i].worldTblidx = m_pTableInfo.sTeamWorldTblidx.finalMatch
                res.aTeleportData[i].byTeamCount = 1

                for memberCnt in range(0, it2.second.byMemberCount):
                    res.aTeleportData[i].aTeamList[0].charId[res.aTeleportData[i].aTeamList[0].byCount] = it2.second.aMembers[memberCnt].charId
                    res.aTeleportData[i].aTeamList[0].byCount += 1

                res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartFinalMatchTeleport: i = %u, WorldTblix = %u, JoinID1 = %u", i, m_pTableInfo.sTeamWorldTblidx.finalMatch, it.second.data.wJoinId1)

            if it.second.data.wJoinId2 != INVALID_TEAMTYPE:
                dict.iterator it3 = m_mapTeamTournament.find(it.second.data.wJoinId2)
                if it3 != m_mapTeamTournament.end():
                    res.aTeleportData[i].worldTblidx = m_pTableInfo.sTeamWorldTblidx.finalMatch
                    res.aTeleportData[i].byTeamCount = 1

                    for memberCnt in range(0, it3.second.byMemberCount):
                        res.aTeleportData[i].aTeamList[0].charId[res.aTeleportData[i].aTeamList[0].byCount] = it3.second.aMembers[memberCnt].charId
                        res.aTeleportData[i].aTeamList[0].byCount += 1

                    res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Failed StartFinalMatchTeleport: i = %u, WorldTblix = %u, JoinID2 = %u", i, m_pTableInfo.sTeamWorldTblidx.finalMatch, it.second.data.wJoinId2)

            #add spectators
            for d in :set<JOINID>.iterator it4 = it.second.m_setSpectator.begin(); it4 != it.second.m_setSpectator.end(); it4 += 1:
                dict.iterator it5 = m_mapTeamTournament.find(*it4)
                if it5 != m_mapTeamTournament.end():
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Success StartFinalMatchTeleport <ADD SPECTATOR>: i = %u, WorldTblix = %u,, WorldId = %u, JoinID = %u", i, m_pTableInfo.sIndividualWorldTblidx.finalMatch, it.second.m_pWorld.GetID(), *it4)

                    res.aTeleportData[i].worldTblidx = m_pTableInfo.sTeamWorldTblidx.finalMatch
                    res.aTeleportData[i].byTeamCount = 1

                    for memberCnt in range(0, it5.second.byMemberCount):
                        res.aTeleportData[i].aTeamList[0].charId[res.aTeleportData[i].aTeamList[0].byCount] = it5.second.aMembers[memberCnt].charId
                        res.aTeleportData[i].aTeamList[0].byCount += 1

                    res.aTeleportData[i += 1].worldId = it.second.m_pWorld.GetID()

            if i == BUDOKAI_MAX_TEAM_MATCH_COUNT:
                break

        packet.SetPacketLen(len(sGT_BUDOKAI_MINOR_MATCH_TEAM_LIST_NFY))
        app.SendTo(app.GetChatServerSession(), packet)

def SendFinalMatchTeamInfo(self, byMatchIndex, match) -> None:
    sData: "sVARIABLE_DATA" = None
    sData.Init(1024)

    i = 0
    wTeamInfo_var = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        info = [None] * 2  # was sMATCH_FINALMATCH_TEAM_INFO_VAR[2]  # 4 because 2 outside and 2 inside

        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer and pPlayer.GetMatchIndex() == byMatchIndex:
                it2 = m_mapIndividual.find(pPlayer.GetJoinID())
                if it2 != m_mapIndividual.end():
                    info[i].wTeamType = GetIndividualTeamType(it2.second.charId)

                    pPlayer.SetBudokaiTeamType(info[i].wTeamType)

                    if it.second.bSpectator:
                        continue

                    if info[i].wTeamType == MATCH_TEAM_TYPE_TEAM1:
                        match.m_byTeam1PlayerCount += 1
                    elif info[i].wTeamType == MATCH_TEAM_TYPE_TEAM2:
                        match.m_byTeam2PlayerCount += 1

                    info[i].wTeamName_var = 0
                    info[i].bDojoRecommender = it2.second.bDojoRecommender
                    info[i].byMemberCount = 1

                    m_wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
                    m_wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

                    NTL_SAFE_WCSCPY(m_wszCharName, pPlayer.GetCharName())
                    NTL_SAFE_WCSCPY(m_wszGuildName, pPlayer.GetGuildName())

                    memberInfo = [None] * 1  # was sMATCH_MEMBER_STATE_INFO[1]
                    memberInfo[0].handle = pPlayer.GetID()
                    memberInfo[0].byState = pPlayer.GetBudokaiPcState()
                    memberInfo[0].byLevel = pPlayer.GetLevel()
                    memberInfo[0].byClass = pPlayer.GetClass()
                    memberInfo[0].wGuildName = sData.Write(len(m_wszGuildName), m_wszGuildName)
                    memberInfo[0].wWinCount = pPlayer.GetRankBattleScoreInfo().dwWin
                    memberInfo[0].wDrawCount = pPlayer.GetRankBattleScoreInfo().dwDraw
                    memberInfo[0].wLoseCount = pPlayer.GetRankBattleScoreInfo().dwLose
                    memberInfo[0].wCharName = sData.Write(len(m_wszCharName), m_wszCharName)

                    info[i].wTeamName_var = sData.Write(len(m_wszCharName), m_wszCharName)
                    info[i].wMembers_var = sData.Write(len(memberInfo), memberInfo)

                    i += 1

        wTeamInfo_var = sData.Write(len(info), info)
    else:
        info = [None] * 2  # was sMATCH_FINALMATCH_TEAM_INFO_VAR[2]
        charName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
        guildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
        partyName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]

        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            if partyInfo.bSpectator:
                for memberCnt in range(0, partyInfo.byMemberCount):
                    pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[memberCnt])
                    if pPlayer and pPlayer.GetCharID() == partyInfo.charId[memberCnt]:
                        pPlayer.SetBudokaiTeamType(GetIndividualTeamType(it.first))

                continue

            memberInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sMATCH_MEMBER_STATE_INFO[NTL_MAX_MEMBER_IN_PARTY]
            memset(memberInfo, -1, len(memberInfo))

            info[i].wTeamType = GetIndividualTeamType(it.first)

            partyInfo.teamType = info[i].wTeamType

            info[i].wTeamName_var = 0
            info[i].bDojoRecommender = False
            info[i].byMemberCount = 0

            NTL_SAFE_WCSCPY(partyName, partyInfo.m_wszTeamName)
            info[i].wTeamName_var = sData.Write(len(partyName), partyName)

            for memberCnt in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[memberCnt])
                if pPlayer and pPlayer.GetCharID() == partyInfo.charId[memberCnt]:
                    NTL_SAFE_WCSCPY(charName, pPlayer.GetCharName())
                    NTL_SAFE_WCSCPY(guildName, pPlayer.GetGuildName())

                    pPlayer.SetBudokaiTeamType(info[i].wTeamType)

                    if info[i].wTeamType == MATCH_TEAM_TYPE_TEAM1:
                        match.m_byTeam1PlayerCount += 1
                    elif info[i].wTeamType == MATCH_TEAM_TYPE_TEAM2:
                        match.m_byTeam2PlayerCount += 1

                    memberInfo[info[i].byMemberCount].handle = pPlayer.GetID()
                    memberInfo[info[i].byMemberCount].byState = pPlayer.GetBudokaiPcState()
                    memberInfo[info[i].byMemberCount].byLevel = pPlayer.GetLevel()
                    memberInfo[info[i].byMemberCount].byClass = pPlayer.GetClass()
                    memberInfo[info[i].byMemberCount].wGuildName = sData.Write(len(guildName), guildName)
                    memberInfo[info[i].byMemberCount].wWinCount = pPlayer.GetRankBattleScoreInfo().dwWin
                    memberInfo[info[i].byMemberCount].wDrawCount = pPlayer.GetRankBattleScoreInfo().dwDraw
                    memberInfo[info[i].byMemberCount].wLoseCount = pPlayer.GetRankBattleScoreInfo().dwLose
                    memberInfo[info[i].byMemberCount += 1].wCharName = sData.Write(len(charName), charName)

            info[i].wMembers_var = sData.Write(len(memberInfo), memberInfo)

            i += 1

        wTeamInfo_var = sData.Write(len(info), info)

    wPacketSize = sData.GetPacketSize(len(sGU_MATCH_FINALMATCH_TEAM_INFO_NFY))

    CNtlPacket packet(wPacketSize)
    res = packet.GetPacketData()
    res.wOpCode = GU_MATCH_FINALMATCH_TEAM_INFO_NFY
    res.byMatchIndex = byMatchIndex
    res.byMatchDepth = m_eMatchDepth
    res.byTeamCount = i
    res.wTeamInfo_var = wTeamInfo_var
    sData.CopyTo(res.sData, sData.GetDataSize())
    match.m_pWorld.Broadcast(packet)

    ERR_LOG(LOG_GENERAL, "Budokai: Final wPacketSize %u, sData.GetDataSize() %u, byTeamCount %u \n", wPacketSize, sData.GetDataSize(), res.byTeamCount)

def FinalMatchUpdatePlayersState(self, match, byMatchIndex, byState) -> None:
    for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
        if it.second.bSpectator == False:  #dont need to update spectators state
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == it.second.charId:
                    if pPlayer.GetMatchIndex() == byMatchIndex:
                        pPlayer.SetBudokaiPcState(byState)

                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_PLAYER_STATE_NFY
                        res2.hPc = it.first
                        res2.byPcState = byState
                        match.m_pWorld.Broadcast(packet2)
                    else:
                        ERR_LOG(LOG_GENERAL, "Player has different match index %u != %u", pPlayer.GetMatchIndex(), byMatchIndex)
                else:
                    ERR_LOG(LOG_GENERAL, "Player has different char id %u != %u", pPlayer.GetCharID(), it.second.charId)
            else:
                ERR_LOG(LOG_GENERAL, "Could not find player")

def ProcessFinalMatch(self, match, byMatchIndex, dwTickDif) -> "bool":
    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second
            if info.bSpectator == False:  # no need to check spectrators
                pPlayer = g_pObjectManager.GetPC(it.first)
                if pPlayer:
                    if pPlayer.GetCharID() == info.charId:
                        if pPlayer.GetMatchIndex() == byMatchIndex:
                            if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL:
                                if IsInsideArena(pPlayer.GetCurLoc(), pPlayer.GetCurWorld()) == False:
                                    pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_OUTOFAREA)

                                    CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                                    res2 = packet2.GetPacketData()
                                    res2.wOpCode = GU_MATCH_FINALMATCH_PLAYER_STATE_NFY
                                    res2.hPc = pPlayer.GetID()
                                    res2.byPcState = MATCH_MEMBER_STATE_OUTOFAREA
                                    packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                                    match.m_pWorld.Broadcast(packet2)

                                    # --- Lose Round

                                    wMatchWinner = (pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1) ? MATCH_TEAM_TYPE_TEAM2 : MATCH_TEAM_TYPE_TEAM1

                                    UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, wMatchWinner)

                                    return False
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            if partyInfo.bSpectator:
                continue

            for i in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[i])
                if pPlayer:
                    if pPlayer.GetCharID() == partyInfo.charId[i]:
                        if pPlayer.GetMatchIndex() == byMatchIndex:
                            if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL:
                                if IsInsideArena(pPlayer.GetCurLoc(), pPlayer.GetCurWorld()) == False:
                                    pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_OUTOFAREA)

                                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                                    res2 = packet2.GetPacketData()
                                    res2.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
                                    res2.hPc = pPlayer.GetID()
                                    res2.byPcState = MATCH_MEMBER_STATE_OUTOFAREA
                                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                                    match.m_pWorld.Broadcast(packet2)

                                    if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                                        match.m_byTeam1UnavailablePlayerCount += 1

                                        if match.m_byTeam1UnavailablePlayerCount >= match.m_byTeam1PlayerCount:
                                            UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM2)
                                            return False
                                    elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                                        match.m_byTeam2UnavailablePlayerCount += 1

                                        if match.m_byTeam2UnavailablePlayerCount >= match.m_byTeam2PlayerCount:
                                            UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM1)
                                            return False

    return True

def UpdateFinalMatchScore(self, match, byMatchIndex, byMatchResult, wMatchWinner, byWins=1*/) -> None:
    if wMatchWinner == MATCH_TEAM_TYPE_TEAM1:
        match.data.byScore1 += byWins
        if match.data.byScore1 > 3:
            match.data.byScore1 = 3
    else:
        match.data.byScore2 += byWins
        if match.data.byScore2 > 3:
            match.data.byScore2 = 3

    CNtlPacket packet(len(sGU_MATCH_FINALMATCH_STAGE_FINISH_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_MATCH_FINALMATCH_STAGE_FINISH_NFY
    res.sMatchScore.byTeam1 = match.data.byScore1
    res.sMatchScore.byTeam2 = match.data.byScore2
    res.byStageResult = byMatchResult
    res.wStageWinner = wMatchWinner
    res.bIsObserver = False
    res.nGetPoint = False
    packet.SetPacketLen(len(sGU_MATCH_FINALMATCH_STAGE_FINISH_NFY))
    match.m_pWorld.Broadcast(packet)

    match.byStage += byWins

    #update players state to none
    FinalMatchUpdatePlayersState(match, byMatchIndex, MATCH_MEMBER_STATE_NONE)

    #check if match finish
    if match.data.byScore1 >= 3 or match.data.byScore2 >= 3:
        ERR_LOG(LOG_GENERAL, "BUDOKAI: Update Tournament Final Match. Index %u. Winner-Team = %u. Score1 = %u, Score2 = %u, byMatchResult = %u ", byMatchIndex, wMatchWinner, match.data.byScore1, match.data.byScore2, byMatchResult)

        match.bFinishMatch = True

    match.m_byMatchState = BUDOKAI_FINALMATCH_STATE_NONE
    match.m_dwMatchTickCount = 5000

    CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
    res2.byMatchState = BUDOKAI_FINALMATCH_STATE_NONE
    res2.bIsEnter = True
    res2.byStage = match.byStage
    res2.dwRemainTime = match.m_dwMatchTickCount
    packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
    match.m_pWorld.Broadcast(packet2)

def FinalMatchMatchFinish(self, match, byMatchIndex) -> None:
    CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_MATCH_FINISH_NFY))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GU_MATCH_FINALMATCH_MATCH_FINISH_NFY
    res2.byMatchResult = MATCH_RESULT_WIN
    res2.sMatchScore.byTeam1 = match.data.byScore1
    res2.sMatchScore.byTeam2 = match.data.byScore2

    if match.data.byScore1 > match.data.byScore2:
        match.wLoserJoinID = match.data.wJoinId2
        match.data.wWinnerTeam = match.data.wJoinId1
        res2.wMatchWinner = MATCH_TEAM_TYPE_TEAM1
    else:
        match.wLoserJoinID = match.data.wJoinId1
        match.data.wWinnerTeam = match.data.wJoinId2
        res2.wMatchWinner = MATCH_TEAM_TYPE_TEAM2

    packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_MATCH_FINISH_NFY))
    match.m_pWorld.Broadcast(packet2)

    # ----

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            if info.bSpectator == False:  #spectators do not receive reward
                pPlayer = g_pObjectManager.GetPC(it.first)
                if pPlayer:
                    pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_NORMAL)

                    CNtlPacket packet3(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                    res3 = packet3.GetPacketData()
                    res3.wOpCode = GU_MATCH_FINALMATCH_PLAYER_STATE_NFY
                    res3.hPc = it.first
                    res3.byPcState = MATCH_MEMBER_STATE_NORMAL
                    packet3.SetPacketLen(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                    pPlayer.SendPacket(packet3)

                    if pPlayer.GetCharID() == it.second.charId and pPlayer.GetMatchIndex() == byMatchIndex:
                        dwMudosaPoints = 0
                        itemIdx = INVALID_TBLIDX
                        byItemCount = 0


                        if pPlayer.GetJoinID() == match.data.wWinnerTeam:
                            match.data.byMatchResult = MATCH_RESULT_WIN

                            if m_type == BUDOKAI_TYPE_JUNIOR:
                                dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint + m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].dwWinnerMudosaPoint
                                itemIdx = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].winnerItem
                                byItemCount = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].byWinerItemStackCount
                            else:
                                dwMudosaPoints = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint + m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].dwWinnerMudosaPoint
                                itemIdx = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].winnerItem
                                byItemCount = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].byWinerItemStackCount
                        elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1 or pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                            if m_type == BUDOKAI_TYPE_JUNIOR:
                                dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint
                                itemIdx = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].loserItem
                                byItemCount = m_pTableInfo.sJuniorIndividualReward.aMajorMatch[m_eMatchDepth].byLoserItemStackCount
                            else:
                                dwMudosaPoints = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].dwBaseMudosaPoint
                                itemIdx = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].loserItem
                                byItemCount = m_pTableInfo.sIndividualReward.aMajorMatch[m_eMatchDepth].byLoserItemStackCount

                        ERR_LOG(LOG_GENERAL, "Budokai Final match reward: CharID = %u, Item Idx = %u, Item Count = %u, Mudosa Points = %u", pPlayer.GetCharID(), itemIdx, byItemCount, dwMudosaPoints)

                        pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                        if itemIdx != INVALID_TBLIDX:
                            g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            dwMudosaPoints = 0
            itemIdx = INVALID_TBLIDX
            byItemCount = 0

            if partyInfo.joinId == match.data.wWinnerTeam:
                match.data.byMatchResult = MATCH_RESULT_WIN

                if m_type == BUDOKAI_TYPE_JUNIOR:
                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwBaseMudosaPoint + m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwWinnerMudosaPoint + (m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sJuniorTeamReward.sMinorMatch.winnerItem
                    byItemCount = m_pTableInfo.sJuniorTeamReward.sMinorMatch.byWinerItemStackCount
                else:
                    dwMudosaPoints = m_pTableInfo.sTeamReward.sMinorMatch.dwBaseMudosaPoint + m_pTableInfo.sTeamReward.sMinorMatch.dwWinnerMudosaPoint + (m_pTableInfo.sTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sTeamReward.sMinorMatch.winnerItem
                    byItemCount = m_pTableInfo.sTeamReward.sMinorMatch.byWinerItemStackCount
            else:
                if m_type == BUDOKAI_TYPE_JUNIOR:
                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwBaseMudosaPoint + (m_pTableInfo.sJuniorTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sJuniorTeamReward.sMinorMatch.loserItem
                    byItemCount = m_pTableInfo.sJuniorTeamReward.sMinorMatch.byLoserItemStackCount
                else:
                    dwMudosaPoints = m_pTableInfo.sTeamReward.sMinorMatch.dwBaseMudosaPoint + (m_pTableInfo.sTeamReward.sMinorMatch.dwKillCountPoint * partyInfo.byKills)
                    itemIdx = m_pTableInfo.sTeamReward.sMinorMatch.loserItem
                    byItemCount = m_pTableInfo.sTeamReward.sMinorMatch.byLoserItemStackCount

            for byMemberCount in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID() and pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.SetBudokaiPcState(MATCH_MEMBER_STATE_NORMAL)

                    CNtlPacket packet3(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                    res3 = packet3.GetPacketData()
                    res3.wOpCode = GU_MATCH_FINALMATCH_PLAYER_STATE_NFY
                    res3.hPc = it.first
                    res3.byPcState = MATCH_MEMBER_STATE_NORMAL
                    packet3.SetPacketLen(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                    pPlayer.SendPacket(packet3)

                    pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                    if itemIdx != INVALID_TBLIDX:
                        g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)


def ResetPlayerFinalMatch(self, match, byMatchIndex, bSpawn) -> None:
    match.m_byTeam1UnavailablePlayerCount = 0
    match.m_byTeam2UnavailablePlayerCount = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            if info.bSpectator == False:  #no need reset spectrators after a match
                pPlayer = g_pObjectManager.GetPC(it.first)
                if pPlayer:
                    if pPlayer.GetCharID() == info.charId:
                        if pPlayer.GetMatchIndex() == byMatchIndex:
                            pPlayer.ChangeAttackProgress(False)
                            pPlayer.SetAttackTarget(INVALID_HOBJECT)

                            #remove buffs
                            pPlayer.GetBuffManager().RemoveAllBuff()

                            #if transformed then cancel transformation
                            if pPlayer.GetTransformationTbldat():
                                pPlayer.CancelTransformation()

                            if pPlayer.GetStateManager().GetConditionState() > 0:
                                pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

                            #re-calculate all stats
                            pPlayer.GetCharAtt().CalculateAll()

                            vNewLoc: "CNtlVector" = None

                            if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                                vNewLoc = m_pTableInfo.aFinalLoc[0].vLoc
                                pPlayer.SetCurDir(m_pTableInfo.aFinalLoc[0].vDir)
                            elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                                vNewLoc = m_pTableInfo.aFinalLoc[5].vLoc
                                pPlayer.SetCurDir(m_pTableInfo.aFinalLoc[5].vDir)

                            pPlayer.SetIsReviving(False)

                            #restore lp/rp/rp/rp balls
                            pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
                            pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
                            pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
                            pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

                            #remove target
                            pPlayer.ChangeTarget(INVALID_HOBJECT)

                            #clear cc reduction
                            pPlayer.ClearCrowdControlReduction()

                            if bSpawn:
                                pPlayer.StartTeleport(vNewLoc, pPlayer.GetCurDir(), match.m_pWorld.GetID(), TELEPORT_TYPE_FINALMATCH)
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            if partyInfo.bSpectator:
                continue

            for i in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[i])
                if pPlayer:
                    if pPlayer.GetCharID() == partyInfo.charId[i]:
                        if pPlayer.GetMatchIndex() == byMatchIndex:
                            pPlayer.ChangeAttackProgress(False)
                            pPlayer.SetAttackTarget(INVALID_HOBJECT)

                            #remove buffs
                            pPlayer.GetBuffManager().RemoveAllBuff()

                            #if transformed then cancel transformation
                            if pPlayer.GetTransformationTbldat():
                                pPlayer.CancelTransformation()

                            if pPlayer.GetStateManager().GetConditionState() > 0:
                                pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

                            #re-calculate all stats
                            pPlayer.GetCharAtt().CalculateAll()

                            vNewLoc: "CNtlVector" = None

                            if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                                vNewLoc = m_pTableInfo.aFinalLoc[i].vLoc
                                pPlayer.SetCurDir(m_pTableInfo.aFinalLoc[i].vDir)
                            elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                                vNewLoc = m_pTableInfo.aFinalLoc[i + 5].vLoc
                                pPlayer.SetCurDir(m_pTableInfo.aFinalLoc[i + 5].vDir)

                            pPlayer.SetIsReviving(False)

                            #restore lp/rp/rp/rp balls
                            pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
                            pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
                            pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
                            pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

                            #remove target
                            pPlayer.ChangeTarget(INVALID_HOBJECT)

                            #clear cc reduction
                            pPlayer.ClearCrowdControlReduction()

                            if bSpawn:
                                pPlayer.StartTeleport(vNewLoc, pPlayer.GetCurDir(), match.m_pWorld.GetID(), TELEPORT_TYPE_FINALMATCH)

def FinalMatchTimeEnd(self, match, byMatchIndex) -> None:
    #if (m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL)
    if True:  # scoped block (python does not have those, so here is an if)
        fTotalLifePercentOwner = 0
        fTotalLifePercentChallenger = 0

        pPlayerOwner = None
        pPlayerChallenger = None

        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            if it.second.bSpectator == False:  # no need to include spectators
                pPlayer = g_pObjectManager.GetPC(it.first)
                if pPlayer and pPlayer.IsInitialized() and pPlayer.GetMatchIndex() == byMatchIndex:
                    if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_NORMAL:
                        if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                            fTotalLifePercentOwner += pPlayer.GetCurLpInPercent()
                            pPlayerOwner = pPlayer
                        elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                            fTotalLifePercentChallenger += pPlayer.GetCurLpInPercent()
                            pPlayerChallenger = pPlayer

        ERR_LOG(LOG_GENERAL, "fTotalLifePercentOwner %f, fTotalLifePercentChallenger %f", fTotalLifePercentOwner, fTotalLifePercentChallenger)

        if fTotalLifePercentOwner > fTotalLifePercentChallenger:
            UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerOwner.GetBudokaiTeamType())
        elif fTotalLifePercentChallenger > fTotalLifePercentOwner:
            UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerChallenger.GetBudokaiTeamType())
        else:
            #dice manager
            dice: "CDiceManager" = None

            fTotalLifePercentOwner = dice.RollDice()
            fTotalLifePercentChallenger = dice.RollDice()

            if pPlayerOwner:
                CNtlPacket packet2(len(sGU_DICE_ROLLED_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_DICE_ROLLED_NFY
                res2.hSubject = pPlayerOwner.GetID()
                res2.wDiceResult = fTotalLifePercentOwner
                packet2.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                pPlayerOwner.Broadcast(packet2)

            if pPlayerChallenger:
                CNtlPacket packet4(len(sGU_DICE_ROLLED_NFY))
                res4 = packet4.GetPacketData()
                res4.wOpCode = GU_DICE_ROLLED_NFY
                res4.hSubject = pPlayerChallenger.GetID()
                res4.wDiceResult = fTotalLifePercentChallenger
                packet4.SetPacketLen(len(sGU_DICE_ROLLED_NFY))
                pPlayerChallenger.Broadcast(packet4)

            if pPlayerOwner and pPlayerChallenger == None:
                UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerOwner.GetBudokaiTeamType())

                return
            elif pPlayerChallenger and pPlayerOwner == None:
                UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerChallenger.GetBudokaiTeamType())

                return

            if pPlayerOwner and fTotalLifePercentOwner >= fTotalLifePercentChallenger:
                UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerOwner.GetBudokaiTeamType())
            elif pPlayerChallenger and fTotalLifePercentChallenger > fTotalLifePercentOwner:
                UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, pPlayerChallenger.GetBudokaiTeamType())

def FinalMatchEnd(self, match, byMatchIndex) -> None:
    app = g_pApp

    ERR_LOG(LOG_GENERAL, "BUDOKAI: Tournament Final Match Index %u END", byMatchIndex)

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetMatchIndex() == byMatchIndex and pPlayer.GetCharID() == info.charId:
                    CNtlPacket packet(len(sGQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ))
                    res = packet.GetPacketData()
                    res.wOpCode = GQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ
                    res.wJoinId = pPlayer.GetJoinID()
                    res.byMatchIndex = byMatchIndex
                    res.byWinnerJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                    if pPlayer.GetJoinID() == match.data.wWinnerTeam:  #check if winner
                        dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
                        if it != m_mapJoinInfo.end():
                            if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_4:  #if semi match
                                it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                                res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                            else:
                                it.second.byJoinResult = BUDOKAI_JOIN_RESULT_WINNER
                                res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_WINNER

                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Tournament Final Match Index %u, Winner CharID = %u, JoinResult = BUDOKAI_JOIN_RESULT_WINNER", byMatchIndex, pPlayer.GetCharID())
                        else:
                            ERR_LOG(LOG_GENERAL, "Could not find prelim winner in m_mapJoinInfo")
                    else:
                        dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
                        if it != m_mapJoinInfo.end():
                            if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_4:  #if semi match
                                it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                                res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                            else:
                                it.second.byJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                                it.second.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                                res.byLoserJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                                res.byLoserResultCondition = INVALID_BUDOKAI_JOIN_RESULT

                            ERR_LOG(LOG_GENERAL, "BUDOKAI: Tournament Final Match Index %u, Loser CharID = %u, byJoinState = BUDOKAI_JOIN_STATE_DROPOUT", byMatchIndex, pPlayer.GetCharID())
                        else:
                            ERR_LOG(LOG_GENERAL, "Could not find player in m_mapJoinInfo")

                    packet.SetPacketLen(len(sGQ_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_REQ))
                    app.SendTo(app.GetQueryServerSession(), packet)

                    pPlayer.TeleportAnotherServer(match.m_pWorld.GetTbldat().outWorldLoc, pPlayer.GetCurDir(), match.m_pWorld.GetTbldat().outWorldTblidx, match.m_pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_BUDOKAI, pPlayer.GetPrevChannelID(), 0, False)
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            CNtlPacket packet(len(sGQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ))
            res = packet.GetPacketData()
            res.wOpCode = GQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ
            res.wJoinId = partyInfo.joinId
            res.byMatchIndex = byMatchIndex
            res.byWinnerJoinResult = INVALID_BUDOKAI_JOIN_RESULT

            if partyInfo.joinId == match.data.wWinnerTeam:
                dict.iterator it = m_mapJoinInfo.find(partyInfo.joinId)
                if it != m_mapJoinInfo.end():
                    if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_4:  #if semi match
                        it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                        res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                    else:
                        it.second.byJoinResult = BUDOKAI_JOIN_RESULT_WINNER
                        res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_WINNER

                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Tournament Final Match Index %u, Winner = %u, JoinResult = %u", byMatchIndex, partyInfo.joinId, it.second.byJoinResult)
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find winner in m_mapJoinInfo")
            else:
                dict.iterator it = m_mapJoinInfo.find(partyInfo.joinId)
                if it != m_mapJoinInfo.end():
                    if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_4:  #if semi match
                        it.second.byJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                        res.byWinnerJoinResult = BUDOKAI_JOIN_RESULT_ENTER_2
                    else:
                        it.second.byJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                        it.second.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT

                        res.byLoserJoinState = BUDOKAI_JOIN_STATE_DROPOUT
                        res.byLoserResultCondition = INVALID_BUDOKAI_JOIN_RESULT
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: Tournament Final Match Index %u, Loser = %u, byJoinResult = %u", byMatchIndex, partyInfo.joinId, it.second.byJoinResult)
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find player in m_mapJoinInfo")

            packet.SetPacketLen(len(sGQ_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_REQ))
            app.SendTo(app.GetQueryServerSession(), packet)


            for byMemberCount in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID() and pPlayer.GetMatchIndex() == byMatchIndex:
                    pPlayer.TeleportAnotherServer(match.m_pWorld.GetTbldat().outWorldLoc, pPlayer.GetCurDir(), match.m_pWorld.GetTbldat().outWorldTblidx, match.m_pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_BUDOKAI, pPlayer.GetPrevChannelID(), 0, False)

def FinalMatchCheckPlayerCount(self, match, byMatchIndex) -> "bool":
    if match.m_byTeam1PlayerCount == 0:
        UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM2, 3)  #give instant 3 wins
        return False

    if match.m_byTeam2PlayerCount == 0:
        UpdateFinalMatchScore(match, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM1, 3)  #give instant 3 wins
        return False

    return True

def FinalMatchFinalDirection(self, match) -> None:
    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        nLoc = 10

        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == info.charId:
                    pPlayer.ChangeAttackProgress(False)
                    pPlayer.SetAttackTarget(INVALID_HOBJECT)

                    #remove buffs
                    pPlayer.GetBuffManager().RemoveAllBuff()

                    #if transformed then cancel transformation
                    if pPlayer.GetTransformationTbldat():
                        pPlayer.CancelTransformation()

                    if pPlayer.GetStateManager().GetConditionState() > 0:
                        pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

                    #re-calculate all stats
                    pPlayer.GetCharAtt().CalculateAll()

                    vNewLoc: "CNtlVector" = None

                    if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1 or pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                        if pPlayer.GetJoinID() == match.data.wWinnerTeam:
                            vNewLoc = m_pTableInfo.aAwardingLoc[0].vLoc
                            pPlayer.SetCurDir(m_pTableInfo.aAwardingLoc[0].vDir)
                        else:
                            vNewLoc = m_pTableInfo.aAwardingLoc[5].vLoc
                            pPlayer.SetCurDir(m_pTableInfo.aAwardingLoc[5].vDir)
                    else:
                        vNewLoc = m_pTableInfo.aAwardingLoc[nLoc].vLoc
                        pPlayer.SetCurDir(m_pTableInfo.aAwardingLoc[nLoc].vDir)

                        nLoc += 4

                    pPlayer.SetIsReviving(False)

                    #restore lp/rp/rp/rp balls
                    pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
                    pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
                    pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
                    pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

                    #remove target
                    pPlayer.ChangeTarget(INVALID_HOBJECT)

                    #clear cc reduction
                    pPlayer.ClearCrowdControlReduction()

                    pPlayer.StartTeleport(vNewLoc, pPlayer.GetCurDir(), match.m_pWorld.GetID(), TELEPORT_TYPE_FINALMATCH)
    else:
        nLocT1 = 0
        nLocT2 = 5
        nLocT3 = 10
        nLocT4 = 15

        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            info = it.second

            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer:
                if pPlayer.GetCharID() == info.charId:
                    pPlayer.ChangeAttackProgress(False)
                    pPlayer.SetAttackTarget(INVALID_HOBJECT)

                    #remove buffs
                    pPlayer.GetBuffManager().RemoveAllBuff()

                    #if transformed then cancel transformation
                    if pPlayer.GetTransformationTbldat():
                        pPlayer.CancelTransformation()

                    if pPlayer.GetStateManager().GetConditionState() > 0:
                        pPlayer.GetStateManager().RemoveConditionFlags(INVALID_QWORD, True)

                    #re-calculate all stats
                    pPlayer.GetCharAtt().CalculateAll()

                    CNtlVector vNewLoc(pPlayer.GetCurLoc())

                    if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1 or pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                        if pPlayer.GetJoinID() == match.data.wWinnerTeam:
                            vNewLoc = m_pTableInfo.aAwardingLoc[nLocT1].vLoc
                            pPlayer.SetCurDir(m_pTableInfo.aAwardingLoc[nLocT1 += 1].vDir)
                        else:
                            vNewLoc = m_pTableInfo.aAwardingLoc[nLocT2].vLoc
                            pPlayer.SetCurDir(m_pTableInfo.aAwardingLoc[nLocT2 += 1].vDir)
                    elif pPlayer.GetBudokaiTeamType() == 2:
                        vNewLoc = m_pTableInfo.aAwardingLoc[nLocT3].vLoc
                        pPlayer.SetCurDir(m_pTableInfo.aAwardingLoc[nLocT3 += 1].vDir)
                    elif pPlayer.GetBudokaiTeamType() == 3 and nLocT4 < BUDOKAI_MAX_AWARDING_LOCATION_COUNT:
                        vNewLoc = m_pTableInfo.aAwardingLoc[nLocT4].vLoc
                        pPlayer.SetCurDir(m_pTableInfo.aAwardingLoc[nLocT4 += 1].vDir)
                    else:
                        ERR_LOG(LOG_GENERAL, "BUDOKAI AWARDING: Player has wrong team type of something wrong with location count. Teamtype: %u, nLocT1: %u, nLocT2: %u, nLocT3: %u, nLocT4: %u", pPlayer.GetBudokaiTeamType(), nLocT1, nLocT2, nLocT3, nLocT4)

                    pPlayer.SetIsReviving(False)

                    #restore lp/rp/rp/rp balls
                    pPlayer.UpdateCurLP(pPlayer.GetMaxLP(), True, False)
                    pPlayer.UpdateCurEP(pPlayer.GetMaxEP(), True, False)
                    pPlayer.UpdateRpBall(pPlayer.GetMaxRPBall(), False, False)
                    pPlayer.UpdateCurRP(pPlayer.GetCharAtt().GetMaxRP(), False, False)

                    #remove target
                    pPlayer.ChangeTarget(INVALID_HOBJECT)

                    #clear cc reduction
                    pPlayer.ClearCrowdControlReduction()

                    pPlayer.StartTeleport(vNewLoc, pPlayer.GetCurDir(), match.m_pWorld.GetID(), TELEPORT_TYPE_FINALMATCH)

def FinalMatchAwarding(self, match) -> None:
    app = g_pApp

    sData: "sVARIABLE_DATA" = None
    sData.Init(1024)

    awTeamName = [None] * MAX_FINALMATCH_RESULT  # was WORD[MAX_FINALMATCH_RESULT]
    memset(awTeamName, INVALID_WORD, len(awTeamName))

    i = 0

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<HOBJECT, sPLAYER_INFO>.iterator it = match.m_mapIndividual.begin(); it != match.m_mapIndividual.end(); it += 1:
            pPlayer = g_pObjectManager.GetPC(it.first)
            if pPlayer and pPlayer.GetCharID() == it.second.charId:
                dwMudosaPoints = 0
                itemIdx = INVALID_TBLIDX
                byItemCount = 0
                titleId = INVALID_TBLIDX

                wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
                NTL_SAFE_WCSCPY(wszTeamName, pPlayer.GetCharName())

                if pPlayer.GetJoinID() == match.data.wWinnerTeam:  #give final winner reward
                    awTeamName[0] = sData.Write(len(wszTeamName), wszTeamName)  #first place

                    # --- ANNOUNCE THE FIRST PLACE WINNER
                    CNtlPacket pChat(len(sGT_BROADCASTING_SYSTEM_NFY))
                    rChat = pChat.GetPacketData()
                    rChat.wOpCode = GT_BROADCASTING_SYSTEM_NFY
                    rChat.byMsgType = DBO_BROADCASTING_MSG_TYPE_BUDOKAI
                    rChat.sData.sBudokaiRecord.wSeason = m_stateInfo.wSeasonCount + 1
                    rChat.sData.sBudokaiRecord.byRank = 0
                    rChat.sData.sBudokaiRecord.byBudokaiType = m_type
                    rChat.sData.sBudokaiRecord.byMatchType = m_matchType
                    rChat.sData.sBudokaiRecord.byMemberCount = 1
                    memset(rChat.sData.sBudokaiRecord.awszMember, None, len(rChat.sData.sBudokaiRecord.awszMember))
                    NTL_SAFE_WCSCPY(rChat.sData.sBudokaiRecord.awszMember[0], pPlayer.GetCharName())
                    pChat.SetPacketLen(len(sGT_BROADCASTING_SYSTEM_NFY))
                    app.SendTo(app.GetChatServerSession(), pChat)

                    if m_type == BUDOKAI_TYPE_JUNIOR:
                        titleId = 501  #WMAT Prodigy

                        dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.sAwarding.sWinner.dwMudosaPoint
                        itemIdx = m_pTableInfo.sJuniorIndividualReward.sAwarding.sWinner.itemTblidx
                        byItemCount = m_pTableInfo.sJuniorIndividualReward.sAwarding.sWinner.byStackCount
                    else:
                        titleId = 507  #WMAT Solo Champion

                        dwMudosaPoints = m_pTableInfo.sIndividualReward.sAwarding.sWinner.dwMudosaPoint
                        itemIdx = m_pTableInfo.sIndividualReward.sAwarding.sWinner.itemTblidx
                        byItemCount = m_pTableInfo.sIndividualReward.sAwarding.sWinner.byStackCount
                elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1 or pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:  #give 2nd reward
                    awTeamName[1] = sData.Write(len(wszTeamName), wszTeamName)  #second place

                    if m_type == BUDOKAI_TYPE_JUNIOR:
                        titleId = 502  # Cosmic Supernova

                        dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.sAwarding.sSemiWinner.dwMudosaPoint
                        itemIdx = m_pTableInfo.sJuniorIndividualReward.sAwarding.sSemiWinner.itemTblidx
                        byItemCount = m_pTableInfo.sJuniorIndividualReward.sAwarding.sSemiWinner.byStackCount
                    else:
                        titleId = 508  # Uncrowned King

                        dwMudosaPoints = m_pTableInfo.sIndividualReward.sAwarding.sSemiWinner.dwMudosaPoint
                        itemIdx = m_pTableInfo.sIndividualReward.sAwarding.sSemiWinner.itemTblidx
                        byItemCount = m_pTableInfo.sIndividualReward.sAwarding.sSemiWinner.byStackCount
                else:  #give 3th and 4th reward
                    awTeamName[2 + i] = sData.Write(len(wszTeamName), wszTeamName)  #3rd/4th place
                    i += 1

                    if m_type == BUDOKAI_TYPE_JUNIOR:
                        titleId = 503  # Star of Tomorrow

                        dwMudosaPoints = m_pTableInfo.sJuniorIndividualReward.sAwarding.sOther.dwMudosaPoint
                        itemIdx = m_pTableInfo.sJuniorIndividualReward.sAwarding.sOther.itemTblidx
                        byItemCount = m_pTableInfo.sJuniorIndividualReward.sAwarding.sOther.byStackCount
                    else:
                        titleId = 509  # Flaming Fist

                        dwMudosaPoints = m_pTableInfo.sIndividualReward.sAwarding.sOther.dwMudosaPoint
                        itemIdx = m_pTableInfo.sIndividualReward.sAwarding.sOther.itemTblidx
                        byItemCount = m_pTableInfo.sIndividualReward.sAwarding.sOther.byStackCount

                ERR_LOG(LOG_GENERAL, "Budokai Final reward: CharID = %u, Item Idx = %u, Item Count = %u, Mudosa Points = %u, TitleID = %u", pPlayer.GetCharID(), itemIdx, byItemCount, dwMudosaPoints, titleId)

                pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                if itemIdx != INVALID_TBLIDX:
                    g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)

                #add title
                if titleId != INVALID_TBLIDX and pPlayer.CheckCharTitle(titleId - 1) == False:
                    pPlayer.AddCharTitle(titleId - 1)
    else:
        for d in :map<JOINID, sPARTY_INFO>.iterator it = match.m_mapTeam.begin(); it != match.m_mapTeam.end(); it += 1:
            partyInfo = &it.second

            dwMudosaPoints = 0
            itemIdx = INVALID_TBLIDX
            byItemCount = 0
            titleId = INVALID_TBLIDX

            wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
            NTL_SAFE_WCSCPY(wszTeamName, partyInfo.m_wszTeamName)

            if partyInfo.joinId == match.data.wWinnerTeam:  #give final winner reward
                awTeamName[0] = sData.Write(len(wszTeamName), wszTeamName)  #first place

                # --- ANNOUNCE THE FIRST PLACE WINNER
                CNtlPacket pChat(len(sGT_BROADCASTING_SYSTEM_NFY))
                rChat = pChat.GetPacketData()
                rChat.wOpCode = GT_BROADCASTING_SYSTEM_NFY
                rChat.byMsgType = DBO_BROADCASTING_MSG_TYPE_BUDOKAI
                rChat.sData.sBudokaiRecord.wSeason = m_stateInfo.wSeasonCount + 1
                rChat.sData.sBudokaiRecord.byRank = 0
                rChat.sData.sBudokaiRecord.byBudokaiType = m_type
                rChat.sData.sBudokaiRecord.byMatchType = m_matchType
                rChat.sData.sBudokaiRecord.byMemberCount = 0
                memset(rChat.sData.sBudokaiRecord.awszMember, None, len(rChat.sData.sBudokaiRecord.awszMember))

                for byMemberCount in range(0, partyInfo.byMemberCount):
                    pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                    if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID():
                        NTL_SAFE_WCSCPY(rChat.sData.sBudokaiRecord.awszMember[byMemberCount], pPlayer.GetCharName())
                        rChat.sData.sBudokaiRecord.byMemberCount += 1

                pChat.SetPacketLen(len(sGT_BROADCASTING_SYSTEM_NFY))
                app.SendTo(app.GetChatServerSession(), pChat)

                if m_type == BUDOKAI_TYPE_JUNIOR:
                    titleId = 504  #WMAT Group Champion

                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.sAwarding.sWinner.dwMudosaPoint
                    itemIdx = m_pTableInfo.sJuniorTeamReward.sAwarding.sWinner.itemTblidx
                    byItemCount = m_pTableInfo.sJuniorTeamReward.sAwarding.sWinner.byStackCount
                else:
                    titleId = 510  #WMAT Team Champion

                    dwMudosaPoints = m_pTableInfo.sTeamReward.sAwarding.sWinner.dwMudosaPoint
                    itemIdx = m_pTableInfo.sTeamReward.sAwarding.sWinner.itemTblidx
                    byItemCount = m_pTableInfo.sTeamReward.sAwarding.sWinner.byStackCount
            elif partyInfo.teamType == MATCH_TEAM_TYPE_TEAM1 or partyInfo.teamType == MATCH_TEAM_TYPE_TEAM2:  #give 2nd reward
                awTeamName[1] = sData.Write(len(wszTeamName), wszTeamName)  #second place

                if m_type == BUDOKAI_TYPE_JUNIOR:
                    titleId = 505  # Fantastical Partner

                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.sAwarding.sSemiWinner.dwMudosaPoint
                    itemIdx = m_pTableInfo.sJuniorTeamReward.sAwarding.sSemiWinner.itemTblidx
                    byItemCount = m_pTableInfo.sJuniorTeamReward.sAwarding.sSemiWinner.byStackCount
                else:
                    titleId = 511  # Perfect Partner

                    dwMudosaPoints = m_pTableInfo.sTeamReward.sAwarding.sSemiWinner.dwMudosaPoint
                    itemIdx = m_pTableInfo.sTeamReward.sAwarding.sSemiWinner.itemTblidx
                    byItemCount = m_pTableInfo.sTeamReward.sAwarding.sSemiWinner.byStackCount
            else:  #give 3th and 4th reward
                awTeamName[2 + i] = sData.Write(len(wszTeamName), wszTeamName)  #3rd/4th place
                i += 1

                if m_type == BUDOKAI_TYPE_JUNIOR:
                    titleId = 506  # Not Harmonic

                    dwMudosaPoints = m_pTableInfo.sJuniorTeamReward.sAwarding.sOther.dwMudosaPoint
                    itemIdx = m_pTableInfo.sJuniorTeamReward.sAwarding.sOther.itemTblidx
                    byItemCount = m_pTableInfo.sJuniorTeamReward.sAwarding.sOther.byStackCount
                else:
                    titleId = 512  # Screech

                    dwMudosaPoints = m_pTableInfo.sTeamReward.sAwarding.sOther.dwMudosaPoint
                    itemIdx = m_pTableInfo.sTeamReward.sAwarding.sOther.itemTblidx
                    byItemCount = m_pTableInfo.sTeamReward.sAwarding.sOther.byStackCount

            for byMemberCount in range(0, partyInfo.byMemberCount):
                pPlayer = g_pObjectManager.GetPC(partyInfo.charHandle[byMemberCount])
                if pPlayer and partyInfo.charId[byMemberCount] == pPlayer.GetCharID():
                    pPlayer.UpdateMudosaPoints(pPlayer.GetMudosaPoints() + dwMudosaPoints, True)

                    if itemIdx != INVALID_TBLIDX:
                        g_pItemManager.CreateQuestRewardItem(pPlayer, itemIdx, byItemCount)

                    #add title
                    if titleId != INVALID_TBLIDX and pPlayer.CheckCharTitle(titleId - 1) == False:
                        pPlayer.AddCharTitle(titleId - 1)

    wPacketSize = sData.GetPacketSize(len(sGU_MATCH_AWARDING_NFY))

    CNtlPacket packet(wPacketSize)
    res = packet.GetPacketData()
    res.wOpCode = GU_MATCH_AWARDING_NFY
    memcpy(res.awTeamName, awTeamName, len(awTeamName))
    sData.CopyTo(res.sData, sData.GetDataSize())
    match.m_pWorld.Broadcast(packet)

    ERR_LOG(LOG_GENERAL, "wPacketSize %u, sData.GetDataSize() %u \n", wPacketSize, sData.GetDataSize())

def AddIndividualToNextRound(self, match, byMatchIndex, joinId, spectatorJoinId=INVALID_JOINID*/) -> None:
    app = g_pApp

    nextMatchDepth = 0
    byPlayersNextMatchIndex = byMatchIndex / 2

    if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_32:
        nextMatchDepth = BUDOKAI_MATCH_DEPTH_16
    elif m_eMatchDepth == BUDOKAI_MATCH_DEPTH_16:
        nextMatchDepth = BUDOKAI_MATCH_DEPTH_8
    elif m_eMatchDepth == BUDOKAI_MATCH_DEPTH_8:
        nextMatchDepth = BUDOKAI_MATCH_DEPTH_4
    elif m_eMatchDepth == BUDOKAI_MATCH_DEPTH_4:
        nextMatchDepth = BUDOKAI_MATCH_DEPTH_2

    m_aTournamentMatch[nextMatchDepth].byMatchCountEnd = 0


    # -- First we check if we can add the winner to next match
    dict.iterator itMatch = m_aTournamentMatch[nextMatchDepth].m_mapTournament.find(byPlayersNextMatchIndex)
    if itMatch != m_aTournamentMatch[nextMatchDepth].m_mapTournament.end():
        pMatch = itMatch.second

        if spectatorJoinId != INVALID_JOINID:
            pMatch.m_setSpectator.insert(spectatorJoinId)

            byTeamType = pMatch.m_setSpectator.size() + 1

            if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                dict.iterator it6 = m_mapIndividualTournament.find(spectatorJoinId)
                if it6 != m_mapIndividualTournament.end():
                    SetIndividualTeamType(it6.second.charId, byTeamType)
                    SetMatchIndex(it6.first, pMatch.data.byMatchNumber)
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find user in m_mapIndividualTournament")
            else:
                dict.iterator it6 = m_mapTeamTournament.find(spectatorJoinId)
                if it6 != m_mapTeamTournament.end():
                    SetIndividualTeamType(it6.first, byTeamType)
                    SetMatchIndex(it6.first, pMatch.data.byMatchNumber)
                else:
                    ERR_LOG(LOG_GENERAL, "Could not find user in m_mapTeamTournament")

        #INFO: DONT DO "else" HERE OTHERWISE FINALISTS WONT GET TELEPORTED IF THERE IS A SPECTATOR

        if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            dict.iterator it5 = m_mapIndividualTournament.find(joinId)
            if it5 != m_mapIndividualTournament.end():
                teamType = DecideTeamType(nextMatchDepth, it5.second.byMinorMatch_MatchIndex)

                if teamType == MATCH_TEAM_TYPE_TEAM1:
                    pMatch.data.wJoinId1 = joinId
                    pMatch.m_byTotalCount += 1

                    SetIndividualTeamType(it5.second.charId, MATCH_TEAM_TYPE_TEAM1)
                    SetMatchIndex(it5.first, pMatch.data.byMatchNumber)
                else:
                    pMatch.data.wJoinId2 = joinId
                    pMatch.m_byTotalCount += 1

                    SetMatchIndex(it5.first, pMatch.data.byMatchNumber)
                    SetIndividualTeamType(it5.second.charId, MATCH_TEAM_TYPE_TEAM2)
            else:
                ERR_LOG(LOG_GENERAL, "Could not find user in m_mapIndividualTournament")
        else:
            dict.iterator it5 = m_mapTeamTournament.find(joinId)
            if it5 != m_mapTeamTournament.end():
                teamType = DecideTeamType(nextMatchDepth, it5.second.byMinorMatch_MatchIndex)

                if teamType == MATCH_TEAM_TYPE_TEAM1:
                    pMatch.data.wJoinId1 = joinId
                    pMatch.m_byTotalCount += 5

                    SetIndividualTeamType(it5.first, MATCH_TEAM_TYPE_TEAM1)
                    SetMatchIndex(it5.first, pMatch.data.byMatchNumber)
                else:
                    pMatch.data.wJoinId2 = joinId
                    pMatch.m_byTotalCount += 5

                    SetMatchIndex(it5.first, pMatch.data.byMatchNumber)
                    SetIndividualTeamType(it5.first, MATCH_TEAM_TYPE_TEAM2)
            else:
                ERR_LOG(LOG_GENERAL, "Could not find user in m_mapIndividualTournament")
    else:
        print("AddIndividualToNextRound: Could not find match...")


def MinorMatchUpdatePlayerState(self, byState, pPlayer) -> None:
    dict.iterator iter = m_mapPrelims.find(pPlayer.GetMatchIndex())
    if iter != m_mapPrelims.end():
        prelim = iter.second

        pPlayer.SetBudokaiPcState(byState)

        CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_MATCH_MINORMATCH_PLAYER_STATE_NFY
        res2.hPc = pPlayer.GetID()
        res2.byPcState = byState
        packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
        prelim.m_pWorld.Broadcast(packet2)

def MajorMatchUpdatePlayerState(self, byState, pPlayer) -> None:
    dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(pPlayer.GetMatchIndex())
    if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
        pPlayer.SetBudokaiPcState(byState)

        #if we revive, then decrease unavailable counter
        if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_RESCUE:
            if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                it4.second.m_byTeam1UnavailablePlayerCount = UnsignedSafeDecrease<BYTE>(it4.second.m_byTeam1UnavailablePlayerCount, 1)
            elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                it4.second.m_byTeam2UnavailablePlayerCount = UnsignedSafeDecrease<BYTE>(it4.second.m_byTeam2UnavailablePlayerCount, 1)

        CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
        res2.hPc = pPlayer.GetID()
        res2.byPcState = byState
        packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
        it4.second.m_pWorld.Broadcast(packet2)

def FinalMatchUpdatePlayerState(self, byState, pPlayer) -> None:
    dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(pPlayer.GetMatchIndex())
    if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
        pPlayer.SetBudokaiPcState(byState)

        #if we revive, then decrease unavailable counter
        if pPlayer.GetBudokaiPcState() == MATCH_MEMBER_STATE_RESCUE:
            if pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM1:
                it4.second.m_byTeam1UnavailablePlayerCount = UnsignedSafeDecrease<BYTE>(it4.second.m_byTeam1UnavailablePlayerCount, 1)
            elif pPlayer.GetBudokaiTeamType() == MATCH_TEAM_TYPE_TEAM2:
                it4.second.m_byTeam2UnavailablePlayerCount = UnsignedSafeDecrease<BYTE>(it4.second.m_byTeam2UnavailablePlayerCount, 1)

        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_MATCH_FINALMATCH_PLAYER_STATE_NFY
        res2.hPc = pPlayer.GetID()
        res2.byPcState = byState
        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
        it4.second.m_pWorld.Broadcast(packet2)

def LoadBudokaiStateInfo(self, pPlayer) -> None:
    if m_stateInfo.byState == BUDOKAI_STATE_JUNIOR_CLOSE or m_stateInfo.byState == BUDOKAI_STATE_CLOSE:
        return

    app = g_pApp

    CNtlPacket packet(len(sGU_BUDOKAI_STATE_INFO_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUDOKAI_STATE_INFO_NFY
    res.tmDefaultOpenTime = m_tmDefaultOpenTime
    res.bRankbattleAllow = m_bRankbattleAllow
    memcpy(res.sStateInfo, m_stateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
    memcpy(res.aMatchStateInfo, m_matchStateInfo, len(m_matchStateInfo))
    #set these invalid as default
    res.sJoinInfo.byJoinState = INVALID_BUDOKAI_JOIN_STATE
    res.sJoinInfo.byJoinResult = INVALID_BUDOKAI_JOIN_RESULT
    res.sJoinInfo.byMatchType = m_matchType

    if pPlayer.GetJoinID() != INVALID_JOINID:
        if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
            if it != m_mapJoinInfo.end():
                res.sJoinInfo.byJoinResult = it.second.byJoinResult
                res.sJoinInfo.byJoinState = it.second.byJoinState

                memcpy(res.sJoinInfo.sIndividualInfo, it.second.sIndividualInfo, len(sBUDOKAI_REGISTER_INDIVIDUAL_INFO))
        elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
            dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
            if it != m_mapJoinInfo.end():
                res.sJoinInfo.byJoinResult = it.second.byJoinResult
                res.sJoinInfo.byJoinState = it.second.byJoinState

                memcpy(res.sJoinInfo.sTeamInfo, it.second.sTeamInfo, len(sBUDOKAI_REGISTER_TEAM_INFO))
        else:
            pass  # TODO(snake): port the rest of this
            # debug

    packet.SetPacketLen(len(sGU_BUDOKAI_STATE_INFO_NFY))
    pPlayer.SendPacket(packet)


    if app.m_config.byChannel != DOJO_CHANNEL_INDEX:
        return

    if pPlayer.GetJoinID() == INVALID_JOINID:
        return

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        if m_matchStateInfo[m_matchType].byState == BUDOKAI_MATCHSTATE_MINOR_MATCH:
            it3 = m_mapIndividual.find(pPlayer.GetJoinID())
            if it3 != m_mapIndividual.end():
                dict.iterator it4 = m_mapPrelims.find(it3.second.byMinorMatch_MatchIndex)
                if it4 != m_mapPrelims.end():
                    pPlayer.SetMatchIndex(it4.first)

                    it4.second.m_mapIndividualPrelim.insert(
                    it4.second.m_byCount += 1

                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = it4.second.m_byMatchState
                    res2.bIsEnter = True
                    res2.byStage = 0
                    res2.dwRemainTime = it4.second.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    pPlayer.SendPacket(packet2)
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND byMinorMatch_MatchIndex %u", it3.second.byMinorMatch_MatchIndex)
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND CHARACTER %u", pPlayer.GetCharID())
        elif m_matchStateInfo[m_matchType].byState > BUDOKAI_MATCHSTATE_MINOR_MATCH and m_matchStateInfo[m_matchType].byState != BUDOKAI_MATCHSTATE_MATCH_END:
            dict.iterator it3 = m_mapIndividualTournament.find(pPlayer.GetJoinID())
            if it3 != m_mapIndividualTournament.end():
                byMatchIndex = GetMatchIndex(pPlayer.GetJoinID())

                dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
                if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
                    pPlayer.SetMatchIndex(byMatchIndex)

                    bSpectator = False

                    if it4.second.m_setSpectator.find(pPlayer.GetJoinID()) != it4.second.m_setSpectator.end():  #is spectator? Then do not add to players
                        bSpectator = True

                    it4.second.m_mapIndividual.insert(

                    if bSpectator == False:  #only increase counter if not false
                        it4.second.m_byCount += 1

                    if m_matchStateInfo[m_matchType].byState < BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH:
                        CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = it4.second.m_byMatchState
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = it4.second.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        pPlayer.SendPacket(packet2)
                    else:
                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = it4.second.m_byMatchState
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = it4.second.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        pPlayer.SendPacket(packet2)
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND byMatchIndex %u, m_eMatchDepth %u", byMatchIndex, m_eMatchDepth)
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND JOINID %u", pPlayer.GetJoinID())
    elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
        if m_matchStateInfo[m_matchType].byState == BUDOKAI_MATCHSTATE_MINOR_MATCH:
            it3 = m_mapTeam.find(pPlayer.GetJoinID())
            if it3 != m_mapTeam.end():
                dict.iterator it4 = m_mapPrelims.find(it3.second.byMinorMatch_MatchIndex)
                if it4 != m_mapPrelims.end():
                    pPlayer.SetMatchIndex(it4.first)

                    it4.second.m_mapIndividualPrelim.insert(

                    # Add Player to team
                    if it4.second.m_mapTeamPrelim.find(pPlayer.GetJoinID()) == it4.second.m_mapTeamPrelim.end():
                        sPARTY_INFO partyInfo(pPlayer.GetJoinID(), False, it3.second.wszTeamName)
                        partyInfo.Add(pPlayer.GetCharID(), pPlayer.GetID(), pPlayer.GetCharID() == it3.second.aMembers[0])

                        it4.second.m_mapTeamPrelim.insert(
                    else:
                        partyInfo = &it4.second.m_mapTeamPrelim.find(pPlayer.GetJoinID()).second
                        partyInfo.Add(pPlayer.GetCharID(), pPlayer.GetID(), pPlayer.GetCharID() == it3.second.aMembers[0])

                    #add player to party. If dont exist, new party is created.
                    g_pPartyManager.BudokaiCreateParty(pPlayer, it3.second.wszTeamName, it3.second.aMembers[0])

                    it4.second.m_byCount += 1

                    CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MINORMATCH_STATE_UPDATE_NFY
                    res2.byMatchState = it4.second.m_byMatchState
                    res2.bIsEnter = True
                    res2.byStage = 0
                    res2.dwRemainTime = it4.second.m_dwMatchTickCount
                    packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_STATE_UPDATE_NFY))
                    pPlayer.SendPacket(packet2)
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND byMinorMatch_MatchIndex %u", it3.second.byMinorMatch_MatchIndex)
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND CHARACTER %u", pPlayer.GetCharID())
        elif m_matchStateInfo[m_matchType].byState > BUDOKAI_MATCHSTATE_MINOR_MATCH and m_matchStateInfo[m_matchType].byState != BUDOKAI_MATCHSTATE_MATCH_END:
            dict.iterator it3 = m_mapTeamTournament.find(pPlayer.GetJoinID())
            if it3 != m_mapTeamTournament.end():
                byMatchIndex = GetMatchIndex(pPlayer.GetJoinID())

                dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
                if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
                    pPlayer.SetMatchIndex(byMatchIndex)

                    bSpectator = False

                    if it4.second.m_setSpectator.find(pPlayer.GetJoinID()) != it4.second.m_setSpectator.end():  #is spectator? Then do not add to players
                        bSpectator = True

                    it4.second.m_mapIndividual.insert(

                    # Add Player to team
                    if it4.second.m_mapTeam.find(pPlayer.GetJoinID()) == it4.second.m_mapTeam.end():
                        sPARTY_INFO partyInfo(pPlayer.GetJoinID(), bSpectator, it3.second.wszTeamName)
                        partyInfo.Add(pPlayer.GetCharID(), pPlayer.GetID(), pPlayer.GetCharID() == it3.second.aMembers[0].charId)

                        it4.second.m_mapTeam.insert(
                    else:
                        partyInfo = &it4.second.m_mapTeam.find(pPlayer.GetJoinID()).second
                        partyInfo.Add(pPlayer.GetCharID(), pPlayer.GetID(), pPlayer.GetCharID() == it3.second.aMembers[0].charId)

                    #add player to party. If dont exist, new party is created.
                    g_pPartyManager.BudokaiCreateParty(pPlayer, it3.second.wszTeamName, it3.second.aMembers[0].charId)

                    if bSpectator == False:  #only increase counter if not false
                        it4.second.m_byCount += 1

                    if m_matchStateInfo[m_matchType].byState < BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH:
                        CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_MAJORMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = it4.second.m_byMatchState
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = it4.second.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_STATE_UPDATE_NFY))
                        pPlayer.SendPacket(packet2)
                    else:
                        CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        res2 = packet2.GetPacketData()
                        res2.wOpCode = GU_MATCH_FINALMATCH_STATE_UPDATE_NFY
                        res2.byMatchState = it4.second.m_byMatchState
                        res2.bIsEnter = True
                        res2.byStage = 0
                        res2.dwRemainTime = it4.second.m_dwMatchTickCount
                        packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_STATE_UPDATE_NFY))
                        pPlayer.SendPacket(packet2)
                else:
                    ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND byMatchIndex %u, m_eMatchDepth %u", byMatchIndex, m_eMatchDepth)
            else:
                ERR_LOG(LOG_GENERAL, "BUDOKAI: COULD NOT FIND JOINID %u", pPlayer.GetJoinID())
    else:
        pass  # TODO(snake): port the rest of this
        # debug

def JoinStateReq(self, pPlayer) -> None:
    CNtlPacket packet(len(sGU_BUDOKAI_JOIN_STATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUDOKAI_JOIN_STATE_RES
    res.wResultCode = GAME_SUCCESS

    dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
    if it != m_mapJoinInfo.end():
        res.byMatchType = m_matchType
        res.byJoinState = it.second.byJoinState
        res.byJoinResult = it.second.byJoinResult
    else:
        res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED

    packet.SetPacketLen(len(sGU_BUDOKAI_JOIN_STATE_RES))
    pPlayer.SendPacket(packet)

def JoinIndividualReq(self, pPlayer) -> None:
    app = g_pApp

    wResultcode = CheckBudokaiOpen(pPlayer)

    if pPlayer.GetJoinID() != INVALID_JOINID:
        wResultcode = GAME_BUDOKAI_CHARACTER_ALREADY_JOIN

    if wResultcode == GAME_SUCCESS:
        CNtlPacket packet(len(sGQ_BUDOKAI_JOIN_INDIVIDUAL_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_BUDOKAI_JOIN_INDIVIDUAL_REQ
        res.charId = pPlayer.GetCharID()
        res.fPoint = pPlayer.GetRankBattleScoreInfo().fPoint
        res.handle = pPlayer.GetID()
        packet.SetPacketLen(len(sGQ_BUDOKAI_JOIN_INDIVIDUAL_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        CNtlPacket packet(len(sGU_BUDOKAI_JOIN_INDIVIDUAL_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_BUDOKAI_JOIN_INDIVIDUAL_RES
        res.wResultCode = wResultcode
        packet.SetPacketLen(len(sGU_BUDOKAI_JOIN_INDIVIDUAL_RES))
        pPlayer.SendPacket(packet)

def LeaveIndividualReq(self, pPlayer) -> None:
    app = g_pApp

    wResultcode = IsBudokaiOpen(m_stateInfo.byState) == True ? GAME_SUCCESS : GAME_BUDOKAI_NOT_OPENED

    if wResultcode == GAME_SUCCESS:
        CNtlPacket packet(len(sGQ_BUDOKAI_LEAVE_INDIVIDUAL_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_BUDOKAI_LEAVE_INDIVIDUAL_REQ
        res.charId = pPlayer.GetCharID()
        res.handle = pPlayer.GetID()
        packet.SetPacketLen(len(sGQ_BUDOKAI_LEAVE_INDIVIDUAL_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        CNtlPacket packet(len(sGU_BUDOKAI_LEAVE_INDIVIDUAL_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_BUDOKAI_LEAVE_INDIVIDUAL_RES
        res.wResultCode = wResultcode
        packet.SetPacketLen(len(sGU_BUDOKAI_LEAVE_INDIVIDUAL_RES))
        pPlayer.SendPacket(packet)

def JoinTeamReq(self, pPlayer, wszTeamName) -> None:
    app = g_pApp

    wResultcode = CheckBudokaiOpen(pPlayer)

    wstrTeamName = wszTeamName

    nameLen = wstrTeamName.length()

    if pPlayer.GetJoinID() != INVALID_JOINID:
        wResultcode = GAME_BUDOKAI_CHARACTER_ALREADY_JOIN
    elif nameLen > NTL_MAX_SIZE_PARTY_NAME:
        wResultcode = GAME_BUDOKAI_TOO_LONG_TEAM_NAME
    elif nameLen < NTL_MIN_SIZE_PARTY_NAME:
        wResultcode = GAME_BUDOKAI_TOO_SHORT_TEAM_NAME
    elif wstrTeamName.find_first_not_of(NTL_W("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ01234567890")) != NtlWString.npos:
        wResultcode = GAME_BUDOKAI_INVALID_TEAM_NAME

    if wResultcode == GAME_SUCCESS:
        pParty = pPlayer.GetParty()

        CNtlPacket packet(len(sGQ_BUDOKAI_JOIN_TEAM_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_BUDOKAI_JOIN_TEAM_REQ
        res.handle = pPlayer.GetID()
        res.charId = pPlayer.GetCharID()
        NTL_SAFE_WCSCPY(res.wszTeamName, wszTeamName)
        res.byMemberCount = pParty.GetPartyMemberCount()
        res.fPoint = 0.0

        for i in range(0, res.byMemberCount):
            pMember = g_pObjectManager.GetPC(pParty.GetMemberInfo(i).hHandle)

            res.aMembers[i] = pMember.GetCharID()
            res.aTeamInfo[i].byClass = pMember.GetClass()
            NTL_SAFE_WCSCPY(res.aTeamInfo[i].wszName, pMember.GetCharName())
            res.aTeamInfo[i].byLevel = pMember.GetLevel()
            res.aTeamInfo[i].fPoint = pMember.GetRankBattleScoreInfo().fPoint

            res.fPoint += res.aTeamInfo[i].fPoint

        packet.SetPacketLen(len(sGQ_BUDOKAI_JOIN_TEAM_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        CNtlPacket packet(len(sGU_BUDOKAI_JOIN_TEAM_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_BUDOKAI_JOIN_TEAM_RES
        res.wResultCode = wResultcode
        packet.SetPacketLen(len(sGU_BUDOKAI_JOIN_TEAM_RES))
        pPlayer.SendPacket(packet)

def LeaveTeamReq(self, pPlayer) -> None:
    app = g_pApp

    wResultcode = IsBudokaiOpen(m_stateInfo.byState) == True ? GAME_SUCCESS : GAME_BUDOKAI_NOT_OPENED

    if wResultcode == GAME_SUCCESS:
        it = m_mapTeam.find(pPlayer.GetJoinID())
        if it != m_mapTeam.end():
            if it.second.aMembers[0] != pPlayer.GetCharID():
                wResultcode = GAME_BUDOKAI_YOU_ARE_NOT_A_TEAM_LEADER
        else:
            wResultcode = GAME_BUDOKAI_CHARACTER_NOT_JOINED

    if wResultcode == GAME_SUCCESS:
        CNtlPacket packet(len(sGQ_BUDOKAI_LEAVE_TEAM_REQ))
        res = packet.GetPacketData()
        res.wOpCode = GQ_BUDOKAI_LEAVE_TEAM_REQ
        res.charId = pPlayer.GetCharID()
        res.handle = pPlayer.GetID()
        packet.SetPacketLen(len(sGQ_BUDOKAI_LEAVE_TEAM_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)
    else:
        CNtlPacket packet(len(sGU_BUDOKAI_LEAVE_TEAM_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_BUDOKAI_LEAVE_TEAM_RES
        res.wResultCode = wResultcode
        packet.SetPacketLen(len(sGU_BUDOKAI_LEAVE_TEAM_RES))
        pPlayer.SendPacket(packet)

def JoinIndividual(self, charId, fPoint, wJoinId, bDojoRecommender, wszCharName) -> None:
    if bDojoRecommender:
        m_byDojoRecommenders += 1

    data: "sBUDOKAI_REGISTER_INDIVIDUAL_DATA" = None
    data.bDojoRecommender = bDojoRecommender
    data.byMinorMatch_MatchIndex = INVALID_BYTE
    data.charId = charId
    data.fPoint = fPoint
    data.wJoinId = wJoinId
    data.wRanking = 4544  #todo
    m_mapIndividual.insert(std.make_pair(wJoinId, data))  #insert into map

    joinInfo: "sBUDOKAI_JOIN_INFO" = None
    joinInfo.byMatchType = BUDOKAI_MATCH_TYPE_INDIVIDIAUL
    joinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY
    joinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER
    joinInfo.sIndividualInfo.bDojoRecommender = bDojoRecommender
    joinInfo.sIndividualInfo.wJoinId = wJoinId
    NTL_SAFE_WCSCPY(joinInfo.sIndividualInfo.wszCharName, wszCharName)
    m_mapJoinInfo.insert(std.make_pair(wJoinId, joinInfo))  #insert into map

def LeaveIndividual(self, joinid) -> None:
    it = m_mapIndividual.find(joinid)
    if it != m_mapIndividual.end():
        if it.second.bDojoRecommender:
            m_byDojoRecommenders -= 1

        m_mapJoinInfo.erase(joinid)

        m_mapIndividual.erase(it)

def JoinTeam(self, charId, wszTeamName, byMemberCount, aMembers, fPoint, wJoinId, aTeamInfo) -> None:
    data: "sBUDOKAI_REGISTER_TEAM_DATA" = None
    NTL_SAFE_WCSCPY(data.wszTeamName, wszTeamName)
    memcpy(data.aMembers, aMembers, len(data.aMembers))
    data.wJoinId = wJoinId
    data.wRanking = 4544  #todo
    data.byMinorMatch_MatchIndex = INVALID_BYTE
    data.fPoint = fPoint
    m_mapTeam.insert(std.make_pair(wJoinId, data))  #insert into map

    joinInfo: "sBUDOKAI_JOIN_INFO" = None
    joinInfo.byMatchType = BUDOKAI_MATCH_TYPE_INDIVIDIAUL
    joinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY
    joinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER
    joinInfo.sTeamInfo.wJoinId = wJoinId
    NTL_SAFE_WCSCPY(joinInfo.sTeamInfo.wszTeamName, wszTeamName)
    memcpy(joinInfo.sTeamInfo.aMemberInfo, aTeamInfo, len(joinInfo.sTeamInfo.aMemberInfo))
    m_mapJoinInfo.insert(std.make_pair(wJoinId, joinInfo))  #insert into map

def LeaveTeam(self, joinid) -> None:
    it = m_mapTeam.find(joinid)
    if it != m_mapTeam.end():
        m_mapJoinInfo.erase(joinid)

        m_mapTeam.erase(it)

def TeleportPrelimReq(self, charId, handle, byServerChannelId, byServerIndex, byMatchType, joinId) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGT_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = GT_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES
    res.charId = charId
    res.handle = handle
    res.byServerChannelId = byServerChannelId
    res.byServerIndex = byServerIndex
    res.byMatchType = byMatchType
    res.joinId = joinId
    res.wResultCode = GAME_SUCCESS
    res.byDestServerChannelId = DOJO_CHANNEL_INDEX
    res.byDestServerIndex = 0

    if IsBudokaiOpen(m_stateInfo.byState):
        if byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            if m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState == BUDOKAI_MATCHSTATE_MINOR_MATCH:
                res.byTeleportType = TELEPORT_TYPE_MINORMATCH
                res.worldTblidx = m_pTableInfo.sIndividualWorldTblidx.minorMatch

                it = m_mapIndividual.find(joinId)
                if it != m_mapIndividual.end():
                    dict.iterator it2 = m_mapPrelims.find(it.second.byMinorMatch_MatchIndex)
                    if it2 != m_mapPrelims.end():
                        res.worldId = it2.second.m_pWorld.GetID()

                        it2.second.m_pWorld.GetTbldat().vStart1Loc.CopyTo(res.vLoc)
                        it2.second.m_pWorld.GetTbldat().vStart1Dir.CopyTo(res.vDir)

                        res.vLoc.x = res.vLoc.x + RandomRangeF(-10.0, 10.0)
                        res.vLoc.z = res.vLoc.z + RandomRangeF(-10.0, 10.0)
                    else:
                        res.wResultCode = GAME_WORLD_NOT_EXIST
                else:
                    res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
            elif m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState == BUDOKAI_MATCHSTATE_MAJORMATCH_32 or m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState == BUDOKAI_MATCHSTATE_MAJORMATCH_16 or m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState == BUDOKAI_MATCHSTATE_MAJORMATCH_08:
                res.byTeleportType = TELEPORT_TYPE_MAJORMATCH
                res.worldTblidx = m_pTableInfo.sIndividualWorldTblidx.majorMatch

                dict.iterator it = m_mapIndividualTournament.find(joinId)
                if it != m_mapIndividualTournament.end():
                    byMatchIndex = GetMatchIndex(joinId)

                    dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
                    if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
                        res.worldId = it4.second.m_pWorld.GetID()

                        if joinId == it4.second.data.wJoinId1:
                            m_pTableInfo.aMajorLoc[0].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aMajorLoc[0].vDir.CopyTo(res.vDir)
                        elif joinId == it4.second.data.wJoinId2:
                            m_pTableInfo.aMajorLoc[5].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aMajorLoc[5].vDir.CopyTo(res.vDir)
                        else:
                            res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
                    else:
                        res.wResultCode = GAME_WORLD_NOT_EXIST
                else:
                    res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
            elif m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState == BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH or m_matchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL].byState == BUDOKAI_MATCHSTATE_FINAL_MATCH:
                res.byTeleportType = TELEPORT_TYPE_FINALMATCH
                res.worldTblidx = m_pTableInfo.sIndividualWorldTblidx.finalMatch

                dict.iterator it = m_mapIndividualTournament.find(joinId)
                if it != m_mapIndividualTournament.end():
                    byMatchIndex = GetMatchIndex(joinId)

                    dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
                    if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
                        res.worldId = it4.second.m_pWorld.GetID()

                        if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_2:
                            if it4.second.m_setSpectator.find(joinId) != it4.second.m_setSpectator.end():  #is spectator?
                                res.vLoc.x = it4.second.m_pWorld.GetTbldat().vDefaultLoc.x + RandomRangeF(-10.0, 10.0)
                                res.vLoc.z = it4.second.m_pWorld.GetTbldat().vDefaultLoc.z + RandomRangeF(-10.0, 10.0)
                                res.vLoc.y = it4.second.m_pWorld.GetTbldat().vDefaultLoc.y

                                m_pTableInfo.aFinalLoc[0].vDir.CopyTo(res.vDir)

                        if joinId == it4.second.data.wJoinId1:
                            m_pTableInfo.aFinalLoc[0].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aFinalLoc[0].vDir.CopyTo(res.vDir)
                        elif joinId == it4.second.data.wJoinId2:
                            m_pTableInfo.aFinalLoc[5].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aFinalLoc[5].vDir.CopyTo(res.vDir)
                    else:
                        res.wResultCode = GAME_WORLD_NOT_EXIST
                else:
                    res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
        elif byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
            if m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState == BUDOKAI_MATCHSTATE_MINOR_MATCH:
                res.byTeleportType = TELEPORT_TYPE_MINORMATCH
                res.worldTblidx = m_pTableInfo.sTeamWorldTblidx.minorMatch

                it = m_mapTeam.find(joinId)
                if it != m_mapTeam.end():
                    dict.iterator it2 = m_mapPrelims.find(it.second.byMinorMatch_MatchIndex)
                    if it2 != m_mapPrelims.end():
                        res.worldId = it2.second.m_pWorld.GetID()

                        it2.second.m_pWorld.GetTbldat().vStart1Loc.CopyTo(res.vLoc)
                        it2.second.m_pWorld.GetTbldat().vStart1Dir.CopyTo(res.vDir)

                        res.vLoc.x = res.vLoc.x + RandomRangeF(-10.0, 10.0)
                        res.vLoc.z = res.vLoc.z + RandomRangeF(-10.0, 10.0)
                    else:
                        res.wResultCode = GAME_WORLD_NOT_EXIST
                else:
                    res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
            elif m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState == BUDOKAI_MATCHSTATE_MAJORMATCH_16 or m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState == BUDOKAI_MATCHSTATE_MAJORMATCH_08:
                res.byTeleportType = TELEPORT_TYPE_MAJORMATCH
                res.worldTblidx = m_pTableInfo.sTeamWorldTblidx.majorMatch

                dict.iterator it = m_mapTeamTournament.find(joinId)
                if it != m_mapTeamTournament.end():
                    byMatchIndex = GetMatchIndex(joinId)

                    dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
                    if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
                        res.worldId = it4.second.m_pWorld.GetID()

                        bySlot = 0
                        for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
                            if it.second.aMembers[i].charId == charId:
                                bySlot = i

                        if joinId == it4.second.data.wJoinId1:
                            m_pTableInfo.aMajorLoc[bySlot].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aMajorLoc[bySlot].vDir.CopyTo(res.vDir)
                        elif joinId == it4.second.data.wJoinId2:
                            m_pTableInfo.aMajorLoc[bySlot + 5].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aMajorLoc[bySlot + 5].vDir.CopyTo(res.vDir)
                        else:
                            res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
                    else:
                        res.wResultCode = GAME_WORLD_NOT_EXIST
                else:
                    res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
            elif m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState == BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH or m_matchStateInfo[BUDOKAI_MATCH_TYPE_TEAM].byState == BUDOKAI_MATCHSTATE_FINAL_MATCH:
                res.byTeleportType = TELEPORT_TYPE_FINALMATCH
                res.worldTblidx = m_pTableInfo.sTeamWorldTblidx.finalMatch

                dict.iterator it = m_mapTeamTournament.find(joinId)
                if it != m_mapTeamTournament.end():
                    byMatchIndex = GetMatchIndex(joinId)

                    dict.iterator it4 = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
                    if it4 != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
                        res.worldId = it4.second.m_pWorld.GetID()

                        if m_eMatchDepth == BUDOKAI_MATCH_DEPTH_2:
                            if it4.second.m_setSpectator.find(joinId) != it4.second.m_setSpectator.end():  #is spectator?
                                res.vLoc.x = it4.second.m_pWorld.GetTbldat().vDefaultLoc.x + RandomRangeF(-10.0, 10.0)
                                res.vLoc.z = it4.second.m_pWorld.GetTbldat().vDefaultLoc.z + RandomRangeF(-10.0, 10.0)
                                res.vLoc.y = it4.second.m_pWorld.GetTbldat().vDefaultLoc.y

                                m_pTableInfo.aFinalLoc[0].vDir.CopyTo(res.vDir)

                        bySlot = 0
                        for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
                            if it.second.aMembers[i].charId == charId:
                                bySlot = i

                        if joinId == it4.second.data.wJoinId1:
                            m_pTableInfo.aFinalLoc[bySlot].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aFinalLoc[bySlot].vDir.CopyTo(res.vDir)
                        elif joinId == it4.second.data.wJoinId2:
                            m_pTableInfo.aFinalLoc[bySlot + 5].vLoc.CopyTo(res.vLoc)
                            m_pTableInfo.aFinalLoc[bySlot + 5].vDir.CopyTo(res.vDir)
                    else:
                        res.wResultCode = GAME_WORLD_NOT_EXIST
                else:
                    res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
        else:
            pass  # TODO(snake): port the rest of this
            # DEBUG
    else:
        res.wResultCode = GAME_BUDOKAI_NOT_OPENED

    packet.SetPacketLen(len(sGT_BUDOKAI_MINOR_MATCH_TELEPORT_INFO_RES))
    app.SendTo(app.GetChatServerSession(), packet)

def MinorMatchUpdateScore(self, byMatchIndex, wTeamType, hSlayer, hFainter) -> None:
    dict.iterator it = m_mapPrelims.find(byMatchIndex)
    if it != m_mapPrelims.end():
        dict.iterator it3 = it.second.m_mapIndividualPrelim.find(hFainter)
        if it3 != it.second.m_mapIndividualPrelim.end():
            #set respawn time
            it3.second.dwTick = 9000

            CNtlPacket packet2(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_MATCH_MINORMATCH_PLAYER_STATE_NFY
            res2.hPc = hFainter
            res2.byPcState = MATCH_MEMBER_STATE_FAINT
            packet2.SetPacketLen(len(sGU_MATCH_MINORMATCH_PLAYER_STATE_NFY))
            it.second.m_pWorld.Broadcast(packet2)

        if wTeamType != INVALID_TEAMTYPE:
            CNtlPacket packet(len(sGU_MATCH_MINORMATCH_UPDATE_SCORE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_MATCH_MINORMATCH_UPDATE_SCORE_NFY
            res.wTeamType = wTeamType
            res.hSlayer = hSlayer
            res.hFainter = hFainter

            if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                dict.iterator it2 = it.second.m_mapIndividualPrelim.find(hSlayer)
                if it2 != it.second.m_mapIndividualPrelim.end():
                    it2.second.byKills += 1

                    res.byScore = it2.second.byKills
            elif m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
                pSlayer = g_pObjectManager.GetPC(hSlayer)
                if pSlayer:
                    dict.iterator it2 = it.second.m_mapTeamPrelim.find(pSlayer.GetJoinID())
                    if it2 != it.second.m_mapTeamPrelim.end():
                        it2.second.byKills += 1

                        res.byScore = it2.second.byKills

            packet.SetPacketLen(len(sGU_MATCH_MINORMATCH_UPDATE_SCORE_NFY))
            it.second.m_pWorld.Broadcast(packet)
    else:
        ERR_LOG(LOG_GENERAL, "Could not update prelim score. byMatchIndex %u, wTeamType %u, hSlayer %u, hFainter %u", byMatchIndex, wTeamType, hSlayer, hFainter)

def MajorMatchUpdateScore(self, byMatchIndex, wTeamType, hFainter, fainterJoinId) -> None:
    if m_eMatchDepth >= BUDOKAI_MATCH_DEPTH_COUNT:
        return

    dict.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
    if it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
        if it.second.m_byMatchState != BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
            return

        dict.iterator it3 = it.second.m_mapIndividual.find(hFainter)
        if it3 != it.second.m_mapIndividual.end():
            CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
            res2.hPc = hFainter
            res2.byPcState = MATCH_MEMBER_STATE_FAINT
            packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
            it.second.m_pWorld.Broadcast(packet2)


        if wTeamType == MATCH_TEAM_TYPE_TEAM1:
            it.second.m_byTeam1UnavailablePlayerCount += 1

            if it.second.m_byTeam1UnavailablePlayerCount >= it.second.m_byTeam1PlayerCount:
                UpdateMajorMatchScore(it.second, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM2)
                return
        elif wTeamType == MATCH_TEAM_TYPE_TEAM2:
            it.second.m_byTeam2UnavailablePlayerCount += 1

            if it.second.m_byTeam2UnavailablePlayerCount >= it.second.m_byTeam2PlayerCount:
                UpdateMajorMatchScore(it.second, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM1)
                return
    else:
        ERR_LOG(LOG_GENERAL, "Could not update match score. byMatchIndex %u, wTeamType %u, m_eMatchDepth %u", byMatchIndex, wTeamType, m_eMatchDepth)

def FinalMatchUpdateScore(self, byMatchIndex, wTeamType, hFainter, fainterJoinId) -> None:
    if m_eMatchDepth >= BUDOKAI_MATCH_DEPTH_COUNT:
        return

    dict.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
    if it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
        if it.second.m_byMatchState != BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
            return

        dict.iterator it3 = it.second.m_mapIndividual.find(hFainter)
        if it3 != it.second.m_mapIndividual.end():
            CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_MATCH_FINALMATCH_PLAYER_STATE_NFY
            res2.hPc = hFainter
            res2.byPcState = MATCH_MEMBER_STATE_FAINT
            packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
            it.second.m_pWorld.Broadcast(packet2)


        if wTeamType == MATCH_TEAM_TYPE_TEAM1:
            it.second.m_byTeam1UnavailablePlayerCount += 1

            if it.second.m_byTeam1UnavailablePlayerCount >= it.second.m_byTeam1PlayerCount:
                UpdateFinalMatchScore(it.second, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM2)
                return
        elif wTeamType == MATCH_TEAM_TYPE_TEAM2:
            it.second.m_byTeam2UnavailablePlayerCount += 1

            if it.second.m_byTeam2UnavailablePlayerCount >= it.second.m_byTeam2PlayerCount:
                UpdateFinalMatchScore(it.second, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM1)
                return

    else:
        ERR_LOG(LOG_GENERAL, "Could not update final match score. byMatchIndex %u, wTeamType %u, m_eMatchDepth %u", byMatchIndex, wTeamType, m_eMatchDepth)

def PlayerDisconnect(self, charId, hPlayer, joinId, byMatchIndex, wTeamType) -> None:
    app = g_pApp

    if m_eMatchDepth != INVALID_BUDOKAI_MATCH_DEPTH:  #check if logout during torunament
        dict.iterator it = m_aTournamentMatch[m_eMatchDepth].m_mapTournament.find(byMatchIndex)
        if it != m_aTournamentMatch[m_eMatchDepth].m_mapTournament.end():
            if it.second.bFinishMatch:
                return

            dict.iterator it3 = it.second.m_mapIndividual.find(hPlayer)
            if it3 != it.second.m_mapIndividual.end():
                if m_eMatchDepth <= BUDOKAI_MATCH_DEPTH_4:
                    CNtlPacket packet2(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_FINALMATCH_PLAYER_STATE_NFY
                    res2.hPc = hPlayer
                    res2.byPcState = MATCH_MEMBER_STATE_GIVEUP
                    packet2.SetPacketLen(len(sGU_MATCH_FINALMATCH_PLAYER_STATE_NFY))
                    it.second.m_pWorld.Broadcast(packet2)
                else:
                    CNtlPacket packet2(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_MATCH_MAJORMATCH_PLAYER_STATE_NFY
                    res2.hPc = hPlayer
                    res2.byPcState = MATCH_MEMBER_STATE_GIVEUP
                    packet2.SetPacketLen(len(sGU_MATCH_MAJORMATCH_PLAYER_STATE_NFY))
                    it.second.m_pWorld.Broadcast(packet2)

                if it3.second.bSpectator == False:
                    it.second.m_byCount = UnsignedSafeDecrease<BYTE>(it.second.m_byCount, 1)

                it.second.m_mapIndividual.erase(it3)  #this is required. If we dont have this, then it bugs in party if someone dc

                if wTeamType == MATCH_TEAM_TYPE_TEAM1:
                    it.second.m_byTeam1PlayerCount = UnsignedSafeDecrease<BYTE>(it.second.m_byTeam1PlayerCount, 1)
                    if it.second.m_byTeam1UnavailablePlayerCount >= it.second.m_byTeam1PlayerCount:
                        UpdateMajorMatchScore(it.second, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM2)
                        return
                elif wTeamType == MATCH_TEAM_TYPE_TEAM2:
                    it.second.m_byTeam2PlayerCount = UnsignedSafeDecrease<BYTE>(it.second.m_byTeam2PlayerCount, 1)
                    if it.second.m_byTeam2UnavailablePlayerCount >= it.second.m_byTeam2PlayerCount:
                        UpdateMajorMatchScore(it.second, byMatchIndex, MATCH_RESULT_WIN, MATCH_TEAM_TYPE_TEAM1)
                        return
    else:  #else logout during prelim
        if m_matchType == BUDOKAI_MATCH_TYPE_TEAM:
            dict.iterator it = m_mapPrelims.find(byMatchIndex)
            if it != m_mapPrelims.end():
                dict.iterator it2 = it.second.m_mapTeamPrelim.find(joinId)
                if it2 != it.second.m_mapTeamPrelim.end():
                    it2.second.byMemberCount = UnsignedSafeDecrease<BYTE>(it2.second.byMemberCount, 1)

                    if it2.second.byMemberCount == 0:  # if member count is 0
                        ERR_LOG(LOG_GENERAL, "BUDOKAI: Prelim Index %u. All players of team %u with join-id left..", byMatchIndex, joinId)

                        if it.second.m_byMatchState == BUDOKAI_MINORMATCH_STATE_WAIT or it.second.m_byMatchState == BUDOKAI_MINORMATCH_STATE_DIRECTION or it.second.m_byMatchState == BUDOKAI_MINORMATCH_STATE_MATCH_READY:
                            it.second.m_byTotalCount = UnsignedSafeDecrease<BYTE>(it.second.m_byTotalCount, 5)  # after BUDOKAI_MINORMATCH_STATE_MATCH_READY finish, the totalcount will be checked and decided what to do
                else:
                    ERR_LOG(LOG_WARNING, "Party Prelim match index %u could not find team with joinid %u", byMatchIndex, joinId)
            else:
                ERR_LOG(LOG_WARNING, "Party Prelim match index %u not found", byMatchIndex)

def CheckBudokaiOpen(self, pPlayer) -> "WORD":
    #printf("%u %u %u %u \n", m_pTableInfo->byJuniorLevelMin, m_pTableInfo->byJuniorLevelMax, m_pTableInfo->byAdultLevelMin, m_pTableInfo->byAdultLevelMax);
    if m_type == BUDOKAI_TYPE_JUNIOR:
        if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            if m_bJuniorBudokaiBegan:
                if pPlayer.GetLevel() < m_pTableInfo.byJuniorLevelMin or pPlayer.GetLevel() > m_pTableInfo.byJuniorLevelMax:
                    return GAME_CHAR_LEVEL_FAIL
            else:
                return GAME_BUDOKAI_NOT_OPENED
        else:
            if m_bPartyJuniorBudokaiBegan:
                pParty = pPlayer.GetParty()

                if pParty == None:
                    return GAME_PARTY_YOU_ARE_NOT_IN_PARTY
                if pParty.GetPartyLeaderID() != pPlayer.GetID():
                    return GAME_BUDOKAI_YOU_ARE_NOT_A_TEAM_LEADER
                if pParty.GetPartyMemberCount() < NTL_MAX_MEMBER_IN_PARTY:
                    return GAME_BUDOKAI_NEED_MORE_MEMBER

                for i in range(0, pParty.GetPartyMemberCount()):
                    if g_pObjectManager.GetPC(pParty.GetMemberInfo(i).hHandle) == None:
                        return GAME_BUDOKAI_NEED_MORE_MEMBER

                    if pParty.GetMemberInfo(i).byLevel < m_pTableInfo.byJuniorLevelMin or pParty.GetMemberInfo(i).byLevel > m_pTableInfo.byJuniorLevelMax:
                        return GAME_CHAR_LEVEL_FAIL
            else:
                return GAME_BUDOKAI_NOT_OPENED
    else:
        if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
            if m_bAdultBudokaiBegan:
                if pPlayer.GetLevel() < m_pTableInfo.byAdultLevelMin or pPlayer.GetLevel() > m_pTableInfo.byAdultLevelMax:
                    return GAME_CHAR_LEVEL_FAIL
            else:
                return GAME_BUDOKAI_NOT_OPENED
        else:
            if m_bPartyAdultBudokaiBegan:
                pParty = pPlayer.GetParty()

                if pParty == None:
                    return GAME_PARTY_YOU_ARE_NOT_IN_PARTY
                if pParty.GetPartyLeaderID() != pPlayer.GetID():
                    return GAME_BUDOKAI_YOU_ARE_NOT_A_TEAM_LEADER
                if pParty.GetPartyMemberCount() < NTL_MAX_MEMBER_IN_PARTY:
                    return GAME_BUDOKAI_NEED_MORE_MEMBER

                for i in range(0, pParty.GetPartyMemberCount()):
                    if g_pObjectManager.GetPC(pParty.GetMemberInfo(i).hHandle) == None:
                        return GAME_BUDOKAI_NEED_MORE_MEMBER

                    if pParty.GetMemberInfo(i).byLevel < m_pTableInfo.byAdultLevelMin or pParty.GetMemberInfo(i).byLevel > m_pTableInfo.byAdultLevelMax:
                        return GAME_CHAR_LEVEL_FAIL
            else:
                return GAME_BUDOKAI_NOT_OPENED

    if IsBudokaiOpen(m_stateInfo.byState) == False or m_matchStateInfo[m_matchType].byState != BUDOKAI_MATCHSTATE_REGISTER:
        return GAME_BUDOKAI_NOT_OPENED

    return GAME_SUCCESS

def IsInsideArena(self, vLoc, pWorld) -> "bool":
    if pWorld:
        if vLoc.x < pWorld.GetTbldat().vBattleStartLoc.x and vLoc.z < pWorld.GetTbldat().vBattleStartLoc.z and vLoc.x > pWorld.GetTbldat().vBattleEndLoc.x and vLoc.z > pWorld.GetTbldat().vBattleEndLoc.z:
            return True

    return False

def SetJoinResult(self, joinid, byResult) -> None:
    dict.iterator it2 = m_mapJoinInfo.find(joinid)
    if it2 != m_mapJoinInfo.end():
        it2.second.byJoinResult = byResult

def SetJoinData(self, joinid, byJoinState, byJoinResult) -> None:
    dict.iterator it2 = m_mapJoinInfo.find(joinid)
    if it2 != m_mapJoinInfo.end():
        it2.second.byJoinResult = byJoinResult
        it2.second.byJoinState = byJoinState

def CanTeleportPrelim(self, pPlayer) -> "bool":
    if m_matchStateInfo[m_matchType].byState != BUDOKAI_MATCHSTATE_MINOR_MATCH:
        return False

    dict.iterator it2 = m_mapJoinInfo.find(pPlayer.GetJoinID())
    if it2 != m_mapJoinInfo.end():
        if it2.second.byJoinResult == BUDOKAI_JOIN_RESULT_MINORMATCH:
            return True

    return False

def CanTeleportMajorMatch(self, pPlayer) -> "bool":
    if m_matchStateInfo[m_matchType].byState < BUDOKAI_MATCHSTATE_MINOR_MATCH:
        return False

    dict.iterator it2 = m_mapJoinInfo.find(pPlayer.GetJoinID())
    if it2 != m_mapJoinInfo.end():
        if it2.second.byJoinResult > BUDOKAI_JOIN_RESULT_MINORMATCH and it2.second.byJoinState == BUDOKAI_JOIN_STATE_PLAY:
            return True

    return False

def SetIndividualTeamType(self, charId, teamType) -> None:
    dict.iterator it = m_mapTeamType.find(charId)
    if it != m_mapTeamType.end():
        it.second = teamType
    else:
        m_mapTeamType.insert(

def GetIndividualTeamType(self, charId) -> "TEAMTYPE":
    dict.iterator it = m_mapTeamType.find(charId)
    if it != m_mapTeamType.end():
        return it.second

    return INVALID_MATCH_TEAM_TYPE

def SetMatchIndex(self, joinId, byIndex) -> None:
    dict.iterator it = m_mapMatchIndex.find(joinId)
    if it != m_mapMatchIndex.end():
        it.second = byIndex
    else:
        m_mapMatchIndex.insert(

def GetMatchIndex(self, joinId) -> "BYTE":
    dict.iterator it = m_mapMatchIndex.find(joinId)
    if it != m_mapMatchIndex.end():
        return it.second

    return INVALID_BYTE

def DecideTeamType(self, nextMatchDepth, byPrelimIndex) -> "TEAMTYPE":
    teamType = MATCH_TEAM_TYPE_TEAM2

    if m_matchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        match nextMatchDepth:
            case BUDOKAI_MATCH_DEPTH_16:
                if byPrelimIndex == 0 or byPrelimIndex == 1 or byPrelimIndex == 4 or byPrelimIndex == 5 or byPrelimIndex == 8 or byPrelimIndex == 9 or byPrelimIndex == 12 or byPrelimIndex == 13 or byPrelimIndex == 16 or byPrelimIndex == 17 or byPrelimIndex == 20 or byPrelimIndex == 21 or byPrelimIndex == 24 or byPrelimIndex == 25 or byPrelimIndex == 28 or byPrelimIndex == 29:
                    return MATCH_TEAM_TYPE_TEAM1
            break
            case BUDOKAI_MATCH_DEPTH_8:
                if byPrelimIndex == 0 or byPrelimIndex == 1 or byPrelimIndex == 2 or byPrelimIndex == 3 or byPrelimIndex == 8 or byPrelimIndex == 9 or byPrelimIndex == 10 or byPrelimIndex == 11 or byPrelimIndex == 16 or byPrelimIndex == 17 or byPrelimIndex == 18 or byPrelimIndex == 19 or byPrelimIndex == 24 or byPrelimIndex == 25 or byPrelimIndex == 26 or byPrelimIndex == 27:
                    return MATCH_TEAM_TYPE_TEAM1
            break
            case BUDOKAI_MATCH_DEPTH_4:
                if byPrelimIndex == 0 or byPrelimIndex == 1 or byPrelimIndex == 2 or byPrelimIndex == 3 or byPrelimIndex == 4 or byPrelimIndex == 5 or byPrelimIndex == 6 or byPrelimIndex == 7 or byPrelimIndex == 16 or byPrelimIndex == 17 or byPrelimIndex == 18 or byPrelimIndex == 19 or byPrelimIndex == 20 or byPrelimIndex == 21 or byPrelimIndex == 22 or byPrelimIndex == 23:
                    return MATCH_TEAM_TYPE_TEAM1
            break
            case BUDOKAI_MATCH_DEPTH_2:
                if byPrelimIndex >= 0 and byPrelimIndex <= 15:
                    return MATCH_TEAM_TYPE_TEAM1
            break
    else:
        match nextMatchDepth:
            case BUDOKAI_MATCH_DEPTH_8:
                if byPrelimIndex == 0 or byPrelimIndex == 1 or byPrelimIndex == 4 or byPrelimIndex == 5 or byPrelimIndex == 8 or byPrelimIndex == 9 or byPrelimIndex == 12 or byPrelimIndex == 13:
                    return MATCH_TEAM_TYPE_TEAM1
            break
            case BUDOKAI_MATCH_DEPTH_4:
                if byPrelimIndex == 0 or byPrelimIndex == 1 or byPrelimIndex == 2 or byPrelimIndex == 3 or byPrelimIndex == 8 or byPrelimIndex == 9 or byPrelimIndex == 10 or byPrelimIndex == 11:
                    return MATCH_TEAM_TYPE_TEAM1
            break
            case BUDOKAI_MATCH_DEPTH_2:
                if byPrelimIndex >= 0 and byPrelimIndex <= 7:
                    return MATCH_TEAM_TYPE_TEAM1
            break

    return teamType
