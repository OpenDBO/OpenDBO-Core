# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlMatch.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlMatch.h` (246 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlMatch.h
#
#	Begin		:	2008-05-06
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)


#---------------------------------------------------------------------------------------

NTL_MAX_MINORMATCH_TEAM_COUNT = 32


# Maximum extended stage count
NTL_MAX_MATCH_EXTENDED_STAGE_COUNT = 3

# Maximum stage count
NTL_MAX_MATCH_STAGE_COUNT = (5 + NTL_MAX_MATCH_EXTENDED_STAGE_COUNT)

# The maximum number of Grand Final of the Grand Final will be counted. Note: Numbers greater than NTL_MAX_MATCH_EXTENDED_STAGE_COUNT can not be reached.
DBO_MAX_MAJORMATCH_EXTENDED_STAGE_COUNT = 1


# The maximum number of items of the competition compensation at the first ball
MAX_BUDOKAI_MATCH_REWARD_ITEM_COUNT = 3

#---------------------------------------------------------------------------------------

# Match Type
class eMATCHWORLD_TYPE(IntEnum):
    MATCHWORLD_TYPE_MINOR_MATCH = auto()  # 예선 : eBUDOKAI_MINORMATCH_STATE
    MATCHWORLD_TYPE_MAJOR_MATCH = auto()  # 본선 : eBUDOKAI_MAJORMATCH_STATE
    MATCHWORLD_TYPE_FINAL_MATCH = auto()  # 결선 : eBUDOKAI_FINALMATCH_STATE

    MAX_MATCHWORLD_TYPE = auto()
    INVALID_MATCHWORLD_TYPE = 0xff



# Member 의 상태
class eMATCH_MEMBER_STATE(IntEnum):
    MATCH_MEMBER_STATE_NONE = auto()  # Initial state
    MATCH_MEMBER_STATE_NORMAL = auto()  # Normal state
    MATCH_MEMBER_STATE_FAINT = auto()  # dead
    MATCH_MEMBER_STATE_OUTOFAREA = auto()  # Outside
    MATCH_MEMBER_STATE_GIVEUP = auto()  # Abandon status (connection termination, etc.)
    MATCH_MEMBER_STATE_NOAPPLY = auto()  # There is PC information but it does not apply to game setting and judgment.
    MATCH_MEMBER_STATE_TELEPORTING = auto()  # It is teleporting. Teleporting from inside the stadium to the inside
    MATCH_MEMBER_STATE_BE_LATE = auto()  # Person entering the game, perception, applied from next game
    MATCH_MEMBER_STATE_RESCUE = auto()  # Resurrection (teleport)


class eMATCH_TEAM_TYPE(IntEnum):
    MATCH_TEAM_TYPE_TEAM1 = auto()
    MATCH_TEAM_TYPE_TEAM2 = auto()

    MAX_MATCH_TEAM_TYPE_COUNT = auto()
    INVALID_MATCH_TEAM_TYPE = 0xffff


#
class eMATCH_RESULT(IntEnum):
    MATCH_RESULT_SUCCESS = auto()

    #	MATCH_RESULT_TYPE_ALL_LEAVED,		// 아무도 없음
    #	MATCH_RESULT_TYPE_STAY_ALONE,		// 혼자 남음

    MATCH_RESULT_DRAW = auto()  # 비김
    MATCH_RESULT_WIN = auto()  # 승자가 나옴

    MATCH_RESULT_TIMEOVER = auto()  # 시간이 끝남

    MATCH_RESULT_DOJO_RECOMMENDER = auto()  # 도장 추천인
    MATCH_RESULT_UNEARNED_WIN = auto()  # 부전승

    INVALID_MATCH_RESULT = 0xff


# Preliminaries: Battle Royale
class eBUDOKAI_MINORMATCH_STATE(IntEnum):
    BUDOKAI_MINORMATCH_STATE_NONE = auto()  # Initial state
    BUDOKAI_MINORMATCH_STATE_WAIT_MINORMATCH = auto()  # Preliminary waiting time
    BUDOKAI_MINORMATCH_STATE_WAIT = auto()  # Waiting for the players
    BUDOKAI_MINORMATCH_STATE_DIRECTION = auto()  # direction
    BUDOKAI_MINORMATCH_STATE_MATCH_READY = auto()  # Preparation for the game
    BUDOKAI_MINORMATCH_STATE_STAGE_READY = auto()  # Stage preparation
    BUDOKAI_MINORMATCH_STATE_STAGE_RUN = auto()  # Stage progress
    BUDOKAI_MINORMATCH_STATE_STAGE_SELECTION = auto()  # A tied winner lottery
    BUDOKAI_MINORMATCH_STATE_STAGE_FINISH = auto()  # End stage
    BUDOKAI_MINORMATCH_STATE_MATCH_FINISH = auto()  # Game end
    BUDOKAI_MINORMATCH_STATE_END = auto()  # End

    MAX_BUDOKAI_MINORMATCH_STATE = auto()
    INVALID_BUDOKAI_MINORMATCH_STATE = INVALID_BYTE



