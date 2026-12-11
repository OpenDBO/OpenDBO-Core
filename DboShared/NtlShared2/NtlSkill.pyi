# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSkill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlSkill.h` (781 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
class eAIR_STATE(IntEnum):  # fixed type: an opaque enum declaration needs one outside MSVC
    CNtlBitFlagManager = object  # forward declaration (python: "what is a forward declaration")


    # Skill related enumeration
    class eSKILL_CLASS(IntEnum):
        NTL_SKILL_CLASS_PASSIVE = 0
        NTL_SKILL_CLASS_ACTIVE = auto()
        NTL_SKILL_CLASS_HTB = auto()

        NTL_SKILL_CLASS_UNKNOWN = 0xFF

        NTL_SKILL_CLASS_FIRST = NTL_SKILL_CLASS_PASSIVE
        NTL_SKILL_CLASS_LAST = NTL_SKILL_CLASS_HTB


# Skill type
class eSKILL_TYPE(IntEnum):
    NTL_SKILL_TYPE_NONE = 0
    NTL_SKILL_TYPE_PHYSICAL = auto()
    NTL_SKILL_TYPE_ENERGY = auto()
    NTL_SKILL_TYPE_STATE = auto()

    NTL_SKILL_TYPE_FIRST = NTL_SKILL_TYPE_NONE
    NTL_SKILL_TYPE_LAST = NTL_SKILL_TYPE_STATE

    NTL_SKILL_TYPE_COUNT = NTL_SKILL_TYPE_LAST - NTL_SKILL_TYPE_FIRST + 1


# skill active type
class eSKILL_ACTIVE_TYPE(IntEnum):
    SKILL_ACTIVE_TYPE_DD = auto()  # Direct Damage ( LP Decrease )
    SKILL_ACTIVE_TYPE_DOT = auto()  # Damage Over Time
    SKILL_ACTIVE_TYPE_DH = auto()  # Direct Heal
    SKILL_ACTIVE_TYPE_HOT = auto()  # Heal Over Time
    SKILL_ACTIVE_TYPE_DB = auto()  # Direct Bless ( Over the treatment of dokdeung, Teleport, ... )
    SKILL_ACTIVE_TYPE_BB = auto()  # Bless Buff
    SKILL_ACTIVE_TYPE_DC = auto()  # Direct Curse ( EP / RP such as reduced, ... )
    SKILL_ACTIVE_TYPE_CB = auto()  # Curse Buff

    SKILL_ACTIVE_TYPE_UNKNOWN = 0xFF

    SKILL_ACTIVE_TYPE_FIRST = SKILL_ACTIVE_TYPE_DD
    SKILL_ACTIVE_TYPE_LAST = SKILL_ACTIVE_TYPE_CB

class eDBO_SKILL_APPOINT_TARGET(IntEnum):
    DBO_SKILL_APPOINT_TARGET_SELF = 0
    DBO_SKILL_APPOINT_TARGET_TARGET = auto()
    DBO_SKILL_APPOINT_TARGET_POINT = auto()

    DBO_SKILL_APPOINT_TARGET_COUNT = auto()

    DBO_SKILL_APPOINT_TARGET_UNKNOWN = 0xFF

    DBO_SKILL_APPOINT_TARGET_FIRST = DBO_SKILL_APPOINT_TARGET_SELF
    DBO_SKILL_APPOINT_TARGET_LAST = DBO_SKILL_APPOINT_TARGET_COUNT - 1

class eDBO_SKILL_APPLY_TARGET(IntEnum):
    DBO_SKILL_APPLY_TARGET_SELF = 0
    DBO_SKILL_APPLY_TARGET_ENEMY = auto()
    DBO_SKILL_APPLY_TARGET_ALLIANCE = auto()
    DBO_SKILL_APPLY_TARGET_PARTY = auto()
    DBO_SKILL_APPLY_TARGET_MOB_PARTY = auto()
    DBO_SKILL_APPLY_TARGET_ANY = auto()
    DBO_SKILL_APPLY_TARGET_SUMMON = auto()  #new
    DBO_SKILL_APPLY_TARGET_ANY_NPC = auto()  #new
    DBO_SKILL_APPLY_TARGET_ANY_MOB = auto()  #new
    DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE = auto()  #new

    DBO_SKILL_APPLY_TARGET_COUNT = auto()

    DBO_SKILL_APPLY_TARGET_UNKNOWN = 0xFF

    DBO_SKILL_APPLY_TARGET_FIRST = DBO_SKILL_APPLY_TARGET_SELF
    DBO_SKILL_APPLY_TARGET_LAST = DBO_SKILL_APPLY_TARGET_COUNT - 1

