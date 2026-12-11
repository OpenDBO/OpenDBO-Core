# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCharacter.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlCharacter.cpp` (529 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlCharacterState.cpp
#
#	Begin		:	2007-10-23
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from Utils import *  # noqa: F403 (it is fine)

DBO_PURE_MAJIN_MODEL_RESOURCE_NAME = "A_PURE_MAJIN"

#-----------------------------------------------------------------------------------
# BotData 초기화
#-----------------------------------------------------------------------------------
def InitBotData(rsBotData) -> None:
    rsBotData.tblidx = INVALID_TBLIDX
    rsBotData.worldID = INVALID_WORLDID
    rsBotData.worldtblidx = INVALID_TBLIDX
    ZeroMemory( rsBotData.vCurLoc, len(sVECTOR3) )
    ZeroMemory( rsBotData.vCurDir, len(sVECTOR3) )

    ZeroMemory( rsBotData.vSpawnLoc, len(sVECTOR3) )
    ZeroMemory( rsBotData.vSpawnDir, len(sVECTOR3) )
    rsBotData.bySpawnRange = 0
    rsBotData.wSpawnTime = 0
    rsBotData.bySpawnFuncFlag = 0

    rsBotData.byMoveType = SPAWN_MOVE_UNKNOWN
    rsBotData.byMoveRange = 0
    rsBotData.byWanderRange = 0

    rsBotData.actionpatternTblIdx = INVALID_TBLIDX

    rsBotData.pathTblidx = INVALID_TBLIDX

    rsBotData.sScriptData.Init()

    rsBotData.partyID = INVALID_PARTYID
    rsBotData.bPartyLeader = False
    ZeroMemory( rsBotData.vPartyLeaderDistance, len(sVECTOR3) )

    rsBotData.qwCharConditionFlag = 0

    rsBotData.hTargetFixedExecuter = INVALID_HOBJECT

    rsBotData.byImmortalMode = 0

    rsBotData.sBotSubData.Init()


#-----------------------------------------------------------------------------------
# NpcData 초기화
#-----------------------------------------------------------------------------------
def InitNpcData(rsNpcData) -> None:
    InitBotData( rsNpcData )


#-----------------------------------------------------------------------------------
# MobData 초기화
#-----------------------------------------------------------------------------------
def InitMobData(rsMobData) -> None:
    InitBotData( rsMobData )

    rsMobData.spawnGroupId = INVALID_SPAWNGROUPID


