# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlParty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlParty.h` (230 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#pragma once

from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

class eNTL_INVITATION_RESPONSE(IntEnum):
    NTL_INVITATION_RESPONSE_ACCEPT = 0  # accept party invite
    NTL_INVITATION_RESPONSE_DECLINE = auto()  # decline party invite
    NTL_INVITATION_RESPONSE_EXPIRE = auto()  # party invite time-out

    NTL_INVITATION_RESPONSE_COUNT = auto()

    NTL_INVITATION_RESPONSE_FIRST = NTL_INVITATION_RESPONSE_ACCEPT
    NTL_INVITATION_RESPONSE_LAST = NTL_INVITATION_RESPONSE_EXPIRE

class eNTL_PARTY_ZENNY_LOOTING(IntEnum):
    NTL_PARTY_ZENNY_LOOTING_GREEDILY = 0  # Looter receive everything
    NTL_PARTY_ZENNY_LOOTING_SHARED = auto()  # Zeni shared in party

    NTL_PARTY_ZENNY_LOOTING_COUNT = auto()

    NTL_PARTY_ZENNY_LOOTING_UNKNOWN = 0xFF

    NTL_PARTY_ZENNY_LOOTING_FIRST = NTL_PARTY_ZENNY_LOOTING_GREEDILY
    NTL_PARTY_ZENNY_LOOTING_LAST = NTL_PARTY_ZENNY_LOOTING_SHARED

class eNTL_PARTY_ITEM_LOOTING(IntEnum):
    NTL_PARTY_ITEM_LOOTING_GREEDILY = 0  # looter receives the item
    NTL_PARTY_ITEM_LOOTING_IN_ORDER = auto()  # distribution in order
    NTL_PARTY_ITEM_LOOTING_IN_ORDER_SEPERATELY = auto()  # Treat distribution orders of Normal and Excellent grades separately.

    NTL_PARTY_ITEM_LOOTING_IN_LEADER = auto()  # Leader randomly distributed
    NTL_PARTY_ITEM_LOOTING_BY_ZENNY = auto()  # Register Zeni and accept and distribute
    NTL_PARTY_ITEM_LOOTING_DICE = auto()  # Dice distribution
    NTL_PARTY_ITEM_LOOTING_DICE_BY_EQUIPED = auto()  # Only allow user to dice if he can equip the item

    NTL_PARTY_ITEM_LOOTING_COUNT = auto()

    NTL_PARTY_ITEM_LOOTING_UNKNOWN = 0xFF

    NTL_PARTY_ITEM_LOOTING_FIRST = NTL_PARTY_ITEM_LOOTING_GREEDILY
    NTL_PARTY_ITEM_LOOTING_LAST = NTL_PARTY_ITEM_LOOTING_COUNT - 1

class eDBO_ITEM_DICE(IntEnum):
    DBO_ITEM_DICE_DICE = 1
    DBO_ITEM_DICE_RESERVE = auto()
    DBO_ITEM_DICE_CANCELED = auto()

class eDBO_PARTY_OPTION(IntEnum):
    DBO_PARTY_OPTION_CANT_INVITE = 0
    DBO_PARTY_OPTION_CANT_LEAVE = auto()
    DBO_PARTY_OPTION_CANT_KICK_OUT = auto()
    DBO_PARTY_OPTION_CANT_APPOINT_LEADER = auto()

class eDBO_PARTY_OPTION_FLAG(IntEnum):
    DBO_PARTY_OPTION_FLAG_CANT_INVITE = 1 << DBO_PARTY_OPTION_CANT_INVITE
    DBO_PARTY_OPTION_FLAG_CANT_LEAVE = 1 << DBO_PARTY_OPTION_CANT_LEAVE
    DBO_PARTY_OPTION_FLAG_CANT_KICK_OUT = 1 << DBO_PARTY_OPTION_CANT_KICK_OUT
    DBO_PARTY_OPTION_FLAG_CANT_APPOINT_LEADER = 1 << DBO_PARTY_OPTION_CANT_APPOINT_LEADER

class eNTL_PARTY_SELECT_TYPE(IntEnum):
    NTL_PARTY_SELECT_TYPE_NONE = 0

    NTL_PARTY_SELECT_TYPE_CCBD_START = auto()
    NTL_PARTY_SELECT_TYPE_CCBD_REWARD = auto()

    NTL_PARTY_SELECT_TYPE_COUNT = auto()

    NTL_PARTY_SELECT_TYPE_FIRST = NTL_PARTY_SELECT_TYPE_NONE
    NTL_PARTY_SELECT_TYPE_LAST = NTL_PARTY_SELECT_TYPE_COUNT - 1

#-----------------------------------------------------------------------------------
#	ÆÄÆ¼ °ü·Ã »ó¼ö Á¤ÀÇ
#-----------------------------------------------------------------------------------
# Basic Values
NTL_MAX_PARTY_COUNT = 2000  #max party per channel

NTL_MAX_MEMBER_IN_PARTY = 5
NTL_VALID_DISTANCE_FOR_EXP_FROM_VICTIM = 100.0
DBO_VALID_DISTANCE_TO_GET_ZENNY_IN_PARTY = 100.0
DBO_VALID_DISTANCE_TO_GET_ITEM_IN_PARTY = 100.0
NTL_PARTY_MAX_AGGRO = 7

DBO_MAX_TIME_PARTY_DICE_ITEM = 60000  #60sec

