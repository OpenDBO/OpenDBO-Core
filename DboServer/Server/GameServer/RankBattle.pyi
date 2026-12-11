# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/RankBattle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/RankBattle.h` (249 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_RANKBATTLE_MANAGER__  (preprocessor? i barely know her)
__SERVER_RANKBATTLE_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from RankBattleTable import *  # noqa: F403 (it is fine)

import unordered_map  # surely this is on PyPI

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")
CParty = object  # forward declaration (python: "what is a forward declaration")

# INFO:
# Owner = Team Blue
# Challenger = Team Red

@dataclass  # was a struct
class sRANK_SOLO:
    self.pOwner: "CPlayer" = None
    self.pChallenger: "CPlayer" = None

@dataclass  # was a struct
class sRANK_PARTY:
    self.pOwner: "CParty" = None
    self.pChallenger: "CParty" = None

#CRankbattleBattle is used for the actual battle
class CRankbattleBattle:

    # public:  (we are all consenting adults here)

    def __init__(self, roomid, pRankTblData): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickCount) -> "bool": ...  #return true if battle finished and can be deleted

    def UpdateBattleStateNfy(self, eBattleState, byStage) -> None: ...

    def AddPlayer(self, pPlayer, eTeamType) -> None: ...
    def AddParty(self, pParty, eTeamType) -> None: ...

    def EnterBattle(self, pPlayer) -> None: ...  #Used when player enter battle

    def Cancel(self, pPlayer) -> None: ...  #Used when player cancel teleportation

    def CheckBattleBegin(self, dwTickCount) -> None: ...  #wait until all player entered

    def SendTeamInfo(self) -> None: ...

    def UpdatePlayerState(self, pPlayer, byState) -> None: ...

    def ResetPlayers(self) -> None: ...  #reset players life, buffs, etc

    def UpdatePlayersAttackable(self) -> None: ...

    def CheckArena(self) -> None: ...  #Checks player left arena

    def CheckStage(self) -> None: ...

    def TimeOut(self) -> None: ...

    def UpdateStageWinner(self, eMatchResult) -> None: ...

    def DecideMatchWinner(self) -> None: ...

    def TeleportAllOut(self) -> None: ...

    def CheckStageWinner(self) -> "bool": ...

    def LeaveBattle(self, pPlayer) -> None: ...  #when player logout etc while battle

    def IsEveryoneOut(self) -> "bool":  #check if all teams left the match. Only use after RANKBATTLE_ROOMSTATE_WAIT
        return m_byOwnerCount == 0 and m_byChallengerCount == 0

    def IsOneTeamOut(self) -> "bool":  #same as "IsEveryoneOut" just checks if one team left.
        return m_byOwnerCount == 0 or m_byChallengerCount == 0

    def CancelMatch(self) -> None: ...

    def IsEnd(self) -> "bool":
        return m_bEnd
    def IsCancel(self) -> "bool":
        return m_bCancelMatch

    # private:  (we are all consenting adults here)

    self.m_roomId: "ROOMID" = None

    self.m_eRoomState: "eRANKBATTLE_ROOMSTATE" = None

    self.m_BattleState: "eRANKBATTLE_BATTLESTATE" = None

    self.m_byStage: "BYTE" = None

    self.m_pRankTblData: "sRANKBATTLE_TBLDAT" = None

    dict m_mapPlayers

    self.m_byOwnerCount: "BYTE" = None  #team blue - amount of players inside battle
    self.m_byChallengerCount: "BYTE" = None  #team red - amount of players inside battle
    self.m_byInviteOwnerCount: "BYTE" = None  #team blue - amount of players still have teleport invite
    self.m_byInviteChallengerCount: "BYTE" = None  #team red - amount of players still have teleport invite
    self.m_byTotalOwnerCount: "BYTE" = None  #team blue - amount of players received teleport invite
    self.m_byTotalChallengerCount: "BYTE" = None  #team red - amount of players received teleport invite

    self.m_byOwnerWins: "BYTE" = None  #team blue - amount of wins
    self.m_byChallengerWins: "BYTE" = None  #team red - amount of wins

    self.m_byUnavailableOwnerCount: "BYTE" = None  #read blue - amount of players which are dead/out of arena..
    self.m_byUnavailableChallengerCount: "BYTE" = None  #read red - amount of players which are dead/out of arena..

    self.m_byOwnerKillScore: "BYTE" = None
    self.m_byChallengerKillScore: "BYTE" = None
    self.m_byTotalOwnerKillScore: "BYTE" = None
    self.m_byTotalChallengerKillScore: "BYTE" = None

    self.m_wchOwnerPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
    self.m_wchChallengerPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]

    self.m_pWorld: "CWorld" = None

    self.m_dwWaitTime: "DWORD" = None
    self.m_dwDirectionTime: "DWORD" = None
    self.m_dwMatchReadyTime: "DWORD" = None
    self.m_dwStageReadyTime: "DWORD" = None  # Stage preparation time
    self.m_dwStageRunTime: "DWORD" = None
    self.m_dwStageFinishTime: "DWORD" = None
    self.m_dwMatchFinishTime: "DWORD" = None
    self.m_dwBossDirectionTime: "DWORD" = None
    self.m_dwBossKillTime: "DWORD" = None
    self.m_dwBossEndingTime: "DWORD" = None
    self.m_dwEndTime: "DWORD" = None

    self.m_bEnd: "bool" = None
    self.m_bCancelMatch: "bool" = None

