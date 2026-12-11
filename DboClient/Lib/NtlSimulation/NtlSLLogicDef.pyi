# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLLogicDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLLogicDef.h` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLLogicDef.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 10
# Abstract		: Simulation game logic definition
#
# Desc         :
#

# #ifndef __NTL_SLLOGIC_DEF_H__  (preprocessor? i barely know her)
__NTL_SLLOGIC_DEF_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////
# keyboard move flag
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////

NTL_BIT_FRONT_MOVE = 0x01
NTL_BIT_BACK_MOVE = 0x04
NTL_BIT_LEFT_MOVE = 0x10
NTL_BIT_RIGHT_MOVE = 0x20

NTL_BIT_TURN_LEFT_MOVE = 0x02
NTL_BIT_TURN_RIGHT_MOVE = 0x08

NTL_BIT_LF_MOVE = 0x03 // move front turn left
NTL_BIT_LB_MOVE = 0x06 // move back turn left
NTL_BIT_RF_MOVE = 0x09 // move front turn right
NTL_BIT_RB_MOVE = 0x0c // move back turn right

NTL_BIT_FL_MOVE = 0x11 // move front and left
NTL_BIT_FR_MOVE = 0x21 // move front and right
NTL_BIT_BL_MOVE = 0x14 // move back and left
NTL_BIT_BR_MOVE = 0x24 // move back and right

NTL_BIT_LL_MOVE = 0x12 // move left turn left
NTL_BIT_LR_MOVE = 0x18 // move left turn right
NTL_BIT_RL_MOVE = 0x22 // move right turn left
NTL_BIT_RR_MOVE = 0x28 // move right turn right

NTL_BIT_DOWN_MOVE = 0x07 // move down while flying

NTL_BIT_FB_MOVE = 0x05


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////
# game logic define
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////
# world item pick range
NTL_WORLD_ITEM_PICK_RANGE = 1.0
NTL_WORLD_ITEM_AUTOLOOTING_RANGE = 10.0

#//////////////////////////////////////////////////////////////////////
# world height data stuff
@dataclass  # was a struct
class _SWorldHeightStuff:
    self.bWaterAttr: "RwBool" = None
    self.fFinialHeight: "RwReal" = None
    self.fWorldHeight: "RwReal" = None
    self.fWaterHeight: "RwReal" = None

#//////////////////////////////////////////////////////////////////////
# skill area sort stuff
@dataclass  # was a struct
class SSkillAreaSortStuff:
    self.fDist: "RwReal" = None
    self.hSerialId: "SERIAL_HANDLE" = None


#//////////////////////////////////////////////////////////////////////
# swimming offseet
NTL_ACTOR_SWIMMIG_OFFSET_RATE = 0.5


#//////////////////////////////////////////////////////////////////////
# npc
NTL_NPC_COMMUNITY_OUT_RANGE = 5.0

#//////////////////////////////////////////////////////////////////////
# trigger object
NTL_TRIGGER_COMMUNITY_IN_RANGE = 3.0
NTL_TRIGGER_COMMUNITY_OUT_RANGE = 5.0

#//////////////////////////////////////////////////////////////////////
# dyanmic object
NTL_DYNAMIC_COMMUNITY_IN_RANGE = 3.0;
NTL_DYNAMIC_COMMUNITY_OUT_RANGE = 5.0;

#//////////////////////////////////////////////////////////////////////
# character edge weight value
NTL_CHARACTER_EDGE_WEIGHT_DIST = 200.0

#//////////////////////////////////////////////////////////////////////
# name color
NTL_BUS_NICK_NAME_COLOR = RGB(176, 254, 90)
NTL_NPC_NICK_NAME_COLOR = RGB(255, 255, 104)
NTL_PLAYER_NAME_COLOR = RGB(255, 185, 83) // 2008. 3. 11 by Kell
NTL_PARTY_NAME_COLOR = RGB(81, 231, 190)
NTL_GUILD_NAME_COLOR = RGB(255, 244, 122)
NTL_MONSTER_NAME_COLOR = RGB(255, 255, 0)
# tw: script\SLConfig.xml monster colors (COMBAT_POWER by level gap, TYPE by mob grade)
NTL_MONSTER_NAME_COLOR_EVEN = RGB(255, 238, 47) // level gap below 2, hardcoded in tw
NTL_MONSTER_NAME_COLOR_STRONG = RGB(255, 150, 37) // mob 2-4 levels above
NTL_MONSTER_NAME_COLOR_VERY_STRONG = RGB(255, 24, 0) // mob 5+ levels above
NTL_MONSTER_NAME_COLOR_WEAKNESS = RGB(136, 243, 32) // mob 2-4 levels below
NTL_MONSTER_NAME_COLOR_VERY_WEAKNESS = RGB(160, 160, 160) // mob 5+ levels below
NTL_MONSTER_NAME_COLOR_SUPER = RGB(94, 219, 255)
NTL_MONSTER_NAME_COLOR_ULTRA = RGB(29, 157, 255)
NTL_MONSTER_NAME_COLOR_BOSS = RGB(162, 41, 255)
NTL_MONSTER_NAME_COLOR_HERO = RGB(253, 80, 255)
NTL_NPC_NAME_COLOR = RGB(255, 255, 255)
NTL_PET_NAME_COLOR = RGB(255, 255, 255)
NTL_OBJ_NAME_COLOR = RGB(255, 255, 255)
NTL_TITLE_NAME_COLOR = RGB(157, 255, 5)
NTL_PVP_NAME_COLOR = RGB(255, 0, 0)


#//////////////////////////////////////////////////////////////////////
# battle
NTL_PHYSIC_ATTACK_TARGET_HEGITH = 0.7
NTL_ENERGY_ATTACK_TARGET_HEGITH = 0.7

#//////////////////////////////////////////////////////////////////////
# quest mark type
class EQuestMarkType(IntEnum):
    EQuestMarkNone = auto()
    EQuestMarkNew = auto()  # quest가 시작이지만 거리가 멀때.
    EQuestMarkProgress = auto()  # quest가 진행중일때
    EQuestMarkReward = auto()  # quest가 보상중일때
    EQuestMarkVisit = auto()  # quest 중 방문 서버 이벤트가 동작 중인 경우
    EQuestMarkBalloonNew = auto()  # quest가 시작이지만, 거리가 가까울때

class EQuestMarkFlag(IntEnum):
    EQuestMarkFlagNew = (1<< EQuestMarkNew)
    EQuestMarkFlagProgress = (1<< EQuestMarkProgress)
    EQuestMarkFlagReward = (1<< EQuestMarkReward)
    EQuestMarkFlagVisit = (1<< EQuestMarkVisit)

NTL_QUEST_MARK_BALLOON_DIST = 25.0

#//////////////////////////////////////////////////////////////////////
# collision

NTL_CHARACTER_COLLI_NONE = 0
NTL_CHARACTER_COLLI_OBJECT = 1
NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT = 2
NTL_CHARACTER_COLLI_OBJECT_JUMP = 3 ///< When colliding in an upward direction

# #endif
