# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlEventDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlEventDef.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedDef import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
# 4.12.2014
#-----------------------------------------------------------------------------------

DBO_MAX_EVENT_PLAY_TIME_TERM = 60000
DBO_MAX_EVENT_PLAY_TIME_SEC = 60
NTL_MAX_EVENT_REWARD_COUNT_IN_LOADING = 1000
NTL_MAX_EVENT_REWARD_COUNT_IN_PACKET = 56

DBO_MAX_DYNAMIC_FIELD_PLAY_TIME_TERM = 60000
DBO_MAX_DYNAMIC_FIELD_PLAY_TIME_SEC = 60
DBO_MAX_DYNAMIC_FIELD_SUB_MONSTER_SPAWN_COUNT = 3000
DBO_DYNAMIC_FIELD_EVENT_TIME = 7800
NTL_MAX_DYNAMIC_FIELD_REWARD_COUNT_IN_PACKET = 100
NTL_MAX_DYNAMIC_FIELD_REWARD_COUNT_IN_LOADING = 1000
NTL_MAX_DYNAMIC_BOSS = 100

# #pragma pack(1)


class eEVENT_SYSTEM_TYPE(IntEnum):
    EVENT_SYSTEM_TYPE_TIME_ONE = auto()
    EVENT_SYSTEM_TYPE_TIME_EACH = auto()
    EVENT_SYSTEM_TYPE_MOB_KILL = auto()
    EVENT_SYSTEM_TYPE_NPC_REWARD = auto()
    EVENT_SYSTEM_TYPE_EVENT_MACHINE = auto()
    EVENT_SYSTEM_TYPE_COUNTING = auto()

    EVENT_SYSTEM_TYPE_COUNT = auto()

class eEVENT_SYSTEM_ACTION(IntEnum):
    EVENT_SYSTEM_ACTION_ITEM = auto()
    EVENT_SYSTEM_ACTION_MOB = auto()
    EVENT_SYSTEM_ACTION_BUFF = auto()
    EVENT_SYSTEM_ACTION_INVEN_INSERT = auto()
    EVENT_SYSTEM_ACTION_COUNTING = auto()
    EVENT_SYSTEM_ACTION_WPS = auto()

@dataclass  # was a struct
class sEVENT_DATA:
    self.eventId: "int" = None
    self.wCount: "WORD" = None
    self.keyEventStatus: "int" = None

# who GQ_EVENT_REWARD_ADD_REQ gives the reward to. A reward is per account: any character of it takes it once
class eEVENT_REWARD_ADD_TARGET(IntEnum):
    EVENT_REWARD_ADD_TARGET_CHAR = auto()  # the account of one character
    EVENT_REWARD_ADD_TARGET_ALL = auto()  # every account

@dataclass  # was a struct
class sEVENT_REWARD_INFO:
    self.eventTblidx: "TBLIDX" = None
    self.charId: "CHARACTERID" = None


@dataclass  # was a struct
class sEVENT_PC_NAME:
    def __init__(self):
        pass
    def __init__(self, id, name):
        charId = id
        memcpy(awchName, name, len(WCHAR) * (NTL_MAX_SIZE_CHAR_NAME + 1))

    self.charId: "CHARACTERID" = None
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]


@dataclass  # was a struct
class sSERVERSCRIPT_EVENTSTATUS_INFO:
    self.byGroup: "BYTE" = None
    self.byIndex: "BYTE" = None
    self.textTblidx: "TBLIDX" = None
    self.byType: "BYTE" = None

    union
        @dataclass  # was a struct
        class sNORMAL:
            pass  # TODO(snake): port the rest of this

        @dataclass  # was a struct
        class sMOBKILL_COUNT:
            self.spawnGroupId: "GROUPID" = None
            self.wMaxKillCount: "WORD" = None

        @dataclass  # was a struct
        class sSCRIPTEVENT_COUNT:
            self.eventId: "TBLIDX" = None
            self.wMaxCount: "WORD" = None

        sNormal: "sNORMAL" = None
        sMobKillCount: "sMOBKILL_COUNT" = None
        sScriptEventCount: "sSCRIPTEVENT_COUNT" = None


class eSERVERSCRIPT_EVENTSTATUS_TYPE(IntEnum):
    SERVERSCRIPT_EVENTSTATUS_NORMAL = auto()
    SERVERSCRIPT_EVENTSTATUS_MOBKILL_COUNT = auto()

    SERVERSCRIPT_EVENTSTATUS_SCRIPTEVENT_COUNT = auto()
    INVALID_SERVERSCRIPT_EVENTSTATUS_TYPE = 0xFF

@dataclass  # was a struct
class sSVRSCR_EVENTSTATUS_DATA:
    self.byGroup: "BYTE" = None
    self.byIndex: "BYTE" = None
    self.textTblidx: "TBLIDX" = None
    self.wpsId: "TBLIDX" = None
    self.eType: "eSERVERSCRIPT_EVENTSTATUS_TYPE" = None

    union
        @dataclass  # was a struct
        class sNORMAL:
            pass  # TODO(snake): port the rest of this

        @dataclass  # was a struct
        class sMOBKILL_COUNT:
            self.spawnGroupId: "GROUPID" = None
            self.wMaxKillCount: "WORD" = None

        @dataclass  # was a struct
        class sSCRIPTEVENT_COUNT:
            self.eventId: "TBLIDX" = None
            self.wMaxCount: "WORD" = None

        sNormal: "sNORMAL" = None
        sMobKillCount: "sMOBKILL_COUNT" = None
        sScriptEventCount: "sSCRIPTEVENT_COUNT" = None



# #pragma pack()
