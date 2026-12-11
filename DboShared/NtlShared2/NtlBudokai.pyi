# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlBudokai.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlBudokai.h` (700 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlBudokai.h
#
#	Begin		:	2008-04-22
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Ju-hyung Lee
#
#	Desc		:	천하제일무도회
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlParty import *  # noqa: F403 (it is fine)

# Find out the next cycle of budokai type.
def CalcBudokaiNextStartTime(tmDefaultTime, byOpenTerm, byOpenDayOfWeek, byOpenHour, byOpenMinute) -> "BUDOKAITIME": ...


# budokai type
class eBUDOKAI_TYPE(IntEnum):
    BUDOKAI_TYPE_JUNIOR = auto()  # junior
    BUDOKAI_TYPE_ADULT = auto()  # adult

    INVALID_BUDOKAI_TYPE = 0xff


# budokai match type
class eBUDOKAI_MATCH_TYPE(IntEnum):
    BUDOKAI_MATCH_TYPE_INDIVIDIAUL = auto()
    BUDOKAI_MATCH_TYPE_TEAM = auto()

    MAX_BUDOKAI_MATCH_TYPE = auto()
    INVALID_BUDOKAI_MATCH_TYPE = 0xff


# Icon Notification Type
class eBUDOKAI_NOTICE_TYPE(IntEnum):
    BUDOKAI_NOTICE_SYSTEM = auto()  # Server sends table index
    BUDOKAI_NOTICE_GM = auto()  # Server sends string
    BUDOKAI_NOTICE_ONLY_CLIENT = auto()  # Client self-processing

    INVALID_BUDOKAI_NOTICE_TYPE = 0xff


#
class eBUDOKAI_STATE(IntEnum):
    # junior
    BUDOKAI_STATE_JUNIOR_CLOSE = auto()
    BUDOKAI_STATE_JUNIOR_OPEN_NOTICE = auto()  # Start notice
    BUDOKAI_STATE_JUNIOR_DOJO_RECOMMEND = auto()  # dojo recommendation
    BUDOKAI_STATE_JUNIOR_OPEN = auto()  # people can start register
    BUDOKAI_STATE_JUNIOR_CLEAR = auto()

    # adult
    BUDOKAI_STATE_CLOSE = auto()
    BUDOKAI_STATE_OPEN_NOTICE = auto()  # Start notice
    BUDOKAI_STATE_DOJO_RECOMMEND = auto()  # dojo recommendation
    BUDOKAI_STATE_OPEN = auto()
    BUDOKAI_STATE_CLEAR = auto()

    MAX_BUDOKAI_STATE = auto()
    BUDOKAI_STATE_JUNIOR_FIRST = BUDOKAI_STATE_JUNIOR_CLOSE
    BUDOKAI_STATE_JUNIOR_LAST = BUDOKAI_STATE_JUNIOR_CLEAR
    BUDOKAI_STATE_ADULT_FIRST = BUDOKAI_STATE_CLOSE
    BUDOKAI_STATE_ADULT_LAST = BUDOKAI_STATE_CLEAR
    BUDOKAI_STATE_FIRST = BUDOKAI_STATE_JUNIOR_CLOSE
    BUDOKAI_STATE_LAST = BUDOKAI_STATE_CLEAR
    INVALID_BUDOKAI_STATE = 0xff

# eBUDOKAI_STATE You need to change the following functions as well.
def GetBudokaiType(byState) -> "eBUDOKAI_TYPE": ...  # eBUDOKAI_STATE

# is open
def IsBudokaiOpen(byState) -> "bool": ...