class eDBO_SKILL_APPLY_RANGE(IntEnum):
    DBO_SKILL_APPLY_RANGE_SINGLE = 0
    DBO_SKILL_APPLY_RANGE_CIRCLE = auto()
    DBO_SKILL_APPLY_RANGE_RECTANGLE = auto()
    DBO_SKILL_APPLY_RANGE_FORWARD = auto()
    DBO_SKILL_APPLY_RANGE_FLEXIBLE_FORWARD = auto()  #new
    DBO_SKILL_APPLY_RANGE_DONUT = auto()  #new
    DBO_SKILL_APPLY_RANGE_FAN = auto()  #new

    DBO_SKILL_APPLY_RANGE_COUNT = auto()

    DBO_SKILL_APPLY_RANGE_UNKNOWN = 0xFF

    DBO_SKILL_APPLY_RANGE_FIRST = DBO_SKILL_APPLY_RANGE_SINGLE
    DBO_SKILL_APPLY_RANGE_LAST = DBO_SKILL_APPLY_RANGE_COUNT - 1

class eDBO_SYSTEM_EFFECT_RESULT_TYPE(IntEnum):
    DBO_SYSTEM_EFFECT_RESULT_TYPE_GENERAL = 0
    DBO_SYSTEM_EFFECT_RESULT_TYPE_DH_HOT = auto()
    DBO_SYSTEM_EFFECT_RESULT_TYPE_DD_DOT = auto()
    DBO_SYSTEM_EFFECT_RESULT_TYPE_LP_EP_STEAL = auto()

    DBO_SYSTEM_EFFECT_RESULT_TYPE_COUNT = auto()

    DBO_SYSTEM_EFFECT_RESULT_TYPE_UNKNOWN = 0xFF

    DBO_SYSTEM_EFFECT_RESULT_TYPE_FIRST = DBO_SYSTEM_EFFECT_RESULT_TYPE_GENERAL
    DBO_SYSTEM_EFFECT_RESULT_TYPE_LAST = DBO_SYSTEM_EFFECT_RESULT_TYPE_COUNT - 1

# WARNING :
# You can add a new RP bonus type but MUST NOT REMOVE one. These index numbers are synchronized with DB.
# by YOSHIKI(2007-11-26)
class eDBO_RP_BONUS_TYPE(IntEnum):
    DBO_RP_BONUS_TYPE_KNOCKDOWN = 0
    DBO_RP_BONUS_TYPE_RESULT_PLUS = auto()  # ABSOLUTE
    DBO_RP_BONUS_TYPE_EP_MINUS = auto()  # PERCENT
    DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS = auto()  # ABSOLUTE
    DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS = auto()  # ABSOLUTE
    DBO_RP_BONUS_TYPE_COOL_TIME_MINUS = auto()  # ABSOLUTE
    DBO_RP_BONUS_TYPE_GUARD_CRASH = auto()

    DBO_RP_BONUS_TYPE_COUNT = auto()
    DBO_RP_BONUS_TYPE_INVALID = 0xFF

    DBO_RP_BONUS_TYPE_FIRST = DBO_RP_BONUS_TYPE_KNOCKDOWN
    DBO_RP_BONUS_TYPE_LAST = DBO_RP_BONUS_TYPE_COUNT - 1

class eDBO_RP_BONUS_SLOT(IntEnum):
    DBO_RP_BONUS_SLOT_RESULT_PLUS = auto()
    DBO_RP_BONUS_SLOT_EP_MINUS = auto()
    DBO_RP_BONUS_SLOT_COOL_TIME_MINUS = auto()
    DBO_RP_BONUS_SLOT_CASTING_TIME_MINUS = auto()
    DBO_RP_BONUS_SLOT_KEEP_TIME_PLUS = auto()
    DBO_RP_BONUS_SLOT_CHANCE_KNOCK_DOWN_TARGET = 4
    DBO_RP_BONUS_SLOT_GUARD_CRASH = auto()

#January 21, 2009 to change the DBO_BLOCK_MODE_TYPE DBO_GUARD_TYPE. (Occupant)
class eDBO_GUARD_TYPE(IntEnum):
    DBO_GUARD_TYPE_DEFENCE = 0
    DBO_GUARD_TYPE_DAMAGE_SKILL = auto()
    DBO_GUARD_TYPE_CURSE_SKILL = auto()
    DBO_GUARD_TYPE_KNOCKDOWN = auto()
    DBO_GUARD_TYPE_HTB = auto()

    DBO_GUARD_TYPE_COUNT = auto()
    DBO_GUARD_TYPE_INVALID = 0xFF

    DBO_GUARD_TYPE_FIRST = DBO_GUARD_TYPE_DEFENCE
    DBO_GUARD_TYPE_LAST = DBO_GUARD_TYPE_COUNT - 1

