# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlBattle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlBattle.h` (385 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlBattle.h
#
#	Begin		:	2006-04-24
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlBitFlag import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)

# Damage Type
class eDBO_DAMAGE_TYPE(IntEnum):
    DBO_DAMAGE_TYPE_PHYSICAL = auto()  #physical damage
    DBO_DAMAGE_TYPE_ENERGY = auto()  #energy damage

    DBO_DAMAGE_TYPE_COUNT = auto()

    DBO_DAMAGE_TYPE_INVALID = 0xFF

    DBO_DAMAGE_TYPE_FIRST = DBO_DAMAGE_TYPE_PHYSICAL
    DBO_DAMAGE_TYPE_LAST = DBO_DAMAGE_TYPE_ENERGY

# Attack Type
class eBATTLE_ATTACK_TYPE(IntEnum):
    BATTLE_ATTACK_TYPE_PHYSICAL = auto()  #melee
    BATTLE_ATTACK_TYPE_ENERGY = auto()  #range

    BATTLE_ATTACK_TYPE_COUNT = auto()

    BATTLE_ATTACK_TYPE_INVALID = 0xFF


# Attack Results
class eBATTLE_ATTACK_RESULT(IntEnum):
    BATTLE_ATTACK_RESULT_HIT = auto()  # General Attack
    BATTLE_ATTACK_RESULT_CRITICAL_HIT = auto()  # Critical Attack
    BATTLE_ATTACK_RESULT_DODGE = auto()  # Dodge attack
    BATTLE_ATTACK_RESULT_RESISTED = auto()  # resist attack
    BATTLE_ATTACK_RESULT_BLOCK = auto()  # block attack
    BATTLE_ATTACK_RESULT_REFLECTED_DAMAGE = auto()  # Reflected damage from the target
    BATTLE_ATTACK_RESULT_KNOCKDOWN = auto()  # Knockdown
    BATTLE_ATTACK_RESULT_SLIDING = auto()  # Sliding
    BATTLE_ATTACK_RESULT_IMMUNE = auto()  #immune

    BATTLE_ATTACK_RESULT_COUNT = auto()

    BATTLE_ATTACK_RESULT_FIRST = BATTLE_ATTACK_RESULT_HIT
    BATTLE_ATTACK_RESULT_LAST = BATTLE_ATTACK_RESULT_IMMUNE

class eNPC_NEST_TYPE(IntEnum):
    NPC_NEST_TYPE_DEFAULT = auto()
    NPC_NEST_TYPE_FIX = auto()
    NPC_NEST_TYPE_COUNT = auto()
    INVALID_NPC_NEST_TYPE = 0xFF

# Combat property
class eBATTLE_ATTRIBUTE(IntEnum):
    BATTLE_ATTRIBUTE_NONE = auto()
    BATTLE_ATTRIBUTE_HONEST = auto()
    BATTLE_ATTRIBUTE_STRANGE = auto()
    BATTLE_ATTRIBUTE_WILD = auto()
    BATTLE_ATTRIBUTE_ELEGANCE = auto()
    BATTLE_ATTRIBUTE_FUNNY = auto()

    BATTLE_ATTRIBUTE_COUNT = auto()
    BATTLE_ATTRIBUTE_UNKNOWN = 0xFF

    BATTLE_ATTRIBUTE_FIRST = BATTLE_ATTRIBUTE_NONE
    BATTLE_ATTRIBUTE_LAST = BATTLE_ATTRIBUTE_FUNNY


# when char die reason
class eFAINT_REASON(IntEnum):
    FAINT_REASON_HIT = auto()  # by hit
    FAINT_REASON_SKILL = auto()  # by skill
    FAINT_REASON_BUFF = auto()  # by buff
    FAINT_REASON_KNOCKDOWN = auto()  # by knockdown
    FAINT_REASON_SLIDING = auto()  # by knockdown
    FAINT_REASON_COMMAND = auto()  # by command
    FAINT_REASON_HTB = auto()  # by htb
    FAINT_REASON_REMOVE = auto()  # Due to the elimination of death (used in TMQ)
    FAINT_REASON_SELF_FAINTING = auto()  # Fainting due to self-destruct skill

    FAINT_REASON_COUNT = auto()

    FAINT_REASON_UNKNOWN = 0xFF


