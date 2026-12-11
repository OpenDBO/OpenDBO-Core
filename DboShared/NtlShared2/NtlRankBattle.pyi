# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlRankBattle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlRankBattle.h` (340 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlRankBattle.h
#
#	Begin		:	2007-05-31
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
# Enumeration
#-----------------------------------------------------------------------------------

# Room State
class eRANKBATTLE_ROOMSTATE(IntEnum):
    RANKBATTLE_ROOMSTATE_NONE = auto()  # Early
    RANKBATTLE_ROOMSTATE_WAIT = auto()  # Waiting for opponent
    RANKBATTLE_ROOMSTATE_MATCH_READY = auto()  # War preparation
    RANKBATTLE_ROOMSTATE_WAIT_MATCH_WORLD = auto()  # The stadium waiting to be created
    RANKBATTLE_ROOMSTATE_MATCH_RUN = auto()  # War begins
    RANKBATTLE_ROOMSTATE_MATCH_END = auto()  # War of Exit -> after the state changed to WAIT again

    RANKBATTLE_ROOMSTATE_COUNT = auto()
    INVALID_RANKBATTLE_ROOMSTATE = INVALID_BYTE


# Rank Battle Mode
class eRANKBATTLE_MODE(IntEnum):
    RANKBATTLE_MODE_INDIVIDUAL = auto()  # Solo
    RANKBATTLE_MODE_PARTY = auto()  # Party

    MAX_RANKBATTLE_MODE = auto()
    INVALID_RANKBATTLE_MODE = INVALID_BYTE

class eRANKBATTLE_TEAM_TYPE(IntEnum):
    RANKBATTLE_TEAM_NONE = 0
    RANKBATTLE_TEAM_OWNER = 0x01 << 0
    RANKBATTLE_TEAM_CHALLENGER = 0x01 << 1
    RANKBATTLE_TEAM_OTHER = 0x01 << 2  # If you are not a team, ex.GM

    RANKBATTLE_TEAM_ALL = RANKBATTLE_TEAM_OWNER | RANKBATTLE_TEAM_CHALLENGER  # Except RANKBATTLE_TEAM_OTHER


# status
class eRANKBATTLE_BATTLESTATE(IntEnum):
    RANKBATTLE_BATTLESTATE_NONE = auto()  # The initial state
    RANKBATTLE_BATTLESTATE_WAIT = auto()  # Waiting for the players
    RANKBATTLE_BATTLESTATE_DIRECTION = auto()  # Production
    RANKBATTLE_BATTLESTATE_STAGE_PREPARE = auto()  # Preparation Stage
    RANKBATTLE_BATTLESTATE_STAGE_READY = auto()  # Ready
    RANKBATTLE_BATTLESTATE_STAGE_RUN = auto()  # Progress fight
    RANKBATTLE_BATTLESTATE_STAGE_FINISH = auto()  # Fight finished
    RANKBATTLE_BATTLESTATE_MATCH_FINISH = auto()  # Rank Finished
    RANKBATTLE_BATTLESTATE_BOSS_DIRECTION = auto()  # BOSS Production
    RANKBATTLE_BATTLESTATE_BOSS_READY = auto()  # BOSS Preparations
    RANKBATTLE_BATTLESTATE_BOSS_RUN = auto()  # BOSS Progress
    RANKBATTLE_BATTLESTATE_BOSS_FINISH = auto()  # BOSS End
    RANKBATTLE_BATTLESTATE_END = auto()  # End

    MAX_RANKBATTLE_BATTLESTATE = auto()
    INVALID_RANKBATTLE_BATTLESTATE = INVALID_BYTE


# Member state
class eRANKBATTLE_MEMBER_STATE(IntEnum):
    RANKBATTLE_MEMBER_STATE_NONE = auto()  # The initial state
    RANKBATTLE_MEMBER_STATE_NORMAL = auto()  # General conditions
    RANKBATTLE_MEMBER_STATE_ATTACKABLE = auto()  # Sets the state attack-able
    RANKBATTLE_MEMBER_STATE_FAINT = auto()  # Death
    RANKBATTLE_MEMBER_STATE_OUTOFAREA = auto()  # Player left arena
    RANKBATTLE_MEMBER_STATE_GIVEUP = auto()  # Abandoned state (disconnection, etc.)
    RANKBATTLE_MEMBER_STATE_NOAPPLY = auto()  # Although PC information does not apply to the game setting and determination.


