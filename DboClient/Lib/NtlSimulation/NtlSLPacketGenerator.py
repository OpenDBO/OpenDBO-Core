# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLPacketGenerator.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLPacketGenerator.cpp` (1068 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

# shared
from NtlClientNet import *  # noqa: F403 (it is fine)
from NtlPacketUG import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlPLApi import *  # noqa: F403 (it is fine)
# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)


def __init__(self, pNetSender):
    super().__init__()  # was a C++ initializer list: CNtlPacketGenerator(pNetSender)


def SendLoadingCompleteNfy(self) -> "bool":
    sPacket: "sUG_LOADING_COMPLETE_NFY" = None

    memset(sPacket, 0, len(sPacket))

    sPacket.wOpCode = UG_LOADING_COMPLETE_NFY

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharSpawnReady(self) -> "bool":
    sPacket: "sUG_CHAR_READY_TO_SPAWN" = None

    memset(sPacket, 0, len(sPacket))

    sPacket.wOpCode = UG_CHAR_READY_TO_SPAWN

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharReady(self, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_READY" = None

    memset(sPacket, 0, len(sPacket))

    sPacket.wOpCode = UG_CHAR_READY
    sPacket.byAvatarType = byAvatarType

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendPetAttackTargetNfy(self, byAvatarType) -> "bool":
    sPacket: "sUG_PET_ATTACK_TARGET_NFY" = None

    memset(sPacket, 0, len(sPacket))

    sPacket.wOpCode = UG_PET_ATTACK_TARGET_NFY
    sPacket.byAvatarType = byAvatarType

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendPetDismissReq(self, byAvatarType) -> "bool":
    sPacket: "sUG_PET_DISMISS_PET_REQ" = None

    memset(sPacket, 0, len(sPacket))

    sPacket.wOpCode = UG_PET_DISMISS_PET_REQ
    sPacket.byAvatarType = byAvatarType

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendJump(self, byMoveDirection, vLoc, vDir) -> "bool":
    sPacket: "sUG_CHAR_JUMP" = None

    memset(sPacket, 0, len(sUG_CHAR_JUMP))

    sPacket.wOpCode = UG_CHAR_JUMP
    sPacket.byMoveDirection = byMoveDirection

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendAirJump(self, byMoveDirection, vLoc, vDir) -> "bool":
    sPacket: "sUG_CHAR_AIR_JUMP" = None

    memset(sPacket, 0, len(sUG_CHAR_AIR_JUMP))

    sPacket.wOpCode = UG_CHAR_AIR_JUMP
    sPacket.byMoveDirection = byMoveDirection

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendChangeDirectionFloating(self, byMoveDirection, vDir) -> "bool":
    sPacket: "sUG_CHAR_CHANGE_DIRECTION_ON_FLOATING" = None

    memset(sPacket, 0, len(sUG_CHAR_CHANGE_DIRECTION_ON_FLOATING))

    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    sPacket.wOpCode = UG_CHAR_CHANGE_DIRECTION_ON_FLOATING
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)
    sPacket.byMoveDirection = byMoveDirection

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendJumpEnd(self) -> "bool":
    sPacket: "sUG_CHAR_JUMP_END" = None

    memset(sPacket, 0, len(sUG_CHAR_JUMP_END))

    sPacket.wOpCode = UG_CHAR_JUMP_END

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharging(self) -> "bool":
    sPacket: "sUG_CHAR_CHARGE" = None

    memset(sPacket, 0, len(sUG_CHAR_CHARGE))

    sPacket.wOpCode = UG_CHAR_CHARGE
    sPacket.bCharge = True

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendChargingEnd(self) -> "bool":
    sPacket: "sUG_CHAR_CHARGE" = None

    memset(sPacket, 0, len(sUG_CHAR_CHARGE))

    sPacket.wOpCode = UG_CHAR_CHARGE
    sPacket.bCharge = False

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendBlocking(self) -> "bool":
    sPacket: "sUG_CHAR_BLOCK_MODE" = None

    memset(sPacket, 0, len(sUG_CHAR_BLOCK_MODE))

    sPacket.wOpCode = UG_CHAR_BLOCK_MODE
    sPacket.bIsOn = True

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendBlockingEnd(self) -> "bool":
    sPacket: "sUG_CHAR_BLOCK_MODE" = None

    memset(sPacket, 0, len(sUG_CHAR_BLOCK_MODE))

    sPacket.wOpCode = UG_CHAR_BLOCK_MODE
    sPacket.bIsOn = False

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendSitAndStand(self, bSitDown) -> "bool":
    sPacket: "sUG_CHAR_TOGG_SITDOWN" = None
    memset(sPacket, 0, len(sUG_CHAR_TOGG_SITDOWN))

    sPacket.wOpCode = UG_CHAR_TOGG_SITDOWN
    sPacket.bSitDown = B2b(bSitDown)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendFalling(self, bFalling, vCurrPos, vCurrDir, byMoveDirection) -> "bool":
    sPacket: "sUG_CHAR_FALLING" = None
    memset(sPacket, 0, len(sUG_CHAR_FALLING))

    sPacket.wOpCode = UG_CHAR_FALLING
    sPacket.bIsFalling = B2b(bFalling)

    NtlLocationCompress(sPacket.vCurLoc, vCurrPos.x, vCurrPos.y, vCurrPos.z)

    vCurrDir.y = 0.0
    RwV3dNormalize(vCurrDir, vCurrDir)

    NtlDirectionCompress(sPacket.vCurDir, vCurrDir.x, vCurrDir.y, vCurrDir.z)

    sPacket.byMoveDirection = byMoveDirection

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendAirFalling(self, vCurrPos, vCurrDir, byMoveDirection) -> "bool":
    sPacket: "sUG_CHAR_AIR_FALLING" = None
    memset(sPacket, 0, len(sUG_CHAR_AIR_FALLING))

    sPacket.wOpCode = UG_CHAR_AIR_FALLING

    NtlLocationCompress(sPacket.vCurLoc, vCurrPos.x, vCurrPos.y, vCurrPos.z)

    vCurrDir.y = 0.0
    RwV3dNormalize(vCurrDir, vCurrDir)

    NtlDirectionCompress(sPacket.vCurDir, vCurrDir.x, vCurrDir.y, vCurrDir.z)

    sPacket.byMoveDirection = byMoveDirection

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendAirEnd(self, vCurrPos, vCurrDir) -> "bool":
    sPacket: "sUG_CHAR_AIR_END" = None
    memset(sPacket, 0, len(sUG_CHAR_AIR_END))

    sPacket.wOpCode = UG_CHAR_AIR_END

    NtlLocationCompress(sPacket.vCurLoc, vCurrPos.x, vCurrPos.y, vCurrPos.z)

    vCurrDir.y = 0.0
    RwV3dNormalize(vCurrDir, vCurrDir)

    NtlDirectionCompress(sPacket.vCurDir, vCurrDir.x, vCurrDir.y, vCurrDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendMouseMove(self, vCurr, vDest, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_DEST_MOVE" = None
    memset(sPacket, 0, len(sUG_CHAR_DEST_MOVE))

    sPacket.wOpCode = UG_CHAR_DEST_MOVE
    sPacket.byAvatarType = byAvatarType

    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)
    NtlLocationCompress(sPacket.vDestLoc, vDest.x, vDest.y, vDest.z)


    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendKeyboardMove(self, vCurr, vDir, byMoveFlag, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_MOVE" = None
    memset(sPacket, 0, len(sUG_CHAR_MOVE))

    sPacket.wOpCode = UG_CHAR_MOVE

    sPacket.byAvatarType = byAvatarType

    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)

    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)


    sPacket.byMoveDirection = byMoveFlag

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendKeyboardAirMove(self, vCurr, vDir, byMoveFlag) -> "bool":
    sPacket: "sUG_CHAR_AIR_MOVE" = None
    memset(sPacket, 0, len(sUG_CHAR_AIR_MOVE))

    sPacket.wOpCode = UG_CHAR_AIR_MOVE
    sPacket.byMoveDirection = byMoveFlag

    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendAirMoveSync(self, vCurr, vDir, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_AIR_MOVE_SYNC" = None
    memset(sPacket, 0, len(sUG_CHAR_AIR_MOVE_SYNC))

    sPacket.wOpCode = UG_CHAR_AIR_MOVE_SYNC
    sPacket.byAvatarType = byAvatarType

    # tw keeps the height of the direction, the flight can climb or dive
    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)