class eMOB_FAINT_BUFF_TYPE(IntEnum):
    eMOB_FAINT_BUFF_SLAYER = auto()
    eMOB_FAINT_BUFF_PARTY = auto()


#-----------------------------------------------------------------------------------
# NEW NEW NEW 4.12.2014
#-----------------------------------------------------------------------------------
# #pragma pack(push, 1)
@dataclass  # was a struct
class sDBO_BATTLE_STATISTICS:
    self.aBattleStatisticsLp = [None] * 9  # was int[9]
# #pragma pack(pop)

# HTB 관련 정의
class eHTB_SKILL_TYPE(IntEnum):
    HTB_SKILL_NONE = auto()
    HTB_SKILL_DASH = auto()  # htb를 처음 시작할 때 client가 target에 dash 이동으로 가까이 접근한다.(자연스러운 연출을 위하여)
    HTB_SKILL_HOMING_UP = auto()  # attacker가 target을 따라서 올라간다.
    HTB_SKILL_HOMING_DOWN = auto()  # attacket가 지면으로 다시 내려온다.
    HTB_SKILL_JUMPING_UP = auto()  # 공중 12m 높이로 무조건 올라간다
    HTB_SKILL_JUMPING_DOWN = auto()  # 공중 12m 높이에서 무조건 내려온다

    HTB_SKILL_TYPE_UNKNOWN = 0xFF

    HTB_SKILL_TYPE_FIRST = HTB_SKILL_NONE
    HTB_SKILL_TYPE_TYPE_LAST = HTB_SKILL_JUMPING_DOWN


# 프리배틀 결과
class eFREEBATTLE_RESULT(IntEnum):
    FREEBATTLE_RESULT_WIN = auto()  # 대전중에 한명이 HP가 0이 되어 승리함
    FREEBATTLE_RESULT_LOSE = auto()  # 대전중에 한명이 대전범위를 벗어나 승리함
    FREEBATTLE_RESULT_DRAW = auto()  # 시간이 경과되어 무승부가 ?

    FREEBATTLE_RESULT_COUNT = auto()


# 공격 액션 정의
class eATTACK_ACTION(IntEnum):
    ATTACK_ACTION_HTB = auto()
    ATTACK_ACTION_PUSH = auto()
    ATTACK_ACTION_KNOCKDOWN = auto()
    ATTACK_ACTION_ACTIVE_PULL = auto()

    MAX_ATTACK_ACTION = auto()
    INVALID_ATTACK_ACTION = auto()

# 공격 액션 플래그
class eATTACK_ACTION_FLAG(IntEnum):
    ATTACK_ACTION_FLAG_HTB = MAKE_BIT_FLAG( ATTACK_ACTION_HTB )
    ATTACK_ACTION_FLAG_PUSH = MAKE_BIT_FLAG( ATTACK_ACTION_PUSH )
    ATTACK_ACTION_FLAG_KNOCKDOWN = MAKE_BIT_FLAG( ATTACK_ACTION_KNOCKDOWN )
    ATTACK_ACTION_FLAG_ACTIVE_PULL = MAKE_BIT_FLAG( ATTACK_ACTION_ACTIVE_PULL )

class eDBO_AGGRO_CHANGE_TYPE(IntEnum):
    DBO_AGGRO_CHANGE_TYPE_INCREASE = auto()
    DBO_AGGRO_CHANGE_TYPE_DECREASE = auto()
    DBO_AGGRO_CHANGE_TYPE_HIGHEST = auto()
    DBO_AGGRO_CHANGE_TYPE_LOWEST = auto()

    DBO_AGGRO_CHANGE_TYPE_PERCENT = auto()
    DBO_AGGRO_CHANGE_TYPE_HIGHEST_PERCENT = auto()
    DBO_AGGRO_CHANGE_TYPE_LOWEST_PERCENT = auto()

    DBO_AGGRO_CHANGE_TYPE_COUNT = auto()

    DBO_AGGRO_CHANGE_TYPE_FIRST = DBO_AGGRO_CHANGE_TYPE_INCREASE
    DBO_AGGRO_CHANGE_TYPE_LAST = DBO_AGGRO_CHANGE_TYPE_COUNT - 1