class eDBO_STUN_TYPE(IntEnum):
    DBO_STUN_TYPE_GENERAL = 0
    DBO_STUN_TYPE_FROZEN = auto()
    DBO_STUN_TYPE_TIED = auto()
    DBO_STUN_TYPE_STONE = auto()
    DBO_STUN_TYPE_CANDY = auto()

    DBO_STUN_TYPE_COUNT = auto()
    DBO_STUN_TYPE_INVALID = 0xFF

    DBO_STUN_TYPE_FIRST = DBO_STUN_TYPE_GENERAL
    DBO_STUN_TYPE_LAST = DBO_STUN_TYPE_COUNT - 1

class eDBO_SKILL_PASSIVE_EFFECT(IntEnum):
    DBO_SKILL_PASSIVE_EFFECT_CASTING_TIME_DOWN = 0
    DBO_SKILL_PASSIVE_EFFECT_COOL_TIME_DOWN = auto()
    DBO_SKILL_PASSIVE_EFFECT_SYSTEM_EFFECT_VALUE_UP = auto()
    DBO_SKILL_PASSIVE_EFFECT_KEEP_TIME_UP = auto()
    DBO_SKILL_PASSIVE_EFFECT_REQUIRED_EP_DOWN = auto()
    DBO_SKILL_PASSIVE_EFFECT_APPLY_RANGE_TYPE = auto()
    DBO_SKILL_PASSIVE_EFFECT_APPLY_AREA_SIZE_UP = auto()
    DBO_SKILL_PASSIVE_EFFECT_USE_RANGE_MAX_UP = auto()

    DBO_SKILL_PASSIVE_EFFECT_COUNT = auto()

    DBO_SKILL_PASSIVE_EFFECT_INVALID = ((unsigned char)0xFF)

    DBO_SKILL_PASSIVE_EFFECT_FIRST = DBO_SKILL_PASSIVE_EFFECT_CASTING_TIME_DOWN
    DBO_SKILL_PASSIVE_EFFECT_LAST = DBO_SKILL_PASSIVE_EFFECT_COUNT - 1

class eSKILL_FUNCTION(IntEnum):
    SKILL_FUNCTION_VOLATILE_BUFF = 0  # Buff disappears when reconnecting
    SKILL_FUNCTION_ONLY_LOW_LP = auto()  # Available only when LP is less than 50% of maximum LP
    SKILL_FUNCTION_IGNORE_AFFECT_TIME = auto()  # Affecting time unconditionally set to 0 regardless of animation
    SKILL_FUNCTION_OVERWRITE_IF_SAME_GROUP = auto()  # Buff group When the same buff exists, it is unconditionally replaced with the latest buff
    SKILL_FUNCTION_STRONG_CASTING = auto()  # Skill that does not delay casting even if attacked
    SKILL_FUNCTION_SPECIAL_COOL_TIME_RULE = auto()  # Cooling time count directly controlled by the server
    SKILL_FUNCTION_SPECIAL_TARGET = auto()  # Show skill targets to nearby players
    SKILL_FUNCTION_FORCED_KNOCKDOWN = auto()  # Unconditional knockdown regardless of skill ability
    SKILL_FUNCTION_CANT_BE_TARGETTED = auto()  # Can not be targeted
    SKILL_FUNCTION_APPLY_NOT_ME = auto()  # Exclude yourself when choosing targets to which skill effects apply
    SKILL_FUNCTION_STOP_AUTO_ATTACK = auto()  # Turn off automatic attack mode after using skill
    SKILL_FUNCTION_SET_INVINCIBLE = auto()  # Invulnerability while using skill
    SKILL_FUNCTION_FAINTING_AFTER_APPLYING = auto()  # Skill effect after applying the skill to become fainted
    SKILL_FUNCTION_DAMAGE_CASTING_CANCEL = auto()
    SKILL_FUNCTION_COOLTIME_INVINCIBILITY = auto()
    SKILL_FUNCTION_CASTINGTIME_INVINCIBILITY = auto()
    SKILL_FUNCTION_BLESS_DEBUFF_INVINCIBILITY = auto()
    SKILL_FUNCTION_SUB_BUFF_SYSTEM = auto()
    SKILL_FUNCTION_INFINITE_DURATION = auto()
    SKILL_FUNCTION_INVISIBLE_ICON = auto()

    SKILL_FUNCTION_COUNT = auto()

    SKILL_FUNCTION_FIRST = SKILL_FUNCTION_VOLATILE_BUFF
    SKILL_FUNCTION_LAST = SKILL_FUNCTION_COUNT - 1

