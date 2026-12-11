# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMDef.h` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMDef.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 18
# Abstract		: Finite state machine definition
#
# Desc         :
#

# #ifndef __NTL_FSM_DEF_H__  (preprocessor? i barely know her)
__NTL_FSM_DEF_H__ = True


# FSMSN => finite state machine state name의 약어.

NTL_FSMSID_INVALID = 0
NTL_FSMSID_CREATE = 1
NTL_FSMSID_SPAWN = 2
NTL_FSMSID_IDLE = 3
NTL_FSMSID_MOVE = 4
NTL_FSMSID_SWIMMING = 5
NTL_FSMSID_ADJUSTMOVE = 6
NTL_FSMSID_DASH = 7
NTL_FSMSID_JUMP = 8
NTL_FSMSID_FALLING = 9
NTL_FSMSID_CHARGING = 10
NTL_FSMSID_BLOCKING = 11
NTL_FSMSID_SITDOWN = 12 // 13 in tw
NTL_FSMSID_SIT = 13
NTL_FSMSID_STANDUP = 14
NTL_FSMSID_SMOOTH_HEADING = 15
NTL_FSMSID_TRIGGER_OPERATE = 16
NTL_FSMSID_FOLLOW = 17
NTL_FSMSID_FIGHTING_FOLLOW = 18
NTL_FSMSID_FIGHTING_POSE = 19
NTL_FSMSID_FIGHTING = 20
NTL_FSMSID_FIGHTING_SHRINK = 21
NTL_FSMSID_HURT = 22
NTL_FSMSID_KNOCKDOWN = 23
NTL_FSMSID_SLIDING = 24
NTL_FSMSID_STUN = 25
NTL_FSMSID_SLEEP = 26
NTL_FSMSID_PARALYZE = 27
NTL_FSMSID_SKILL_FOLLOW = 28
NTL_FSMSID_SKILL_FOCUS = 29
NTL_FSMSID_SKILL_READY = 30
NTL_FSMSID_SKILL_CASTING = 31
NTL_FSMSID_SKILL_ACTION = 32
NTL_FSMSID_SOCIAL_ACTION = 33
NTL_FSMSID_HTB_FOLLOW = 34
NTL_FSMSID_HTB_READY = 35
NTL_FSMSID_HTB = 36
NTL_FSMSID_HTB_SANDBAG = 37
NTL_FSMSID_ITEM_READY = 38
NTL_FSMSID_ITEM_CASTING = 39
NTL_FSMSID_FAINTING = 40 // in tw its 41
NTL_FSMSID_DIE = 41 // in tw its 42
NTL_FSMSID_TELEPORT = 42
NTL_FSMSID_PRIVATESHOP = 43
NTL_FSMSID_DIRECTION = 44
NTL_FSMSID_DESPAWN = 45
NTL_FSMSID_LEAVING = 46
NTL_FSMSID_ONBUS = 49 ///< 버스 탑승 상태
NTL_FSMSID_ONVEHICLE = 50 ///< 탈것 탑승 상태
NTL_FSMSID_TURNING = 51 ///< 버스가 회전하는 상태
NTL_FSMSID_SEQUELA = 52 ///< 초사이야인 변신 휴유증 상태 // 52 in tw
NTL_FSMSID_SPIN_ATTACK = 53 ///< 회전 공격중인 상태
NTL_FSMSID_PUSHING = 54 ///< 회전 공격을 당해서 Pushing 상태
NTL_FSMSID_RIDEONOFF = 55 ///< 탈것에 타거나 내리는 상태
NTL_FSMSID_KEEPING_EFFECT = 56 ///< 스킬 Action Loop 상태
NTL_FSMSID_AIR_JUMP = 57
NTL_FSMSID_AIR_ACCEL = 58
NTL_FSMSID_ROLLING_ATTACK = 59