# Match Result
class eRANKBATTLE_MATCH_RESULT(IntEnum):
    RANKBATTLE_MATCH_NONE = auto()  # Exception: If everyone left the arena, etc ... a wholly-thereby.
    RANKBATTLE_MATCH_WIN_OWNER = auto()  # Master wins
    RANKBATTLE_MATCH_WIN_CHALLENGER = auto()  # Challenger wins
    RANKBATTLE_MATCH_DRAW = auto()  # Draw

    INVALID_RANKBATTLE_MATCH = INVALID_BYTE



# Update used to query servers in the RankBattle Score
class eRANKBATTLE_QUERY_UPDATE_TYPE(IntEnum):
    RANKBATTLE_QUERY_UPDATE_NONE = auto()  # Stay put, (not updated).
    RANKBATTLE_QUERY_UPDATE_ADD = auto()  # And one additional
    RANKBATTLE_QUERY_UPDATE_INIT = auto()  # It initializes to zero.


#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#	Constant Defined
#-----------------------------------------------------------------------------------
DBO_RANKBATTLE_MAX_ROOM_COUNT = 100  # Battle rank maepdang room maximum number

DBO_RANKBATTLE_MAX_ROOM_COUNT_PER_PAGE = 10  # Maximum number of rooms per page to print (server transfer)

DBO_RANKBATTLE_USER_WAIT_TIME = 120000  # User standby 2 minutes

DBO_RANKBATTLE_NAME_LENGTH = 128  # RankBattle name max size

DBO_RANKBATTLE_PARTY_MEMBER_RESTRICTION = 1  # Party personnel limited

DBO_RANKBATTLE_ROOM_READY_TIME = 10000  # Start a standby time of up to war after war

DBO_RANKBATTLE_ENDSTAGE_WAIT_TIME = 5000  # End Stage In the waiting time

DBO_RANKBATTLE_MAX_RANK_BOARD_RECORD_COUNT = 10  # The maximum record count is output to the Forum Rank

DBO_RANKBATTLE_MAX_COMPARE_DAY = 7  # The maximum number of days in the comparable Rank Bulletin

DBO_RANKBATTLE_RANK_REQUEST_TERM = 500  # You may request a list Rank every two seconds.

DBO_RANKBATTLE_RANK_BACKUP_TIME = 6  # Backup time for a Rank 0 ~ 23, should be updated with the schedule of NB DB. *

DBO_RANKBATTLE_MAX_ARENA_TYPE = 10  # The maximum number of solo World Arena, each party before 10

DBO_RANKBATTLE_MATCH_START_TERM = 60  # Economic cycle begins

DBO_RANKBATTLE_MAX_MATCHING_LEVEL = 3  # The maximum difference in level between the PC and each Party to start the game old = 1 / new = 3

DBO_RANKBATTLE_MAX_BGM_NAME = 40

DBO_RANKBATTLE_MAX_REGISTER = 10


#-----------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
#	Data structure definitions
#-----------------------------------------------------------------------------------
# #pragma pack(1)

@dataclass  # was a struct
class sRANKBATTLE_ARENA_INFO:
    self.rankBattleTblidx: "TBLIDX" = None
    self.wRegisterCount: "WORD" = None



# Solo room information
@dataclass  # was a struct
class sRANKBATTLE_ROOMLIST_INDIVIDUAL:
    self.roomId: "ROOMID" = None
    self.wszOwnerPc = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Owner
    self.wWinCounter: "WORD" = None



# Party room information
@dataclass  # was a struct
class sRANKBATTLE_ROOMLIST_PARTY:
    self.roomId: "ROOMID" = None
    self.wszOwnerParty = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]  # Owner
    self.wWinCounter: "WORD" = None


#--------------------------------------------------------------------------------
# Room Details

# More room information used for the transport of the Member
@dataclass  # was a struct
class sRANKBATTLE_ROOMINFO_MEMBER:
    self.hPc: "HOBJECT" = None


# Room details Private room information used to transfer
@dataclass  # was a struct
class sRANKBATTLE_ROOMINFO_INDIVIDUAL:
    self.rankBattleTblidx: "TBLIDX" = None  # RankBattle Tblidx
    self.roomId: "ROOMID" = None
    self.sMember: "sRANKBATTLE_ROOMINFO_MEMBER" = None  # Member


# Party room details Room information that is used to transfer
@dataclass  # was a struct
class sRANKBATTLE_ROOMINFO_PARTY:
    self.rankBattleTblidx: "TBLIDX" = None  # RankBattle Tblidx
    self.roomId: "ROOMID" = None
    self.byMemberCount: "BYTE" = None  # Room의 MemberCount
    self.asMember = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sRANKBATTLE_ROOMINFO_MEMBER[NTL_MAX_MEMBER_IN_PARTY]  # Member
    self.hObject: "HOBJECT" = None


