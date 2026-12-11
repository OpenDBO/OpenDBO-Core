# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCharacterState.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlCharacterState.cpp` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlCharacterState.cpp
#
#	Begin		:	2006-05-22
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlCharacterState import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
const char * s_character_state_string[ CHARSTATE_COUNT ] =
    "CHARSTATE_SPAWNING",
    "CHARSTATE_DESPAWNING",
    "CHARSTATE_STANDING",
    "CHARSTATE_SITTING",
    "CHARSTATE_FAINTING",
    "CHARSTATE_CAMPING",
    "CHARSTATE_LEAVING",

    "CHARSTATE_MOVING",
    "CHARSTATE_DESTMOVE",
    "CHARSTATE_FOLLOWING",
    "CHARSTATE_FALLING",
    "CHARSTATE_DASH_PASSIVE",
    "CHARSTATE_TELEPORTING",
    "CHARSTATE_SLIDING",
    "CHARSTATE_KNOCKDOWN",

    "CHARSTATE_FOCUSING",
    "CHARSTATE_CASTING",
    "CHARSTATE_SKILL_AFFECTING",
    "CHARSTATE_KEEPING_EFFECT",
    "CHARSTATE_CASTING_ITEM",

    "CHARSTATE_STUNNED",
    "CHARSTATE_SLEEPING",
    "CHARSTATE_PARALYZED",

    "CHARSTATE_HTB",
    "CHARSTATE_SANDBAG",
    "CHARSTATE_CHARGING",
    "CHARSTATE_GUARD",

    "CHARSTATE_PRIVATESHOP",  #  [7/16/2007 SGpro]
    "CHARSTATE_DIRECT_PLAY",
    "CHARSTATE_OPERATING",
    "CHARSTATE_RIDEON",
    "CHARSTATE_TURNING",

    "CHARSTATE_AIR_JUMP",
    "CHARSTATE_AIR_DASH_ACCEL",


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
const char * s_character_aspect_string[ ASPECTSTATE_COUNT ] =
    "ASPECTSTATE_SUPER_SAIYAN",
    "ASPECTSTATE_PURE_MAJIN",
    "ASPECTSTATE_GREAT_NAMEK",
    "ASPECTSTATE_KAIOKEN",
    "ASPECTSTATE_SPINNING_ATTACK",
    "ASPECTSTATE_VEHICLE",
    "ASPECTSTATE_ROLLING_ATTACK",


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
const char * s_character_condition_string[ CHARCONDITION_COUNT ] =
    "CHARCOND_INVISIBLE",
    "CHARCOND_HIDING_KI",
    "CHARCOND_INVINCIBLE",
    "CHARCOND_TAUNT",
    "CHARCOND_ATTACK_DISALLOW",
    "CHARCOND_TRANSPARENT",
    "CHARCOND_CANT_BE_TARGETTED",
    "CHARCOND_DIRECT_PLAY",

    "CHARCOND_BLEEDING",
    "CHARCOND_POISON",
    "CHARCOND_STOMACHACHE",
    "CHARCOND_CONFUSED",
    "CHARCOND_TERROR",
    "CHARCOND_BARRIER",
    "CHARCOND_DAMAGE_REFLECTION",

    "CHARCOND_AFTEREFFECT",
    "CHARCOND_CHARGING_BLOCKED",
    "CHARCOND_FAKE_DEATH",
    "CHARCOND_NULLIFIED_DAMAGE",

    "CHARCOND_MOB_ROLE",

    "CHARCOND_CLICK_DISABLE",
    "CHARCOND_CLIENT_UI_DISABLE",


#-----------------------------------------------------------------------------------
# 상태 관련 함수 정의 :
#-----------------------------------------------------------------------------------
def NtlGetCharStateString(byStateID) -> "char":
    if byStateID >= CHARSTATE_COUNT:
        return "UNDEFINED_CHAR_STATE"

    return s_character_state_string[ byStateID ]


#-----------------------------------------------------------------------------------
# 상태 관련 함수 정의 :
#-----------------------------------------------------------------------------------
def NtlGetAspectStateString(byStateID) -> "char":
    if byStateID >= ASPECTSTATE_COUNT:
        return "UNDEFINED_ASPECT_STATE"

    return s_character_aspect_string[ byStateID ]


#-----------------------------------------------------------------------------------
# 상태 관련 함수 정의 :
#-----------------------------------------------------------------------------------
def NtlGetConditionStateString(byStateID) -> "char":
    if byStateID >= CHARCONDITION_COUNT:
        return "UNDEFINED_CONDITION_STATE"

    return s_character_condition_string[ byStateID ]
