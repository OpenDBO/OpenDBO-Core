# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlDojo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlDojo.h` (240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlDojo.h
#
#	Begin		:	2009-01-07
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Chung,DooSup (mailto:john@ntl-inc.com)
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

# #pragma pack(1)

DBO_MAX_COUNT_DOJO_IN_WORLD = 7
DBO_MAX_COUNT_DOJO_BANK_HISTORY = 40
DBO_DOJO_SCRAMBLE_REQUEST_FARE = 1000000  # The amount of the application for the painting contest (when it is done without rain)
DBO_DOJO_SCRAMBLE_REJECT_FARE = 150000000  # Refusal of dojo contest (when it is done without rain)
DBO_DOJO_SCRAMBLE_REQUIRED_REPUTATION = 100000
DBO_DOJO_SCRAMBLE_MAX_REJECT_COUNT = 2  # How many challenges the dojo owner can refuse per challenge period

DBO_DOJO_SCRAMBLE_MAX_WAIT_TICK = 10 * 60 * 1000  # Notify Leader Notification Wait 10 minutes
DBO_DOJO_SCRAMBLE_INIT_WAIT_SEC = 30  # 30 seconds after returning to normal //old 10

DBO_DOJO_SCRAMBLE_MAX_MEMBER = 30  # Maximum number of competitors

DBO_DOJO_SCRAMBLE_BROADCAST_TERM = 5 * 1000  # Competition Score Broadcast Term
DBO_MAX_LEVEL_DOJO_IN_WORLD = 3

#new
DBO_DOJO_SCRAMBLE_PLAYER_CHECK_TICK = 30000

class eDOJO_STATE(IntEnum):
    DOJO_STATE_CLOSE = auto()
    DOJO_STATE_OPEN = auto()
    DOJO_STATE_CLEAR = auto()

    MAX_DOJO_STATE = auto()
    INVALID_DOJO_STATE = 0xff

#---------------------------------------------------------------------------------------
@dataclass  # was a struct
class sDOJO_STATE_INFO:
    self.eState: "eDOJO_STATE" = None  # eDOJO_STATE
    self.tmNextStepTime: "DOJOTIME" = None
    self.tmRemainTime: "DOJOTIME" = None

class eDBO_DOJO_STATUS(IntEnum):
    eDBO_DOJO_STATUS_NORMAL = 0  # Normal state without contest (other than contest) (Shows time when dojo begin)
    eDBO_DOJO_STATUS_RECEIVE = auto()  # Waiting for a contest (BroadCast starts accepting applications) (Shows that dojo war can be requested)
    eDBO_DOJO_STATUS_REJECT_END = auto()  # Conflicting denial termination status (denyable timeout status) (Shows nothing)
    eDBO_DOJO_STATUS_STANDBY = auto()  # Display of guilds in participating guilds ready for contest (guild-limited notification messages for attack defense participation) (SHOWS "STANDBY: FIGHT STARTING")
    eDBO_DOJO_STATUS_INITIAL = auto()  # Initialization of the battleground seal (Creation of a non-transferable seal in the NPC erasure dojo at the entrance of the caric dojo in the seal)		 (SHOWS NOTHING)
    eDBO_DOJO_STATUS_READY = auto()  # Scramble (Scramble admission is possible.) (SHOWS: "Get Ready")
    eDBO_DOJO_STATUS_START = auto()  # Start a scramble ~ (start scoring with a seal) (SHOWS: "FIGHT STARTED")
    eDBO_DOJO_STATUS_END = auto()  # Competition complete (loser redemption winner compensation) (SHOWS: "FIGHT END")


@dataclass  # was a struct
class sDOJO_MATCHSTATE_INFO:
    self.eState: "eDBO_DOJO_STATUS" = None  # eDBO_DOJO_STATUS
    self.tmNextStepTime: "DOJOTIME" = None
    self.tmRemainTime: "DOJOTIME" = None

