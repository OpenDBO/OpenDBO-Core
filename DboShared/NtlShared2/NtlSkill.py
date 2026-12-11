# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlSkill.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlSkill.cpp` (665 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSkill.cpp
#
#	Begin		:	2006-08-31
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
from NtlBitFlagManager import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
# 스킬 이펙트 코드 정의
#-----------------------------------------------------------------------------------
# #ifdef DEF_SYSTEM_EFFECT_CODE  (preprocessor? i barely know her)
# #undef DEF_SYSTEM_EFFECT_CODE
# #endif
DEF_SYSTEM_EFFECT_CODE = lambda c, can_cast_when_being_interrupted: #c,

const char * s_system_effect_string[ MAX_SYSTEM_EFFECT_CODE ] =
    from NtlSystemEffect import *  # noqa: F403 (it is fine)

# #ifdef DEF_SYSTEM_EFFECT_CODE
# #undef DEF_SYSTEM_EFFECT_CODE
# #endif
DEF_SYSTEM_EFFECT_CODE = lambda c, can_cast_when_being_interrupted: can_cast_when_being_interrupted,

const bool s_system_effect_can_cast_when_being_interrupted[ MAX_SYSTEM_EFFECT_CODE ] =
    from NtlSystemEffect import *  # noqa: F403 (it is fine)
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlGetSystemEffectString(dwSystemEffectCode) -> "char":
    if dwSystemEffectCode >= MAX_SYSTEM_EFFECT_CODE:
        return "NOT DEFINED CODE"

    return s_system_effect_string[ dwSystemEffectCode ]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlCanCastWhenBeingInterrupted(eSystemEffectCode) -> "bool":
    if eSystemEffectCode >= MAX_SYSTEM_EFFECT_CODE:
        return False

    return s_system_effect_can_cast_when_being_interrupted[ eSystemEffectCode ]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_IsForBlessBuff(byActiveEffectType) -> "bool":
    match byActiveEffectType:
        case SKILL_ACTIVE_TYPE_DD:
            case SKILL_ACTIVE_TYPE_DOT:
                case SKILL_ACTIVE_TYPE_DH:
                    return False

        case SKILL_ACTIVE_TYPE_HOT:
            return True

        case SKILL_ACTIVE_TYPE_DB:
            return False

        case SKILL_ACTIVE_TYPE_BB:
            return True

        case SKILL_ACTIVE_TYPE_DC:
            case SKILL_ACTIVE_TYPE_CB:
                return False

        case _:
            return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_IsForCurseBuff(byActiveEffectType) -> "bool":
    match byActiveEffectType:
        case SKILL_ACTIVE_TYPE_DD:
            return False

        case SKILL_ACTIVE_TYPE_DOT:
            return True

        case SKILL_ACTIVE_TYPE_DH:
            case SKILL_ACTIVE_TYPE_HOT:
                case SKILL_ACTIVE_TYPE_DB:
                    case SKILL_ACTIVE_TYPE_BB:
                        case SKILL_ACTIVE_TYPE_DC:
                            return False

        case SKILL_ACTIVE_TYPE_CB:
            return True

        case _:
            return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_IsHarmfulEffectType(byActiveEffectType) -> "bool":
    match byActiveEffectType:
        case SKILL_ACTIVE_TYPE_DD:
            case SKILL_ACTIVE_TYPE_DOT:
                return True

        case SKILL_ACTIVE_TYPE_DH:
            case SKILL_ACTIVE_TYPE_HOT:
                case SKILL_ACTIVE_TYPE_DB:
                    case SKILL_ACTIVE_TYPE_BB:
                        return False

        case SKILL_ACTIVE_TYPE_DC:
            case SKILL_ACTIVE_TYPE_CB:
                return True

        case _:
            return False


def Dbo_IsCurseType(byActiveEffectType) -> "bool":
    return byActiveEffectType == SKILL_ACTIVE_TYPE_DC or byActiveEffectType == SKILL_ACTIVE_TYPE_CB


def Dbo_GetLevelUpGainSP(byLevel, byLevelDiff) -> "DWORD":
    return Dbo_GetLevelSP( byLevel ) - Dbo_GetLevelSP( byLevel-byLevelDiff )


def Dbo_GetLevelSP(byLevel) -> "DWORD":
    if byLevel<1:
        return 0
    elif 1 == byLevel:
        return DWORD( 0 )
    else:
        float fLevel( byLevel )
        return DWORD( fLevel-1 )


