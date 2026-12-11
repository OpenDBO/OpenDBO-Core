# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharAirMove.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharAirMove.cpp` (550 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_ntlsimulation.h"
from NtlBehaviorCharAirMove import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)

# presentation
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)


# simulation
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

AIR_TILT_MAX_DIR_Y = 0.785398 // tw: highest climb/dive of the flight direction
AIR_TILT_LEVEL_SPEED = 2.0 // tw: flying straight up/down levels the flight self fast
AIR_TILT_SYNC_DIR_Y = 0.087266 // tw: 5 degrees
AIR_TILT_SYNC_TIME = 3.0
AIR_MOVE_SYNC_SEND_TIME = 0.5 // tw: interval of UG_CHAR_AIR_MOVE_SYNC

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_CHAR_AIR_MOVE)
        SetBehaviorName(NTL_BENAME_CHAR_AIR_MOVE)

        m_pPLAirEffect = None

        m_bAirTiltSync = False
        m_fAirTiltStartY = 0.0
        m_fAirTiltTime = 0.0

        m_fSyncSendTime = 0.0

def __del__(self):
    DestroyAirEffect()

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    memcpy(m_MoveStuff, pMoveStuff, len(SMoveStuff))

    m_bAirTiltSync = False

    SetAnim(pMoveStuff.byMoveFlags)

    # base class enter
    CNtlBehaviorBase.Enter()

def Exit(self) -> None:
    DestroyAirEffect()

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    pPLCharacter = CNtlPLCharacter(pSobProxy.GetPLMainEntity())
    pPLCharacter.SetBlend(BLEND_TWEEN)

    # 나중에 base class enter를 호출한다.
    CNtlBehaviorBase.Exit()

def Update(self, fElapsed) -> None:
    # Avoid sudden splashes when the frame is low
    fElapsed = min(fElapsed, 0.2)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    UpdateAirTilt(pMoveStuff, fElapsed)

    bFinish = False

    if pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY:
        bFinish = UpdateAirFly(pMoveStuff, fElapsed)
    elif pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_DASH:
        if pMoveStuff.byType == NTL_MOVETARGET_AIR_DASH:
            bFinish = UpdateAirStart(pMoveStuff, fElapsed)
        else:
            bFinish = UpdateAirDash(pMoveStuff, fElapsed)
    elif pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_ACCEL:
        bFinish = UpdateAirAccel(pMoveStuff, fElapsed)

    # effect position update
    if m_pPLAirEffect:
        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()
        vPos = vPos + m_vEffectOffset
        m_pPLAirEffect.SetPosition(vPos)
        m_pPLAirEffect.SetDirection(vDir)

        UpdateAirEffect(vDir)

    UpdateSendSync(fElapsed)

    if bFinish:
        Finish()

def UpdateSendSync(self, fElapsed) -> None:
    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        return

    m_fSyncSendTime += fElapsed
    if m_fSyncSendTime < AIR_MOVE_SYNC_SEND_TIME:
        return

    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()
    API_GetSLPacketGenerator().SendAirMoveSync(vPos, vDir, m_pActor.GetServerSyncAvatarType())

    m_fSyncSendTime = 0.0

# tw: a relayed GU_CHAR_AIR_MOVE_SYNC puts the flying player back where it really is, the
# keyboard move then carries on from there
def ApplyMoveSync(self, vLoc, vDir) -> None:
    m_pActor.SetPosition(vLoc)
    m_pActor.SetDirection(vDir)


def UpdateAirEffect(self, vDir) -> None:
    vPos = m_pActor.GetPosition()

    # Effect
    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    RwV3dAssignMacro(mat.at, vDir)
    RwV3dCrossProduct(mat.right, mat.at, CNtlPLGlobal.m_vYAxisV3)
    RwV3dNormalize(mat.right, mat.right)
    RwV3dCrossProduct(mat.up, mat.at, mat.right)
    RwV3dNormalize(mat.up, mat.up)
    RwV3dAssignMacro(mat.up, CNtlPLGlobal.m_vYAxisV3)
    RwMatrixUpdate(mat)

    CNtlMath.MathRwV3dAssign(m_vEffectOffset, vDir.x * 0.6, 0.5, vDir.z * 0.5)

    RwV3dAdd(vPos, vPos, m_vEffectOffset)
    RwMatrixTranslate(mat, vPos, rwCOMBINEPOSTCONCAT)

    if m_pPLAirEffect:
        m_pPLAirEffect.SetMatrix(mat)