#-----------------------------------------------------------------------------------
# Copy character state data
#-----------------------------------------------------------------------------------
def CopyCharState(pDest, pSrc) -> None:
    # State base

    memcpy( pDest.sCharStateBase, pSrc.sCharStateBase, len( sCHARSTATE_BASE ) )


    # Detail state

    match pSrc.sCharStateBase.byStateID:
        case CHARSTATE_SPAWNING:
            pDest.sCharStateDetail.sCharStateSpawning = pSrc.sCharStateDetail.sCharStateSpawning
        break

        case CHARSTATE_DESPAWNING:
            pDest.sCharStateDetail.sCharStateDespawning = pSrc.sCharStateDetail.sCharStateDespawning
        break

        case CHARSTATE_STANDING:
            pDest.sCharStateDetail.sCharStateStanding = pSrc.sCharStateDetail.sCharStateStanding
        break

        case CHARSTATE_SITTING:
            pDest.sCharStateDetail.sCharStateSitting = pSrc.sCharStateDetail.sCharStateSitting
        break

        case CHARSTATE_FAINTING:
            pDest.sCharStateDetail.sCharStateFainting = pSrc.sCharStateDetail.sCharStateFainting
        break

        case CHARSTATE_CAMPING:
            pDest.sCharStateDetail.sCharStateCamping = pSrc.sCharStateDetail.sCharStateCamping
        break

        case CHARSTATE_LEAVING:
            pDest.sCharStateDetail.sCharStateLeaving = pSrc.sCharStateDetail.sCharStateLeaving
        break

        case CHARSTATE_MOVING:
            pDest.sCharStateDetail.sCharStateMoving = pSrc.sCharStateDetail.sCharStateMoving
        break

        case CHARSTATE_DESTMOVE:
            pDest.sCharStateDetail.sCharStateDestMove.byMoveFlag = pSrc.sCharStateDetail.sCharStateDestMove.byMoveFlag
            pDest.sCharStateDetail.sCharStateDestMove.bHaveSecondDestLoc = pSrc.sCharStateDetail.sCharStateDestMove.bHaveSecondDestLoc
            pDest.sCharStateDetail.sCharStateDestMove.vSecondDestLoc = pSrc.sCharStateDetail.sCharStateDestMove.vSecondDestLoc
            pDest.sCharStateDetail.sCharStateDestMove.byDestLocCount = pSrc.sCharStateDetail.sCharStateDestMove.byDestLocCount
            .CopyMemory(pDest.sCharStateDetail.sCharStateDestMove.avDestLoc, pSrc.sCharStateDetail.sCharStateDestMove.avDestLoc, len((pDest.sCharStateDetail.sCharStateDestMove.avDestLoc)[0]) * pDest.sCharStateDetail.sCharStateDestMove.byDestLocCount)
        break

        case CHARSTATE_FOLLOWING:
            pDest.sCharStateDetail.sCharStateFollwing = pSrc.sCharStateDetail.sCharStateFollwing
        break

        case CHARSTATE_FALLING:
            pDest.sCharStateDetail.sCharStateFalling = pSrc.sCharStateDetail.sCharStateFalling
        break

        case CHARSTATE_DASH_PASSIVE:
            pDest.sCharStateDetail.sCharStateDashPassive = pSrc.sCharStateDetail.sCharStateDashPassive
        break

        case CHARSTATE_TELEPORTING:
            pDest.sCharStateDetail.sCharStateTeleporting = pSrc.sCharStateDetail.sCharStateTeleporting
        break

        case CHARSTATE_SLIDING:
            pDest.sCharStateDetail.sCharStateSliding = pSrc.sCharStateDetail.sCharStateSliding
        break

        case CHARSTATE_KNOCKDOWN:
            pDest.sCharStateDetail.sCharStateKnockdown = pSrc.sCharStateDetail.sCharStateKnockdown
        break

        case CHARSTATE_FOCUSING:
            pDest.sCharStateDetail.sCharStateFocusing = pSrc.sCharStateDetail.sCharStateFocusing
        break

        case CHARSTATE_CASTING:
            pDest.sCharStateDetail.sCharStateCasting = pSrc.sCharStateDetail.sCharStateCasting
        break

        case CHARSTATE_SKILL_AFFECTING:
            pDest.sCharStateDetail.sCharStateSkillAffecting = pSrc.sCharStateDetail.sCharStateSkillAffecting
        break

        case CHARSTATE_KEEPING_EFFECT:
            pDest.sCharStateDetail.sCharStateKeepingEffect = pSrc.sCharStateDetail.sCharStateKeepingEffect
        break

        case CHARSTATE_CASTING_ITEM:
            pDest.sCharStateDetail.sCharStateCastingItem = pSrc.sCharStateDetail.sCharStateCastingItem
        break

        case CHARSTATE_STUNNED:
            pDest.sCharStateDetail.sCharStateStunned = pSrc.sCharStateDetail.sCharStateStunned
        break

        case CHARSTATE_SLEEPING:
            pDest.sCharStateDetail.sCharStateSleeping = pSrc.sCharStateDetail.sCharStateSleeping
        break

        case CHARSTATE_PARALYZED:
            pDest.sCharStateDetail.sCharStateParalyzed = pSrc.sCharStateDetail.sCharStateParalyzed
        break

        case CHARSTATE_HTB:
            pDest.sCharStateDetail.sCharStateHTB.HTBId = pSrc.sCharStateDetail.sCharStateHTB.HTBId
            pDest.sCharStateDetail.sCharStateHTB.hTarget = pSrc.sCharStateDetail.sCharStateHTB.hTarget
            pDest.sCharStateDetail.sCharStateHTB.byStepCount = pSrc.sCharStateDetail.sCharStateHTB.byStepCount
            pDest.sCharStateDetail.sCharStateHTB.byCurStep = pSrc.sCharStateDetail.sCharStateHTB.byCurStep
            pDest.sCharStateDetail.sCharStateHTB.byResultCount = pSrc.sCharStateDetail.sCharStateHTB.byResultCount
            for i in range(0, pSrc.sCharStateDetail.sCharStateHTB.byResultCount):
                pDest.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i] = pSrc.sCharStateDetail.sCharStateHTB.aHTBSkillResult[i]
        break

        case CHARSTATE_SANDBAG:
            pDest.sCharStateDetail.sCharStateSandBag = pSrc.sCharStateDetail.sCharStateSandBag
        break

        case CHARSTATE_CHARGING:
            pDest.sCharStateDetail.sCharStateCharging = pSrc.sCharStateDetail.sCharStateCharging
        break

        case CHARSTATE_GUARD:
            pass  # TODO(snake): port the rest of this
        break

        case CHARSTATE_PRIVATESHOP:
            pDest.sCharStateDetail.sCharStatePrivateShop = pSrc.sCharStateDetail.sCharStatePrivateShop
        break

        case CHARSTATE_DIRECT_PLAY:
            pDest.sCharStateDetail.sCharStateDirectPlay = pSrc.sCharStateDetail.sCharStateDirectPlay
        break

        case CHARSTATE_OPERATING:
            pDest.sCharStateDetail.sCharStateOperating = pSrc.sCharStateDetail.sCharStateOperating
        break

        case CHARSTATE_RIDEON:
            pDest.sCharStateDetail.sCharStateRideOn = pSrc.sCharStateDetail.sCharStateRideOn
        break

        case CHARSTATE_TURNING:
            pDest.sCharStateDetail.sCharStateTurning = pSrc.sCharStateDetail.sCharStateTurning
        break

        case CHARSTATE_AIR_JUMP:
            pDest.sCharStateDetail.sCharStateAirJumping = pSrc.sCharStateDetail.sCharStateAirJumping
        break

        case CHARSTATE_AIR_DASH_ACCEL:
            pDest.sCharStateDetail.sCharStateAirAccel = pSrc.sCharStateDetail.sCharStateAirAccel
        break