def Dbo_IsAdvantageSkillType(byActiveEffectType) -> "bool":
    match byActiveEffectType:
        case SKILL_ACTIVE_TYPE_DD:
            case SKILL_ACTIVE_TYPE_DOT:
                return False

        case SKILL_ACTIVE_TYPE_DH:
            case SKILL_ACTIVE_TYPE_HOT:
                case SKILL_ACTIVE_TYPE_DB:
                    case SKILL_ACTIVE_TYPE_BB:
                        return True

        case SKILL_ACTIVE_TYPE_DC:
            case SKILL_ACTIVE_TYPE_CB:
                return False

        case _:
            return False

    #return false;


def Dbo_GetRequiredZennyForNpcSkillInit(byLevel) -> "DWORD":
    if byLevel == 1:
        return 350

    return (525 * (byLevel - 1)) + 350


def Dbo_IsValidStateToUseSkill(dwTransformUseInfoBitFlag, byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, bIsSwimmingState, bIsJumpingState, eAirState, pwResultCode) -> "bool":
    validState: "CNtlBitFlagManager" = None
    validAspectState: "CNtlBitFlagManager" = None
    bInit = False
    qwInvalidCondition = 0

    if pwResultCode:
        *pwResultCode = 601  # GAME_SKILL_CANT_CAST_NOW;

    if bIsSwimmingState or bIsJumpingState:
        return False
    elif eAirState == AIR_STATE_ON:
        return False
    else:
        if not bInit:
            #can only use skills when char is in one of these states
            validState.Create(CHARSTATE_COUNT)
            validState.Set(CHARSTATE_STANDING)
            validState.Set(CHARSTATE_MOVING)
            validState.Set(CHARSTATE_DESTMOVE)
            validState.Set(CHARSTATE_FOLLOWING)
            validState.Set(CHARSTATE_KEEPING_EFFECT)

            validAspectState.Create(ASPECTSTATE_COUNT)

            #cant use skills when char has one of these conditions
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_ATTACK_DISALLOW))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_DIRECT_PLAY))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_CONFUSED))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_TERROR))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_AFTEREFFECT))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_FAKE_DEATH))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_BATTLE_INABILITY))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_SKILL_INABILITY))
            BIT_FLAG_SET(qwInvalidCondition, MAKE_BIT_FLAG64(CHARCOND_RABIES))

            bInit = True

        CNtlBitFlagManager validStateNew(validState)
        CNtlBitFlagManager validAspectStateNew(validAspectState)
        qwInvalidCharConditionNew = qwInvalidCondition
        bAnyRestrictedState = False

        if BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_GREAT_NAMEK) and Dbo_IsState_GreatNamek(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 638  # GAME_SKILL_CANT_USE_SKILL_WHEN_GREAT_NAMEK;

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SUPER_SAIYAN) and Dbo_IsState_SuperSaiyan(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 636  # GAME_SKILL_CANT_USE_SKILL_WHEN_SUPER_SAIYAN;

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_PURE_MAJIN) and Dbo_IsState_PureMajin(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 637  # GAME_SKILL_CANT_USE_SKILL_WHEN_PURE_MAJIN;

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_KAIOKEN) and Dbo_IsState_Kaioken(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 639  # GAME_SKILL_CANT_USE_SKILL_WHEN_KAIOKEN;

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SPINNING_ATTACK) and Dbo_IsState_SpinningAttack(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 640  # GAME_SKILL_CANT_USE_SKILL_WHEN_SPINNING_ATTACK;

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_VEHICLE) and Dbo_IsState_Vehicle(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 641  # GAME_SKILL_CANT_USE_SKILL_WHEN_VEHICLE;

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_MIND_CURSE) and Dbo_IsState_MindCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_BODY_CURSE) and Dbo_IsState_BodyCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_CHANGE_CURSE) and Dbo_IsState_ChangeCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_ROLLING_ATTACK) and Dbo_IsState_RollingAttack(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 1456  # GAME_SKILL_CANT_USE_SKILL_WHEN_ROLLING_ATTACK;

        if bAnyRestrictedState == False and BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_RABIES) and Dbo_IsState_Rabies(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validStateNew, validAspectStateNew, qwInvalidCharConditionNew):
            bAnyRestrictedState = True
            if pwResultCode:
                *pwResultCode = 1457  # GAME_SKILL_CANT_USE_SKILL_WHEN_RABIES;

        if bAnyRestrictedState or BIT_FLAG_TEST(dwTransformUseInfoBitFlag, SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_NORMAL):
            if validStateNew.IsSet(byCurStateId):
                if (qwInvalidCharConditionNew & qwCurCharCondition) == 0:  #check if forbidden char conditions are not set
                    if byCurAspectStateId == ASPECTSTATE_INVALID or validAspectStateNew.IsSet(byCurAspectStateId):
                        if pwResultCode:
                            *pwResultCode = 500  # GAME_SUCCESS;
                        #	printf("qwInvalidCharConditionNew %I64u, qwCurCharCondition %I64u, %I64u \n", qwInvalidCharConditionNew, qwCurCharCondition, qwCurCharCondition | qwInvalidCharConditionNew);
                        return True
            else:
                if byCurStateId == CHARSTATE_SKILL_AFFECTING:
                    if pwResultCode:
                        *pwResultCode = 666  # GAME_ANOTHER_SKILL_CANT_CAST_NOW;

    return False