def BeginAirTiltSync(self, fDirY) -> None:
    if m_pActor.GetClassID() != SLCLASS_AVATAR or m_bAirTiltSync:
        return

    m_bAirTiltSync = True
    m_fAirTiltStartY = fDirY
    m_fAirTiltTime = 0.0

# tw: holding the up/down key while moving tilts the flight (1 per second, up to 45 degrees),
# flying straight up/down levels it. The avatar sends the heading every 5 degrees or 3 seconds.
def UpdateAirTilt(self, pMoveStuff, fElapsed) -> None:
    vDir = m_pActor.GetDirection()
    bChange = False

    if pMoveStuff.byMoveFlags == NTL_MOVE_HEIGHT_UP or pMoveStuff.byMoveFlags == NTL_MOVE_HEIGHT_DOWN:
        BeginAirTiltSync(vDir.y)

        if vDir.y != 0.0:
            fStep = fElapsed * AIR_TILT_LEVEL_SPEED
            if vDir.y > 0.0:
                vDir.y = max(0.0, vDir.y - fStep)
            else:
                vDir.y = min(0.0, vDir.y + fStep)

            bChange = True

    if pMoveStuff.byMoveFlags != NTL_MOVE_NONE:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        byAirUpDown = pBeData.GetAirUpDown()

        if byAirUpDown == AVATAR_AIR_UPDOWN_UP:
            BeginAirTiltSync(vDir.y)
            vDir.y = min(vDir.y + fElapsed, AIR_TILT_MAX_DIR_Y)
            bChange = True
        elif byAirUpDown == AVATAR_AIR_UPDOWN_DOWN:
            BeginAirTiltSync(vDir.y)
            vDir.y = max(vDir.y - fElapsed, -AIR_TILT_MAX_DIR_Y)
            bChange = True

    if bChange:
        RwV3dNormalize(vDir, vDir)
        m_pActor.SetDirection(vDir)

    if m_bAirTiltSync:
        m_fAirTiltTime += fElapsed

        if fabsf(vDir.y - m_fAirTiltStartY) > AIR_TILT_SYNC_DIR_Y or m_fAirTiltTime > AIR_TILT_SYNC_TIME:
            m_bAirTiltSync = False
            API_GetSLPacketGenerator().SendChangeHeading(vDir)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlBehaviorCharAirMove::HandleEvents")

    if pMsg.Id == g_EventSobMoveSync:
        # the avatar is the one sending the sync
        if m_pActor.GetClassID() != SLCLASS_AVATAR:
            pMoveSync = SNtlEventSobMoveSync(pMsg.pData)
            ApplyMoveSync(pMoveSync.vLoc, pMoveSync.vDir)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def UpdateData(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    memcpy(m_MoveStuff, pMoveStuff, len(SMoveStuff))

    SetAnim(pMoveStuff.byMoveFlags)


def SetAnim(self, byMoveFlags) -> None:
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    uiNextAnimKey = 0

    if m_MoveStuff.byType == NTL_MOVETARGET_AIR_DASH:
        uiNextAnimKey = FLYING_JUMP_HIGH

        CreateAirEffect("max_fly_Up_effect_01")
        UpdateAirEffect(m_MoveStuff.vDir)
    elif m_MoveStuff.byType == NTL_MOVETARGET_DIR:
        if m_MoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY:
            if byMoveFlags == NTL_MOVE_F or byMoveFlags == NTL_MOVE_F_TURN_L or byMoveFlags == NTL_MOVE_F_TURN_R:
                uiNextAnimKey = FLYING_MOVE_FRONT
            elif byMoveFlags == NTL_MOVE_B or byMoveFlags == NTL_MOVE_B_TURN_L or byMoveFlags == NTL_MOVE_B_TURN_R:
                uiNextAnimKey = FLYING_MOVE_BACK
            elif byMoveFlags == NTL_MOVE_L or byMoveFlags == NTL_MOVE_L_TURN_L or byMoveFlags == NTL_MOVE_L_TURN_R:
                uiNextAnimKey = FLYING_MOVE_LEFT
            elif byMoveFlags == NTL_MOVE_R or byMoveFlags == NTL_MOVE_R_TURN_L or byMoveFlags == NTL_MOVE_R_TURN_R:
                uiNextAnimKey = FLYING_MOVE_RIGHT
            elif byMoveFlags == NTL_MOVE_TURN_L or byMoveFlags == NTL_MOVE_TURN_R:
                uiNextAnimKey = FLYING_STAND_IDLE
            elif byMoveFlags == NTL_MOVE_HEIGHT_DOWN:
                uiNextAnimKey = FLYING_STAND_DOWN
            elif byMoveFlags == NTL_MOVE_HEIGHT_UP:
                uiNextAnimKey = FLYING_STAND_UP
        elif m_MoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_DASH:
            CreateAirEffect("max_floating_foward_01")
            UpdateAirEffect(m_MoveStuff.vDir)

            uiNextAnimKey = FLYING_DASH_FRONT
        elif m_MoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_ACCEL:
            CreateAirEffect("max_fly_effect_01")
            UpdateAirEffect(m_MoveStuff.vDir)

            uiNextAnimKey = FLYING_POSE_1
    elif m_MoveStuff.byType == NTL_MOVETARGET_LOC:
        if m_MoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_DASH:
            uiNextAnimKey = FLYING_DASH_FRONT
        elif m_MoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_ACCEL:
            uiNextAnimKey = FLYING_POSE_1
        else:
            uiNextAnimKey = FLYING_MOVE_FRONT

    if uiCurrAnimKey != uiNextAnimKey:
        pPLCharacter = CNtlPLCharacter(pSobProxy.GetPLMainEntity())
        pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.20)

        pSobProxy.SetBaseAnimation(uiNextAnimKey)