NTL_FSMSN_CREATE = "State_Create"
NTL_FSMSN_SPAWN = "State_Spawn"
NTL_FSMSN_IDLE = "State_Idle"
NTL_FSMSN_MOVE = "State_Move"
NTL_FSMSN_SWIMMING = "State_Swimming"
NTL_FSMSN_ADJUSTMOVE = "State_AdjustMove"
NTL_FSMSN_DASH = "State_Dash"
NTL_FSMSN_JUMP = "State_Jump"
NTL_FSMSN_FALLING = "State_Falling"
NTL_FSMSN_CHARGING = "State_Charging"
NTL_FSMSN_BLOCKING = "State_Blocking"
NTL_FSMSN_SITDOWN = "State_SitDown"
NTL_FSMSN_SIT = "State_Sit"
NTL_FSMSN_STANDUP = "State_StandUp"
NTL_FSMSN_SMOOTH_HEADING = "State_SmoothHeading"
NTL_FSMSN_TRIGGER_OPERATE = "State_TriggerOperate"
NTL_FSMSN_FOLLOW = "State_Follow"
NTL_FSMSN_FIGHTING_FOLLOW = "State_FightingFollow"
NTL_FSMSN_FIGHTING_POSE = "State_FightingPose"
NTL_FSMSN_FIGHTING = "State_Fighting"
NTL_FSMSN_FIGHTING_SHRINK = "State_FightingShrink"
NTL_FSMSN_HURT = "State_Hurt"
NTL_FSMSN_KNOCKDOWN = "State_KnockDown"
NTL_FSMSN_SLIDING = "State_Sliding"
NTL_FSMSN_STUN = "State_Stun"
NTL_FSMSN_SLEEP = "State_Sleep"
NTL_FSMSN_PARALYZE = "State_Paralyze"
NTL_FSMSN_SKILL_FOLLOW = "State_SkillFollow"
NTL_FSMSN_SKILL_FOCUS = "State_SkillFocus"
NTL_FSMSN_SKILL_READY = "State_SkillReady"
NTL_FSMSN_SKILL_CASTING = "State_SkillCasting"
NTL_FSMSN_SKILL_ACTION = "State_SkillAction"
NTL_FSMSN_SOCIAL_ACTION = "State_SocialAction"
NTL_FSMSN_HTB_FOLLOW = "State_HTBFollow"
NTL_FSMSN_HTB_READY = "State_HTBReady"
NTL_FSMSN_HTB = "State_HTB"
NTL_FSMSN_HTB_SANDBAG = "State_HTBSandbag"
NTL_FSMSN_ITEM_READY = "State_ItemReady"
NTL_FSMSN_ITEM_CASTING = "State_ItemCasting"
NTL_FSMSN_FAINTING = "State_Fainting"
NTL_FSMSN_DIE = "State_Die"
NTL_FSMSN_TELEPORT = "State_Teleport"
NTL_FSMSN_PRIVATESHOP = "State_PrivateShop"
NTL_FSMSN_DIRECTION = "State_Direction"
NTL_FSMSN_DESPAWN = "State_Despawn"
NTL_FSMSN_LEAVING = "State_Leaving"
NTL_FSMSN_ONBUS = "State_OnBus"
NTL_FSMSN_ONVEHICLE = "State_OnVehicle"
NTL_FSMSN_TURNNING = "State_Turning"
NTL_FSMSN_SEQUELA = "State_Sequela"
NTL_FSMSN_SPIN_ATTACK = "State_Spin_Attack"
NTL_FSMSN_PUSHING = "State_Pushing"
NTL_FSMSN_RIDEONOFF = "State_RideOnOff"
NTL_FSMSN_KEEPING_EFFECT = "State_KeepingEffect"
NTL_FSMSN_AIR_JUMP = "State_AirJump"
NTL_FSMSN_AIR_ACCEL = "State_AirAccel"
NTL_FSMSN_ROLLING_ATTACK = "State_Rolling_Attack"

# FSMSF => finite state machine state flag의 약어.
NTL_FSMSF_NOT_MOVE = 0x00000001 // No mouse movement.
NTL_FSMSF_NOT_ATTACK_STATE = 0x00000002 // Can not switch attack state.
NTL_FSMSF_NOT_HURT_STATE = 0x00000004 // hurt status can not be switched.
NTL_FSMSF_NOT_JUMP = 0x00000008 // No jump possible.
NTL_FSMSF_NOT_SKILLUSE = 0x00000010 // Disable skill.
NTL_FSMSF_NOT_SOCIALUSE = 0x00000020 // Disable social action.
NTL_FSMSF_NOT_SIT = 0x00000040 // You can not use sit / stand.
NTL_FSMSF_NOT_CAHNGE_HEADING = 0x00000080 // You can not change the heading.
NTL_FSMSF_NOT_ADJUSTMOVE = 0x00000100 // Can not compensate movement ...
NTL_FSMSF_NOT_STATECHANGE = 0x00000200 //The state can not be transferred.
NTL_FSMSF_NOT_ATTACK_CAN = 0x00000400 // I can not attack.
NTL_FSMSF_NOT_HURT_CAN = 0x00000800 // I can not be shot.
NTL_FSMSF_NOT_RUNJUMP = 0x00001000 // I can not run jump.
NTL_FSMSF_NOT_INPUT = 0x00002000 // You can not handle events related to input.
NTL_FSMSF_NOT_GROUNDMOVE = 0x00004000 // It does not move along the height of the world.

NTL_FSMSF_SKIP_SITDOWN = 0x01000000 // sit down 사용 skip.
NTL_FSMSF_SKIP_STANDUP = 0x02000000 // stand up 사용 skip.
NTL_FSMSF_SKIP_ATTACK_CLICK = 0x04000000 // attack click 사용 skip.


NTL_FSMSF_NOT_ALL = 0x07007fff

# 비쥬얼 관련 FSM 플래그 (이 플래그들은 NOT_ALL에 포함되지 않는다)
NTL_FSMSF_VISUAL_RPBOUNS = 0x10000000 // RP Bonus Effect 표시 가능 플래그


# FSM controller type
NTL_FSM_INPUT_CONTROLLER = 0x00000001
NTL_FSM_AI_CONTROLLER = 0x00000002
NTL_FSM_SERVER_CONTROLLER = 0x00000004


# FSM event에 대한 처리 결과.
NTL_FSM_EVENTRES_PASS = 0x00000001
NTL_FSM_EVENTRES_BLOCK = 0x00000002
NTL_FSM_EVENTRES_CHANGE_STATE = 0x00000003
NTL_FSM_EVENTRES_QUEUING = 0x00000004
NTL_FSM_EVENTRES_QUEUING_REFRESH = 0x00000005

# #endif
