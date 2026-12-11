# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLRankBattle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLRankBattle.h` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlRankBattle.h
# Author		: Pee Sangjun
# Copyright		: (주)NTL
# Date			: 2007. 8. 10
# Abstract		: Simulation Rank Battle
#
# Desc          : 랭크 배틀.

# #ifndef __NTL_RANK_BATTLE_H__  (preprocessor? i barely know her)
__NTL_RANK_BATTLE_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from RankBattleTable import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

class CNtlRankBattle(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    # !type
    @dataclass  # was a struct
    class stRankBattleMember:
        def __init__(self, arg1):
            hSerial = INVALID_DWORD
            byState = INVALID_BYTE
            byClass = INVALID_BYTE

        self.hSerial: "RwUInt32" = None
        self.byState: "RwUInt8" = None
        self.byClass: "RwUInt8" = None
        self.wstrName: "str" = None

    MAP_RBMEMBER = dict
    MAP_RBMEMBER_ITER = dict.iterator

    class RESULT(IntEnum):
        NONE = auto()
        WIN = auto()
        LOSE = auto()
        DRAW = auto()
    enum REQUEST_STATE { RB_REQUEST_STATE_NONE = 0,
    RB_REQUEST_STATE_REQUEST,
    RB_REQUEST_STATE_WAIT_MATCH,
    RB_REQUEST_STATE_IN_MATCH }

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def ResetMatchData(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def IsAttackableEnemy(self, hSerialId) -> "RwBool": ...
    def GetNearAttackableEnemy(self, pActor) -> "CNtlSobActor": ...

    def GetTblData(self) -> "sRANKBATTLE_TBLDAT":
        return m_pTblDat
    def SetTblData(self, tblidx) -> None: ...

    def IsPartyBattle(self, arg1) -> "RwBool": ...

    # State
    def SetRBRequestState(self, eRBRequestState) -> None:
        m_eRequestState = eRBRequestState
    def GetRBRequestState(self, arg1) -> "RwUInt32":
        return m_eRequestState

    def IsEnableRBBoard(self, arg1) -> "RwBool": ...

    def GetMyTeamWinScore(self, arg1) -> "RwInt32":
        return m_nMyTeamWinScore
    def GetEnemyTeamWinScore(self, arg1) -> "RwInt32":
        return m_nEnemyTeamWinScore

    def GetBlueTeamStraightWinScore(self, arg1) -> "RwInt32":
        return m_nBlueTeamStraightWinScore
    def GetBlueTeamPerfectWinScore(self, arg1) -> "RwInt32":
        return m_nBlueTeamPerfectWinScore

    def GetResult(self) -> "RESULT":  # 게임 결과
        return m_eResult
    def IsRoomOwner(self) -> "RwBool":  # 방 소유
        return m_bRoomOwner
    def IsRedTeam(self, arg1) -> "RwBool":
        return IsRoomOwner() ? False : True
    def IsBlueTeam(self, arg1) -> "RwBool":
        return IsRoomOwner() ? True : False
    def IsRedTeamWin(self, arg1) -> "RwBool":
        return ( IsRedTeam() and m_eResult == WIN ) ? True : False
    def IsBlueTeamWin(self, arg1) -> "RwBool":
        return ( IsBlueTeam() and m_eResult == WIN ) ? True : False

    def FindMemberData(self, hSerialID) -> "stRankBattleMember": ...
    def GetMyTeamMap(self, arg1) -> "MAP_RBMEMBER":
        return &m_mapMyTeam
    def GetEnemyTeamMap(self, arg1) -> "MAP_RBMEMBER":
        return &m_mapEnemyTeam

    def GetRedTeamMap(self, arg1) -> "MAP_RBMEMBER":
        return IsRoomOwner() ? m_mapEnemyTeam : m_mapMyTeam
    def GetBlueTeamMap(self, arg1) -> "MAP_RBMEMBER":
        return IsRoomOwner() ? m_mapMyTeam : m_mapEnemyTeam

    def GetMyTeamName(self, arg1) -> "str":
        return m_MyTeamName
    def GetEnemyTeamName(self, arg1) -> "str":
        return m_EnemyTeamName

    def GetRedTeamName(self, arg1) -> "str":
        return IsRoomOwner() ? m_EnemyTeamName : m_MyTeamName
    def GetBlueTeamName(self, arg1) -> "str":
        return IsRoomOwner() ? m_MyTeamName : m_EnemyTeamName

    def GetRankBattleScore(self, arg1) -> "sRANKBATTLE_SCORE_INFO":
        return &m_myRankScore

    # protected:  (we are all consenting adults here)
    self.m_mapMyTeam: "MAP_RBMEMBER" = None
    self.m_mapEnemyTeam: "MAP_RBMEMBER" = None

    self.m_MyTeamName: "str" = None  # 개인전인 경우 캐릭터이름
    self.m_EnemyTeamName: "str" = None

    self.m_bRoomOwner: "RwBool" = None
    self.m_eResult: "RESULT" = None

    self.m_nMyTeamWinScore: "RwInt32" = None  # 현재 게임내에서의 스코어
    self.m_nEnemyTeamWinScore: "RwInt32" = None

    self.m_nBlueTeamStraightWinScore: "RwInt32" = None  # 방주인 연승정보
    self.m_nBlueTeamPerfectWinScore: "RwInt32" = None  # 방주인 완승정보

    self.m_eRequestState: "RwUInt32" = None  # REQUEST_STATE

    self.m_myRankScore: "sRANKBATTLE_SCORE_INFO" = None
    self.m_pTblDat: "sRANKBATTLE_TBLDAT" = None

# #endif// __NTL_RANK_BATTLE_H__
