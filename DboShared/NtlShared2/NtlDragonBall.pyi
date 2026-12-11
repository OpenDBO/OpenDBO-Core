# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlDragonBall.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlDragonBall.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#updated 4.12.2014
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

# #pragma pack(1)
class eSCHEDULE_EVENT_TYPE(IntEnum):
    SCHEDULE_EVENT_TYPE_BASIC_DRAGONBALL = auto()  # Basic Dragon Ball collection
    SCHEDULE_EVENT_TYPE_NORMAL_DRAGONBALL = auto()
    SCHEDULE_EVENT_TYPE_LEGENDARY_DRAGONBALL = auto()
    SCHEDULE_EVENT_TYPE_EVENT_DRAGONBALL = auto()
    SCHEDULE_EVENT_TYPE_BATTLE_DRAGONBALL = auto()

    SCHEDULE_EVENT_TYPE_COUNT = auto()

    SCHEDULE_EVENT_TYPE_FIRST = SCHEDULE_EVENT_TYPE_BASIC_DRAGONBALL
    SCHEDULE_EVENT_TYPE_LAST = SCHEDULE_EVENT_TYPE_BATTLE_DRAGONBALL

@dataclass  # was a struct
class sSCHEDULE_INFO:
    self.byEventType: "BYTE" = None  #eSCHEDULE_EVENT_TYPE
    self.nStartTime: "__int64" = None
    self.nEndTime: "__int64" = None
    self.nMainTerm: "int" = None
    self.nSubTerm: "int" = None
    self.byTermType: "BYTE" = None  #eSCHEDULE_TERM_TYPE
    self.tCreateTime: "sDBO_TIME" = None

class eCOLLECT_STATE(IntEnum):
    COLLECT_STATE_NONE = 0
    COLLECT_STATE_DB_UI_OK = auto()
    COLLECT_STATE_DRAGON_OUT = auto()
    COLLECT_STATE_DRAGON_DESPAWN = auto()

    COLLECT_STATE_COUNT = auto()

    COLLECT_STATE_FIRST = COLLECT_STATE_DB_UI_OK
    COLLECT_STATE_LAST = COLLECT_STATE_DRAGON_DESPAWN

@dataclass  # was a struct
class sCOLLECT_BRIEF:
    self.charId: "CHARACTERID" = None
    self.byState: "BYTE" = None  # Progress
    self.dwTick: "DWORD" = None  # Processing time
    self.hDragon: "HOBJECT" = None  # shenron handle
    self.asData = [None] * NTL_ITEM_MAX_DRAGONBALL  # was sITEM_DELETE_DATA[NTL_ITEM_MAX_DRAGONBALL]  # Dragon ball to be cleared
    self.hAltar: "HOBJECT" = None
    self.byBallType: "BYTE" = None

class eDRAGONBALL_REWARD_TYPE(IntEnum):
    DRAGONBALL_REWARD_TYPE_ITEM = auto()
    DRAGONBALL_REWARD_TYPE_SKILL = auto()
    DRAGONBALL_REWARD_TYPE_ZENNY = auto()
    DRAGONBALL_REWARD_TYPE_HTB = auto()

class eDRAGON_BALL_TYPE(IntEnum):
    DRAGON_BALL_TYPE_NONE = 0
    DRAGON_BALL_TYPE_BASIC = auto()
    DRAGON_BALL_TYPE_NORMAL = auto()
    DRAGON_BALL_TYPE_LEGENDARY = auto()
    DRAGON_BALL_TYPE_EVENT = auto()
    DRAGON_BALL_TYPE_BATTLE = auto()

    DRAGON_BALL_TYPE_COUNT = auto()
    DRAGON_BALL_TYPE_FIRST = DRAGON_BALL_TYPE_BASIC
    DRAGON_BALL_TYPE_LAST = DRAGON_BALL_TYPE_BATTLE

DBO_MAX_TIMER_DB_UI_OK = 3 * 60 * 1000  # 3Minute

DBO_MAX_TIMER_DRAGON_OUT = 6000  # 10Second

DBO_MAX_TIMER_DRAGON_DESPAWN = 6000  # 5Second

DBO_MAX_DRAGONBALL_BASIC_MOB_LEVEL = 20  # 20 레벨 미만만

DBO_DRAGONBALL_SCRAMBLE_JOIN_LEVEL = 45
DBO_DRAGONBALL_SCRAMBLE_JOIN_BONUS = 15
DBO_BATTLE_DRAGONBALL_FIRST_TBLIDX = 200041  # 1 star battle dragonball (dragonball scramble)
DBO_BATTLE_DRAGONBALL_LAST_TBLIDX = 200047  # 7 star

DBO_MAX_WORLD_DRAGONBALLDROP = 5

DBO_DRAGONBALL_EVENT_DROP_LEVEL_DIFF = 5


class eDRAGONBALLSCRAMBLE_MESSAGE(IntEnum):
    DRAGONBALLSCRAMBLE_MESSAGE_ENTER_PK_FORBIDDEN_AREA = 0
    DRAGONBALLSCRAMBLE_MESSAGE_ADD_MUDOSA_POINT = auto()
    DRAGONBALLSCRAMBLE_MESSAGE_PARTY_LEAVE = auto()

# GU_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY::wSeasonState
class eDRAGONBALLSCRAMBLE_SEASON_STATE(IntEnum):
    DRAGONBALLSCRAMBLE_SEASON_STATE_REFRESH = 0  # sent to a participant after joining or entering the game
    DRAGONBALLSCRAMBLE_SEASON_STATE_START = auto()
    DRAGONBALLSCRAMBLE_SEASON_STATE_COOLTIME = auto()  # battle dragonballs turned into stone
    DRAGONBALLSCRAMBLE_SEASON_STATE_END = auto()


# #pragma pack()
#-----------------------------------------------------------------------------------