@dataclass  # was a struct
class sDBO_DOJO_DATA:
    # public:  (we are all consenting adults here)
    def __init__(self):
        guildId = INVALID_GUILDID
        byLevel = 0
        dojoTblidx = INVALID_TBLIDX
        byPeaceStatus = 0
        dwPeacePoint = 0
        memset( wszName,0x00, len(wszName) )
        challengeGuildId = INVALID_GUILDID
        memset( wszSeedCharName,0x00, len(wszSeedCharName) )
        memset( wchLeaderName,0x00, len(wchLeaderName) )
        memset( wchNotice,0x00, len(wchNotice) )
    self.guildId: "GUILDID" = None
    self.byLevel: "BYTE" = None  # Dojo level
    self.dojoTblidx: "TBLIDX" = None  # Dojo table index
    self.byPeaceStatus: "BYTE" = None  # Security status eDBO_DOJO_PEACE_TYPE
    self.dwPeacePoint: "DWORD" = None  # Security point
    self.wszName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]  # Guild Name
    self.challengeGuildId: "GUILDID" = None  # Challenge guild id
    self.wszSeedCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Seed allocation Carrick

    self.wchLeaderName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # ''	Announcer
    self.wchNotice = [None] * NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1]  #'' Notice
@dataclass  # was a struct
class sDOJO_SCRAMBLE_POINT:
    self.dojoTblidx: "TBLIDX" = None
    self.byDefCount: "BYTE" = None  # Defenders
    self.byAttCount: "BYTE" = None  # Attackers
    self.byDefSealCount: "BYTE" = None  # Defenders Guild Seal Count
    self.byAttSealCount: "BYTE" = None  # Attackers Guild Seal Count
    self.dwDefPoint: "DWORD" = None  # Goal 100
    self.dwAttPoint: "DWORD" = None  # Goal 100
    self.dwDefCharge: "DWORD" = None  # 300 -> 8 Point
    self.dwAttCharge: "DWORD" = None  # 300 -> 8 Point

@dataclass  # was a struct
class sDBO_DOJO_BRIEF:
    self.guildId: "GUILDID" = None
    self.dojoTblidx: "TBLIDX" = None
    self.byLevel: "BYTE" = None
    self.sMark: "sDBO_GUILD_MARK" = None

class eDBO_DOJO_PEACE_TYPE(IntEnum):
    eDBO_DOJO_PEACE_TYPE_PANIC = 0
    eDBO_DOJO_PEACE_TYPE_FEAR = auto()
    eDBO_DOJO_PEACE_TYPE_COMMON = auto()
    eDBO_DOJO_PEACE_TYPE_QUIET = auto()
    eDBO_DOJO_PEACE_TYPE_FESTIVAL = auto()

@dataclass  # was a struct
class sDBO_DOJO_BANK_HISTORY_DATA:
    self.sTime: "sDBO_TIME" = None
    self.byType: "BYTE" = None  # eDBO_GUILD_ZENNY_UPDATE_TYPE
    self.dwAmount: "DWORD" = None
    self.bIsSave: "bool" = None  #	0: withdraw 1:save
    self.dwBalance: "DWORD" = None  # balance

@dataclass  # was a struct
class sDBO_DOJO_NPC_INFO:
    self.dojoTblidx: "TBLIDX" = None  # Dojo Table index
    self.wszName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]  # Guild name
    self.byLevel: "BYTE" = None
    self.dwGuildReputation: "DWORD" = None  # Guild reputation
    self.dwMaxGuildPointEver: "DWORD" = None  # Maximal dwGuildReputation ever had
    self.byPeaceStatus: "BYTE" = None
    self.wszSeedCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Seed allocation Name
    self.wchLeaderName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Leader Name
    self.wchNotice = [None] * NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_DOJO_NOTICE + 1]
    self.wszChallengeName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]  #challenger guild name
    self.wszChallengeLeaderName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Challenger guild leader name