def Dbo_IsState_GreatNamek(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurAspectStateId == ASPECTSTATE_GREAT_NAMEK:
        if validAspectState:
            validAspectState.Set(byCurAspectStateId)
        return True

    return False


def Dbo_IsState_SuperSaiyan(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurAspectStateId == ASPECTSTATE_SUPER_SAIYAN:
        if validAspectState:
            validAspectState.Set(byCurAspectStateId)

        return True

    return False


def Dbo_IsState_PureMajin(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurAspectStateId == ASPECTSTATE_PURE_MAJIN:
        if validAspectState:
            validAspectState.Set(byCurAspectStateId)
        return True

    return False


def Dbo_IsState_Kaioken(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurAspectStateId == ASPECTSTATE_KAIOKEN:
        if validAspectState:
            validAspectState.Set(byCurAspectStateId)
        return True

    return False


def Dbo_IsState_SpinningAttack(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurAspectStateId == ASPECTSTATE_SPINNING_ATTACK:
        if validAspectState:
            validAspectState.Set(byCurAspectStateId)
        return True

    return False


def Dbo_IsState_Vehicle(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurAspectStateId == ASPECTSTATE_VEHICLE:
        if validAspectState:
            validAspectState.Set(byCurAspectStateId)
        return True

    return False


def Dbo_IsState_MindCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurAspectStateId)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(validAspectState)

    if BIT_FLAG_TEST(qwCurCharCondition, MAKE_BIT_FLAG64(CHARCOND_TAUNT)) or BIT_FLAG_TEST(qwCurCharCondition, MAKE_BIT_FLAG64(CHARCOND_CONFUSED)) or BIT_FLAG_TEST(qwCurCharCondition, MAKE_BIT_FLAG64(CHARCOND_TERROR)) or BIT_FLAG_TEST(qwCurCharCondition, MAKE_BIT_FLAG64(CHARCOND_SKILL_INABILITY)):
        BIT_FLAG_UNSET(*qwValidCharCondition, MAKE_BIT_FLAG64(CHARCOND_TAUNT))
        BIT_FLAG_UNSET(*qwValidCharCondition, MAKE_BIT_FLAG64(CHARCOND_CONFUSED))
        BIT_FLAG_UNSET(*qwValidCharCondition, MAKE_BIT_FLAG64(CHARCOND_TERROR))
        BIT_FLAG_UNSET(*qwValidCharCondition, MAKE_BIT_FLAG64(CHARCOND_SKILL_INABILITY))

        return True

    return False


def Dbo_IsState_BodyCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(byCurAspectStateId)
    UNREFERENCED_PARAMETER(validAspectState)

    if byCurStateId == CHARSTATE_KNOCKDOWN:
        return False

    if byCurStateId == CHARSTATE_PARALYZED:
        if validState:
            validState.Set(byCurStateId)
        return True
    elif byCurStateId != CHARSTATE_STUNNED or (eStunType != DBO_STUN_TYPE_GENERAL and eStunType != DBO_STUN_TYPE_TIED):
        if BIT_FLAG_TEST(qwCurCharCondition, MAKE_BIT_FLAG64(CHARCOND_SKILL_INABILITY)):
            #BIT_FLAG_SET(*qwValidCharCondition, qwCurCharCondition);
            BIT_FLAG_UNSET(*qwValidCharCondition, MAKE_BIT_FLAG64(CHARCOND_SKILL_INABILITY))

        if validState:  #if we dont do this, then players cant use ssj while debuff like candy
            validState.Set(byCurStateId)

        return True
    else:
        if validState:
            validState.Set(byCurStateId)

        return True

    return False


def Dbo_IsState_ChangeCurse(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(byCurAspectStateId)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validAspectState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurStateId != CHARSTATE_STUNNED or eStunType != DBO_STUN_TYPE_STONE or eStunType != DBO_STUN_TYPE_CANDY:
        return False
    else:
        if validState:
            validState.Set(byCurStateId)

        return True


def Dbo_IsState_RollingAttack(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(qwCurCharCondition)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(qwValidCharCondition)

    if byCurAspectStateId == ASPECTSTATE_ROLLING_ATTACK:
        if validAspectState:
            validAspectState.Set(byCurAspectStateId)
        return True

    return False


def Dbo_IsState_Rabies(byCurStateId, eStunType, byCurAspectStateId, qwCurCharCondition, validState, validAspectState, qwValidCharCondition) -> "bool":
    UNREFERENCED_PARAMETER(byCurStateId)
    UNREFERENCED_PARAMETER(eStunType)
    UNREFERENCED_PARAMETER(byCurAspectStateId)
    UNREFERENCED_PARAMETER(validState)
    UNREFERENCED_PARAMETER(validAspectState)

    if BIT_FLAG_TEST(qwCurCharCondition, MAKE_BIT_FLAG64(CHARCOND_RABIES)):
        BIT_FLAG_UNSET(*qwValidCharCondition, MAKE_BIT_FLAG64(CHARCOND_RABIES))

        return True

    return False


def Dbo_IsSystemEffectForMindCurse(eSystemEffect) -> "bool":
    return eSystemEffect == ACTIVE_TAUNT or eSystemEffect == ACTIVE_CONFUSE or eSystemEffect == ACTIVE_TERROR


def Dbo_IsSystemEffectForBodyCurse(eSystemEffect) -> "bool":
    return eSystemEffect == ACTIVE_PARALYZE or eSystemEffect == ACTIVE_STUN
    or eSystemEffect == ACTIVE_SLEEP
    or eSystemEffect == ACTIVE_STONE or eSystemEffect == ACTIVE_CANDY or eSystemEffect == ACTIVE_TIED_UP
    or eSystemEffect == ACTIVE_FREEZE or eSystemEffect == ACTIVE_WARP_STUN


def Dbo_IsSystemEffectForStun(wSystemEffect) -> "bool":
    return wSystemEffect == ACTIVE_PARALYZE or wSystemEffect == ACTIVE_STUN or wSystemEffect == ACTIVE_WARP_STUN


def Dbo_IsSystemEffectForChangeCurse(eSystemEffect) -> "bool":
    return eSystemEffect == ACTIVE_STONE or eSystemEffect == ACTIVE_CANDY


def Dbo_IsSystemEffectForFly(eSystemEffect) -> "bool":
    return eSystemEffect == ACTIVE_AIR_MOVE or eSystemEffect == ACTIVE_AIR_MOVE_DASH_ACCEL


def Dbo_IsSystemEffectForFlyDash(eSystemEffect) -> "bool":
    return eSystemEffect == ACTIVE_AIR_DASH or eSystemEffect == ACTIVE_AIR_MOVE_DASH_ACCEL


def Dbo_IsSystemEffectForFlyAccel(eSystemEffect) -> "bool":
    return eSystemEffect == ACTIVE_AIR_ACCEL or eSystemEffect == ACTIVE_AIR_MOVE_DASH_ACCEL

def Dbo_IsCcReduction(eSystemEffect) -> "bool":
    return eSystemEffect == ACTIVE_YELL or eSystemEffect == ACTIVE_TAUNT or eSystemEffect == ACTIVE_PARALYZE
    or eSystemEffect == ACTIVE_CONFUSE or eSystemEffect == ACTIVE_TERROR or eSystemEffect == ACTIVE_STUN
    or eSystemEffect == ACTIVE_SLEEP or eSystemEffect == ACTIVE_MOVE_SPEED_DOWN or eSystemEffect == ACTIVE_TIED_UP
    or eSystemEffect == ACTIVE_FREEZE or eSystemEffect == ACTIVE_WARP_STUN or eSystemEffect == ACTIVE_BATTLE_INABILITY or eSystemEffect == ACTIVE_SKILL_INABILITY
