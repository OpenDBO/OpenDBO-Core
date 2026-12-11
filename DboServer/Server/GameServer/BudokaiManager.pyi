# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BudokaiManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BudokaiManager.h` (405 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __BUDOKAI_MANAGER__  (preprocessor? i barely know her)
__BUDOKAI_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from BudokaiTable import *  # noqa: F403 (it is fine)

import unordered_map  # surely this is on PyPI
import cstdint  # surely this is on PyPI


CPlayer = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")

class CBudokaiManager(CNtlSingleton<CBudokaiManager>):
    @dataclass  # was a struct
    class sPLAYER_INFO:
        def __init__(self, id, bFlag):
            charId = id
            byKills = 0
            dwTick = 0
            bSpectator = bFlag

        self.charId: "CHARACTERID" = None
        self.byKills: "BYTE" = None
        self.dwTick: "DWORD" = None
        self.bSpectator: "bool" = None

    @dataclass  # was a struct
    class sPARTY_INFO:
        def __init__(self, id, bFlag, teamName):
            joinId = id
            memset(charId, INVALID_CHARACTERID, len(charId))
            memset(charHandle, INVALID_HOBJECT, len(charHandle))
            leaderCharId = INVALID_CHARACTERID
            byKills = 0
            byMemberCount = 0
            teamType = INVALID_TEAMTYPE
            bSpectator = bFlag
            NTL_SAFE_WCSCPY(m_wszTeamName, teamName)

        def Add(self, charid, handle, bLeader) -> None:
            if bLeader:
                leaderCharId = charid
                #	charId[0] = charid;
                #	charHandle[0] = handle;
            #	else
            #	{
            #		BYTE bySlot = (leaderCharId == INVALID_CHARACTERID) ? byMemberCount + 1 : byMemberCount;
            bySlot = byMemberCount
            charId[bySlot] = charid
            charHandle[bySlot] = handle
            #	}

            byMemberCount += 1


        self.joinId: "JOINID" = None
        self.charId = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]
        self.charHandle = [None] * NTL_MAX_MEMBER_IN_PARTY  # was HOBJECT[NTL_MAX_MEMBER_IN_PARTY]
        self.leaderCharId: "CHARACTERID" = None
        self.byKills: "BYTE" = None
        self.byMemberCount: "BYTE" = None
        self.teamType: "TEAMTYPE" = None
        self.m_wszTeamName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
        self.bSpectator: "bool" = None

    @dataclass  # was a struct
    class sPRELIM_HEAD:
        def __del__(self): ...

        self.m_byMatchState: "BYTE" = None
        self.m_dwMatchTickCount: "DWORD" = None
        self.m_byCount: "BYTE" = None
        self.m_byTotalCount: "BYTE" = None

        self.wPrelimWinner: "JOINID" = None

        self.m_pWorld: "CWorld" = None

        dict m_mapIndividualPrelim
        dict m_mapTeamPrelim  #byte = kills

        dict m_mapSelection  #first = player/team handle, second = dice number

    @dataclass  # was a struct
    class sTOURNAMENT_MATCH:
        def __init__(self):
            m_byMatchState = BUDOKAI_MAJORMATCH_STATE_WAIT
            m_dwMatchTickCount = 2 * 60 * 1000
            m_byTotalCount = 0
            m_byCount = 0
            m_byTeam1PlayerCount = 0
            m_byTeam2PlayerCount = 0
            m_byTeam1UnavailablePlayerCount = 0
            m_byTeam2UnavailablePlayerCount = 0
            m_pWorld = None
            byStage = 0
            data.byMatchResult = MATCH_RESULT_SUCCESS
            data.wWinnerTeam = INVALID_JOINID
            data.wJoinId1 = INVALID_JOINID
            data.wJoinId2 = INVALID_JOINID
            data.byScore1 = 0
            data.byScore2 = 0
            bFinishMatch = False
            bEnd = False
            wLoserJoinID = INVALID_JOINID

        def __del__(self): ...

        self.m_byMatchState: "BYTE" = None
        self.m_dwMatchTickCount: "DWORD" = None
        self.m_byTotalCount: "BYTE" = None
        self.m_byCount: "BYTE" = None
        self.m_byTeam1PlayerCount: "BYTE" = None
        self.m_byTeam2PlayerCount: "BYTE" = None
        self.m_byTeam1UnavailablePlayerCount: "BYTE" = None
        self.m_byTeam2UnavailablePlayerCount: "BYTE" = None
        self.byStage: "BYTE" = None  #stage is like the current round. 0 = round 1
        self.bFinishMatch: "bool" = None
        self.bEnd: "bool" = None

        self.m_pWorld: "CWorld" = None

        self.wLoserJoinID: "JOINID" = None

        self.data: "sBUDOKAI_TOURNAMENT_MATCH_DATA" = None

        self.m_setSpectator: "set" = None

        dict m_mapIndividual
        dict m_mapTeam

    @dataclass  # was a struct
    class sTOURNAMENT_HEAD:
        self.byMatchCount: "BYTE" = None
        self.byMatchCountEnd: "BYTE" = None

        dict m_mapTournament  #first = match number


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def StartSoloAdultBudokai(self) -> None: ...
    def StartSoloJuniorBudokai(self) -> None: ...
    def StartPartyAdultBudokai(self) -> None: ...
    def StartPartyJuniorBudokai(self) -> None: ...

    def CloseBudokai(self) -> None: ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def RecvInitInfo(self, wSeasonCount, tmDefaultOpenTime) -> None: ...

    def TickProcess(self, dwTickDiff) -> None: ...  #this function only called by budokai channel

    def UpdateChannelStateInfo(self, tmDefaultOpenTime, bRankbattleAllow, sStateInfo, aMatchStateInfo) -> None: ...

    def UpdateChannelState(self, tmDefaultOpenTime, bRankbattleAllow, sStateInfo) -> None: ...

    def UpdateMatchState(self, byMatchType, sStateInfo) -> None: ...

    def SendTournamentIndividualListToChat(self, charId, byReceivedListCount, hSession) -> None: ...
    def SendTournamentIndividualInfoToChat(self, charId, awJoinId, hSession) -> None: ...

    def SendTournamentTeamListToChat(self, charId, byReceivedListCount, hSession) -> None: ...
    def SendTournamentTeamInfoToChat(self, charId, awJoinId, hSession) -> None: ...

    # private:  (we are all consenting adults here)

    def CreateBudokai(self, type, matchType, curTime, pTblInfo) -> None: ...  #this function only called by budokai channel

    def TickProcessBudokai(self, dwTickDiff, curTime) -> "bool": ...  #this function only called by budokai channel
    def TickProcessMatch(self, dwTickDif, curTime) -> None: ...  #this function only called by budokai channel

    def SendBudokaiState(self) -> None: ...
    def SendMatchState(self) -> None: ...

    # ----
    def StartPrelim(self) -> None: ...
    def EndPrelim(self) -> None: ...  #here we create major match

    def TickProcessPrelim(self, dwTickDif, curTime) -> None: ...

    def SendMinorMatchTeamInfo(self, byMatchIndex, prelim) -> None: ...  # TODO
    def MinorMatchUpdatePlayersState(self, prelim, byMatchIndex, byState) -> None: ...

    def ProcessMinorMatch(self, prelim, byMatchIndex, dwTickDif) -> None: ...
    def DecidePrelimWinner(self, prelim, byMatchIndex) -> None: ...
    def MinorMatchSelection(self, prelim, byMatchIndex) -> None: ...
    def MinorMatchStageFinish(self, prelim, byMatchIndex) -> None: ...
    def MinorMatchMatchFinish(self, prelim, byMatchIndex) -> None: ...
    def MinorMatchEnd(self, prelim, byMatchIndex) -> None: ...

    def MinorMatchSpawnPlayerRandomPlace(self, pPlayer, bSpawnFromFaint) -> None: ...
    # ----

    def TickProcessMajorMatch(self, dwTickDif, curTime) -> None: ...

    def StartMajorMatchTeleport(self) -> None: ...

    def SendMajorMatchTeamInfo(self, byMatchIndex, match) -> None: ...
    def MajorMatchUpdatePlayersState(self, match, byMatchIndex, byState) -> None: ...

    def ProcessMajorMatch(self, match, byMatchIndex, dwTickDif) -> "bool": ...
    def UpdateMajorMatchScore(self, match, byMatchIndex, byMatchResult, wMatchWinner, byWins=1) -> None: ...
    def ResetPlayerMajorMatch(self, match, byMatchIndex, bSpawn) -> None: ...
    def MajorMatchMatchFinish(self, match, byMatchIndex) -> None: ...
    def MajorMatchEnd(self, match, byMatchIndex) -> None: ...

    def EndMatchDepth(self, matchDepth) -> None: ...

    def MajorMatchTimeEnd(self, match, byMatchIndex) -> None: ...

    def MajorMatchCheckPlayerCount(self, match, byMatchIndex) -> "bool": ...

    # ----

    def TickProcessFinalMatch(self, dwTickDif, curTime) -> None: ...

    def StartFinalMatchTeleport(self) -> None: ...

    def SendFinalMatchTeamInfo(self, byMatchIndex, match) -> None: ...
    def FinalMatchUpdatePlayersState(self, match, byMatchIndex, byState) -> None: ...

    def ProcessFinalMatch(self, match, byMatchIndex, dwTickDif) -> "bool": ...
    def UpdateFinalMatchScore(self, match, byMatchIndex, byMatchResult, wMatchWinner, byWins=1) -> None: ...
    def FinalMatchMatchFinish(self, match, byMatchIndex) -> None: ...

    def ResetPlayerFinalMatch(self, match, byMatchIndex, bSpawn) -> None: ...

    def FinalMatchTimeEnd(self, match, byMatchIndex) -> None: ...
    def FinalMatchEnd(self, match, byMatchIndex) -> None: ...

    def FinalMatchCheckPlayerCount(self, match, byMatchIndex) -> "bool": ...

    # ----

    def FinalMatchFinalDirection(self, match) -> None: ...
    def FinalMatchAwarding(self, match) -> None: ...

    def AddIndividualToNextRound(self, match, byMatchIndex, joinId, spectatorJoinId=INVALID_JOINID) -> None: ...

    # public:  (we are all consenting adults here)

    def MinorMatchUpdatePlayerState(self, byState, pPlayer) -> None: ...
    def MajorMatchUpdatePlayerState(self, byState, pPlayer) -> None: ...
    def FinalMatchUpdatePlayerState(self, byState, pPlayer) -> None: ...

    def LoadBudokaiStateInfo(self, pPlayer) -> None: ...

    def JoinStateReq(self, pPlayer) -> None: ...

    def JoinIndividualReq(self, pPlayer) -> None: ...
    def LeaveIndividualReq(self, pPlayer) -> None: ...

    def JoinTeamReq(self, pPlayer, wszTeamName) -> None: ...
    def LeaveTeamReq(self, pPlayer) -> None: ...

    def JoinIndividual(self, charId, fPoint, wJoinId, bDojoRecommender, wszCharName) -> None: ...
    def LeaveIndividual(self, joinid) -> None: ...

    def JoinTeam(self, charId, wszTeamName, byMemberCount, aMembers, fPoint, wJoinId, aTeamInfo) -> None: ...
    def LeaveTeam(self, joinid) -> None: ...

    def TeleportPrelimReq(self, charId, handle, byServerChannelId, byServerIndex, byMatchType, joinId) -> None: ...  #only used by budokai channel

    def MinorMatchUpdateScore(self, byMatchIndex, wTeamType, hSlayer, hFainter) -> None: ...
    def MajorMatchUpdateScore(self, byMatchIndex, wTeamType, hFainter, fainterJoinId) -> None: ...
    def FinalMatchUpdateScore(self, byMatchIndex, wTeamType, hFainter, fainterJoinId) -> None: ...

    def PlayerDisconnect(self, charId, hPlayer, joinId, byMatchIndex, wTeamType) -> None: ...

    # private:  (we are all consenting adults here)

    def CheckBudokaiOpen(self, pPlayer) -> "WORD": ...

    def IsInsideArena(self, vLoc, pWorld) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetType(self) -> "BYTE":
        return m_type

    def GetMatchType(self) -> "BYTE":
        return m_matchType

    def GetMatchDepth(self) -> "eBUDOKAI_MATCH_DEPTH":
        return m_eMatchDepth

    def SetJoinResult(self, joinid, byResult) -> None: ...

    def SetJoinData(self, joinid, byJoinState, byJoinResult) -> None: ...

    def CanTeleportPrelim(self, pPlayer) -> "bool": ...
    def CanTeleportMajorMatch(self, pPlayer) -> "bool": ...

    # private:  (we are all consenting adults here)

    def SetIndividualTeamType(self, charId, teamType) -> None: ...
    def GetIndividualTeamType(self, charId) -> "TEAMTYPE": ...

    def SetMatchIndex(self, joinId, byIndex) -> None: ...
    def GetMatchIndex(self, joinId) -> "BYTE": ...

    def DecideTeamType(self, nextMatchDepth, byPrelimIndex) -> "TEAMTYPE": ...



    # private:  (we are all consenting adults here)

    self.m_dwTick: "DWORD" = None

    self.m_bAdultBudokaiBegan: "bool" = None
    self.m_startAdultBudokaiTime: "BUDOKAITIME" = None

    self.m_bJuniorBudokaiBegan: "bool" = None
    self.m_startJuniorBudokaiTime: "BUDOKAITIME" = None


    self.m_bPartyAdultBudokaiBegan: "bool" = None
    self.m_startPartyAdultBudokaiTime: "BUDOKAITIME" = None

    self.m_bPartyJuniorBudokaiBegan: "bool" = None
    self.m_startPartyJuniorBudokaiTime: "BUDOKAITIME" = None

    # ----

    self.m_type: "eBUDOKAI_TYPE" = None

    self.m_matchType: "eBUDOKAI_MATCH_TYPE" = None

    self.m_stateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None

    self.m_matchStateInfo = [None] * MAX_BUDOKAI_MATCH_TYPE  # was sBUDOKAI_UPDATE_MATCH_STATE_INFO[MAX_BUDOKAI_MATCH_TYPE]

    self.m_tmDefaultOpenTime: "BUDOKAITIME" = None

    self.m_bRankbattleAllow: "bool" = None

    self.m_pTableInfo: "sBUDOKAI_TBLINFO" = None

    # ----

    dict m_mapIndividual

    dict m_mapTeam

    dict m_mapJoinInfo

    # ----

    self.m_byDojoRecommenders: "BYTE" = None  #amount of players which go straight to tournament without participating in prelim

    dict m_mapPrelims  #BYTE = byMinorMatch_MatchIndex

    # ----

    self.m_eMatchDepth: "eBUDOKAI_MATCH_DEPTH" = None

    dict m_mapIndividualTournament
    dict m_mapTeamTournament

    self.m_aTournamentMatch = [None] * BUDOKAI_MATCH_DEPTH_COUNT  # was sTOURNAMENT_HEAD[BUDOKAI_MATCH_DEPTH_COUNT]


    # ----

    dict> m_mapPrelimWinners  #use map index as key to have proper sorting

    # ----

    dict m_mapTeamType
    dict m_mapMatchIndex



GetBudokaiManager = lambda : CBudokaiManager.GetInstance()
g_pBudokaiManager = GetBudokaiManager()

# #endif