class eSKILL_FUNCTION_FLAG(IntEnum):
    SKILL_FUNCTION_FLAG_VOLATILE_BUFF = 1 << SKILL_FUNCTION_VOLATILE_BUFF
    SKILL_FUNCTION_FLAG_ONLY_LOW_LP = 1 << SKILL_FUNCTION_ONLY_LOW_LP
    SKILL_FUNCTION_FLAG_IGNORE_AFFECT_TIME = 1 << SKILL_FUNCTION_IGNORE_AFFECT_TIME
    SKILL_FUNCTION_FLAG_OVERWRITE_IF_SAME_GROUP = 1 << SKILL_FUNCTION_OVERWRITE_IF_SAME_GROUP
    SKILL_FUNCTION_FLAG_STRONG_CASTING = 1 << SKILL_FUNCTION_STRONG_CASTING
    SKILL_FUNCTION_FLAG_SPECIAL_COOL_TIME_RULE = 1 << SKILL_FUNCTION_SPECIAL_COOL_TIME_RULE
    SKILL_FUNCTION_FLAG_SPECIAL_TARGET = 1 << SKILL_FUNCTION_SPECIAL_TARGET
    SKILL_FUNCTION_FLAG_FORCED_KNOCKDOWN = 1 << SKILL_FUNCTION_FORCED_KNOCKDOWN
    SKILL_FUNCTION_FLAG_CANT_BE_TARGETTED = 1 << SKILL_FUNCTION_CANT_BE_TARGETTED
    SKILL_FUNCTION_FLAG_APPLY_NOT_ME = 1 << SKILL_FUNCTION_APPLY_NOT_ME
    SKILL_FUNCTION_FLAG_STOP_AUTO_ATTACK = 1 << SKILL_FUNCTION_STOP_AUTO_ATTACK
    SKILL_FUNCTION_FLAG_SET_INVINCIBLE = 1 << SKILL_FUNCTION_SET_INVINCIBLE
    SKILL_FUNCTION_FLAG_FAINTING_AFTER_APPLYING = 1 << SKILL_FUNCTION_FAINTING_AFTER_APPLYING
    SKILL_FUNCTION_FLAG_DAMAGE_CASTING_CANCEL = 1 << SKILL_FUNCTION_DAMAGE_CASTING_CANCEL
    SKILL_FUNCTION_FLAG_COOLTIME_INVINCIBILITY = 1 << SKILL_FUNCTION_COOLTIME_INVINCIBILITY
    SKILL_FUNCTION_FLAG_CASTINGTIME_INVINCIBILITY = 1 << SKILL_FUNCTION_CASTINGTIME_INVINCIBILITY
    SKILL_FUNCTION_FLAG_BLESS_DEBUFF_INVINCIBILITY = 1 << SKILL_FUNCTION_BLESS_DEBUFF_INVINCIBILITY
    SKILL_FUNCTION_FLAG_SUB_BUFF_SYSTEM = 1 << SKILL_FUNCTION_SUB_BUFF_SYSTEM
    SKILL_FUNCTION_FLAG_INFINITE_DURATION = 1 << SKILL_FUNCTION_INFINITE_DURATION
    SKILL_FUNCTION_FLAG_INVISIBLE_ICON = 1 << SKILL_FUNCTION_INVISIBLE_ICON

class eSKILL_TRANSFORM_USE_INFO(IntEnum):
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_NORMAL = 0
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_GREAT_NAMEK = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_SUPER_SAIYAN = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_PURE_MAJIN = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_KAIOKEN = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_SPINNING_ATTACK = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_VEHICLE = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_MIND_CURSE = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_BODY_CURSE = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_CHANGE_CURSE = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_ROLLING_ATTACK = auto()
    SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_RABIES = auto()

    SKILL_TRANSFORM_USE_INFO_COUNT = auto()

    SKILL_TRANSFORM_USE_INFO_FIRST = SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_NORMAL
    SKILL_TRANSFORM_USE_INFO_LAST = SKILL_TRANSFORM_USE_INFO_COUNT - 1

class eSKILL_TRANSFORM_USE_INFO_FLAG(IntEnum):
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_NORMAL = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_NORMAL
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_GREAT_NAMEK = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_GREAT_NAMEK
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SUPER_SAIYAN = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_SUPER_SAIYAN
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_PURE_MAJIN = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_PURE_MAJIN
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_KAIOKEN = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_KAIOKEN
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SPINNING_ATTACK = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_SPINNING_ATTACK
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_VEHICLE = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_VEHICLE
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_MIND_CURSE = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_MIND_CURSE
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_BODY_CURSE = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_BODY_CURSE
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_CHANGE_CURSE = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_CHANGE_CURSE
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_ROLLING_ATTACK = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_ROLLING_ATTACK
    SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_RABIES = 1 << SKILL_TRANSFORM_USE_INFO_ABLE_WHEN_RABIES

#-----------------------------------------------------------------------------------
# 스킬 이펙트 코드 정의
#-----------------------------------------------------------------------------------
# #ifdef DEF_SYSTEM_EFFECT_CODE  (preprocessor? i barely know her)
# #undef DEF_SYSTEM_EFFECT_CODE
# #endif
DEF_SYSTEM_EFFECT_CODE = lambda c, can_cast_when_being_interrupted: c,

