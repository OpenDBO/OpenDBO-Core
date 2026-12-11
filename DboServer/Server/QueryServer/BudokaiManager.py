# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/BudokaiManager.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/BudokaiManager.cpp` (538 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BudokaiManager import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from NtlPacketQG import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from PlayerCache import *  # noqa: F403 (it is fine)
from Servermanager import *  # noqa: F403 (it is fine)
from Dojo import *  # noqa: F403 (it is fine)
from Repository.BudokaiRepository import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Init(self) -> None:
    memset(m_sBudokai, -1, len(m_sBudokai))

    result = g_pBudokaiRepository.LoadBudokaiState()
    if result:
        f = result.Fetch()

        m_sBudokai.wSeasonCount = f[0].GetWORD()
        m_sBudokai.tmDefaultOpenTime = f[1].GetDWORD()

    m_wJoinId = 1

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def SendInitNfy(self, hSession) -> None:
    CNtlPacket packet(len(sQG_BUDOKAI_INIT_DATA_NFY))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_INIT_DATA_NFY
    res.wSeasonCount = m_sBudokai.wSeasonCount
    res.nDefaultOpenTime = m_sBudokai.tmDefaultOpenTime
    packet.SetPacketLen(len(sQG_BUDOKAI_INIT_DATA_NFY))
    g_pApp.Send(hSession, packet)

def UpdateState(self, stateData) -> None:
    m_sBudokai.sStateData.byState = stateData.byState
    m_sBudokai.sStateData.tmNextStepTime = stateData.tmNextStepTime

def UpdateMatchState(self, byMatchType, stateData) -> None:
    if byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        m_sBudokai.sIndividualStateData.byState = stateData.byState
        m_sBudokai.sIndividualStateData.tmNextStepTime = stateData.tmNextStepTime
    else:
        m_sBudokai.sTeamStateData.byState = stateData.byState
        m_sBudokai.sTeamStateData.tmNextStepTime = stateData.tmNextStepTime