def SendMouseDashMove(self, vDest) -> "bool":
    sPacket: "sUG_CHAR_DASH_MOUSE" = None
    memset(sPacket, 0, len(sUG_CHAR_DASH_MOUSE))

    sPacket.wOpCode = UG_CHAR_DASH_MOUSE
    NtlLocationCompress(sPacket.vDestLoc, vDest.x, vDest.y, vDest.z)


    return m_pNetSender.SendPacket(len(sPacket), sPacket)


def SendKeyboardDashMove(self, vCurr, vDir, byMoveFlag) -> "bool":
    sPacket: "sUG_CHAR_DASH_KEYBOARD" = None
    memset(sPacket, 0, len(sUG_CHAR_DASH_KEYBOARD))

    sPacket.wOpCode = UG_CHAR_DASH_KEYBOARD
    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)

    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    sPacket.byMoveDirection = byMoveFlag

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendAirDashMove(self, vCurr, vDir, byMoveDirection) -> "bool":
    sPacket: "sUG_CHAR_AIR_DASH" = None
    memset(sPacket, 0, len(sUG_CHAR_AIR_DASH))

    sPacket.wOpCode = UG_CHAR_AIR_DASH
    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)

    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    sPacket.byMoveDirection = byMoveDirection

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendAirAccelMove(self, vCurr, vDir, byMoveDirection) -> "bool":
    sPacket: "sUG_CHAR_AIR_ACCEL" = None
    memset(sPacket, 0, len(sUG_CHAR_AIR_ACCEL))

    sPacket.wOpCode = UG_CHAR_AIR_ACCEL
    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)

    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    sPacket.byMoveDirection = byMoveDirection

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharToggleFighting(self, bFightingMode, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_TOGG_FIGHTING" = None
    memset(sPacket, 0, len(sUG_CHAR_TOGG_FIGHTING))

    sPacket.wOpCode = UG_CHAR_TOGG_FIGHTING
    sPacket.byAvatarType = byAvatarType

    if bFightingMode:
        sPacket.bFightMode = True
    else:
        sPacket.bFightMode = False

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharAttackBegin(self, byType, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_ATTACK_BEGIN" = None
    memset(sPacket, 0, len(sUG_CHAR_ATTACK_BEGIN))

    sPacket.wOpCode = UG_CHAR_ATTACK_BEGIN

    sPacket.byAvatarType = byAvatarType
    sPacket.byType = byType

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharAttackEnd(self, byType, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_ATTACK_END" = None
    memset(sPacket, 0, len(sUG_CHAR_ATTACK_END))

    sPacket.wOpCode = UG_CHAR_ATTACK_END

    sPacket.byAvatarType = byAvatarType
    sPacket.byType = byType

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendChangePosition(self, vCurr, vDir) -> "bool":
    sPacket: "sUG_CHAR_LOCATION_SYNC" = None

    memset(sPacket, 0, len(sUG_CHAR_LOCATION_SYNC))

    sPacket.wOpCode = UG_CHAR_LOCATION_SYNC
    NtlLocationCompress(sPacket.vCurLoc, vCurr.x, vCurr.y, vCurr.z)

    #vDir.y = 0.0f;
    #RwV3dNormalize(&vDir, &vDir);
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendChangeHeading(self, vDir) -> "bool":
    sPacket: "sUG_CHAR_CHANGE_HEADING" = None
    memset(sPacket, 0, len(sUG_CHAR_CHANGE_HEADING))

    sPacket.wOpCode = UG_CHAR_CHANGE_HEADING

    NtlDirectionCompress(sPacket.vCurrentHeading, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharMoveCollision(self, vLoc, vDir, fMoveRate) -> "bool":
    sPacket: "sUG_CHAR_MOVE_COLLISION" = None
    memset(sPacket, 0, len(sUG_CHAR_MOVE_COLLISION))

    sPacket.wOpCode = UG_CHAR_MOVE_COLLISION
    sPacket.fMoveRate = fMoveRate

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharMoveCollisionEnd(self, vLoc, vDir) -> "bool":
    sPacket: "sUG_CHAR_MOVE_COLLISION_END" = None
    memset(sPacket, 0, len(sUG_CHAR_MOVE_COLLISION_END))

    sPacket.wOpCode = UG_CHAR_MOVE_COLLISION_END

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)


def SendCharTargetSelect(self, hSerialId) -> "bool":
    sPacket: "sUG_CHAR_TARGET_SELECT" = None
    memset(sPacket, 0, len(sUG_CHAR_TARGET_SELECT))

    sPacket.wOpCode = UG_CHAR_TARGET_SELECT

    sPacket.byAvatarType = DBO_AVATAR_TYPE_AVATAR
    sPacket.hTarget = hSerialId

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharTargetFacing(self, hSerialId, bStart) -> "bool":
    sPacket: "sUG_CHAR_TARGET_FACING" = None
    memset(sPacket, 0, len(sUG_CHAR_TARGET_FACING))

    sPacket.wOpCode = UG_CHAR_TARGET_FACING
    sPacket.hTarget = hSerialId
    sPacket.bStart = bStart

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharFollowMove(self, hTargetSerialId, fFollowRange, byMovementReason, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_FOLLOW_MOVE" = None
    memset(sPacket, 0, len(sUG_CHAR_FOLLOW_MOVE))

    sPacket.wOpCode = UG_CHAR_FOLLOW_MOVE

    sPacket.byAvatarType = byAvatarType
    sPacket.hTarget = hTargetSerialId
    sPacket.fDistance = fFollowRange
    sPacket.byMovementReason = byMovementReason

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharSkillReq(self, pActor, hTargetSerialId, bySlotIdx, byRpBonusType, byAvatarType) -> "bool":
    sPacket: "sUG_CHAR_SKILL_REQ" = None
    memset(sPacket, 0, len(sUG_CHAR_SKILL_REQ))

    sPacket.wOpCode = UG_CHAR_SKILL_REQ

    sPacket.byAvatarType = byAvatarType
    sPacket.bySlotIndex = bySlotIdx
    sPacket.byRpBonusType = byRpBonusType
    sPacket.hTarget = hTargetSerialId

    vLoc = pActor.GetPosition()
    vDir = pActor.GetDirection()

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    # get targets
    iIdx = 0
    it: "list.iterator" = None
    listApplyActor: "list" = None

    Logic_GetAvatarSkillApplyArea(pActor, hTargetSerialId, bySlotIdx, listApplyActor)

    sPacket.byApplyTargetCount = listApplyActor.size()

    for it in range(listApplyActor.begin(), listApplyActor.end()):
        sPacket.ahApplyTarget[iIdx] = (*it)
        iIdx += 1

    # get final location
    vFinalLoc = pActor.GetPosition()
    vFinalSubjectLoc: "RwV3d" = None
    Logic_GetSkillFinalLocation(pActor, hTargetSerialId, bySlotIdx, vFinalLoc, vFinalSubjectLoc)

    NtlLocationCompress(sPacket.vFinalLoc, vFinalLoc.x, vFinalLoc.y, vFinalLoc.z)
    NtlLocationCompress(sPacket.vFinalSubjectLoc, vFinalSubjectLoc.x, vFinalSubjectLoc.y, vFinalSubjectLoc.z)

    Logic_SetSkillReqFlag(True)

    iDataLen = len(sPacket) - len(HOBJECT)*(NTL_MAX_NUMBER_OF_SKILL_TARGET - sPacket.byApplyTargetCount)

    return m_pNetSender.SendPacket(iDataLen, sPacket)

def SendCharSkillTargetList(self, byAvatarType) -> "bool":
    sPacket: "sUG_SKILL_TARGET_LIST" = None
    memset(sPacket, 0, len(sUG_SKILL_TARGET_LIST))

    sPacket.wOpCode = UG_SKILL_TARGET_LIST
    sPacket.byAvatarType = byAvatarType

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pBeCharData = CNtlBeCharData( pSobAvatar.GetBehaviorData() )
    pSkillStuff = pBeCharData.GetSkillStuff()

    it: "list.iterator" = None
    listApplyActor: "list" = None
    Logic_GetAvatarSkillApplyArea(pSkillStuff.hTargetSerialId, pSkillStuff.uiSkillTblId, listApplyActor)

    iIdx = 0
    sPacket.byApplyTargetCount = listApplyActor.size()
    for it in range(listApplyActor.begin(), listApplyActor.end()):
        sPacket.ahApplyTarget[iIdx] = (*it)
        iIdx += 1

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharSocialReq(self, uiTblId) -> "bool":
    sPacket: "sUG_SOCIAL_ACTION" = None
    memset(sPacket, 0, len(sUG_SOCIAL_ACTION))

    sPacket.wOpCode = UG_SOCIAL_ACTION
    sPacket.socialActionId = uiTblId

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharHTBReq(self, hTargetSerialId, bySlotIdx) -> "bool":
    sPacket: "sUG_HTB_START_REQ" = None
    memset(sPacket, 0, len(sUG_HTB_START_REQ))

    sPacket.wOpCode = UG_HTB_START_REQ
    sPacket.hTarget = hTargetSerialId
    sPacket.bySkillSlot = bySlotIdx

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharHTBForward(self, vCurr, vDir) -> "bool":
    sPacket: "sUG_HTB_FORWARD_REQ" = None
    memset(sPacket, 0, len(sUG_HTB_FORWARD_REQ))

    sPacket.wOpCode = UG_HTB_FORWARD_REQ

    sPacket.vCurLoc.x = vCurr.x
    sPacket.vCurLoc.y = vCurr.y
    sPacket.vCurLoc.z = vCurr.z

    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    sPacket.vCurDir.x = vDir.x
    sPacket.vCurDir.z = vDir.z

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharItemUseReq(self, pActor, hTargetSerialId, byPlace, byPos, hRefObject, byKeyPlace, byKeyPos) -> "bool":
    if API_GetSLPacketLockManager().IsLock( GU_ITEM_USE_RES ):
        return False

    sPacket: "sUG_ITEM_USE_REQ" = None

    memset(sPacket, 0, len(sUG_ITEM_USE_REQ))

    sPacket.wOpCode = UG_ITEM_USE_REQ

    sPacket.hTarget = hTargetSerialId
    sPacket.byPlace = byPlace
    sPacket.byPos = byPos
    sPacket.byKeyPlace = byKeyPlace
    sPacket.byKeyPos = byKeyPos
    sPacket.hRefObject = hRefObject

    sPacket.byApplyTargetCount = 0

    vLoc = pActor.GetPosition()
    vDir = pActor.GetDirection()

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)


    # std::list<SERIAL_HANDLE>::iterator it;
    # std::list<SERIAL_HANDLE> listApplyActor;
    #
    # Logic_GetAvatarSkillApplyArea(hTargetSerialId, pSkillStuff->uiSkillTblId, listApplyActor);
    #
    # RwInt32 iIdx = 0;
    # sPacket.byApplyTargetCount = (RwUInt8)listApplyActor.size();
    # for (it = listApplyActor.begin(); it != listApplyActor.end(); it++)
    # {
    # sPacket.ahApplyTarget[iIdx] = (*it);
    # iIdx++;
    # }

    iDataLen = len(sPacket) - len(HOBJECT)*(NTL_MAX_NUMBER_OF_SKILL_TARGET - sPacket.byApplyTargetCount)

    API_GetSLPacketLockManager().Lock( GU_ITEM_USE_RES )
    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharTeleportReq(self) -> "bool":
    sPacket: "sUG_CHAR_TELEPORT_REQ" = None
    memset(sPacket, 0, len(sUG_CHAR_TELEPORT_REQ))

    sPacket.wOpCode = UG_CHAR_TELEPORT_REQ

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharDirectPlayCancel(self) -> "bool":
    sPacket: "sUG_CHAR_DIRECT_PLAY_CANCEL" = None
    memset(sPacket, 0, len(sUG_CHAR_DIRECT_PLAY_CANCEL))

    sPacket.wOpCode = UG_CHAR_DIRECT_PLAY_CANCEL

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharDirectPlayAck(self) -> "bool":
    sPacket: "sUG_CHAR_DIRECT_PLAY_ACK" = None
    memset(sPacket, 0, len(sUG_CHAR_DIRECT_PLAY_ACK))

    sPacket.wOpCode = UG_CHAR_DIRECT_PLAY_ACK

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharBindReq(self, bindObjectTblidx) -> "bool":
    sPacket: "sUG_CHAR_BIND_REQ" = None

    memset(sPacket, 0, len(sUG_CHAR_BIND_REQ))

    sPacket.wOpCode = UG_CHAR_BIND_REQ

    sPacket.bindObjectTblidx = bindObjectTblidx

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendTSConfirmStepReq(self, byTSType, tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData) -> "bool":
    sPacket: "sUG_TS_CONFIRM_STEP_REQ" = None

    memset(sPacket, 0, len(sUG_TS_CONFIRM_STEP_REQ))

    sPacket.wOpCode = UG_TS_CONFIRM_STEP_REQ

    sPacket.byTsType = byTSType
    sPacket.tId = tId
    sPacket.tcCurId = tcCurId
    sPacket.tcNextId = tcNextId

    for i in range(0, QUEST_REWARD_SEL_MAX_CNT):
        sPacket.adwParam[i] = uiParam[i]

    sPacket.byEventType = byEventType
    sPacket.dwEventData = uiEventData

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendQuestGiveUpReq(self, tId) -> "bool":
    sPacket: "sUG_QUEST_GIVEUP_REQ" = None

    memset(sPacket, 0, len(sUG_QUEST_GIVEUP_REQ))

    sPacket.wOpCode = UG_QUEST_GIVEUP_REQ

    sPacket.tId = tId

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendTSUpdateState(self, tId, byTSType, byType, wTSState, uiParam) -> "bool":
    sPacket: "sUG_TS_UPDATE_STATE" = None

    memset(sPacket, 0, len(sUG_TS_UPDATE_STATE))

    sPacket.wOpCode = UG_TS_UPDATE_STATE

    sPacket.tId = tId
    sPacket.byTsType = byTSType
    sPacket.byType = byType
    sPacket.wTSState = wTSState
    sPacket.dwParam = uiParam

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendTSExcuteTriggerObject(self, hSource, hTarget, byEvtGenType, uiParam) -> "bool":
    sPacket: "sUG_TS_EXCUTE_TRIGGER_OBJECT" = None

    memset(sPacket, 0, len(sUG_TS_EXCUTE_TRIGGER_OBJECT))

    sPacket.wOpCode = UG_TS_EXCUTE_TRIGGER_OBJECT

    sPacket.hSource = hSource
    sPacket.hTarget = hTarget
    sPacket.byEvtGenType = byEvtGenType
    sPacket.uiParam = uiParam

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendQuestShare(self, tId) -> "bool":
    sPacket: "sUG_QUEST_SHARE" = None

    memset(sPacket, 0, len(sUG_QUEST_SHARE))

    sPacket.wOpCode = UG_QUEST_SHARE

    sPacket.tId = tId

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendQuestObjectVisitReq(self, tId, uiWorldID, byObjType, uiObjectTblIdx) -> "bool":
    sPacket: "sUG_QUEST_OBJECT_VISIT_REQ" = None

    memset(sPacket, 0, len(sUG_QUEST_OBJECT_VISIT_REQ))

    sPacket.wOpCode = UG_QUEST_OBJECT_VISIT_REQ

    sPacket.qId = tId
    sPacket.worldId = uiWorldID
    sPacket.byObjType = byObjType
    sPacket.objectTblidx = uiObjectTblIdx

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

# PrivateShop
def SendPrivateShopCreateReq(self) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_PRIVATESHOP_CREATE_RES):
        return False

    sPacket: "sUG_PRIVATESHOP_CREATE_REQ" = None
    sPacket.wOpCode = UG_PRIVATESHOP_CREATE_REQ

    API_GetSLPacketLockManager().Lock(GU_PRIVATESHOP_CREATE_RES)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

# ActionMap
def SendCharKeyUpdateReq(self, pUpdateData, byCount) -> "bool":
    sPacket: "sUG_CHAR_KEY_UPDATE_REQ" = None
    sPacket.byCount = byCount
    memcpy( sPacket.asData, pUpdateData, len(sSHORTCUT_UPDATE_DATA) * byCount )

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendMailLoadReq(self, hSerialID, uiCount, aMailID) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_MAIL_LOAD_RES):
        return False

    sPacket: "sUG_MAIL_LOAD_REQ" = None
    sPacket.wOpCode = UG_MAIL_LOAD_REQ
    sPacket.hObject = hSerialID
    sPacket.byCount = uiCount

    memcpy(sPacket.aMailID, aMailID, len(MAILID) * NTL_MAX_MAIL_SLOT_COUNT)

    API_GetSLPacketLockManager().Lock(GU_MAIL_LOAD_RES)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCrossFireReq(self, hSerialID) -> "bool":
    sPacket: "sUG_CROSSFIRE_REQ" = None
    sPacket.wOpCode = UG_CROSSFIRE_REQ
    sPacket.hAnotherUser = hSerialID

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendRideOnBus(self, hTargetId) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_RIDE_ON_BUS_RES):
        return False

    sPacket: "sUG_RIDE_ON_BUS_REQ" = None
    sPacket.wOpCode = UG_RIDE_ON_BUS_REQ
    sPacket.hTarget = hTargetId

    API_GetSLPacketLockManager().Lock(GU_RIDE_ON_BUS_RES)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendRideOffBus(self) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_RIDE_OFF_BUS_RES):
        return False

    sPacket: "sUG_RIDE_OFF_BUS_REQ" = None
    sPacket.wOpCode = UG_RIDE_OFF_BUS_REQ

    API_GetSLPacketLockManager().Lock(GU_RIDE_OFF_BUS_RES)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendVehicle_EngineStartReq(self, idxItem) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_VEHICLE_ENGINE_START_RES):
        return False

    sPacket: "sUG_VEHICLE_ENGINE_START_REQ" = None
    sPacket.wOpCode = UG_VEHICLE_ENGINE_START_REQ
    sPacket.idFuelItemTblidx = idxItem

    API_GetSLPacketLockManager().Lock(GU_VEHICLE_ENGINE_START_RES)
    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendVehicle_EngineStopReq(self) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_VEHICLE_ENGINE_STOP_RES):
        return False

    sPacket: "sUG_VEHICLE_ENGINE_STOP_REQ" = None
    sPacket.wOpCode = UG_VEHICLE_ENGINE_STOP_REQ

    API_GetSLPacketLockManager().Lock(GU_VEHICLE_ENGINE_STOP_RES)
    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendVehicle_EngineFuelRemoveNfy(self) -> "bool":
    sPacket: "sUG_VEHICLE_FUEL_REMOVE_NFY" = None
    sPacket.wOpCode = UG_VEHICLE_FUEL_REMOVE_NFY

    return m_pNetSender.SendPacket( len( sPacket ), sPacket )