class eSYSTEM_EFFECT_CODE(IntEnum):
    from NtlSystemEffect import *  # noqa: F403 (it is fine)

    MAX_SYSTEM_EFFECT_CODE = auto()

    INVALID_SYSTEM_EFFECT_CODE = 0xFFFFFFFF
#-----------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
# 스킬 관련 정의
#-----------------------------------------------------------------------------------
NTL_MAX_PC_HAVE_SKILL = 60  #new 60 old 120

NTL_MAX_NPC_HAVE_SKILL = 7

NTL_MAX_BLESS_BUFF_CHARACTER_HAS = 16
NTL_MAX_CURSE_BUFF_CHARACTER_HAS = 16
NTL_MAX_SUB_BUFF_CHARACTER_HAS = 16

DBO_MAX_BUFF_CHARACTER_HAS = NTL_MAX_BLESS_BUFF_CHARACTER_HAS + NTL_MAX_CURSE_BUFF_CHARACTER_HAS + NTL_MAX_SUB_BUFF_CHARACTER_HAS

NTL_MAX_EFFECT_IN_SKILL = 2
NTL_MAX_ARGUMENT_IN_EFFECT = 3  #new

NTL_SYSTEM_EFFECT_1 = 0

NTL_SYSTEM_EFFECT_2 = 1

NTL_EFFECT_APPLY_INTERVAL = 2000  # in millisecs.

NTL_MAX_NUMBER_OF_SKILL_TARGET = 32  #old 8 new 32

INVALID_BUFF_GROUP = 0xFF

DBO_BACKSTAB_DAMAGE_BONUS_IN_PERCENT = 50.0  # in percent

DBO_MAX_RP_BONUS_COUNT_PER_SKILL = 6

DBO_DEFAULT_BLOCK_MODE_SUCCESS_RATE = 70.0  # in percent

DBO_MAX_BLOCK_MODE_SUCCESS_RATE = 70.0  # in percent

DBO_MAX_CRITICAL_BLOCK_SUCCESS_RATE = 100.0  # in percent

DBO_CONFUSE_SCAN_DISTANCE_PC = 20.0  # in meters.

DBO_MAX_TERROR_MOVEMENT_DISTANCE = 30.0  # in meters.

DBO_SYSTEM_EFFECT_PULL_DISTANCE = 1.0  # in meters.

DBO_MIN_POWER_LEVEL_WHEN_HIDING_KI = 1

DBO_KEEPING_EFFECT_VALID_DISTANCE_BUFFER = 10.0  # in meters.

DBO_STRIKE_RUSH_MOVEMENT_SPEED = 60.0  # in m/s
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
# HTB 관련 정의
#-----------------------------------------------------------------------------------
NTL_HTB_MAX_PC_HAVE_HTB_SKILL = 2  # The maximum number of HTB skills the PC has // 30
NTL_HTB_MAX_SKILL_COUNT_IN_SET = 10  # The maximum number of skills that can be included in an HTB skill set
DBO_HTB_PREREQUISITE_RP_BALL = 1  # Minimum RP ball required to write HTB
#-----------------------------------------------------------------------------------


# AI skill condition information [2/15/2008 SGpro]
class eSKILLPRIORITY(IntEnum):
    SKILLPRIORITY_CALL = 0  # not used [2/15/2008 SGpro]
    SKILLPRIORITY_START = auto()  # not used [2/15/2008 SGpro]
    SKILLPRIORITY_FAINTING = auto()  # not used [2/15/2008 SGpro]
    SKILLPRIORITY_LP = auto()  # If lp is smaller than lp of table, cool time becomes, and it is delayed than table time, [10/29/2008 SGpro]
    SKILLPRIORITY_GIVE = auto()  # If lp is smaller than lp in table, it is cool time, and it is delayed than table time, [10/29/2008 SGpro]
    SKILLPRIORITY_TIME = auto()  # If the time and cool time of the table are appropriate for the condition, [10/29/2008 SGpro]
    SKILLPRIORITY_RINGRANGE = auto()  # Skills are activated if there are enemies in the donuts area. [8/12/2008 SGpro]
    SKILLPRIORITY_ONLYLP = auto()  # If lp is lower than lp of table and it is cool time, it will activate the skill, only once (it will play again when the energy is full and then decreased again) [10/29/2008 SGpro]

class eSKILL_USE_TYPE(IntEnum):
    SKILL_USE_TYPE_NORMAL = 0x0
    SKILL_USE_TYPE_SERVICE_SCS = auto()

    SKILL_USE_TYPE_COUNT = auto()

    SKILL_USE_TYPE_FIRST = 0
    SKILL_USE_TYPE_LAST = SKILL_USE_TYPE_COUNT - 1