# Contribution Point
#const DWORD NTL_PARTY_MAX_CONTRIBUTION_POINT = 200;

#Party matchin
NTL_PARTY_MATCHING_PARTY_LIST_COUNT = 8


# Party Option
DBO_PARTY_OPTION_FLAG_DEFAULT = 0
const DWORD DBO_PARTY_OPTION_FLAG_TMQ =
DBO_PARTY_OPTION_FLAG_CANT_INVITE |
DBO_PARTY_OPTION_FLAG_CANT_LEAVE |
DBO_PARTY_OPTION_FLAG_CANT_KICK_OUT |
DBO_PARTY_OPTION_FLAG_CANT_APPOINT_LEADER
const DWORD DBO_PARTY_OPTION_FLAG_RANK_BATTLE =
DBO_PARTY_OPTION_FLAG_CANT_INVITE |
DBO_PARTY_OPTION_FLAG_CANT_LEAVE |
DBO_PARTY_OPTION_FLAG_CANT_KICK_OUT |
DBO_PARTY_OPTION_FLAG_CANT_APPOINT_LEADER

const DWORD DBO_PARTY_OPTION_FLAG_BUDOKAI =
DBO_PARTY_OPTION_FLAG_CANT_INVITE |
DBO_PARTY_OPTION_FLAG_CANT_LEAVE |
DBO_PARTY_OPTION_FLAG_CANT_KICK_OUT |
DBO_PARTY_OPTION_FLAG_CANT_APPOINT_LEADER


NTL_MAX_SHARETARGET_COUNT = 5  # °øÀ¯Å¸°Ù ½½·Ô ÃÖ´ë °³¼ö[3/28/2008 SGpro]
#-----------------------------------------------------------------------------------

class eROLEPLAY_TYPE(IntEnum):
    ROLEPLAY_TYPE_DEFENCE = auto()
    ROLEPLAY_TYPE_HEAL = auto()
    ROLEPLAY_TYPE_ATTACK = auto()

    ROLEPLAY_TYPE_COUNT = auto()
    ROLEPLAY_TYPE_INVALID = 0xFF

class ePARTY_MATCHING_DUNGEON_TYPE(IntEnum):
    ePARTY_MATCHING_DUNGEON_TYPE_ULTIMATE_DUNGEON = auto()
    ePARTY_MATCHING_DUNGEON_TYPE_TIMEMACHINE_QUEST = auto()
    ePARTY_MATCHING_DUNGEON_TYPE_CC_BATTLE_DUNGEON = auto()
    ePARTY_MATCHING_DUNGEON_TYPE_RANK_BATTLE = auto()

    ePARTY_MATCHING_DUNGEON_TYPE_COUNT = auto()
    ePARTY_MATCHING_DUNGEON_TYPE_INVALID = 0xFF

# #pragma pack(1)

@dataclass  # was a struct
class sPARTY_MEMBER_INFO:
    self.hHandle: "HOBJECT" = None
    self.awchMemberName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byRace: "BYTE" = None
    self.byClass: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.curLp: "int" = None
    self.maxLp: "int" = None
    self.wCurEP: "WORD" = None
    self.wMaxEP: "WORD" = None
    self.dwZenny: "DWORD" = None
    self.worldTblidx: "TBLIDX" = None
    self.worldId: "WORLDID" = None
    self.vCurLoc: "sVECTOR3" = None

@dataclass  # was a struct
class sDBO_ZENNY_DATA:
    self.memberCharId: "CHARACTERID" = None
    self.dwZenny: "DWORD" = None

@dataclass  # was a struct
class sINVEST_ZENNY_INFO:
    self.hMember: "HOBJECT" = None
    self.dwZenny: "DWORD" = None

@dataclass  # was a struct
class sZENNY_INFO:
    self.charId: "CHARACTERID" = None
    self.dwZenny: "DWORD" = None  #È¹µæÇÑ ÃÑ Á¦´Ï( dwOrgZenny + dwBonusZenny )
    self.dwOrgZenny: "DWORD" = None  #¿ø·¡ È¹µæÇÒ Á¦´Ï
    self.dwBonusZenny: "DWORD" = None  #Ãß°¡ È¹µæ Á¦´Ï

# °øÀ¯Å¸°Ù µ¥ÀÌÅ¸ [3/28/2008 SGpro]
@dataclass  # was a struct
class sSHARETARGET_INFO:
    self.hTarget: "HOBJECT" = None

@dataclass  # was a struct
class sPARTY_SELECT:
    self.hPc: "HOBJECT" = None
    self.charId: "CHARACTERID" = None
    self.bySelectState: "BYTE" = None

@dataclass  # was a struct
class sPARTY_SELECT_DATA:
    self.aMameber = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sPARTY_SELECT[NTL_MAX_MEMBER_IN_PARTY]

@dataclass  # was a struct
class SPartyMatchingList:
    self.partyId: "PARTYID" = None
    self.wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
    self.byDifficulty: "BYTE" = None
    self.byDungeonType: "BYTE" = None
    self.byRegionType: "BYTE" = None
    self.byCurMemberCount: "BYTE" = None

@dataclass  # was a struct
class SPartyMatchingMemberInfo:
    self.byRoleplay: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byServerChannelIndex: "SERVERCHANNELID" = None
    self.bPartyLeader: "bool" = None


# #pragma pack()