#
class eBUDOKAI_MATCHSTATE(IntEnum):
    BUDOKAI_MATCHSTATE_REGISTER = auto()  # Registration period
    BUDOKAI_MATCHSTATE_WAIT_MINOR_MATCH = auto()  # Waiting for qualification
    BUDOKAI_MATCHSTATE_MINOR_MATCH = auto()  # Preliminaries
    BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_32 = auto()
    BUDOKAI_MATCHSTATE_MAJORMATCH_32 = auto()
    BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_16 = auto()
    BUDOKAI_MATCHSTATE_MAJORMATCH_16 = auto()
    BUDOKAI_MATCHSTATE_WAIT_MAJORMATCH_08 = auto()
    BUDOKAI_MATCHSTATE_MAJORMATCH_08 = auto()
    BUDOKAI_MATCHSTATE_WAIT_SEMIFINAL_MATCH = auto()  # Semi-waiting
    BUDOKAI_MATCHSTATE_SEMIFINAL_MATCH = auto()  # semifinal
    BUDOKAI_MATCHSTATE_WAIT_FINAL_MATCH = auto()  # Final Standby: Not used
    BUDOKAI_MATCHSTATE_FINAL_MATCH = auto()  # finals
    BUDOKAI_MATCHSTATE_MATCH_END = auto()  #End. Grace time

    MAX_BUDOKAI_MATCHSTATE = auto()
    INVALID_BUDOKAI_MATCHSTATE = 0xff


# Player's Participation Status
class eBUDOKAI_JOIN_STATE(IntEnum):
    BUDOKAI_JOIN_STATE_PLAY = 0  # Participating - It should not be changed since it is the default value that matches DB.
    BUDOKAI_JOIN_STATE_DROPOUT = auto()  # It is a value that matches with DB - DB should not be changed.

    INVALID_BUDOKAI_JOIN_STATE = 0xff  # Not participating


# Player's participation result
class eBUDOKAI_JOIN_RESULT(IntEnum):
    BUDOKAI_JOIN_RESULT_REGISTER = 0  # Registering - It should not be changed since it is initial value adjusted with DB.
    BUDOKAI_JOIN_RESULT_MINORMATCH = auto()  # Preliminary advance - It is a value matched with DB and should not be changed.
    BUDOKAI_JOIN_RESULT_ENTER_32 = auto()
    BUDOKAI_JOIN_RESULT_ENTER_16 = auto()
    BUDOKAI_JOIN_RESULT_ENTER_8 = auto()
    BUDOKAI_JOIN_RESULT_ENTER_4 = auto()
    BUDOKAI_JOIN_RESULT_ENTER_2 = auto()
    BUDOKAI_JOIN_RESULT_WINNER = auto()

    INVALID_BUDOKAI_JOIN_RESULT = 0xff


class eBUDOKAI_MATCH_DEPTH(IntEnum):
    BUDOKAI_MATCH_DEPTH_2 = 0  # 1	2^0
    BUDOKAI_MATCH_DEPTH_4 = auto()  # 2	2^1
    BUDOKAI_MATCH_DEPTH_8 = auto()  # 4	2^2
    BUDOKAI_MATCH_DEPTH_16 = auto()  # 8	2^3
    BUDOKAI_MATCH_DEPTH_32 = auto()  # 16	2^4

    BUDOKAI_MATCH_DEPTH_COUNT = auto()
    MAX_BUDOKAI_MATCH_DEPTH_INDIVIDUAL = BUDOKAI_MATCH_DEPTH_32
    MAX_BUDOKAI_MATCH_DEPTH_TEAM = BUDOKAI_MATCH_DEPTH_16
    INVALID_BUDOKAI_MATCH_DEPTH = 0xff


#--------------------------
# Budokai Condition

