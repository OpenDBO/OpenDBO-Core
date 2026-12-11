# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLDef.h` (260 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLDef.h
# Author		: HyungSuk, Jang
# Copyright	: (c)NTL
# Date			: 2005. 8. 10
# Abstract		: Simulation object entity base class
#
# Desc         :
#


# #ifndef __NTL_SLDEF_H__  (preprocessor? i barely know her)
__NTL_SLDEF_H__ = True

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////
# simulation object class type
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////

SERIAL_HANDLE = unsigned int
INVALID_SERIAL_ID = 0xffffffff

SYNCEVENT_HANDLE = unsigned int
INVALID_SYNCEVENT_ID = 0xffffffff

INVALID_SLCLASS_ID = 0xffffffff
MAX_SLCLASS_NAME = 32

INVALID_INDEX = 0xffffffff

CINEMATIC_HANDLE = void
INVALID_CINEMATIC_ID = 0x00000000

#--------------------------------------------------------------
# simulation class id

SLCLASS_AVATAR = 1 // myself
SLCLASS_PLAYER = 2 // other players
SLCLASS_NPC = 3
SLCLASS_MONSTER = 4
SLCLASS_PET = 5
SLCLASS_MASCOT = 6 // mascot
SLCLASS_WORLD_ITEM = 7
SLCLASS_SLOT_ITEM = 8
SLCLASS_SLOT_QUESTITEM = 9
SLCLASS_PROJECTILE = 10
SLCLASS_INFLUENCE = 11
SLCLASS_BUFF = 12
SLCLASS_SKILL = 13
SLCLASS_HTBSKILL = 14
SLCLASS_ACTIONSKILL = 15
SLCLASS_SYNC_STATUS = 16
SLCLASS_ITEM_ICON = 17
SLCLASS_QUESTITEM_ICON = 18
SLCLASS_BUFF_ICON = 19
SLCLASS_SKILL_ICON = 20
SLCLASS_HTBSKILL_ICON = 21
SLCLASS_ACTIONSKILL_ICON = 22
SLCLASS_MERCHANT_ITEM = 23
SLCLASS_TRIGGER_OBJECT = 24
SLCLASS_EVENT_OBJECT = 25
SLCLASS_VEHICLE = 26
SLCLASS_DYNAMIC_OBJECT = 27

MAX_SLCLASS = 27

#--------------------------------------------------------------
# simulation class name

SLCLASS_NAME_AVATAR = "Sob_Avatar"
SLCLASS_NAME_PLAYER = "Sob_Player"
SLCLASS_NAME_NPC = "Sob_Npc"
SLCLASS_NAME_MONSTER = "Sob_Monster"
SLCLASS_NAME_PET = "Sob_Pet"
SLCLASS_NAME_MASCOT = "Sob_Mascot"
SLCLASS_NAME_WORLD_ITEM = "Sob_WorldItem"
SLCLASS_NAME_SLOT_ITEM = "Sob_SlotItem"
SLCLASS_NAME_SLOT_QUESTITEM = "Sob_SlotQuestItem"
SLCLASS_NAME_PROJECTILE = "Sob_Projectile"
SLCLASS_NAME_INFLUENCE = "Sob_Influence"
SLCLASS_NAME_BUFF = "Sob_SlotBuff"
SLCLASS_NAME_SKILL = "Sob_SlotSkill"
SLCLASS_NAME_HTBSKILL = "Sob_SlotHTBSkill"
SLCLASS_NAME_ACTIONSKILL = "Sob_SlotActionSkill"
SLCLASS_NAME_DAMAGE_STATUS = "Sob_DamageStatus"
SLCLASS_NAME_ITEM_ICON = "Sob_ItemIcon"
SLCLASS_NAME_QUESTITEM_ICON = "Sob_QuestItemIcon"
SLCLASS_NAME_BUFF_ICON = "Sob_BuffIcon"
SLCLASS_NAME_SKILL_ICON = "Sob_SkillIcon"
SLCLASS_NAME_HTBSKILL_ICON = "Sob_HTBSkillIcon"
SLCLASS_NAME_ACTIONSKILL_ICON = "Sob_ActionSkillIcon"
SLCLASS_NAME_MERCHANT_ITEM = "Sob_MerchantItem"
SLCLASS_NAME_TRIGGER_OBJECT = "Sob_TriggerObject"
SLCLASS_NAME_EVENT_OBJECT = "Sob_EventObject"
SLCLASS_NAME_VEHICLE = "Sob_Vehicle"
SLCLASS_NAME_DYNAMIC_OBJECT = "Sob_DynamicObject"