def JoinIndividual(self, handle, charId, fPoint, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sQG_BUDOKAI_JOIN_INDIVIDUAL_RES))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_JOIN_INDIVIDUAL_RES
    res.wResultCode = GAME_SUCCESS
    res.handle = handle
    res.charId = charId
    res.bDojoRecommender = False
    res.fPoint = fPoint

    if CPlayerCache* pPlayer = g_pPlayerCache.GetCharacter(charId):
        if pPlayer.GetJoinID() == INVALID_JOINID:
            if IsBudokaiOpen(m_sBudokai.sStateData.byState):
                if m_sBudokai.sIndividualStateData.byState == BUDOKAI_MATCHSTATE_REGISTER:
                    NTL_SAFE_WCSCPY(res.wszCharName, pPlayer.GetCharName())

                    # DOJO SEED
                    if pPlayer.GetGuildID() != 0 and m_mapDojoSeed.size() < DBO_MAX_COUNT_DOJO_IN_WORLD:
                        if sDBO_DOJO_DATA* pDojo = g_pDojo.GetDojoData(pPlayer.GetGuildID()):
                            dict.iterator it = m_mapDojoSeed.find(pDojo.dojoTblidx)

                            if it == m_mapDojoSeed.end() and _wcsicmp(pDojo.wszSeedCharName, pPlayer.GetCharName()) == 0:
                                res.bDojoRecommender = True
                                m_mapDojoSeed.insert(

                                res.wJoinId = GenerateJoinId()  #generate a join id

                                m_mapJoinID.insert(

                                pPlayer.SetJoinID(res.wJoinId)

                                joinInfo: "sBUDOKAI_JOIN_INFO" = None
                                joinInfo.byMatchType = BUDOKAI_MATCH_TYPE_INDIVIDIAUL
                                joinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY
                                joinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER
                                joinInfo.sIndividualInfo.bDojoRecommender = True
                                joinInfo.sIndividualInfo.wJoinId = res.wJoinId
                                NTL_SAFE_WCSCPY(joinInfo.sIndividualInfo.wszCharName, pPlayer.GetCharName())
                                m_mapJoinInfo.insert(std.make_pair(res.wJoinId, joinInfo))  #insert into map

                    if res.bDojoRecommender == False:
                        if m_mapJoinInfo.size() < BUDOKAI_MAX_INDIVIDUAL_REGISTER_COUNT:
                            res.wJoinId = GenerateJoinId()  #generate a join id

                            m_mapJoinID.insert(

                            pPlayer.SetJoinID(res.wJoinId)

                            joinInfo: "sBUDOKAI_JOIN_INFO" = None
                            joinInfo.byMatchType = BUDOKAI_MATCH_TYPE_INDIVIDIAUL
                            joinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY
                            joinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER
                            joinInfo.sIndividualInfo.bDojoRecommender = False
                            joinInfo.sIndividualInfo.wJoinId = res.wJoinId
                            NTL_SAFE_WCSCPY(joinInfo.sIndividualInfo.wszCharName, pPlayer.GetCharName())
                            m_mapJoinInfo.insert(std.make_pair(res.wJoinId, joinInfo))  #insert into map
                        else:
                            res.wResultCode = GAME_BUDOKAI_OVER_COUNT

                else:
                    res.wResultCode = GAME_BUDOKAI_NOT_REGISTER_PERIOD
            else:
                res.wResultCode = GAME_BUDOKAI_NOT_OPENED
        else:
            res.wResultCode = GAME_BUDOKAI_CHARACTER_ALREADY_JOIN
    else:
        res.wResultCode = GAME_DB_CHAR_NOT_FOUND

    packet.SetPacketLen(len(sQG_BUDOKAI_JOIN_INDIVIDUAL_RES))

    if res.wResultCode == GAME_SUCCESS:
        g_SrvMgr.Broadcast(packet)
    else:
        app.Send(hSession, packet)

def LeaveIndividual(self, handle, charId, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sQG_BUDOKAI_LEAVE_INDIVIDUAL_RES))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_LEAVE_INDIVIDUAL_RES
    res.handle = handle
    res.wResultCode = GAME_SUCCESS
    res.charId = charId

    if IsBudokaiOpen(m_sBudokai.sStateData.byState):
        if CPlayerCache* pPlayer = g_pPlayerCache.GetCharacter(charId):
            if pPlayer.GetJoinID() != INVALID_JOINID:
                res.joinId = pPlayer.GetJoinID()

                #free the join id so it can be reused
                EraseJoinId(res.joinId)

                pPlayer.SetJoinID(INVALID_JOINID)

                # DOJO SEED
                if pPlayer.GetGuildID() != 0:
                    if sDBO_DOJO_DATA* pDojo = g_pDojo.GetDojoData(pPlayer.GetGuildID()):
                        dict.iterator it = m_mapDojoSeed.find(pDojo.dojoTblidx)

                        if it != m_mapDojoSeed.end() and _wcsicmp(pDojo.wszSeedCharName, pPlayer.GetCharName()) == 0:
                            if it.second == pPlayer.GetCharID():
                                m_mapDojoSeed.erase(pDojo.dojoTblidx)

                m_mapJoinInfo.erase(res.joinId)
                m_mapJoinID.erase(res.joinId)
            else:
                res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
        else:
            res.wResultCode = GAME_DB_CHAR_NOT_FOUND

    packet.SetPacketLen(len(sQG_BUDOKAI_LEAVE_INDIVIDUAL_RES))

    if res.wResultCode == GAME_SUCCESS:
        g_SrvMgr.Broadcast(packet)
    else:
        app.Send(hSession, packet)

def TournamentIndividualAddEntry(self, wJoinId, byMatchIndex, byWinnerJoinResult, byLoserResultCondition, byLoserJoinState) -> None:
    CNtlPacket packet(len(sQG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_RES))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_RES
    res.byMatchIndex = byMatchIndex
    res.wResultCode = GAME_SUCCESS

    dict.iterator it = m_mapJoinInfo.find(wJoinId)
    if it != m_mapJoinInfo.end():
        dict.iterator it2 = m_mapJoinID.find(wJoinId)
        if it2 != m_mapJoinID.end():
            if byWinnerJoinResult != INVALID_BUDOKAI_JOIN_RESULT:
                it.second.byJoinResult = byWinnerJoinResult
            else:
                it.second.byJoinResult = byLoserResultCondition
                it.second.byJoinState = byLoserJoinState

            res.joinData.charId = it2.second
            res.joinData.joinId = wJoinId
            res.joinData.byJoinState = it.second.byJoinState
            res.joinData.byJoinResult = it.second.byJoinResult
        else:
            res.wResultCode = GAME_FAIL
    else:
        res.wResultCode = GAME_FAIL

    packet.SetPacketLen(len(sQG_BUDOKAI_TOURNAMENT_INDIVIDUAL_ADD_ENTRY_LIST_RES))
    g_SrvMgr.Broadcast(packet, DOJO_CHANNEL_INDEX)

def JoinTeam(self, handle, charId, wszTeamName, byMemberCount, aMembers, fPoint, aTeamInfo, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sQG_BUDOKAI_JOIN_TEAM_RES))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_JOIN_TEAM_RES
    res.wResultCode = GAME_SUCCESS
    res.handle = handle
    res.charId = charId
    res.fPoint = fPoint
    NTL_SAFE_WCSCPY(res.wszTeamName, wszTeamName)
    res.byMemberCount = byMemberCount
    memcpy(res.aTeamInfo, aTeamInfo, len(res.aTeamInfo))
    memcpy(res.aMembers, aMembers, len(res.aMembers))

    for i in range(0, byMemberCount):
        pMember = g_pPlayerCache.GetCharacter(aMembers[i])
        if pMember == None or pMember.GetJoinID() != INVALID_JOINID:
            res.wResultCode = GAME_BUDOKAI_MEMBER_ALREADY_JOINED
            break

    if res.wResultCode == GAME_SUCCESS:
        for d in :map<JOINID, sBUDOKAI_JOIN_INFO>.iterator it = m_mapJoinInfo.begin(); it != m_mapJoinInfo.end(); it += 1:
            if wcscmp(it.second.sTeamInfo.wszTeamName, res.wszTeamName) == 0:
                res.wResultCode = GAME_BUDOKAI_INVALID_TEAM_NAME
                break

    if res.wResultCode == GAME_SUCCESS:
        if IsBudokaiOpen(m_sBudokai.sStateData.byState):
            if m_sBudokai.sTeamStateData.byState == BUDOKAI_MATCHSTATE_REGISTER:
                if m_mapJoinInfo.size() < BUDOKAI_MAX_TEAM_REGISTER_COUNT:
                    res.wJoinId = GenerateJoinId()  #generate a join id

                    for i in range(0, byMemberCount):
                        pMember = g_pPlayerCache.GetCharacter(aMembers[i])
                        if pMember:
                            pMember.SetJoinID(res.wJoinId)

                            m_mapJoinID.insert(

                    joinInfo: "sBUDOKAI_JOIN_INFO" = None
                    joinInfo.byMatchType = BUDOKAI_MATCH_TYPE_TEAM
                    joinInfo.byJoinState = BUDOKAI_JOIN_STATE_PLAY
                    joinInfo.byJoinResult = BUDOKAI_JOIN_RESULT_REGISTER
                    joinInfo.sTeamInfo.wJoinId = res.wJoinId
                    NTL_SAFE_WCSCPY(joinInfo.sTeamInfo.wszTeamName, wszTeamName)
                    memcpy(joinInfo.sTeamInfo.aMemberInfo, aTeamInfo, len(sBUDOKAI_TEAM_POINT_INFO) * byMemberCount)
                    m_mapJoinInfo.insert(std.make_pair(res.wJoinId, joinInfo))  #insert into map
                else:
                    res.wResultCode = GAME_BUDOKAI_OVER_COUNT
            else:
                res.wResultCode = GAME_BUDOKAI_NOT_REGISTER_PERIOD
        else:
            res.wResultCode = GAME_BUDOKAI_NOT_OPENED
    else:
        res.wResultCode = GAME_BUDOKAI_CHARACTER_ALREADY_JOIN

    packet.SetPacketLen(len(sQG_BUDOKAI_JOIN_TEAM_RES))

    if res.wResultCode == GAME_SUCCESS:
        g_SrvMgr.Broadcast(packet)
    else:
        app.Send(hSession, packet)

def LeaveLeam(self, handle, charId, hSession) -> None:
    app = g_pApp

    CNtlPacket packet(len(sQG_BUDOKAI_LEAVE_TEAM_RES))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_LEAVE_TEAM_RES
    res.handle = handle
    res.wResultCode = GAME_SUCCESS
    res.charId = charId
    res.byMemberCount = 0

    if IsBudokaiOpen(m_sBudokai.sStateData.byState):
        if CPlayerCache* pPlayer = g_pPlayerCache.GetCharacter(charId):
            dict.iterator it = m_mapJoinInfo.find(pPlayer.GetJoinID())
            if it != m_mapJoinInfo.end():
                if it.second.byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
                    res.wJoinId = it.first

                    #free the join id so it can be reused
                    EraseJoinId(it.first)

                    std.multimap<JOINID, CHARACTERID>.iterator itLow = m_mapJoinID.lower_bound(res.wJoinId)
                    std.multimap<JOINID, CHARACTERID>.iterator itUp = m_mapJoinID.upper_bound(res.wJoinId)

                    while itLow != itUp:
                        if res.byMemberCount < NTL_MAX_MEMBER_IN_PARTY:
                            res.aMembers[res.byMemberCount += 1] = itLow.second

                        pMember = g_pPlayerCache.GetCharacter(itLow.second)
                        if pMember:
                            pMember.SetJoinID(INVALID_JOINID)

                        itLow += 1

                    m_mapJoinID.erase(res.wJoinId)
                    m_mapJoinInfo.erase(it.first)
            else:
                res.wResultCode = GAME_BUDOKAI_CHARACTER_NOT_JOINED
        else:
            res.wResultCode = GAME_DB_CHAR_NOT_FOUND

    packet.SetPacketLen(len(sQG_BUDOKAI_LEAVE_TEAM_RES))

    if res.wResultCode == GAME_SUCCESS:
        g_SrvMgr.Broadcast(packet)
    else:
        app.Send(hSession, packet)

def TournamentTeamAddEntry(self, wJoinId, byMatchIndex, byWinnerJoinResult, byLoserResultCondition, byLoserJoinState) -> None:
    CNtlPacket packet(len(sQG_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_RES))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_RES
    res.byMatchIndex = byMatchIndex
    res.wResultCode = GAME_SUCCESS
    res.joinData.joinId = wJoinId

    dict.iterator it = m_mapJoinInfo.find(wJoinId)
    if it != m_mapJoinInfo.end():
        if byWinnerJoinResult != INVALID_BUDOKAI_JOIN_RESULT:
            it.second.byJoinResult = byWinnerJoinResult
        else:
            it.second.byJoinResult = byLoserResultCondition
            it.second.byJoinState = byLoserJoinState

        res.joinData.byJoinState = it.second.byJoinState
        res.joinData.byJoinResult = it.second.byJoinResult
    else:
        res.wResultCode = GAME_FAIL

    packet.SetPacketLen(len(sQG_BUDOKAI_TOURNAMENT_TEAM_ADD_ENTRY_LIST_RES))
    g_SrvMgr.Broadcast(packet, DOJO_CHANNEL_INDEX)

def HistoryWrite(self, byBudokaiType, byMatchType) -> None:
    if byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        for d in :map<JOINID, sBUDOKAI_JOIN_INFO>.iterator it = m_mapJoinInfo.begin(); it != m_mapJoinInfo.end(); it += 1:
            if it.second.byJoinResult == BUDOKAI_JOIN_RESULT_WINNER:
                std.multimap<JOINID, CHARACTERID>.iterator it2 = m_mapJoinID.find(it.first)
                if it2 != m_mapJoinID.end():
                    g_pBudokaiRepository.InsertWinnerIndividual(m_sBudokai.wSeasonCount, byBudokaiType, byMatchType, it2.second)

                break

    else:
        for d in :map<JOINID, sBUDOKAI_JOIN_INFO>.iterator it = m_mapJoinInfo.begin(); it != m_mapJoinInfo.end(); it += 1:
            if it.second.byJoinResult == BUDOKAI_JOIN_RESULT_WINNER:
                std.multimap<JOINID, CHARACTERID>.iterator itLow = m_mapJoinID.lower_bound(it.first)
                std.multimap<JOINID, CHARACTERID>.iterator itUp = m_mapJoinID.upper_bound(it.first)

                aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
                i = 0

                while itLow != itUp:
                    aMembers[i] = itLow.second

                    i += 1
                    itLow += 1

                    if i == NTL_MAX_MEMBER_IN_PARTY:
                        break

                g_pBudokaiRepository.InsertWinnerTeam(m_sBudokai.wSeasonCount, byBudokaiType, byMatchType, aMembers[0], aMembers[1], aMembers[2], aMembers[3], aMembers[4])

                break

    #IMPRTANT: THIS SHOULD BE DONE WHEN ALL BUDOKAI FINISHED
    if byMatchType == BUDOKAI_MATCH_TYPE_TEAM and byBudokaiType == BUDOKAI_TYPE_ADULT:  #solo adult is the last one. So we update when solo adult ends
        m_sBudokai.wSeasonCount += 1
        g_pBudokaiRepository.UpdateSeasonCount(m_sBudokai.wSeasonCount)

    #clear everything except m_sBudokai. So we are ready for next budokai
    Clear()

def Clear(self) -> None:
    CNtlPacket packet(len(sQG_BUDOKAI_HISTORY_WRITE_RES))
    res = packet.GetPacketData()
    res.wOpCode = QG_BUDOKAI_HISTORY_WRITE_RES
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sQG_BUDOKAI_HISTORY_WRITE_RES))
    g_SrvMgr.Broadcast(packet, DOJO_CHANNEL_INDEX)


    m_wJoinId = 1
    m_vevJoinId.clear()

    for d in :multimap<JOINID, CHARACTERID>.iterator it = m_mapJoinID.begin(); it != m_mapJoinID.end(); it += 1:
        pPlayer = g_pPlayerCache.GetCharacter(it.second)
        if pPlayer:
            pPlayer.SetJoinID(INVALID_JOINID)

    m_mapJoinID.clear()
    m_mapJoinInfo.clear()
    m_mapDojoSeed.clear()

    memset(m_sBudokai.sIndividualStateData, -1, len(m_sBudokai.sIndividualStateData))
    memset(m_sBudokai.sStateData, -1, len(m_sBudokai.sStateData))
    memset(m_sBudokai.sTeamStateData, -1, len(m_sBudokai.tmDefaultOpenTime))

def GenerateJoinId(self) -> "JOINID":
    wID = INVALID_JOINID

    if m_vevJoinId.size() > 0:
        wID = m_vevJoinId.front()
        m_vevJoinId.erase(m_vevJoinId.begin())
    else:
        wID = m_wJoinId += 1

    return wID

def EraseJoinId(self, wId) -> None:
    m_vevJoinId.push_back(wId)