class eBUDOKAI_PROGRESS_MESSAGE(IntEnum):
    BUDOKAI_PROGRESS_MESSAGE_START = 0  # The budokai will begin. News ....

    # 예선
    BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_ENTERING = auto()  # Qualification starts to enter. Start your position ....
    BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_BEFORE_1MIN = auto()  # The preliminary battle will begin soon. Standing ad ...
    BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_WINNER = auto()  # You have decided to advance to the 32nd ...
    BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_LOSER = auto()  # You failed to to advance to the 32nd ...
    BUDOKAI_PROGRESS_MESSAGE_MINORMATCH_ALL_FINISHED = auto()  #All qualifiers have been finished. Main Line Gene ....

    # 본선
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_BEFORE_10SEC = auto()  # After 10 seconds, you will automatically enter the 32st Stadium.
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_WINNER = auto()  # OOO님의 32강.... 축하합니다. 16강진출이.
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_LOSER = auto()  # OOO님의 32강.... 안타깝게도, 16강에 준..
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_32_ALL_FINISHED = auto()  # All the 32 rounds are finished.

    BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_BEFORE_10SEC = auto()  # After 10 seconds, it automatically enters the 16th Stadium.
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_WINNER = auto()  # OOO님의 16강.... 축하합니다. 16강진출이.
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_LOSER = auto()  # OOO님의 16강.... 안타깝게도, 16강에 준..
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_16_ALL_FINISHED = auto()  # 16th round ends ... Semi finalists

    BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_BEFORE_10SEC = auto()  # After 10 seconds, it will automatically enter the 8th Stadium.
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_WINNER = auto()  # OOO님의 8강.... 축하합니다. 8강진출이.
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_LOSER = auto()  # OOO님의 8강.... 안타깝게도, 8강에 준..
    BUDOKAI_PROGRESS_MESSAGE_DEPTH_08_ALL_FINISHED = auto()  # 8th round ends ... Semi finalists

    #
    BUDOKAI_PROGRESS_MESSAGE_SEMI_FINAL_BEFORE_10SEC = auto()
    BUDOkAI_PROGRESS_MESSAGE_SEMI_FINAL_RUNNING = auto()
    BUDOkAI_PROGRESS_MESSAGE_FINAL_WAIT_LOSER = auto()

    BUDOkAI_PROGRESS_MESSAGE_END = auto()

    INVALID_BUDOKAI_PROGRESS_MESSAGE = 0xff


#------------------------------------------------------------------------------------
# define

#-----------------------------------------------
# [8/4/2008 SGpro]
INVALID_MUDOSAPOINT = INVALID_DWORD

MAX_MUDOSA_POINT = (500000)

BUDOKAI_SERVER_INDEX = 9


BUDOKAI_MAX_NOTICE_LENGTH = 255


# Game <-> Query The maximum number of packets that can fit in a packet
BUDOKAI_MAX_INDIVIDUAL_DB_DATA_PACKET_COUNT = 20
BUDOKAI_MAX_TEAM_DB_DATA_PACKET_COUNT = (BUDOKAI_MAX_INDIVIDUAL_DB_DATA_PACKET_COUNT / NTL_MAX_MEMBER_IN_PARTY)


# Protocol related
BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_ENTRY_PACKET_COUNT = (NTL_MAX_MEMBER_IN_PARTY * 4)
BUDOKAI_MAX_TOURNAMENT_TEAM_ENTRY_PACKET_COUNT = 4



#-----------------------------------------------
# Rule define

# Qualifying rounds, Main Line
BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT = 32
BUDOKAI_MAX_TEAM_MATCH_COUNT = 16

# #if BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT > BUDOKAI_MAX_TEAM_MATCH_COUNT  (preprocessor? i barely know her)
BUDOKAI_MAX_MATCH_COUNT = BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT
# #else
BUDOKAI_MAX_MATCH_COUNT = BUDOKAI_MAX_TEAM_MATCH_COUNT
# #endif


# Maximum number of qualifiers and team members
BUDOKAI_MAX_INDIVIDUAL_REGISTER_COUNT = 1000
BUDOKAI_MAX_TEAM_REGISTER_COUNT = 200

# Minimum, maximum number of team members
BUDOKAI_MIN_TEAM_MEMBER_COUNT = NTL_MAX_MEMBER_IN_PARTY
BUDOKAI_MAX_TEAM_MEMBER_COUNT = NTL_MAX_MEMBER_IN_PARTY;


# Personnel and teams per qualification
BUDOKAI_MINOR_MATCH_INDIVIDUAL_COUNT = 15
BUDOKAI_MINOR_MATCH_TEAM_COUNT = 5

# #if BUDOKAI_MINOR_MATCH_INDIVIDUAL_COUNT > BUDOKAI_MINOR_MATCH_TEAM_COUNT
BUDOKAI_MAX_MINORMATCH_TEAM_COUNT = BUDOKAI_MINOR_MATCH_INDIVIDUAL_COUNT
# #else
BUDOKAI_MAX_MINORMATCH_TEAM_COUNT = BUDOKAI_MINOR_MATCH_TEAM_COUNT
# #endif