#-----------------------------------------------------------------------------------
# 전투력 계산
#-----------------------------------------------------------------------------------
def Dbo_CalculatePowerLevel(wLastPhysicalOffence, wLastPhysicalDefence, wLastEnergyOffence, wLastEnergyDefence, wLastAttackRate, wLastDodgeRate, wLastCurseSuccessRate, wLastCurseTolerance, wLastPhysicalCriticalRate, wLastEnergyCriticalRate, wAttackSpeedRate, wLastMaxLp, wLastMaxEp, byLevel, byMobGrade) -> "DWORD":
    fB = (wLastPhysicalOffence + wLastPhysicalDefence + wLastEnergyOffence + wLastEnergyDefence)
    fC = (wLastAttackRate + wLastDodgeRate + wLastCurseSuccessRate + wLastCurseTolerance)
    fD = (wLastPhysicalCriticalRate + wLastEnergyCriticalRate)
    fAttackSpeedRate = wAttackSpeedRate
    fMaxLp = wLastMaxLp
    fMaxEp = wLastMaxEp
    fLevel = byLevel

    fPowerLevel = 0

    fPowerLevel += fB * 1.5
    fPowerLevel += (fMaxLp + fMaxEp) * 0.2
    fPowerLevel += (fC + fD * 20.0 + (1300.0 - fAttackSpeedRate)) * 0.1
    fPowerLevel *= fLevel * 2.0 + powf(2.0, byMobGrade)
    fPowerLevel *= 0.1

    if 1.0 > fPowerLevel:
        fPowerLevel = 1.0

    return fPowerLevel

def Dbo_ConvertToAgentRadius(fObjectRadius) -> "float":
    if fObjectRadius <= 0.3:
        return 0.3
    elif fObjectRadius <= 1.0:
        return 1.0
    elif fObjectRadius <= 2.0:
        return 2.0

    return 3.0

def Dbo_GetTransformScale(eAspect, byGrade) -> "float":
    # The rate of change is hard-coded priority.
    if eAspect == ASPECTSTATE_GREAT_NAMEK:
        # NOTE : First, the current three times. Later it is changed according to the grade.
        return 3.0 * byGrade

    return 1.0

# 레벨에 따른 RP Ball 최대치를 반환한다.
# 현재 기획 ->  1~ 9 -> 1개
#			 -> 10~19 -> 2개
#			 ->     .
#			 ->     .
#			 ->     .  (레벨 10 마다 1개씩 늘어남. 최대치는 7)
def CalculateRPBallMaxByLevel(byLevel) -> "BYTE":
    BYTE byNewRPBallMax( 1 )

    byNewRPBallMax += byLevel/NTL_CHAR_RP_BALL_INCREASE_LEVEL
    if byNewRPBallMax>NTL_CHAR_RP_BALL_MAX:
        byNewRPBallMax = NTL_CHAR_RP_BALL_MAX

    return byNewRPBallMax

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetSafeRetAdd(dwMax, dwCur, dwAdd) -> "DWORD":
    dwMargin = dwMax - dwCur  # 최대값에서 남은금액
    if dwMargin > dwAdd:  # 더할 돈을 더할 수 있다.
        return (dwCur + dwAdd)
    else:
        return dwMax

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_IncreaseDboLp(oldLp, diff, maxLP) -> "int":
    finallp = oldLp + diff

    if finallp > maxLP:
        finallp = maxLP

    return finallp

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_DecreaseDboLp(oldLp, diff, maxLP) -> "int":
    UNREFERENCED_PARAMETER(maxLP)

    finalLp = oldLp - diff

    if finalLp < 0:
        finalLp = 0

    return finalLp

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_IncreaseDboEp(oldEp, diff, maxEP) -> "WORD":
    finalEp = UnsignedSafeIncrease<WORD>(oldEp, diff)

    if finalEp > maxEP:
        finalEp = maxEP

    return finalEp
#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_DecreaseDboEp(oldEp, diff, maxEP) -> "WORD":
    finalEp = UnsignedSafeDecrease<WORD>(oldEp, diff)

    if maxEP < finalEp:
        finalEp = 0
    return finalEp

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_IncreaseDboAp(oldAp, diff, maxAP) -> "int":
    finalAp = oldAp + diff

    if diff <= 0:
        if oldAp < -diff:
            finalAp = 0
    elif maxAP < finalAp:
        finalAp = maxAP
    return finalAp

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_DecreaseDboAp(oldAp, diff, maxAP) -> "int":
    finalAp = oldAp - diff

    if diff <= 0:
        if maxAP < finalAp:
            finalAp = maxAP
    elif oldAp < diff:
        finalAp = 0
    return finalAp


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Dbo_GetWeightRateInPercent(dwTotalWeight, dwWeightLimit) -> "float":
    if dwWeightLimit == 0 or dwWeightLimit == INVALID_DWORD:
        return 0.0

    return dwTotalWeight / dwWeightLimit * 100.0