#
class uRANKBATTLE_ROOMINFO:
    self.sIndividual: "sRANKBATTLE_ROOMINFO_INDIVIDUAL" = None
    self.sParty: "sRANKBATTLE_ROOMINFO_PARTY" = None


#-------------------------------------------------------------------------------


# Rooms used to send the list to the client
class uRANKBATTLE_ROOMINFO_LIST:
    # The size of the array: the actual data transmission is sent as much by Room Count.
    self.asIndividualRoom = [None] * DBO_RANKBATTLE_MAX_ROOM_COUNT_PER_PAGE  # was sRANKBATTLE_ROOMLIST_INDIVIDUAL[DBO_RANKBATTLE_MAX_ROOM_COUNT_PER_PAGE]  # byRoomMode == RANKBATTLE_MODE_INDIVIDUAL
    self.asPartyRoom = [None] * DBO_RANKBATTLE_MAX_ROOM_COUNT_PER_PAGE  # was sRANKBATTLE_ROOMLIST_PARTY[DBO_RANKBATTLE_MAX_ROOM_COUNT_PER_PAGE]  # byRoomMode == RANKBATTLE_MODE_PARTY

@dataclass  # was a struct
class sRANKBATTLE_SCORE_INFO:
    def __init__(self):
        wMaxStraightWin = 0
        wStraightWin = 0
        wMaxStraightKOWin = 0
        wStraightKOWin = 0
        dwWin = 0
        dwDraw = 0
        dwLose = 0
        fPoint = 0.0

    self.wMaxStraightWin: "WORD" = None  # Highest winning streak
    self.wStraightWin: "WORD" = None  # Current winning streak
    self.wMaxStraightKOWin: "WORD" = None  # Most consecutive KO Count
    self.wStraightKOWin: "WORD" = None  # KO wins count
    self.dwWin: "DWORD" = None  # Victory Count
    self.dwDraw: "DWORD" = None  # Draw Count
    self.dwLose: "DWORD" = None  # Lose Count
    self.fPoint: "float" = None  # Point


#
@dataclass  # was a struct
class sRANKBATTLE_MEMBER_RESULT:
    self.hPc: "HOBJECT" = None
    self.wResultCode: "WORD" = None

# Information on their PC to participate Rank Battle
@dataclass  # was a struct
class sRANKBATTLE_MATCH_MEMBER_INFO:
    self.hPc: "HOBJECT" = None
    self.byTeam: "BYTE" = None  # eRANKBATTLE_TEAM_TYPE
    self.byState: "BYTE" = None  # eRANKBATTLE_MEMBER_STATE



# Score: [Battle Score - the result of the match, Stage Score - the results of the Stage] is used for.
@dataclass  # was a struct
class sRANKBATTLE_SCORE:
    self.byOwner: "BYTE" = None
    self.byChallenger: "BYTE" = None



# Point : BattlePoint
@dataclass  # was a struct
class sRANKBATTLE_POINT:
    self.fOwner: "float" = None
    self.fChallenger: "float" = None


# Results
@dataclass  # was a struct
class sRANKBATTLE_MATCH_FINISH_INFO:
    self.byMatchWinner: "BYTE" = None
    self.bPerfectWin: "bool" = None
    self.sScore: "sRANKBATTLE_SCORE" = None
    self.fRankPoint: "float" = None
    self.dwMudosaPoint: "DWORD" = None
    self.byMatchRating: "BYTE" = None


#
@dataclass  # was a struct
class sRANKBATTLE_RANK_DATA:
    self.wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME]
    self.byLevel: "BYTE" = None
    self.byClass: "BYTE" = None
    self.wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME]
    self.nPoint: "int" = None
    self.wStraightWinCount: "WORD" = None
    self.adwCompareRank = [None] * DBO_RANKBATTLE_MAX_COMPARE_DAY  # was DWORD[DBO_RANKBATTLE_MAX_COMPARE_DAY]

@dataclass  # was a struct
class sRANKBATTLE_RANK_INFO:
    self.wCharName: "WORD" = None  # WCHAR [NTL_MAX_SIZE_CHAR_NAME]
    self.byLevel: "BYTE" = None
    self.byClass: "BYTE" = None
    self.wGuildName: "WORD" = None  # WCHAR [NTL_MAX_SIZE_GUILD_NAME]
    self.nPoint: "int" = None
    self.wStraightWinCount: "WORD" = None
    self.dwCompareRank: "DWORD" = None


def CalculateMileageReward(byWinnerLevel, byLoserLevel, byWins, byLoses, byMemberCount, byEnemyCount) -> "float": ...

# #pragma pack()
#-------------------------------------------------------------------------------------