class eDBO_BATTLE_STATISTICS_LP_TYPE(IntEnum):
    DBO_BATTLE_STATISTICS_LP_TYPE_DAMAGE_DONE = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_DAMAGE_GET = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_HEAL_DONE = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_HEAL_GET = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_STOLEN_LP = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_REGEN = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_AUTO_HEAL = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_ETC_PLUS = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_ETC_MINUS = auto()

    DBO_BATTLE_STATISTICS_LP_TYPE_COUNT = auto()
    DBO_BATTLE_STATISTICS_LP_TYPE_INVALID = 0xFF
    DBO_BATTLE_STATISTICS_LP_TYPE_FIRST = DBO_BATTLE_STATISTICS_LP_TYPE_DAMAGE_DONE
    DBO_BATTLE_STATISTICS_LP_TYPE_LAST = DBO_BATTLE_STATISTICS_LP_TYPE_ETC_MINUS

class eDBO_SPECIAL_ATTACK_TYPE(IntEnum):
    DBO_SPECIAL_ATTACK_TYPE_SPINNING_ATTACK = auto()
    DBO_SPECIAL_ATTACK_TYPE_ROLLING_ATTACK = auto()
    DBO_SPECIAL_ATTACK_TYPE_CURSE_REFLECT = auto()

    DBO_SPECIAL_ATTACK_TYPE_COUNT = auto()
    DBO_SPECIAL_ATTACK_TYPE_INVALID = 0xFF
    DBO_SPECIAL_ATTACK_TYPE_FIRST = DBO_SPECIAL_ATTACK_TYPE_SPINNING_ATTACK
    DBO_SPECIAL_ATTACK_TYPE_LAST = DBO_SPECIAL_ATTACK_TYPE_CURSE_REFLECT

class eDBO_BATTLE_LP_CHANGE_TYPE(IntEnum):
    DBO_BATTLE_LP_CHANGE_TYPE_DAMAGE = auto()
    DBO_BATTLE_LP_CHANGE_TYPE_HEAL = auto()
    DBO_BATTLE_LP_CHANGE_TYPE_STOLEN_LP = auto()
    DBO_BATTLE_LP_CHANGE_TYPE_REGEN = auto()
    DBO_BATTLE_LP_CHANGE_TYPE_AUTO_HEAL = auto()
    DBO_BATTLE_LP_CHANGE_TYPE_ETC = auto()

    DBO_BATTLE_LP_CHANGE_TYPE_COUNT = auto()
    DBO_BATTLE_LP_CHANGE_TYPE_INVALID = 0xFF
    DBO_BATTLE_LP_CHANGE_TYPE_FIRST = DBO_BATTLE_LP_CHANGE_TYPE_DAMAGE
    DBO_BATTLE_LP_CHANGE_TYPE_LAST = DBO_BATTLE_LP_CHANGE_TYPE_ETC

#TODO !
class eIMMUNITY_FLAG(IntEnum):
    # -THESE EXIST
    # IMMUNITY_FLAG_MIND
    # IMMUNITY_FLAG_BODY

    IMMUNITY_FLAG_CHARGE_BLOCK = auto()  #maybe
    IMMUNITY_FLAG_TAUNT = auto()  # maybe
    IMMUNITY_FLAG_PARALYZE = auto()
    IMMUNITY_FLAG_CONFUSION = auto()
    IMMUNITY_FLAG_FEAR = auto()
    IMMUNITY_FLAG_STUN = auto()  #stuns like quick attack or kidney shot
    IMMUNITY_FLAG_CHANGE = auto()  # MAYBE
    IMMUNITY_FLAG_PETRIFICATION = auto()  # maybe
    IMMUNITY_FLAG_CANDY = auto()  # maybe
    IMMUNITY_FLAG_10 = auto()
    IMMUNITY_FLAG_FREEZE = auto()
    IMMUNITY_FLAG_FIGHT_INABILITY = auto()  # maybe
    IMMUNITY_FLAG_SKILL_LOCK = auto()  # maybe
    IMMUNITY_FLAG_SLEEP = auto()
    IMMUNITY_FLAG_BLEED = auto()
    IMMUNITY_FLAG_ABDOMINAL = auto()
    IMMUNITY_FLAG_POISON = auto()
    IMMUNITY_FLAG_BURN = auto()
    IMMUNITY_FLAG_19 = auto()
    IMMUNITY_FLAG_CHEWING_GUM = auto()  # only event boss "Nana" has it. So it makes sense.

    IMMUNITY_FLAG_COUNT = auto()

