# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorDef.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorDef.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 22
# Abstract		: actor behavior definition stuff
#
# Desc         :
#

# #ifndef __NTL_BEHAVIORDEF_H__  (preprocessor? i barely know her)
__NTL_BEHAVIORDEF_H__ = True

NTL_MAX_BEHAVIOR_NAME = 32

NTL_BEHID_INVALID = 0

# character behavior id
NTL_BEID_CHAR_SPAWN = 1000
NTL_BEID_CHAR_GROUNDMOVE = 1001
NTL_BEID_CHAR_GROUNDADJUSTMOVE = 1002
NTL_BEID_CHAR_SWIMMINGMOVE = 1003
NTL_BEID_CHAR_JUMP = 1004
NTL_BEID_CHAR_SMOOTHHEADING = 1005
NTL_BEID_CHAR_NORMALATTACK = 1006
NTL_BEID_CHAR_FALLDOWNATTACK = 1007
NTL_BEID_CHAR_PUSHFOLLOW = 1008
NTL_BEID_CHAR_PUSH = 1009
NTL_BEID_CHAR_SLIDING = 1010
NTL_BEID_CHAR_SHOCK = 1011
NTL_BEID_CHAR_KNOCKDOWN = 1012
NTL_BEID_CHAR_HURT = 1013
NTL_BEID_CHAR_HURTTOSS_UP = 1014
NTL_BEID_CHAR_HURTTOSS_DOWN = 1015
NTL_BEID_CHAR_HOMING_UP = 1016
NTL_BEID_CHAR_HOMING_DOWN = 1017
NTL_BEID_CHAR_JUMPING_UP = 1018
NTL_BEID_CHAR_JUMPING_DOWN = 1019
NTL_BEID_CHAR_BUS_MOVE = 1020
NTL_BEID_CHAR_AIR_MOVE = 1021
NTL_BEID_CHAR_BATTLE_ADJUST_MOVE = 1022 // tw ids
NTL_BEID_CHAR_STRETCH_ATTACK = 1023

# vehicle behavior id
NTL_BEID_VEHICLE_MOVE = 1100

# MASCOT
NTL_BEID_MASCOT_IDLE = 1200
NTL_BEID_MASCOT_DIRECT_ANIM = 1201
NTL_BEID_MASCOT_MOVE = 1202


# character behavior name
NTL_BENAME_CHAR_SPAWN = "Behavior_Spawn"
NTL_BENAME_CHAR_GROUNDMOVE = "Behavior_GroundMove"
NTL_BENAME_CHAR_GROUNDADJUSTMOVE = "Behavior_GroundAdjustMove"
NTL_BENAME_CHAR_SWIMMNGMOVE = "Behavior_SwimmingMove"
NTL_BENAME_CHAR_JUMP = "Behavior_Jump"
NTL_BENAME_CHAR_SMOOTHHEADING = "Behavior_SmoothHeading"
NTL_BENAME_CHAR_NORMALATTACK = "Behavior_NormalAttack"
NTL_BENAME_CHAR_FALLDOWNATTACK = "Behavior_FallDownAttack"
NTL_BENAME_CHAR_PUSHFOLLOW = "Behavior_PushFollow"
NTL_BENAME_CHAR_PUSH = "Behavior_Push"
NTL_BENAME_CHAR_SLIDING = "Behavior_Sliding"
NTL_BENAME_CHAR_SHOCK = "Behavior_Shock"
NTL_BENAME_CHAR_KNOCKDOWN = "Behavior_KnownDown"
NTL_BENAME_CHAR_HURT = "Behavior_Hurt"
NTL_BENAME_CHAR_HURTTOSS_UP = "Behavior_HurtTossUp"
NTL_BENAME_CHAR_HURTTOSS_DOWN = "Behavior_HurtTossDown"
NTL_BENAME_CHAR_HOMING_UP = "Behavior_HomingUp"
NTL_BENAME_CHAR_HOMING_DOWN = "Behavior_HomingDown"
NTL_BENAME_CHAR_JUMPING_UP = "Behavior_JumpingUp"
NTL_BENAME_CHAR_JUMPING_DOWN = "Behavior_JumpingDown"
NTL_BENAME_CHAR_BUS_MOVE = "Behavior_BusMove"
NTL_BENAME_CHAR_AIR_MOVE = "Behavior_Air_Move"

NTL_BENAME_VEHICLE_MOVE = "Behavior_VehicleMove"

# new
NTL_BENAME_STRETCH_ATTACK = "Behavior_StretchAttack"
NTL_BENAME_LINKED_TARGET_EFFECT = "Behavior_LinkedTargetEffect"
NTL_BENAME_BATTLE_ADJUST_MOVE = "Behavior_BattleAdjustMove"
NTL_BENAME_MASCOT_IDLE = "Behavior_MascotIdle"
NTL_BENAME_MASCOT_DIRECT_ANIM = "Behavior_MascotDirectAnim"
NTL_BENAME_MASCOT_MOVE = "Behavior_MascotMove"


# projectile behavior id
NTL_BEID_PROJ_BALL = 2000
NTL_BEID_PROJ_BEAM = 2001
NTL_BEID_PROJ_HISSHIDAN = 2002
NTL_BEID_PROJ_HELLZONE_GRENADE = 2003
NTL_BEID_PROJ_MULTI_HISSHIDAN = 2004
NTL_BEID_PROJ_MAGARE = 2005
NTL_BEID_PROJ_STEAL = 2010



# projectile behavior name
NTL_BENAME_PROJ_BALL = "Behavior_ProjBall"
NTL_BENAME_PROJ_BEAM = "Behavior_ProjBeam"
NTL_BENAME_PROJ_HISSHIDAN = "Behavior_ProjHisshidan"
NTL_BENAME_PROJ_HELLZONE_GRENADE = "Behavior_ProjHellzone"
NTL_BENAME_PROJ_STEAL = "Behavior_ProjSteal"
NTL_BENAME_PROJ_MULTI_HISSHIDAN = "Behavior_ProjMultiHisshidan"
NTL_BENAME_PROJ_MAGARE = "Behaviot_ProjMagare"

# actor 좌표 보정에 대한 정보
NTL_POSITION_JUMPING_LIMIT = 10.0

# #endif