# Total Qualifying Selection
BUDOKAI_MINOR_MATCH_MAX_INDIVIDUAL_COUNT = (BUDOKAI_MINOR_MATCH_INDIVIDUAL_COUNT * BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT)
BUDOKAI_MINOR_MATCH_MAX_TEAM_COUNT = (BUDOKAI_MINOR_MATCH_TEAM_COUNT * BUDOKAI_MAX_TEAM_MATCH_COUNT)
BUDOKAI_MINOR_MATCH_MAX_TEAM_MEMBER_COUNT = (BUDOKAI_MINOR_MATCH_MAX_TEAM_COUNT * NTL_MAX_MEMBER_IN_PARTY)


# Number of individuals who will enter the Individual Finals:
# Change QG_BUDOKAI_INDIVIDUAL_LIST_RES Check that the size of the packet does not exceed.
BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER = (BUDOKAI_MAX_INDIVIDUAL_MATCH_COUNT)


# 팀전 본선 진출 인원 : 변경할 경우 QG_BUDOKAI_TEAM_LIST_RES 패킷의 크기가 넘어가지 않는지 체크한다.
BUDOKAI_MAJOR_MATCH_TEAM_NUMBER = (BUDOKAI_MAX_TEAM_MATCH_COUNT)


# Automatic resurrection time (sec)
BUDOKAI_MINORMATCH_RESCUE_TIME = 10

# STAGE SELECTION state Time
BUDOKAI_MINORMATCH_SELECTION_STATE_TIME = 20

# Size of Random Number on Stage Selection
BUDOKAI_MINORMATCH_SELECTION_NUMBER = 100


#-----------------------------------------------
# Mudosa

# Maximum number of masters information
BUDOKAI_MAX_MUDOSA_INFO_COUNT = 5

# Maximum Capacity
BUDOKAI_MAX_MUDOSA_PLAYER_COUNT = 200

# Maximum Length : DBO_MAX_LENGTH_WORLD_NAME_IN_UNICODE/
BUDOKAI_MAX_MUDOSA_NAME_IN_UNICODE = 32




# 최대 토너먼트 개인전 대전 횟수
BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_MATCH_COUNT = (BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER - 1)

# 최대 토너먼트 팀 대전 횟수
BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_COUNT = (BUDOKAI_MAJOR_MATCH_TEAM_NUMBER - 1)


# FinalMatch Max Team Count
BUDOKAI_MAX_FINALMATCH_TEAM_COUNT = 4



# DB 쿼리 관련
# 토너먼트 개인전 결과 최대 레코드 카운트
BUDOKAI_MAX_TOURNAMENT_INDIVIDUAL_MATCH_RECORD_COUNT = (BUDOKAI_MAJOR_MATCH_PLAYER_NUMBER * 2)
# 토너먼트 팀전 결과 최대 레코드 카운트
BUDOKAI_MAX_TOURNAMENT_TEAM_MATCH_RECORD_COUNT = (BUDOKAI_MAJOR_MATCH_TEAM_NUMBER * 2)



#------------------------------------------------------------------------------------
# history 관련

# 개인전 입상자 카운트 : 결선 4명
BUDOKAI_MAX_SEASON_HISTORY_INDIVIAUL_WINNER_COUNT = (4)
# 팀전 입상자 카운트 : 결선 4개팀 20명
BUDOKAI_MAX_SEASON_HISTORY_TEAM_WINNER_COUNT = (NTL_MAX_MEMBER_IN_PARTY * 4)

# 개인전 및 팀전 입상자 카운트
BUDOKAI_MAX_SEASON_HISTORY_WINNER_PLAYER_COUNT = (BUDOKAI_MAX_SEASON_HISTORY_INDIVIAUL_WINNER_COUNT + BUDOKAI_MAX_SEASON_HISTORY_TEAM_WINNER_COUNT)


# join state를 보낼때 한패킷에 넣을수 있는 최대 갯수
BUDOkAI_MAX_PLAYER_JOIN_STATE_DATA_COUNT = 100


#------------------------------------------------------------------------------------


# #pragma pack(1)


# 상태 정보 : DB 저장용
@dataclass  # was a struct
class sBUDOKAI_STATE_DATA:
    self.byState: "BYTE" = None  # eBUDOKAI_STATE or eBUDOKAI_MATCHSTATE
    self.tmNextStepTime: "BUDOKAITIME" = None