#CRankbattleRoom is used to apply join room and queue finding match
class CRankbattleRoom:

    # public:  (we are all consenting adults here)

    def __init__(self, tbldat): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickCount) -> None: ...

    def GetBattle(self, roomid) -> "CRankbattleBattle": ...

    # private:  (we are all consenting adults here)

    self.m_wRegisterCount: "WORD" = None

    self.m_pRankTblData: "sRANKBATTLE_TBLDAT" = None

    # public:  (we are all consenting adults here)

    def GetRegisterCount(self) -> "WORD":
        return m_wRegisterCount

    def GetTblidx(self) -> "TBLIDX":
        return m_pRankTblData.tblidx
    def GetBattleMode(self) -> "BYTE":
        return m_pRankTblData.byBattleMode
    def GetRequiredMinLevel(self) -> "BYTE":
        return 29
        /* m_pRankTblData.byMinLevel
        */
    def GetRequiredMaxLevel(self) -> "BYTE":
        return m_pRankTblData.byMaxLevel

    # public:  (we are all consenting adults here)

    def JoinQueue(self, pPlayer, hObject) -> "bool": ...  #return false when room is full

    def LeaveQueue(self, pPlayer) -> None: ...
    def LeaveQueue(self, partyId) -> None: ...

    def UpdateMatchmakingQueue(self) -> None: ...

    # private:  (we are all consenting adults here)

    dict m_mapRankBattleBattle

    dict m_mapSoloQueue

    dict m_mapPartyQueue  #hobject = party leader




#// Manager
class CRankbattle(CNtlSingleton<CRankbattle>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickCount) -> None: ...

    # public:  (we are all consenting adults here)

    def LoadRankBattleInfo(self, pPlayer, byBattleMode) -> None: ...  # eRANKBATTLE_MODE

    def JoinRoom(self, pPlayer, roomTblidx, hBoardObject) -> None: ...

    def LeaveRoom(self, pPlayer, roomTblidx, bIsLogout=False) -> None: ...
    def LeaveRoom(self, partyId, roomTblidx) -> None: ...

    def EnterBattle(self, pPlayer) -> None: ...

    def CancelTeleport(self, pPlayer) -> None: ...

    def LeaveBattle(self, pPlayer) -> None: ...

    def DoesBattleStillExist(self, battleTblidx, roomid) -> "bool": ...

    def UpdatePlayerState(self, battleTblidx, roomid, pPlayer, byState) -> None: ...

    def AcquireRoomID(self) -> "ROOMID":
        m_BattleRoomId = UnsignedSafeIncrease<ROOMID>(m_BattleRoomId + 1, 1)
        return m_BattleRoomId

    # private:  (we are all consenting adults here)

    dict m_mapRankBattleRoom

    self.m_BattleRoomId: "ROOMID" = None

    self.m_dwMatchMakingCycle: "DWORD" = None


GetRankbattleManager = lambda : CRankbattle.GetInstance()
g_pRankbattleManager = GetRankbattleManager()

# #endif