class eSYSTEM_EFFECT_APPLY_TYPE(IntEnum):
    SYSTEM_EFFECT_APPLY_TYPE_VALUE = 0
    SYSTEM_EFFECT_APPLY_TYPE_PERCENT = auto()
    SYSTEM_EFFECT_APPLY_TYPE_MAX_LP = auto()
    SYSTEM_EFFECT_APPLY_TYPE_MAX_EP = auto()
    SYSTEM_EFFECT_APPLY_TYPE_MAX_RP = auto()
    SYSTEM_EFFECT_APPLY_TYPE_CURRENT_LP = auto()
    SYSTEM_EFFECT_APPLY_TYPE_CURRENT_EP = auto()
    SYSTEM_EFFECT_APPLY_TYPE_CURRENT_RP = auto()
    SYSTEM_EFFECT_APPLY_TYPE_CURRENT_PHYSICAL_OFFENCE = auto()
    SYSTEM_EFFECT_APPLY_TYPE_CURRENT_ENERGY_OFFENCE = auto()
    SYSTEM_EFFECT_APPLY_TYPE_CURRENT_PHYSICAL_DEFENCE = auto()
    SYSTEM_EFFECT_APPLY_TYPE_CURRENT_ENERGY_DEFENCE = auto()
    SYSTEM_EFFECT_APPLY_TYPE_MAX_MASCOT_SP = auto()  #new

    SYSTEM_EFFECT_APPLY_TYPE_COUNT = auto()

    SYSTEM_EFFECT_APPLY_TYPE_UNKNOWN = 0xFF

    SYSTEM_EFFECT_APPLY_TYPE_FIRST = SYSTEM_EFFECT_APPLY_TYPE_VALUE
    SYSTEM_EFFECT_APPLY_TYPE_LAST = SYSTEM_EFFECT_APPLY_TYPE_CURRENT_ENERGY_DEFENCE

#-----------------------------------------------------------------------------------
# 전투 관련 상수 정의 : [4/25/2006 zeroera] : 수정필요 : lua로 옮길 것
#-----------------------------------------------------------------------------------
NTL_BATTLE_PUSH_DISTANCE = 1.0  # PUSH 거리
NTL_BATTLE_KNOCKDOWN_DISTANCE = 5.6  # KNOCKDOWN 거리. // Am I crazy or this is set to 5.930f in the KR client? (See CreateFallupTimeSequence and arrDistX).
NTL_BATTLE_SLIDING_DISTANCE = 4.0  # SLIDING 거리

NTL_BATTLE_CHAIN_ATTACK_START_NPC = 0  # chain attack start id for npcs
NTL_BATTLE_CHAIN_ATTACK_START_PLAYER = 1  # chain attack start id for players

NTL_BATTLE_MAX_CHAIN_ATTACK_COUNT_NPC = 2  # NPC attacks (currently 2 types)
NTL_BATTLE_MAX_CHAIN_ATTACK_COUNT_PLAYER = 6  # The maximum value chain attack for players

NTL_BATTLE_BLOCK_DAMAGE_REDUCE_RATE = 0.3
DBO_BATTLE_OFFENCE_CHANGE_RATE_BY_BLOCK = 0.3
NTL_BATTLE_CRITICAL_DAMAGE_INCREASE_RATE = 1.5
DBO_BATTLE_OFFENCE_BONUS_RATE_BY_CRITICAL = 75.0  # in percent. Seems like default was 50?

NTL_BATTLE_HIT_FRONT_SIDE_BONUS_RATE = 1.0
NTL_BATTLE_HIT_BACK_SIDE_BONUS_RATE = 1.5

NTL_BATTLE_ATTACK_DELAY_TIME = 1000

NTL_BATTLE_COMBAT_DISABLE = 6000

