# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlWorld.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlWorld.h` (240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlWorld.h
#
#	Begin		:	2006-11-15
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)


NUM_WORLD_COUNT = 24

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------

# Game World Rules
class eGAMERULE_TYPE(IntEnum):
    GAMERULE_NORMAL = auto()  # normal world
    GAMERULE_RANKBATTLE = auto()  # ranking battle
    GAMERULE_MUDOSA = auto()  # 천하제일무도회장
    GAMERULE_DOJO = auto()  # dojo
    GAMERULE_RAID = auto()  # Raid
    GAMERULE_HUNT = auto()  # ultimate dungeon
    GAMERULE_TIMEQUEST = auto()  # time quest
    GAMERULE_TUTORIAL = auto()  # tutorial
    GAMERULE_MINORMATCH = auto()  # budokai minor match
    GAMERULE_MAJORMATCH = auto()  # budokai major match
    GAMERULE_FINALMATCH = auto()  # budokai final match
    GAMERULE_TEINKAICHIBUDOKAI = auto()  # budokai world
    GAMERULE_TLQ = auto()  # tlq
    GAMERULE_DWC = auto()
    GAMERULE_CCBATTLEDUNGEON = auto()  # ccbd
    GAMERULE_SKD = auto()  #sky dungeon

    GAMERULE_TYPE_COUNT = auto()
    INVALID_GAMERULE = 0xFFFFFFFF  # invalid

# WorldPlay Executer
class eWORLDPLAY_EXECUTER_TYPE(IntEnum):
    WORLDPLAY_EXECUTER_TS = auto()
    WORLDPLAY_EXECUTER_WPS = auto()
    WORLDPLAY_EXECUTER_TLQ = auto()
    WORLDPLAY_EXECUTER_STATIC_WORLD = auto()
    WORLDPLAY_EXECUTER_DYNAMIC_WORLD = auto()
    WORLDPLAY_EXECUTER_OBJECTTRIGGER = auto()
    WORLDPLAY_EXECUTER_ITEM_USE_BY_LOCATION = auto()

    WORLDPLAY_EXECUTER_TYPE_COUNT = auto()
    INVALID_WORLDPLAY_EXECUTER_TYPE = 0xff


# World Play Share Type
class eWORLDPLAY_SHARE_TYPE(IntEnum):
    WORLDPLAY_SHARE_NONE = auto()
    WORLDPLAY_SHARE_INDIVIDUAL = auto()
    WORLDPLAY_SHARE_PARTY = auto()

    WORLDPLAY_SHARE_TYPE_COUNT = auto()
    INVALID_WORLDPLAY_SHARE_TYPE = 0xff


#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
# 월드 관련 정의
#-----------------------------------------------------------------------------------
NTL_DUMMY_AREA_WIDTH_IN_WORLD = 512.0  # in meters

DBO_MAX_WAYPOINT_COUNT = 255
#-----------------------------------------------------------------------------------

DYNAMIC_WORLD_SEPARATOR = 10000
MAX_DYNAMIC_WORLD_CREATE_COUNT = 1000

#-----------------------------------------------------------------------------------
# 월드 관련 함수
#-----------------------------------------------------------------------------------
def MakeTriggerObjectHandle(hWorldTriggerObjectOffset, dwTriggerObjectSequence) -> "HOBJECT": ...

def NtlGetGameRuleTypeString(byRuleType) -> "char": ...
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
# 월드 관련 packet structure
#-----------------------------------------------------------------------------------
# #pragma pack(1)

class eDBO_WORLDZONE_FUNC(IntEnum):
    eDBO_WORLDZONE_FUNC_LEVEL_0120 = 0x1
    eDBO_WORLDZONE_FUNC_LEVEL_2130 = 0x2
    eDBO_WORLDZONE_FUNC_LEVEL_3150 = 0x4
    eDBO_WORLDZONE_FUNC_LEVEL_5155 = 0x8
    eDBO_WORLDZONE_FUNC_LEVEL_5660 = 0x10