# 본선
class eBUDOKAI_MAJORMATCH_STATE(IntEnum):
    BUDOKAI_MAJORMATCH_STATE_NONE = auto()  # 초기 상태
    BUDOKAI_MAJORMATCH_STATE_WAIT = auto()  # 대전자들을 기다림
    BUDOKAI_MAJORMATCH_STATE_DIRECTION = auto()  # 연출
    BUDOKAI_MAJORMATCH_STATE_MATCH_READY = auto()  # 경기 준비
    BUDOKAI_MAJORMATCH_STATE_STAGE_READY = auto()  # 스테이지 준비
    BUDOKAI_MAJORMATCH_STATE_STAGE_RUN = auto()  # 스테이지 진행
    BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH = auto()  # 스테이지 종료
    BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH = auto()  # 경기 종료
    BUDOKAI_MAJORMATCH_STATE_END = auto()  # 종료

    MAX_BUDOKAI_MAJORMATCH_STATE = auto()
    INVALID_BUDOKAI_MAJORMATCH_STATE = INVALID_BYTE



# 결선
class eBUDOKAI_FINALMATCH_STATE(IntEnum):
    BUDOKAI_FINALMATCH_STATE_NONE = auto()  # Initial state
    BUDOKAI_FINALMATCH_STATE_WAIT = auto()  # Waiting for the electrons
    BUDOKAI_FINALMATCH_STATE_DIRECTION = auto()  # direction
    BUDOKAI_FINALMATCH_STATE_MATCH_READY = auto()  # New game preparation
    BUDOKAI_FINALMATCH_STATE_STAGE_READY = auto()  # Stage preparation
    BUDOKAI_FINALMATCH_STATE_STAGE_RUN = auto()  # Stage progress
    BUDOKAI_FINALMATCH_STATE_STAGE_FINISH = auto()  # End stage
    BUDOKAI_FINALMATCH_STATE_MATCH_FINISH = auto()  # Game end
    BUDOKAI_FINALMATCH_STATE_FINALDIRECTION = auto()  # Final Directing
    BUDOKAI_FINALMATCH_STATE_AWARDING = auto()  # Awarding
    BUDOKAI_FINALMATCH_STATE_END = auto()  # End

    MAX_BUDOKAI_FINALMATCH_STATE = auto()
    INVALID_BUDOKAI_FINALMATCH_STATE = INVALID_BYTE



#---------------------------------------------------------------------------------------
# Final Match

class eFINALMATCH_TYPE(IntEnum):
    FINALMATCH_TYPE_SEMIFINAL_1 = 0
    FINALMATCH_TYPE_SEMIFINAL_2 = auto()
    FINALMATCH_TYPE_FINAL = auto()

    FINALMATCH_TYPE_COUNT = auto()
    INVALID_FINALMATCH_TYPE = 0xFF

class eFINALMATCH_RESULT(IntEnum):
    FINALMATCH_RESULT_WINNER = auto()  # 우승
    FINALMATCH_RESULT_SEMIWINNER = auto()  # 준우승
    FINALMATCH_RESULT_MATCH1_LOSER = auto()  # 준결승 1경기 패배
    FINALMATCH_RESULT_MATCH2_LOSER = auto()  # 준결승 2경기 패배

    MAX_FINALMATCH_RESULT = auto()


#---------------------------------------------------------------------------------------
# #pragma pack(1)


@dataclass  # was a struct
class sMATCH_SCORE:
    self.byTeam1: "BYTE" = None
    self.byTeam2: "BYTE" = None


#
@dataclass  # was a struct
class sMATCH_MEMBER_STATE_INFO:
    self.handle: "HOBJECT" = None  # pc handle
    self.byState: "BYTE" = None  # eMATCH_MEMBER_STATE
    self.byLevel: "BYTE" = None
    self.byClass: "BYTE" = None  # ePC_CLASS
    self.wGuildName: "WORD" = None  # WCHAR		wszGuildName[NTL_MAX_SIZE_GUILD_NAME + 1];
    self.wWinCount: "WORD" = None  # RankBattle 기록 Win
    self.wDrawCount: "WORD" = None  # RankBattle 기록 Draw
    self.wLoseCount: "WORD" = None  # RankBattle 기록 Lose
    self.wCharName: "WORD" = None  # WCHAR		wszCharName[NTL_MAX_SIZE_CHAR_NAME + 1];


# MinorMatch TeamInfo
@dataclass  # was a struct
class sMATCH_MINORMATCH_TEAM_INFO:
    self.wTeamType: "TEAMTYPE" = None
    self.wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
    self.bDojoRecommender: "bool" = None
    self.byMemberCount: "BYTE" = None
    self.aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sMATCH_MEMBER_STATE_INFO[NTL_MAX_MEMBER_IN_PARTY]

# MinorMatch TeamInfo Variable Data
@dataclass  # was a struct
class sMATCH_MINORMATCH_TEAM_INFO_VAR:
    self.wTeamType: "TEAMTYPE" = None
    self.wTeamName_var: "WORD" = None  #	WCHAR [NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1];
    self.bDojoRecommender: "bool" = None  # 도장 추천
    self.byMemberCount: "BYTE" = None
    self.wMembers_var: "WORD" = None  # sMATCH_MEMBER_STATE_INFO [NTL_MAX_MEMBER_IN_PARTY];

sMATCH_MAJORMATCH_TEAM_INFO = sMATCH_MINORMATCH_TEAM_INFO
sMATCH_MAJORMATCH_TEAM_INFO_VAR = sMATCH_MINORMATCH_TEAM_INFO_VAR

sMATCH_FINALMATCH_TEAM_INFO = sMATCH_MINORMATCH_TEAM_INFO
sMATCH_FINALMATCH_TEAM_INFO_VAR = sMATCH_MINORMATCH_TEAM_INFO_VAR


# MinorMatch Team score
@dataclass  # was a struct
class sMATCH_MINORMATCH_TEAM_SCORE:
    self.teamType: "TEAMTYPE" = None
    self.byScore: "BYTE" = None

# #pragma pack()