def SendVehicle_EndReq(self) -> "bool":
    if API_GetSLPacketLockManager().IsLock( GU_VEHICLE_END_RES ):
        return False

    sPacket: "sUG_VEHICLE_END_REQ" = None
    sPacket.wOpCode = UG_VEHICLE_END_REQ

    API_GetSLPacketLockManager().Lock( GU_VEHICLE_END_RES )
    return m_pNetSender.SendPacket( len( sPacket ), sPacket )

def SendVehicle_FuelInsertReq(self, byPlace, byPos) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_VEHICLE_FUEL_INSERT_RES):
        return False

    sPacket: "sUG_VEHICLE_FUEL_INSERT_REQ" = None
    sPacket.wOpCode = UG_VEHICLE_FUEL_INSERT_REQ
    sPacket.byPlace = byPlace
    sPacket.byPos = byPos

    API_GetSLPacketLockManager().Lock(GU_VEHICLE_FUEL_INSERT_RES)
    return m_pNetSender.SendPacket(len(sPacket), sPacket)


def SendVehicleDirectPlayCancelNfy(self) -> "bool":
    sPacket: "sUG_VEHICLE_DIRECT_PLAY_CANCEL_NFY" = None
    sPacket.wOpCode = UG_VEHICLE_DIRECT_PLAY_CANCEL_NFY

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendVehicleStuntNfy(self) -> "bool":
    sPacket: "sUG_VEHICLE_STUNT_NFY" = None
    sPacket.wOpCode = UG_VEHICLE_STUNT_NFY

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendBudokaiMudosaTeleport(self, byMudosaIndex) -> "bool":
    if API_GetSLPacketLockManager().IsLock(GU_BUDOKAI_MUDOSA_TELEPORT_RES):
        return False

    sPacket: "sUG_BUDOKAI_MUDOSA_TELEPORT_REQ" = None
    sPacket.wOpCode = UG_BUDOKAI_MUDOSA_TELEPORT_REQ
    sPacket.byMudosaIndex = byMudosaIndex

    API_GetSLPacketLockManager().Lock(GU_BUDOKAI_MUDOSA_TELEPORT_RES)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendBudokaiJoinStateReq(self) -> "bool":
    if API_GetSLPacketLockManager().IsLock( GU_BUDOKAI_JOIN_STATE_RES ):
        return False

    sPacket: "sUG_BUDOKAI_JOIN_STATE_REQ" = None
    sPacket.wOpCode = UG_BUDOKAI_JOIN_STATE_REQ

    API_GetSLPacketLockManager().Lock( GU_BUDOKAI_JOIN_STATE_RES )

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendBudokaiSocialAction(self, uiAnimId) -> "bool":
    sPacket: "sUG_BUDOKAI_SOCIAL_ACTION" = None
    sPacket.wOpCode = UG_BUDOKAI_SOCIAL_ACTION
    sPacket.socialAction = uiAnimId

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendHTBRPBallUseReq(self, byBallCount) -> "bool":
    sPacket: "sUG_HTB_RP_BALL_USE_REQ" = None
    sPacket.wOpCode = UG_HTB_RP_BALL_USE_REQ
    sPacket.byRpBallCount = byBallCount

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharSkillCastingCanceledNfy(self, uiResultCode) -> "bool":
    sPacket: "sUG_SKILL_CASTING_CANCELED_NFY" = None
    sPacket.wOpCode = UG_SKILL_CASTING_CANCELED_NFY
    sPacket.wResultCode = uiResultCode

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharLocAfterKnockdownNfy(self, vLoc, vDir) -> "bool":
    sPacket: "sUG_CHAR_LOC_AFTER_KNOCKDOWN_NFY" = None
    sPacket.wOpCode = UG_CHAR_LOC_AFTER_KNOCKDOWN_NFY

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharLocAfterSlidingNfy(self, vLoc, vDir) -> "bool":
    sPacket: "sUG_CHAR_LOC_AFTER_SLIDING_NFY" = None
    sPacket.wOpCode = UG_CHAR_LOC_AFTER_SLIDING_NFY

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)

def SendCharLocAfterPushNfy(self, vLoc, vDir) -> "bool":
    sPacket: "sUG_CHAR_LOC_AFTER_PUSH_NFY" = None
    sPacket.wOpCode = UG_CHAR_LOC_AFTER_PUSH_NFY

    NtlLocationCompress(sPacket.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    NtlDirectionCompress(sPacket.vCurDir, vDir.x, vDir.y, vDir.z)

    return m_pNetSender.SendPacket(len(sPacket), sPacket)