sBUDOKAI_MATCHSTATE_DATA = sBUDOKAI_STATE_DATA


@dataclass  # was a struct
class sBUDOKAI_UPDATEDB_INITIALIZE:
    self.wSeasonCount: "WORD" = None  # How many times is the budokai in the world?
    self.tmDefaultOpenTime: "BUDOKAITIME" = None  # Default start time

    self.bRankPointInitialized: "bool" = None

    self.sStateData: "sBUDOKAI_STATE_DATA" = None
    self.sIndividualStateData: "sBUDOKAI_MATCHSTATE_DATA" = None
    self.sTeamStateData: "sBUDOKAI_MATCHSTATE_DATA" = None

#-----------------------------------------------------------------------------------


# Status information: Enabled
@dataclass  # was a struct
class sBUDOKAI_STATE_INFO:
    self.eState: "eBUDOKAI_STATE" = None  # eBUDOKAI_STATE
    self.tmNextStepTime: "BUDOKAITIME" = None
    #	BUDOKAITIME		tmRemainTime;


#
@dataclass  # was a struct
class sBUDOKAI_MATCHSTATE_INFO:
    self.eState: "eBUDOKAI_MATCHSTATE" = None  # eBUDOKAI_MATCHSTATE
    self.tmNextStepTime: "BUDOKAITIME" = None
    #	BUDOKAITIME			tmRemainTime;


#---------------------------------------------------------------------------------------

# Personal information information of player who applied for the budokai
@dataclass  # was a struct
class sBUDOKAI_PLAYER_DATA:
    #	sBUDOKAI_PLAYER_DATA() : charId(INVALID_CHARACTERID), byClass(INVALID_BYTE), byLevel(INVALID_BYTE), fPoint(0)
    #	{
    #		memset( wszName, 0x00, sizeof(wszName));
    #	}

    self.charId: "CHARACTERID" = None
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.fPoint: "float" = None
    self.wszName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]



#---------------------------------------------------------------------------------------
# List of qualifiers

#
@dataclass  # was a struct
class sBUDOKAI_REGISTER_DATA:
    self.wJoinId: "JOINID" = None
    self.wRanking: "WORD" = None
    self.byMinorMatch_MatchIndex: "BYTE" = None
    self.fPoint: "float" = None

# DB's private data: If changed, make sure that QG_BUDOKAI_INDIVIDUAL_LIST_DATA does not exceed the size of the packet.
@dataclass  # was a struct
class sBUDOKAI_REGISTER_INDIVIDUAL_DATA(sBUDOKAI_REGISTER_DATA):
    self.charId: "CHARACTERID" = None
    self.bDojoRecommender: "bool" = None

# DB's private data: Check if the size of QG_BUDOKAI_TEAM_LIST_RES packet is not exceeded when changing.
@dataclass  # was a struct
class sBUDOKAI_REGISTER_TEAM_DATA(sBUDOKAI_REGISTER_DATA):
    self.wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
    self.aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]


#---------------------------------------------------------------------------------------
# List of finalists

@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_ENTRY_DATA:
    self.wJoinId: "JOINID" = None
    self.byMinorMatch_MatchIndex: "BYTE" = None


@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA(sBUDOKAI_TOURNAMENT_ENTRY_DATA):
    self.charId: "CHARACTERID" = None
    self.wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.fRankPoint: "float" = None
    self.bDojoRecommender: "bool" = None
    self.wRankBattleWinCount: "WORD" = None
    self.wRankBattleDrawCount: "WORD" = None
    self.wRankBattleLoseCount: "WORD" = None
    self.wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]


@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_TEAM_ENTRY_MEMBER_DATA:
    self.charId: "CHARACTERID" = None
    self.wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.fRankPoint: "float" = None

@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA(sBUDOKAI_TOURNAMENT_ENTRY_DATA):
    self.wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
    self.byMemberCount: "BYTE" = None
    self.aMembers = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TOURNAMENT_TEAM_ENTRY_MEMBER_DATA[NTL_MAX_MEMBER_IN_PARTY]