class eBUFF_TYPE(IntEnum):
    BUFF_TYPE_BLESS = 0x0
    BUFF_TYPE_CURSE = auto()
    BUFF_TYPE_SUB = auto()

    BUFF_TYPE_COUNT = auto()
    BUFF_TYPE_INVALID = 0xFF


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
def NtlGetSystemEffectString(dwSystemEffectCode) -> "char": ...
def NtlCanCastWhenBeingInterrupted(eSystemEffectCode) -> "bool": ...
def Dbo_IsForBlessBuff(byActiveEffectType) -> "bool": ...
def Dbo_IsForCurseBuff(byActiveEffectType) -> "bool": ...
def Dbo_IsHarmfulEffectType(byActiveEffectType) -> "bool": ...
def Dbo_IsCurseType(byActiveEffectType) -> "bool": ...
def Dbo_GetLevelUpGainSP(byLevel, byLevelDiff=1) -> "DWORD": ...
def Dbo_GetLevelSP(byLevel) -> "DWORD": ...
def Dbo_IsAdvantageSkillType(byActiveEffectType) -> "bool": ...
def Dbo_GetRequiredZennyForNpcSkillInit(byLevel) -> "DWORD": ...
def Dbo_IsValidStateToUseSkill(dwTransformUseInfoBitFlag, byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, bIsSwimmingState, bIsJumpingState, eAirState, pwResultCode) -> "bool": ...