class eCONTENTSONOFF_INDEX(IntEnum):
    CONTENTSONOFF_WESTCITY_PORTAL = 0
    CONTENTSONOFF_ZONE_2130_TRIGGER = auto()
    CONTENTSONOFF_ZONE_3150_TRIGGER = auto()
    CONTENTSONOFF_ZONE_5155_TRIGGER = auto()
    CONTENTSONOFF_ZONE_5660_TRIGGER = auto()
    CONTENTSONOFF_UD1_TRIGGER = auto()
    CONTENTSONOFF_UD2_TRIGGER = auto()
    CONTENTSONOFF_UD3_TRIGGER = auto()
    CONTENTSONOFF_UD4_TRIGGER = auto()
    CONTENTSONOFF_UD5_TRIGGER = auto()
    CONTENTSONOFF_UD6_TRIGGER = auto()
    CONTENTSONOFF_TMQ1_1_NPC = auto()
    CONTENTSONOFF_TMQ1_2_NPC = auto()
    CONTENTSONOFF_TMQ1_3_NPC = auto()
    CONTENTSONOFF_TMQ1_4_NPC = auto()
    CONTENTSONOFF_TMQ2_1_NPC = auto()
    CONTENTSONOFF_TMQ2_2_NPC = auto()
    CONTENTSONOFF_TMQ2_3_NPC = auto()
    CONTENTSONOFF_TMP = auto()
    CONTENTSONOFF_FREEBATTLE = auto()
    CONTENTSONOFF_RANKBATTLE = auto()
    CONTENTSONOFF_DOJO = auto()
    CONTENTSONOFF_MASCOT = auto()
    CONTENTSONOFF_HOIPOIMIX = auto()
    CONTENTSONOFF_DUNGEON001_WORLD = auto()
    CONTENTSONOFF_DUNGEON001_TRIGGER = auto()
    CONTENTSONOFF_DUNGEON002_NPC = auto()
    CONTENTSONOFF_DUNGEON003_TRIGGER = auto()
    CONTENTSONOFF_DUNGEON004_WORLD = auto()
    CONTENTSONOFF_DUNGEON004_TRIGGER = auto()
    CONTENTSONOFF_DUNGEON006_TRIGGER = auto()
    CONTENTSONOFF_DUNGEON007_TRIGGER = auto()
    CONTENTSONOFF_WZONE1_NPC = auto()
    CONTENTSONOFF_BDUNGEON001_TRIGGER = auto()
    CONTENTSONOFF_DWC = auto()
    CONTENTSONOFF_DB_SCRAMBLE = auto()
    CONTENTSONOFF_CCBD = auto()
    CONTENTSONOFF_QUESTTYPE_BITFLAG = auto()
    CONTENTSONOFF_CONTENTS_CONDITION = auto()
    CONTENTSONOFF_CHARDATA_HISTORY = auto()
    CONTENTSONOFF_UD1_HELP = auto()
    CONTENTSONOFF_TMQ1_1_HELP = auto()
    CONTENTSONOFF_TMP_HELP = auto()
    CONTENTSONOFF_FREEBATTLE_HELP = auto()
    CONTENTSONOFF_RANKTITLE_HELP = auto()
    CONTENTSONOFF_DOJO_HELP = auto()
    CONTENTSONOFF_MASCOT_HELP = auto()
    CONTENTSONOFF_DWC_HELP = auto()
    CONTENTSONOFF_DB_SCRAMBLE_HELP = auto()
    CONTENTSONOFF_CHARDATA_HISTORY_HELP = auto()

    CONTENTSONOFF_COUNT = auto()
    CONTENTSONOFF_FIRST = CONTENTSONOFF_WESTCITY_PORTAL
    CONTENTSONOFF_LAST = CONTENTSONOFF_COUNT - 1

class eQUESTONOFF_FLAG(IntEnum):
    QUESTONOFF_YAHHOI_WEST = 0x0
    QUESTONOFF_PORUNGA_ROCKS_NORTH = auto()
    QUESTONOFF_FRAFRAN_DESERT_NORTH = auto()
    QUESTONOFF_KARIN_FOREST = auto()
    QUESTONOFF_WEST_LAND = auto()
    QUESTONOFF_YAHHOI_EAST = auto()
    QUESTONOFF_MUSHROOM_ROCKS_NORTH = auto()
    QUESTONOFF_MUSHROOM_ROCKS_SOUTH = auto()
    QUESTONOFF_OSORO_SHIMA = auto()
    QUESTONOFF_UD01 = auto()
    QUESTONOFF_UD02 = auto()
    QUESTONOFF_UD03 = auto()
    QUESTONOFF_UD04 = auto()
    QUESTONOFF_UD05 = auto()
    QUESTONOFF_MARKET = auto()
    QUESTONOFF_FREEBATTLE = auto()
    QUESTONOFF_RANKBATTLE = auto()
    QUESTONOFF_MASCOT = auto()
    QUESTONOFF_HOIPOI_MIX = auto()
    QUESTONOFF_CONVERT_CLASS = auto()
    QUESTONOFF_DWC = auto()
    QUESTONOFF_CCBD_MAIL = auto()
    QUESTONOFF_PORUNGA_ROCKS_SOUTH = auto()

    QUESTONOFF_COUNT = auto()
    QUESTONOFF_INVALID = 0xFFFFFFFF

@dataclass  # was a struct
class sBATTLEDUNGEON_RULE_INFO:
    self.bLpRegen: "bool" = None
    self.bEpRegen: "bool" = None
    self.bItemDrop: "bool" = None
    self.bItemUse: "bool" = None
    self.bExpAdd: "bool" = None

@dataclass  # was a struct
class sGAME_RULE_INFO:
    self.byRuleType: "BYTE" = None  # eGAMERULE_TYPE
    union
        sTimeQuestRuleInfo: "sTIMEQUEST_RULE_INFO" = None
        sBattleDungeonRuleInfo: "sBATTLEDUNGEON_RULE_INFO" = None


@dataclass  # was a struct
class sWORLD_INFO:
    self.worldID: "WORLDID" = None  # Worlds instance handle
    self.tblidx: "TBLIDX" = None  # World Table Index
    self.hTriggerObjectOffset: "HOBJECT" = None  # Start trigger object handle value (will create an object in the object table to trigger the start handle when creating a table code + number)
    self.sRuleInfo: "sGAME_RULE_INFO" = None

@dataclass  # was a struct
class sWORLD_ZONE_INFO:
    self.zoneId: "ZONEID" = None
    self.bIsDark: "bool" = None

# #pragma pack()
#-----------------------------------------------------------------------------------