# variable data ----

@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA_VAR(sBUDOKAI_TOURNAMENT_ENTRY_DATA):
    self.charId: "CHARACTERID" = None
    self.wCharName: "WORD" = None  #WCHAR			wszCharName[NTL_MAX_SIZE_CHAR_NAME + 1];
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.fRankPoint: "float" = None
    self.bDojoRecommender: "bool" = None  # dojo recommended
    self.wRankBattleWinCount: "WORD" = None
    self.wRankBattleDrawCount: "WORD" = None
    self.wRankBattleLoseCount: "WORD" = None
    self.wGuildName: "WORD" = None  #WCHAR			wszGuildName[NTL_MAX_SIZE_GUILD_NAME + 1];


@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_TEAM_ENTRY_MEMBER_DATA_VAR:
    self.charId: "CHARACTERID" = None
    self.wCharName: "WORD" = None  #WCHAR			wszCharName[NTL_MAX_SIZE_CHAR_NAME + 1];
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.fRankPoint: "float" = None

@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA_VAR(sBUDOKAI_TOURNAMENT_ENTRY_DATA):
    self.wTeamName: "WORD" = None  #WCHAR			wszTeamName[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1];
    self.byMemberCount: "BYTE" = None
    self.wMembers: "WORD" = None  #sBUDOKAI_TOURNAMENT_TEAM_ENTRY_MEMBER_DATA	aMembers[NTL_MAX_MEMBER_IN_PARTY];


#---------------------------------------------------------------------------------------
# Game Server <-> Client



# Request information from the application team when applying for a team
@dataclass  # was a struct
class sBUDOKAI_TEAM_POINT_INFO:
    self.byClass: "BYTE" = None
    self.wszName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byLevel: "BYTE" = None
    self.fPoint: "float" = None


#
@dataclass  # was a struct
class sBUDOKAI_REGISTER_INDIVIDUAL_INFO:
    self.bDojoRecommender: "bool" = None  # Acknowledgment
    self.wJoinId: "JOINID" = None
    self.wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]


#
@dataclass  # was a struct
class sBUDOKAI_REGISTER_TEAM_INFO:
    self.wJoinId: "JOINID" = None
    self.wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]

    self.aMemberInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sBUDOKAI_TEAM_POINT_INFO[NTL_MAX_MEMBER_IN_PARTY]


# Personal information sent to client upon connection
@dataclass  # was a struct
class sBUDOKAI_JOIN_INFO:
    self.byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
    self.byJoinState: "BYTE" = None  # eBUDOKAI_JOIN_STATE
    self.byJoinResult: "BYTE" = None  # eBUDOKAI_JOIN_RESULT

    union
        sIndividualInfo: "sBUDOKAI_REGISTER_INDIVIDUAL_INFO" = None
        sTeamInfo: "sBUDOKAI_REGISTER_TEAM_INFO" = None



#-----------------------
# List of finalists


@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO:
    self.wJoinId: "JOINID" = None
    self.bDojoRecommender: "bool" = None
    self.wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]


@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO_VAR:
    self.wJoinId: "JOINID" = None
    self.bDojoRecommender: "bool" = None
    self.wTeamName: "WORD" = None  # WCHAR	wszTeamName[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1];



#-----------------------

@dataclass  # was a struct
class sBUDOKAI_TOURNAMENT_MATCH_DATA:
    self.byDepth: "BYTE" = None
    self.byMatchNumber: "BYTE" = None
    self.byMatchResult: "BYTE" = None  # eMATCH_RESULT
    self.wWinnerTeam: "JOINID" = None  # Winner Team JoinID
    self.wJoinId1: "JOINID" = None
    self.wJoinId2: "JOINID" = None
    self.byScore1: "BYTE" = None
    self.byScore2: "BYTE" = None


#---------------------------------------------------------------------------------------
@dataclass  # was a struct
class sBUDOKAI_UPDATE_STATE_INFO:
    self.byState: "BYTE" = None  # eBUDOKAI_STATE
    self.tmNextStepTime: "BUDOKAITIME" = None
    self.tmRemainTime: "BUDOKAITIME" = None
    self.wSeasonCount: "WORD" = None  #budokai counter. 0 = first budokai. 10 = 11th budokai