#--------------------------------------------------------------
# simulation object fsm controller

SLCONTROLLER_PLYAER = 0x0001 // avatar control
SLCONTROLLER_PLAYER_SYNC = 0x0002 // player sync control
SLCONTROLLER_SERVER = 0x0004 // server control
SLCONTROLLER_SUMMON_PET = 0x0008 // summon pet that I control
SLCONTROLLER_ITEM_PET = 0x0010 // item pet that I control
SLCONTROLLER_VEHICLE = 0x0020 // Vehicle control
SLCONTROLLER_VEHICLE_SYNC = 0x0040 // Vehicle sysnc control

#--------------------------------------------------------------
# component types

COMPTYPE_MASCOT = 0x0001 // mascot component type

#--------------------------------------------------------------
# simulation object flags

SLFLAG_ADD_UPDATE = 0x00000001 // add to update
SLFLAG_UPDATE_PAUSE = 0x00000002 // pause update
SLFLAG_NOT_INPUT = 0x00000004 // cannot process input
SLFLAG_NOT_VISIBLE = 0x00000008 // Do not render.
SLFLAG_CAN_SKILLUSE = 0x00000010 // It is an object that can use skill.
SLFLAG_CAN_REVIVAL = 0x00000020 // Is it possible to resurrect?
SLFLAG_LUA_INTERLOCKING = 0x00000040 // link with lua.
SLFLAG_LUA_TRANSFORM_ENABLE = 0x00000080 // Is it possible to transform objects in lua?
SLFLAG_NOT_HITSHOCK = 0x00000100 // Do not use a hit shock.
SLFLAG_CAMERASHAKE_ENABLE = 0x00000200 // Is camera shake an available object?
SLFLAG_CAN_GROUND_FLY = 0x00000400 // An object that flies low along the terrain.
SLFLAG_OBJECT_COLLISION = 0x00000800 // object The object whose conflict should be handled.
SLFLAG_WEIGHT_ELAPSED_TIME = 0x00001000 // Quickly update an object to an invisible state (used by HTB)
SLFLAG_NOT_WORLD_HEIGHT_CHECK = 0x00002000 // Do not check the height.
SLFLAG_SERVER_SENDER = 0x00004000 // Is it the object to send a packet to the server?
# Usually it is sent from the fsm player controller, but sometimes it is sent from the state.
# Use in this case.
SLFLAG_TARGET_SELECT_GUI_UPDATE = 0x00008000 // Should I update the gui when I select target?
SLFLAG_TARGET_NEAR_APPROACH = 0x00010000 // When you select a target, you approach the nearest location.
SLFLAG_TARGET_TRIGGER_OPERATION = 0x00020000 // Should target trigger operation?
SLFLAG_NOT_TARGETED = 0x00040000 // Is the target an object?
SLFLAG_NOT_HIGHLIGHTED = 0x00080000 //Is target a highlightable object?
SLFLAG_CAN_SWIMMING = 0x00100000 // Objects that can swim
SLFLAG_HURT_NOT_HEADING_CHANGE = 0x00200000 // Do not look for objects to be attacked even if they are attacked.
SLFLAG_FALLING_ENABLE = 0x00400000 // Is it possible to use the falling state?
SLFLAG_CAN_AUTO_FOLLOW_TARGET = 0x00800000 // Is it appropriate as an automatic follow-up target?
SLFLAG_LARGE_FOOT_SOUND = 0x01000000 // Is it an object that sounds like a huge mob footprint?
SLFLAG_NOT_ALPHA_CAMERA_COLLI = 0x02000000 // Should the camera crash if it crashes?