@dataclass  # was a struct
class sDBO_DOJO_TELEPORT_DATA:
    self.byTeleportType: "BYTE" = None
    self.wWaitTime: "WORD" = None
    self.destWorldId: "WORLDID" = None
    self.destWorldTblidx: "TBLIDX" = None
    self.vDestDefLoc: "CNtlVector" = None
    self.vDestAttLoc: "CNtlVector" = None
    self.destServerChannelId: "SERVERCHANNELID" = None
    self.destServerIndex: "SERVERINDEX" = None


#--------------------------
# 출력 Condition

class eDOJO_PROGRESS_MESSAGE(IntEnum):
    DOJO_PROGRESS_MESSAGE_NORMAL = auto()  # Before the contest
    DOJO_PROGRESS_MESSAGE_RECEIVE = auto()  # Start a contest
    DOJO_PROGRESS_MESSAGE_REJECT_END = auto()  # End of contest denial
    DOJO_PROGRESS_MESSAGE_STANDBY = auto()  # Display of guilds in participating guilds ready for contest (guild-limited notification messages for attack defense participation)
    DOJO_PROGRESS_MESSAGE_INITIAL = auto()  # Initialization of the battleground seal (Creation of a non-transferable seal in the NPC erasure paint at the entrance of the caric paint in the seal)
    DOJO_PROGRESS_MESSAGE_READY = auto()  # Scramble (Scramble admission is possible.)
    DOJO_PROGRESS_MESSAGE_START = auto()  # Start a scramble ~ (start scoring with a seal)
    DOJO_PROGRESS_MESSAGE_END = auto()  # Competition complete (loser redemption winner compensation)

    INVALID_DOJO_PROGRESS_MESSAGE = 0xff


class eDBO_DOJO_REPEAT_TYPE(IntEnum):
    eDBO_DOJO_REPEAT_TYPE_TIME = 0
    eDBO_DOJO_REPEAT_TYPE_DAY = auto()
    eDBO_DOJO_REPEAT_TYPE_WEEK = auto()

class eDBO_DOJO_WEEK_BITFLAG(IntEnum):
    eDBO_DOJO_WEEK_BITFLAG_MON = 0x01 << 0
    eDBO_DOJO_WEEK_BITFLAG_TUE = 0x01 << 1
    eDBO_DOJO_WEEK_BITFLAG_WED = 0x01 << 2
    eDBO_DOJO_WEEK_BITFLAG_THU = 0x01 << 3
    eDBO_DOJO_WEEK_BITFLAG_FRI = 0x01 << 4
    eDBO_DOJO_WEEK_BITFLAG_SAT = 0x01 << 5
    eDBO_DOJO_WEEK_BITFLAG_SUN = 0x01 << 6

class eDBO_DOJO_PC_TYPE(IntEnum):
    eDBO_DOJO_PC_TYPE_OWNNER = 0
    eDBO_DOJO_PC_TYPE_CHALLENGER = auto()

    eDBO_DOJO_PC_TYPE_NONE = 0xff

class eDBO_DOJO_REWARD_TYPE(IntEnum):
    eDBO_DOJO_REWARD_TYPE_PERFECT_DEF = 0  # Obtain maximum defense points
    eDBO_DOJO_REWARD_TYPE_WIN_DEF = auto()  # Defense advantage
    eDBO_DOJO_REWARD_TYPE_SAME_DEF = auto()  # Same defensive score

    eDBO_DOJO_REWARD_TYPE_PERFECT_ATT = auto()  # Achieve maximum points of attack
    eDBO_DOJO_REWARD_TYPE_WIN_ATT = auto()  # Attack dominance

    eDBO_DOJO_REWARD_TYPE_NONE = 0xff

class eDBO_DOJO_COMMAND_TYPE(IntEnum):
    eDBO_DOJO_COMMAND_TYPE_CLEAR = 0
    eDBO_DOJO_COMMAND_TYPE_START = auto()
    eDBO_DOJO_COMMAND_TYPE_NEXT = auto()
    eDBO_DOJO_COMMAND_TYPE_RESPONSE = auto()

# #pragma pack()