@dataclass  # was a struct
class sBUDOKAI_UPDATE_MATCH_STATE_INFO:
    self.byState: "BYTE" = None  # eBUDOKAI_MATCHSTATE
    self.tmNextStepTime: "BUDOKAITIME" = None
    self.tmRemainTime: "BUDOKAITIME" = None


#---------------------------------------------------------------------------------------

@dataclass  # was a struct
class sBUDOKAI_MUDOSA_INFO:
    self.wszMudosaName = [None] * BUDOKAI_MAX_MUDOSA_NAME_IN_UNICODE + 1  # was WCHAR[BUDOKAI_MAX_MUDOSA_NAME_IN_UNICODE + 1]
    self.wCurrentUserCount: "WORD" = None


# Information of the player of the previous season
@dataclass  # was a struct
class sBUDOKAI_PREV_SEASON_PLAYER_INFO:
    self.byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
    self.charId: "CHARACTERID" = None
    self.wszName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.byJoinResult: "BYTE" = None  # eBUDOKAI_JOIN_RESULT


#---------------------------------------------------------------------------------------
# Information about the contestants who are notified by the server

# Preliminary Individual Exhibition Teleport Information
@dataclass  # was a struct
class sMINORMATCH_TELEPORT_INDIVIDUAL_DATA:
    self.worldId: "WORLDID" = None
    self.worldTblidx: "TBLIDX" = None
    self.byPlayerCount: "BYTE" = None
    self.aPlayers = [None] * BUDOKAI_MINOR_MATCH_INDIVIDUAL_COUNT  # was CHARACTERID[BUDOKAI_MINOR_MATCH_INDIVIDUAL_COUNT]


# Preliminary Match Team Teleport Information
@dataclass  # was a struct
class sMINORMATCH_TELEPORT_TEAM_MEMBER_LIST:
    self.byCount: "BYTE" = None
    self.charId = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CHARACTERID[NTL_MAX_MEMBER_IN_PARTY]

@dataclass  # was a struct
class sMINORMATCH_TELEPORT_TEAM_DATA:
    self.worldId: "WORLDID" = None
    self.worldTblidx: "TBLIDX" = None
    self.byTeamCount: "BYTE" = None
    self.aTeamList = [None] * BUDOKAI_MINOR_MATCH_TEAM_COUNT  # was sMINORMATCH_TELEPORT_TEAM_MEMBER_LIST[BUDOKAI_MINOR_MATCH_TEAM_COUNT]



class eBUDOKAI_GM_MATCH_PROGRESS_STATE(IntEnum):
    BUDOKAI_GM_MATCH_PROGRESS_STATE_READY = auto()  # Preparing default
    BUDOKAI_GM_MATCH_PROGRESS_STATE_RUN = auto()  # Proceeding
    BUDOKAI_GM_MATCH_PROGRESS_STATE_FINISHED = auto()  # complete


# GM information output
@dataclass  # was a struct
class sBUDOKAI_GM_MATCH_PROGRESS_STATE:
    self.byMatchIndex: "BYTE" = None
    self.byProgressState: "BYTE" = None  # eBUDOKAI_GM_MATCH_PROGRESS_STATE

    self.byMatchResult: "BYTE" = None  # eMATCH_RESULT
    self.winnerTeamType: "TEAMTYPE" = None  # eMATCH_TEAM_TYPE

    # Team1
    self.wszTeamName1 = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
    self.byScore1: "BYTE" = None

    # Team2
    self.wszTeamName2 = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
    self.byScore2: "BYTE" = None


# Preliminary match winner lottery data
@dataclass  # was a struct
class sMINORMATCH_SELECTION_DATA:
    self.teamType: "TEAMTYPE" = None
    self.byNumber: "BYTE" = None


@dataclass  # was a struct
class sBUDOKAI_JOIN_STATE_DATA:
    self.charId: "CHARACTERID" = None
    self.joinId: "JOINID" = None
    self.byJoinState: "BYTE" = None  # eBUDOKAI_JOIN_STATE
    self.byJoinResult: "BYTE" = None  # eBUDOKAI_JOIN_RESULT

# #pragma pack()