def Dbo_IsState_GreatNamek(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_SuperSaiyan(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_PureMajin(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_Kaioken(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_SpinningAttack(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_Vehicle(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_MindCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_BodyCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_ChangeCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_RollingAttack(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...
def Dbo_IsState_Rabies(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool": ...

def Dbo_IsSystemEffectForMindCurse(eSystemEffect) -> "bool": ...
def Dbo_IsSystemEffectForBodyCurse(eSystemEffect) -> "bool": ...
def Dbo_IsSystemEffectForStun(wSystemEffect) -> "bool": ...
def Dbo_IsSystemEffectForChangeCurse(eSystemEffect) -> "bool": ...
def Dbo_IsSystemEffectForFly(eSystemEffect) -> "bool": ...
def Dbo_IsSystemEffectForFlyDash(eSystemEffect) -> "bool": ...
def Dbo_IsSystemEffectForFlyAccel(eSystemEffect) -> "bool": ...

def Dbo_IsCcReduction(eSystemEffect) -> "bool": ...

#-----------------------------------------------------------------------------------

@dataclass  # was a struct
class sSKILL_TARGET_LIST:
    def __init__(self):
        Init()

    def Init(self) -> None:
        byTargetCount = 0
        memset(ahTarget, INVALID_HOBJECT, len(ahTarget))

    def AddTarget(self, hObject) -> "bool":
        if byTargetCount < NTL_MAX_NUMBER_OF_SKILL_TARGET:
            ahTarget[byTargetCount += 1] = hObject
            return True
        return False

    def IsExist(self, hObject) -> "bool":
        for j in range(0, byTargetCount):
            if hObject == ahTarget[j]:
                return True
        return False

    self.byTargetCount: "BYTE" = None
    self.ahTarget = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was HOBJECT[NTL_MAX_NUMBER_OF_SKILL_TARGET]


# Skill related packet structure
# #pragma pack(1)
@dataclass  # was a struct
class sDBO_LP_EP_RECOVERED:
    def Reset(self) -> None:
        bIsLpRecoveredWhenHit = False
        targetLpRecoveredWhenHit = 0
        bIsEpRecoveredWhenHit = False
        dwTargetEpRecoveredWhenHit = 0

    # void operator= (sDBO_LP_EP_RECOVERED& recover)
    # {
    # bIsLpRecoveredWhenHit = recover.bIsLpRecoveredWhenHit;
    # targetLpRecoveredWhenHit = recover.targetLpRecoveredWhenHit;
    # bIsEpRecoveredWhenHit = recover.bIsEpRecoveredWhenHit;
    # dwTargetEpRecoveredWhenHit = recover.dwTargetEpRecoveredWhenHit;
    # }

    self.bIsLpRecoveredWhenHit: "bool" = None
    self.targetLpRecoveredWhenHit: "int" = None
    self.bIsEpRecoveredWhenHit: "bool" = None
    self.dwTargetEpRecoveredWhenHit: "DWORD" = None

# System Effect 결과
@dataclass  # was a struct
class sDBO_SYSTEM_EFFECT_RESULT:

    self.eResultType: "eDBO_SYSTEM_EFFECT_RESULT_TYPE" = None

    union
        fResultValue: "float" = None

        # DH/HOT
        struct
            DH_HOT_fHealAmount_Lp: "float" = None
            DH_HOT_fHealAmount_Ep: "float" = None

        # DD/DOT
        struct
            DD_DOT_fDamage: "float" = None
            DD_DOT_fAbsorbedDamage: "float" = None
            DD_DOT_fReflectedDamage: "float" = None
            DD_DOT_lpEpRecovered: "sDBO_LP_EP_RECOVERED" = None  #new

        # ACTIVE_LP_STEAL, ACTIVE_EP_STEAL, ACTIVE_LP_STEAL_OVER_TIME, ACTIVE_EP_STEAL_OVER_TIME
        struct
            LP_EP_STEAL_fLpDamage: "float" = None
            LP_EP_STEAL_fEpDamage: "float" = None
            LP_EP_STEAL_fAbsorbedDamage: "float" = None
            LP_EP_STEAL_fReflectedDamage: "float" = None
            LP_EP_STEAL_fLpGained: "float" = None
            LP_EP_STEAL_fEpGained: "float" = None

# SKILL Result value
@dataclass  # was a struct
class sSKILL_RESULT:
    self.hTarget: "HOBJECT" = None
    self.byAttackResult: "BYTE" = None  # eBATTLE_ATTACK_RESULT
    self.effectResult = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_SYSTEM_EFFECT_RESULT[NTL_MAX_EFFECT_IN_SKILL]
    self.byBlockedAction: "BYTE" = None  # eDBO_GUARD_TYPE
    self.damageByReflectingCurse: "int" = None  #new
    self.vShift: "sVECTOR3" = None
    self.vFinalSubjectLoc: "sVECTOR3" = None

@dataclass  # was a struct
class sSKILL_DATA:
    self.skillIndex: "BYTE" = None  #old bySlot
    self.skillId: "TBLIDX" = None
    self.nRemainSec: "int" = None
    self.nExp: "int" = None
    self.byRpBonusType: "BYTE" = None
    self.bIsRpBonusAuto: "bool" = None

@dataclass  # was a struct
class sBUFF_DATA:
    self.buffIndex: "BYTE" = None  #new
    self.sourceTblidx: "TBLIDX" = None
    self.bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
    self.dwInitialDuration: "DWORD" = None
    self.dwTimeRemaining: "DWORD" = None  # in Millisecs.
    self.anArgument1 = [None] * 3  # was int[3]
    self.anArgument2 = [None] * 3  # was int[3]
    self.effectValue1: "NTL_LONG_DOUBLE" = None
    self.effectValue2: "NTL_LONG_DOUBLE" = None
    self.byBuffGroup: "BYTE" = None
    self.bIsDBUpdateFiltering: "bool" = None


@dataclass  # was a struct
class sPET_BUFF_DATA:
    self.byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
    self.buffIndex: "BYTE" = None  #new
    self.bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
    self.sourceTblidx: "TBLIDX" = None
    self.dwInitialDuration: "DWORD" = None
    self.dwTimeRemaining: "DWORD" = None  # in Millisecs.
    self.anArgument1 = [None] * NTL_MAX_ARGUMENT_IN_EFFECT  # was int[NTL_MAX_ARGUMENT_IN_EFFECT]
    self.anArgument2 = [None] * NTL_MAX_ARGUMENT_IN_EFFECT  # was int[NTL_MAX_ARGUMENT_IN_EFFECT]
    self.effectValue1: "double" = None
    self.effectValue2: "double" = None


# HTB skill data (for DB loading)
@dataclass  # was a struct
class sHTB_SKILL_DATA:
    self.skillId: "TBLIDX" = None  # HTB Skill ID
    self.dwSkillTime: "DWORD" = None  # Remaining time(in millisecs.)


# Skill information
@dataclass  # was a struct
class sSKILL_INFO:
    self.tblidx: "TBLIDX" = None  # skill tblidx
    self.dwTimeRemaining: "DWORD" = None  # in millisecs.
    self.nExp: "int" = None
    self.skillIndex: "BYTE" = None  # old bySlotId;
    self.byRpBonusType: "BYTE" = None  # eDBO_RP_BONUS_TYPE
    self.bIsRpBonusAuto: "bool" = None


# Pet Skill Information
@dataclass  # was a struct
class sSKILL_INFO_PET:
    self.tblidx: "TBLIDX" = None  # skill tblidx
    self.skillIndex: "BYTE" = None  # old bySlotIndex;


class uDBO_BUFF_PARAMETER:
    self.fParameter: "float" = None

    struct
        DOT_fDamage: "float" = None
        DOT_fBonusDamage: "float" = None
        DOT_fReflecetedDamage: "float" = None
        DOT_lpEpRecovered: "sDBO_LP_EP_RECOVERED" = None
    struct
        HOT_fHealAmount_Lp: "float" = None
        HOT_fHealAmount_Ep: "float" = None
    struct
        ACTIVE_LP_EP_STEAL_OVER_TIME_fDamage: "float" = None
        ACTIVE_LP_EP_STEAL_OVER_TIME_bInPercent: "bool" = None
        ACTIVE_LP_EP_STEAL_OVER_TIME_fRatio: "float" = None
    struct
        commonConfigTblidx: "TBLIDX" = None
        dwRemainTime: "DWORD" = None
        dwRemainValue: "DWORD" = None
    struct
        ACTIVE_VIABILITY_fParameter: "float" = None
        ACTIVE_VIABILITY_bIsEffectActivated: "bool" = None

class eDBO_BUFF_PARAMETER_TYPE(IntEnum):
    DBO_BUFF_PARAMETER_TYPE_DEFAULT = 0
    DBO_BUFF_PARAMETER_TYPE_DOT = auto()
    DBO_BUFF_PARAMETER_TYPE_HOT = auto()
    DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_STEAL_OVER_TIME = auto()
    DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_AUTO_RECOVER = auto()

    DBO_BUFF_PARAMETER_TYPE_COUNT = auto()
    DBO_BUFF_PARAMETER_TYPE_FIRST = DBO_BUFF_PARAMETER_TYPE_DEFAULT
    DBO_BUFF_PARAMETER_TYPE_LAST = DBO_BUFF_PARAMETER_TYPE_COUNT - 1

#new
@dataclass  # was a struct
class sDBO_BUFF_PARAMETER:
    def __init__(self, DBO_BUFF_PARAMETER_TYPE_DEFAULT):
        .ZeroMemory(buffParameter, len(uDBO_BUFF_PARAMETER))

    self.byBuffParameterType: "BYTE" = None
    self.buffParameter: "uDBO_BUFF_PARAMETER" = None

@dataclass  # was a struct
class sBUFF_INFO:
    def __init__(self):
        buffIndex = INVALID_BYTE
        sourceTblidx = INVALID_TBLIDX
        bySourceType = INVALID_BYTE
        dwInitialDuration = INVALID_DWORD
        dwTimeRemaining = INVALID_DWORD
        bActive = False

    self.buffIndex: "BYTE" = None  #new
    self.sourceTblidx: "TBLIDX" = None
    self.bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
    self.dwInitialDuration: "DWORD" = None
    self.dwTimeRemaining: "DWORD" = None  # in millisecs.
    self.bActive: "bool" = None  #set buff active or inactive
    self.aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]


# HTB Skill data (for client delivery)
@dataclass  # was a struct
class sHTB_SKILL_INFO:
    self.skillId: "TBLIDX" = None  # HTB Skill ID
    self.bySlotId: "BYTE" = None
    self.dwTimeRemaining: "DWORD" = None  # millisecs


# HTB Skill result
@dataclass  # was a struct
class sHTBSKILL_RESULT:
    self.byStep: "BYTE" = None  # Current HTB step
    self.sSkillResult: "sSKILL_RESULT" = None

@dataclass  # was a struct
class sDBO_UPDATED_SKILL_DATA:
    self.bySkillPassiveEffect: "BYTE" = None  # eDBO_SKILL_PASSIVE_EFFECT
    union
        # DBO_SKILL_PASSIVE_EFFECT_CASTING_TIME_DOWN
        fCasting_Time: "float" = None

        # DBO_SKILL_PASSIVE_EFFECT_COOL_TIME_DOWN
        wCool_Time: "WORD" = None

        # DBO_SKILL_PASSIVE_EFFECT_SYSTEM_EFFECT_VALUE_UP
        aSkill_Effect_Value = [None] * NTL_MAX_EFFECT_IN_SKILL  # was double[NTL_MAX_EFFECT_IN_SKILL]  #change from float to double

        # DBO_SKILL_PASSIVE_EFFECT_KEEP_TIME_UP
        wKeep_Time: "WORD" = None

        # DBO_SKILL_PASSIVE_EFFECT_REQUIRED_EP_DOWN
        wRequire_EP: "WORD" = None

        # DBO_SKILL_PASSIVE_EFFECT_APPLY_RANGE_TYPE
        byApply_Range: "BYTE" = None

        # DBO_SKILL_PASSIVE_EFFECT_APPLY_AREA_SIZE_UP
        struct
            byApply_Area_Size_1: "BYTE" = None
            byApply_Area_Size_2: "BYTE" = None

        # DBO_SKILL_PASSIVE_EFFECT_USE_RANGE_MAX_UP
        byUse_Range_Max: "BYTE" = None


@dataclass  # was a struct
class sBUFF_MAP:
    self.buffIndex: "BYTE" = None  #new
    self.sourceTblidx: "TBLIDX" = None
    self.bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
    self.dwInitialDuration: "DWORD" = None
    self.dwTimeRemaining: "DWORD" = None  # in millisecs.
    self.bActive: "bool" = None  #set buff active or inactive
    self.aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]
    self.hCaster: "HOBJECT" = None
    self.auiEffectCode = [None] * NTL_MAX_EFFECT_IN_SKILL  # was TBLIDX[NTL_MAX_EFFECT_IN_SKILL]
    self.byBuffType: "BYTE" = None  #eBUFF_TYPE


# #pragma pack()