NTL_BATTLE_KNOCKDOWN_WAKEUP_TIME = 4000  # KNOCKDOWN TIME FOR NPC/MOB
NTL_BATTLE_KNOCKDOWN_MIN_WAKEUP_TIME = 1000  # MIN KNOCKDOWN TIME FOR PC
NTL_BATTLE_KNOCKDOWN_MAX_WAKEUP_TIME = 6000  # MAX KNOCKDOWN TIME FOR PC
NTL_BATTLE_KNOCKDOWN_WAKEUP_TIME_DIFF = NTL_BATTLE_KNOCKDOWN_MAX_WAKEUP_TIME - NTL_BATTLE_KNOCKDOWN_MIN_WAKEUP_TIME
NTL_BATTLE_SLIDING_END_TIME = 1200  # 슬라이딩 끝나는 타임
NTL_BATTLE_HTB_SANDBAG_END_TIME = 10000  # HTB시 SANDBAG 끝나는 타임

DBO_BATTLE_ANGLE_IN_DEGREE_PC = 120

# Free Battle
DBO_FREEBATTLE_CHALLENGE_RANGE = 10.0  # Free battle city streets can be a challenge
DBO_FREEBATTLE_MATCH_INSIDE_RADIUS = 45.0  # Inside the pre-war range from battle when the reference point (radius)
DBO_FREEBATTLE_MATCH_OUTSIDE_RADIUS = 50.0  # From the pre-war outside of the scope of the battle when the reference point (radius)
DBO_FREEBATTLE_CHALLENGE_RETRY_TIME = 10  # Free battle city jaedojeon (s)
DBO_FREEBATTLE_CHALLENGE_RETRY_MILLITIME = DBO_FREEBATTLE_CHALLENGE_RETRY_TIME * 1000  # 프리배틀시 재도전(밀리세컨드)
DBO_FREEBATTLE_CHALLENGE_WAIT_TIME = 60  # 프리배틀시 재도전(초)
DBO_FREEBATTLE_CHALLENGE_WAIT_MILLITIME = DBO_FREEBATTLE_CHALLENGE_WAIT_TIME * 1000  # 프리배틀시 재도전(밀리세컨드)
DBO_FREEBATTLE_OUTSIDE_ALLOW_TIME = 10  # 프리배틀시 장외허용 시간(초)
DBO_FREEBATTLE_OUTSIDE_ALLOW_MILLITIME = DBO_FREEBATTLE_OUTSIDE_ALLOW_TIME * 1000  # 프리배틀시 장외허용 시간(밀리세컨드)
DBO_FREEBATTLE_MATCH_TIME = 3600  # 프리배틀 경기 시간(초)
DBO_FREEBATTLE_MATCH_MILLITIME = DBO_FREEBATTLE_MATCH_TIME * 1000  # 프리배틀 경기시간(밀리세컨드단위)

# ARENA
DBO_ARENA_BASE_LOC_X = 5770.0
DBO_ARENA_BASE_LOC_Y = -97.0
DBO_ARENA_BASE_LOC_Z = 766.0
DBO_ARENA_FREEBATTLELOC_RANGE = 100.0


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
def NtlGetBattleAttackTypeString(byAttackType) -> "char": ...

def NtlGetBattleAttackResultString(byAttackResult) -> "char": ...

def DboGetFreeBattleResultString(byBattleResult) -> "char": ...


#-----------------------------------------------------------------------------------
# 전투 관련 함수 정의 : [4/25/2006 zeroera] : 수정필요 : lua로 옮길 것
#-----------------------------------------------------------------------------------
def NtlGetBattleChainAttackSequence(byCharLevel) -> "BYTE": ...  # 레벨당 최대 CHAIN ATTACK 수

def NtlGetBattleAttributeBonusRate(bySubjectAtt, byTargetAtt) -> "float": ...

def GetBattleAttributeEffectCode(byAtt) -> "eSYSTEM_EFFECT_CODE": ...
def GetBattleAttributeEffectApplyType(byAtt) -> "BYTE": ...
def GetBattleAttributeEffectApplyValue(byAtt, Source) -> "float": ...

def NtlGetBattleChainAttackBounsRate(byAttackSequence) -> "float": ...  # 체인 어택에 따른 보너스 공격률

def IsInBattleArena(worldTblidx, vCurLoc) -> "bool": ...


@dataclass  # was a struct
class sBOT_AGGROPOINT:
    self.hObject: "HOBJECT" = None
    self.dwTotalDamage: "DWORD" = None
    self.dwAggroPoint: "DWORD" = None

    def __init__(self, hObj, dwTot, dwAggr):
        super().__init__()  # was a C++ initializer list: hObject(hObj), dwTotalDamage(dwTot), dwAggroPoint(dwAggr)