#--------------------------------------------------------------
# simulation object actor flags

SLFLAG_ACTOR_HAVE_LIFE = 0x00000001
SLFLAG_ACTOR_HAVE_MOVEABLE = 0x00000002
SLFLAG_ACTOR_HAVE_BATTLE = 0x00000004
SLFLAG_ACTOR_HAVE_SOCIAL = 0x00000008
SLFLAG_ACTOR_CALC_HEIGHT = 0x00000010 // Set self flag if you need to recalculate the height.

#--------------------------------------------------------------
# object update priority

SLUPDATE_PRIORITY_CROWD = 11
SLUPDATE_PRIORITY_INPUT = 10
SLUPDATE_PRIORITY_SOB = 9
SLUPDATE_PRIORITY_CINEMATIC = 8
SLUPDATE_PRIORITY_STAGE = 1

#--------------------------------------------------------------
# name define

NTL_MAX_BONE_NAME = 32
NTL_MAX_EFFECT_NAME = 40
NTL_MAX_DIRECT_NAME = 32
NTL_MAX_PRIVATESHOP_NAME = 33
NTL_MAX_SPLINE_NAME = 32

#--------------------------------------------------------------
# warehouse index

NTL_COMMON_WAREHOUSE = 3

#--------------------------------------------------------------
# invalid value

NTL_INVALID_LP = 0xffffffff
NTL_INVALID_EP = 0xffffffff
NTL_INVALID_RP = 0xffffffff
NTL_INVALID_EXP = 0xffffffff
NTL_INVALID_LEVEL = 0xff
NTL_INVALID_VALUE = 0xffffffff

#--------------------------------------------------------------
# team infomation
class eDBO_TEAM(IntEnum):
    DBO_TEAM_MY_TEAM = auto()
    DBO_TEAM_ENEMY = auto()
    DBO_TEAM_NEUTRAILITY = auto()

    NUM_DBO_TEAM = auto()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////
# file / directory definition
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////

NTL_GAME_TABLE_DATA_XML_FOLDER = "devdata\\table"
NTL_GAME_TABLE_DATA_BIN_FOLDER = "data"
NTL_GAME_TABLE_DATA_ENC_FOLDER = "data"
NTL_GAME_DT_DATA_FILE = "property\\direct.dsf"
NTL_GAME_LUA_DATA_FOLDER = "script"


#--------------------------------------------------------------
# game development user key

NTL_GAME_DEVUSER_KEY = "devmaster.xml"


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////
# memory pool macro
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////

# default state machine pool Define the number.
NTL_DEFAULT_MEMORY_POOL = 50
NTL_SMALL_MEMORY_POOL = 10
NTL_LARGE_MEMORY_POOL = 100
NTL_HARD_LARGE_MEMORY_POOL = 500

DECLEAR_MEMORY_POOL = lambda class_name, blocksize: None
\
static RwInt32 m_i##class_name##AddRef
\
static RwFreeList *m_p##class_name##FreeList
\
void* operator new(size_t size) \
{ \
if m_p##class_name##FreeList == None:
    \
{ \
m_p##class_name##FreeList = RwFreeListCreate(len(class_name), blocksize, 16, rwMEMHINTDUR_GLOBAL); \
\
m_i##class_name##AddRef += 1
\
return RwFreeListAlloc(m_p##class_name##FreeList, rwMEMHINTDUR_GLOBAL); \
\
void operator delete(void *pObj) \
{ \
if m_p##class_name##FreeList:
    \
{ \
RwFreeListFree(m_p##class_name##FreeList, pObj); \
m_i##class_name##AddRef -= 1
\
if m_i##class_name##AddRef <= 0:
    \
{ \
RwFreeListDestroy(m_p##class_name##FreeList); \
m_p##class_name##FreeList = None
\
\
\


DEFINITION_MEMORY_POOL = lambda class_name: None
RwInt32 class_name.m_i##class_name##AddRef = 0
\
RwFreeList* class_name.m_p##class_name##FreeList = 0


# #endif