def CreateAirEffect(self, effectName) -> None:
    if not m_pActor:
        return

    DestroyAirEffect()

    m_pPLAirEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, effectName)

    if m_MoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_ACCEL:
        scale: "RwV3d" = None
        scale.x = 1.5
        scale.y = 1.5
        scale.z = 1.5

        Offset: "RwV3d" = None
        Offset.x = 0.0
        Offset.y = 0.0
        Offset.z = 0.0

        Helper_AttachBone(m_pActor.GetSobProxy().GetPLMainEntity(), m_pPLAirEffect, "Bip01", Offset, scale)
    else:
        pPLChar = m_pActor.GetSobProxy().GetPLMainEntity()
        pPLChar.Attach(m_pPLAirEffect)


def DestroyAirEffect(self) -> None:
    if m_pPLAirEffect:
        m_pPLAirEffect.Finish()
        m_pPLAirEffect = None





def UpdatePositionMove(self, pMoveStuff, vPos, bIncHeight, fElapsed, fSpeed) -> "RwBool":
    if pMoveStuff.byMoveFlags != NTL_MOVE_NONE:
        vDir = m_pActor.GetDirection()

        CNtlVector vHeading, vDest
        #	DBO_WARNING_MESSAGE("pMoveStuff->byMoveFlags: " << (int)pMoveStuff->byMoveFlags);
        NtlGetDestination_Keyboard(vDir.x, vDir.y, vDir.z, fSpeed, vPos.x, vPos.y, vPos.z, pMoveStuff.byMoveFlags, fElapsed * 1000., 1.0, vHeading, vDest)

        vNewDir: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vNewDir, vHeading.x, vHeading.y, vHeading.z)

        m_pActor.SetDirection(vNewDir)

        vPos.x = vDest.x
        vPos.y = vDest.y
        vPos.z = vDest.z

        # If it's a player, correct Move Sync.
        #if (m_pActor->GetClassID() == SLCLASS_PLAYER)
        #{
        #UpdateMoveSync(vPos, fElapsed);

        # Apply the calculated result.
        #vPos = m_pActor->GetPosition();
        #	return FALSE; // return, we dont need collision check on player
        #}

        # Prevent flying above the defined height.
        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        if vPos.y >= MAX_ALLOWED_FLY_HEIGHT:
            vPos.y = MAX_ALLOWED_FLY_HEIGHT

        # Collision check.
        if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
            fCurrHeight = vPos.y
            bCollMoveImPossible: "RwBool" = None
            byColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fSpeed, vPos, bCollMoveImPossible, fElapsed, False)
            vPos.y = fCurrHeight

            # Uncommenting this will make the player fall when colliding with an obstacle (like invisible walls).
            # TW client doesn't have this behavior so I leave it commented out.
            #if (byColliResult != NTL_CHARACTER_COLLI_NONE && bCollMoveImPossible)
            #{
            #	SetFalling();
            #	return TRUE;
            #}

        if vPos.y <= m_sHStuff.fFinialHeight + 0.25:
            vPos.y = m_sHStuff.fFinialHeight
            SetFalling()
            return True

    m_pActor.SetPosition(vPos)
    return False

def UpdateAirStart(self, pMoveStuff, fElapsed) -> "RwBool":
    vPos = m_pActor.GetPosition()
    fMoveSpeed = Logic_GetFlyDashSpeed(m_pActor)

    return UpdatePositionMove(pMoveStuff, vPos, True, fElapsed, fMoveSpeed)

def UpdateAirFly(self, pMoveStuff, fElapsed) -> "RwBool":
    vPos = m_pActor.GetPosition()
    fSpeed = Logic_GetFrontFlySpeed(m_pActor)

    return UpdatePositionMove(pMoveStuff, vPos, True, fElapsed, fSpeed)

def UpdateAirDash(self, pMoveStuff, fElapsed) -> "RwBool":
    vPos = m_pActor.GetPosition()
    fSpeed = Logic_GetFlyDashSpeed(m_pActor)

    return UpdatePositionMove(pMoveStuff, vPos, True, fElapsed, fSpeed)

def UpdateAirAccel(self, pMoveStuff, fElapsed) -> "RwBool":
    vPos = m_pActor.GetPosition()
    fSpeed = Logic_GetFlyAccelSpeed(m_pActor)

    return UpdatePositionMove(pMoveStuff, vPos, True, fElapsed, fSpeed)

def UpdateMoveSync(self, vPos, fElapsedTime) -> "RwBool":
    if m_pActor.GetClassID() != SLCLASS_PLAYER:
        return False

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveSyncStuff = pBeData.GetMoveSyncStuff()

    if pMoveSyncStuff.m_pMoveSyncCurr == None:
        if pMoveSyncStuff.Next() == None:  # I have not received the packet yet.
            return False
    else:
        if not pMoveSyncStuff.m_MoveSyncQ.empty():  # Receive and process the next packet.
            pMoveSyncStuff.Next()

    # After calculating the position that should be in accordance with the original MoveSync, determine the force to go to that position.
    vSyncDir = pMoveSyncStuff.m_pMoveSyncCurr.vLoc - vPos
    # vSyncDir.y = 0.0f;
    vSyncDistance = RwV3dLength(vSyncDir)
    RwV3dNormalize(vSyncDir, vSyncDir)
    vPos += vSyncDir * (vSyncDistance / MOVE_SYNC_SPEED) * fElapsedTime * 2.0

    # Final position
    m_pActor.SetPosition(vPos)

    return True

def SetFalling(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())

    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_FALLING

    pCtrlStuff = pBeData.GetCtrlStuff()

    pCtrlStuff.uExtra.sFalling.vFallingDir = m_pActor.GetDirection()

    pCtrlStuff.uExtra.sFalling.byMoveDirection = m_MoveStuff.byMoveFlags
    pCtrlStuff.uExtra.sFalling.fSpeed = DBO_FALLING_SPEED
    pCtrlStuff.uExtra.sFalling.fSearchHeight = m_sHStuff.fFinialHeight
