# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharMove.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharMove.cpp` (1052 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_ntlsimulation.h"
from NtlBehaviorCharMove import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)
from NtlDTNode import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#

def __init__(self):
    m_fAnimSpeed = 1.0
    m_byPrevMoveFlag = NTL_MOVE_F

def __del__(self):
    m_listPathNode.clear()

def IsEmptyPathNode(self) -> "RwBool":
    return m_listPathNode.empty() ? True : False

def AddPathNode(self, vPos) -> None:
    m_listPathNode.push_back(vPos)

def PopPathNode(self, vPos) -> "RwBool":
    if m_listPathNode.empty():
        return False

    it = m_listPathNode.begin()
    vPos = (*it)

    m_listPathNode.erase(it)

    return True

def ClearPathNode(self) -> None:
    m_listPathNode.clear()

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventSobMoveSync:
        # Take a MoveSync packet and queue it.
        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            NTL_RETURN(NTL_FSM_EVENTRES_PASS)

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveSync = pMsg.pData
        pNewMoveSync = NTL_NEW SNtlEventSobMoveSync()
        memcpy_s(pNewMoveSync, len(SNtlEventSobMoveSync), pMoveSync, len(SNtlEventSobMoveSync))
        pNewMoveSync.byMoveFlag = pBeData.GetMoveStuff().byMoveFlags

        pMoveSyncStuff = pBeData.GetMoveSyncStuff()
        pMoveSyncStuff.m_MoveSyncQ.push_back(pNewMoveSync)


    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def IsMoveSyncState(self) -> "RwBool":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    if m_pActor.GetClassID() == SLCLASS_PLAYER and pMoveStuff.byType == NTL_MOVETARGET_DIR and pMoveStuff.byMoveFlags == NTL_MOVE_F:
        return True

    return False

def IsMoveSyncSend(self) -> "RwBool":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    if m_pActor.GetClassID() == SLCLASS_AVATAR and pMoveStuff.byType == NTL_MOVETARGET_DIR and not (pMoveStuff.byMoveFlags == NTL_MOVE_TURN_L or pMoveStuff.byMoveFlags == NTL_MOVE_TURN_R):
        return True

    return False

def UpdateAnimSpeed(self) -> None:
    m_fAnimSpeed = m_fAnimSpeed < 0.0 ? 1.0 : m_fAnimSpeed

    fAnimSpeed = 1.0

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    if pBeData.GetMoveStuff().byFormFlag == NTL_MOVE_FLAG_DASH:
        fAnimSpeed = Logic_GetDashAnimSpeed(m_pActor)
    elif not Logic_IsActorWalkMove(m_pActor, pBeData.GetMoveStuff().byFormFlag):
        fAnimSpeed = m_fAnimSpeed * Logic_GetRunAnimSpeed(m_pActor)

    fAnimSpeed = fAnimSpeed < 0.0 ? 1.0 : fAnimSpeed

    m_pActor.GetSobProxy().SetAnimSpeed(fAnimSpeed)

def GetMoveSpeed(self, byMoveFlag) -> "RwReal":
    if byMoveFlag == NTL_MOVE_B or byMoveFlag == NTL_MOVE_B_TURN_L or byMoveFlag == NTL_MOVE_B_TURN_R:
        return Logic_GetBackSpeed(m_pActor)
    else:
        return Logic_GetFrontRunSpeed(m_pActor)

def IsMoveSyncEmpty(self) -> "RwBool":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveSyncStuff = pBeData.GetMoveSyncStuff()
    return pMoveSyncStuff.m_MoveSyncQ.empty()


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#
def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pDTNode = None
        m_pDTProp = None

def __del__(self):
    NTL_DELETE( m_pDTNode )

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    m_pDTProp = API_GetDTContainter().Find(pMoveStuff.chSpline)

    pDTSplineNode = NTL_NEW CNtlDTSplineNode

    if pMoveStuff.bSplineGroundCheck:
        pDTSplineNode.SetDataGroundMove(m_pDTProp, m_pActor, pMoveStuff.vCurrLoc)
    else:
        pDTSplineNode.SetDataFlyMove(m_pDTProp, m_pActor, pMoveStuff.vCurrLoc)

    m_pDTNode = pDTSplineNode

    # animation setting

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    uiNextAnimKey = 0

    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
    if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
        uiNextAnimKey = NML_STAFF_FRONT_RUN
    else:
        if pMoveStuff.bSplineRunMove:
            uiNextAnimKey = RUN_FRONT
        else:
            uiNextAnimKey = WALK_FRONT

    if uiCurrAnimKey != uiNextAnimKey:
        pSobProxy.SetBaseAnimation(uiNextAnimKey)

    # base enter
    CNtlBehaviorBase.Enter()

def Exit(self) -> None:
    CNtlBehaviorBase.Exit()

def Update(self, fElapsed) -> None:
    m_pDTNode.Update(fElapsed)
    if m_pDTNode.IsFinish():
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.byMoveResult = 0

        Finish()

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#
def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_byFallingState = FALLINGSTATE_WALK
        m_fFallingSpeed = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    m_vFallingPos = m_pActor.GetPosition()

    m_byMoveDirection = pCtrlStuff.uExtra.sFalling.byMoveDirection

    m_vFallingDir = pCtrlStuff.uExtra.sFalling.vFallingDir
    m_fFallingHeight = pCtrlStuff.uExtra.sFalling.fSearchHeight
    m_fFallingWalkSpeed = pCtrlStuff.uExtra.sFalling.fSpeed * 0.5

    if m_byMoveDirection == NTL_MOVE_NONE:
        ChangeFallingState(FALLINGSTATE_FALLING)

    # 나중에 base class enter를 호출한다.
    CNtlBehaviorBase.Enter()

def Exit(self) -> None:
    pSobProxy = m_pActor.GetSobProxy()
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )

    pPLCharacter.SetBlend(BLEND_TWEEN)

    CNtlBehaviorBase.Exit()

def Update(self, fElapsed) -> None:
    if m_byFallingState == FALLINGSTATE_END:
        pSobProxy: "auto" = None

        if pSobProxy.GetBaseAnimationKey() != JUMP_LANDING_SHORT:
            Finish()

        return

    m_fFallingSpeed = m_fFallingSpeed - (JUMP_GRAVITY_SPEED * fElapsed)

    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()

    UpdatePositionMove(vPos, fElapsed)

    if m_byFallingState == FALLINGSTATE_WALK:
        UpdateWalking(vPos, fElapsed)
    elif m_byFallingState == FALLINGSTATE_FALLING:
        UpdateFalling(vPos, fElapsed)
    elif m_byFallingState == FALLINGSTATE_MOVE_LANDING:
        UpdateMoveLanding(vPos, fElapsed)
    elif m_byFallingState == FALLINGSTATE_WATER_LANDING:
        UpdateWaterLanding(vPos, fElapsed)

    bLandSuccess: "RwBool" = None

    if m_fFallingHeight + FALLING_CHECK_LEN / 2.0 < m_sHStuff.fFinialHeight:
        if vPos.y <= m_sHStuff.fFinialHeight:
            bLandSuccess = True
    else:
        if vPos.y < m_fFallingHeight + FALLING_CHECK_LEN / 2.0 and vPos.y < m_sHStuff.fFinialHeight:
            bLandSuccess = True

    if bLandSuccess:
        vPos.y = m_sHStuff.fFinialHeight
        ChangeFallingState(FALLINGSTATE_END)

    CNtlVector vHeading, vDest
    NtlGetDestination_Jump(vDir.x, vDir.y, vDir.z, m_fFallingSpeed, vPos.x, vPos.y, vPos.z, m_vFallingDir.x, m_vFallingDir.z, m_byMoveDirection, (fElapsed*1000.), 1.0, vHeading, vDest)

    vNewDir: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vNewDir, vHeading.x, 0.0, vHeading.z)

    m_pActor.SetPosition(vPos)
    m_pActor.SetDirection(vNewDir)

def UpdateData(self) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlBehaviorCharFalling::HandleEvents")

    if pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        uiAnimKey = pAnimEnd.uiBaseAnimKey

        if uiAnimKey == JUMP_LANDING_SHORT:
            Finish()

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def SetAnimFalling(self) -> None:
    pSobProxy = m_pActor.GetSobProxy()
    pSobProxy.SetBaseAnimation(JUMP_HOVER, True)

def SetAnimMoveLanding(self) -> None:
    pSobProxy = m_pActor.GetSobProxy()
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)

    pSobProxy.SetBaseAnimation(JUMP_LANDING_SHORT, False)

def SetAnimWaterLanding(self) -> None:
    vPos = m_pActor.GetPosition()
    vPos.y = m_sHStuff.fWaterHeight
    pSobProxy = m_pActor.GetSobProxy()
    pSobProxy.CreatePLEffect(NTL_VID_WATER_JUMP, vPos)

def LandingCheck(self, vPos) -> "RwBool":
    bLandSuccess: "RwBool" = None

    if vPos.y <= m_sHStuff.fFinialHeight + 0.25:
        bLandSuccess = True

    if bLandSuccess:
        if Logic_IsSwimming(m_pActor, vPos, m_sHStuff.fWorldHeight, m_sHStuff.fWaterHeight):
            ChangeFallingState(FALLINGSTATE_WATER_LANDING)
        else:
            ChangeFallingState(FALLINGSTATE_MOVE_LANDING)

        return True

    return False

def UpdatePositionMove(self, vPos, fElapsed) -> None:
    vOldPos: "RwV3d" = None
    RwV3dAssignMacro(vOldPos, vPos)

    fSpeed = m_fFallingWalkSpeed * fElapsed

    if m_byMoveDirection == NTL_MOVE_NONE:
        vPos.y += m_fFallingSpeed * fElapsed  # if move_none, then we fall straight down
    else:
        vPos.x += m_vFallingDir.x * fSpeed
        vPos.y += m_fFallingSpeed * fElapsed
        vPos.z += m_vFallingDir.z * fSpeed

    Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)

    vNextPos: "RwV3d" = None
    RwV3dAssignMacro(vNextPos, vPos)

    bCollMoveImPossible: "RwBool" = None
    byColliResult = Logic_CharacterCollisionEx(m_pActor, vNextPos, fSpeed, vNextPos, bCollMoveImPossible, fElapsed)

    if byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
        vPos.x = vOldPos.x
        vPos.z = vOldPos.z
    else:
        vPos.x = vNextPos.x
        vPos.z = vNextPos.z

def UpdateWalking(self, vPos, fElapsed) -> None:
    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vPos, m_vFallingPos)
    fWalkLen = RwV3dLength(vSub)

    if fWalkLen > FALLING_WALK_LEN:
        ChangeFallingState(FALLINGSTATE_FALLING)

    LandingCheck(vPos)



def UpdateFalling(self, vPos, fElapsed) -> None:
    LandingCheck(vPos)

def UpdateMoveLanding(self, vPos, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def UpdateWaterLanding(self, vPos, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def ChangeFallingState(self, byFallingState) -> None:
    match byFallingState:
        case FALLINGSTATE_WALK:
            break
        case FALLINGSTATE_FALLING:
            SetAnimFalling()
        break
        case FALLINGSTATE_MOVE_LANDING:
            SetAnimMoveLanding()
        break
        case FALLINGSTATE_WATER_LANDING:
            SetAnimWaterLanding()
        break
        case FALLINGSTATE_END:
            if m_byFallingState == FALLINGSTATE_WATER_LANDING:
                Finish()
        break

    m_byFallingState = byFallingState


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
#


def DEFINITION_MEMORY_POOL(arg0):


    def Init(self) -> None:
        m_matHermite._11 = 2.
        m_matHermite._12 = -2.
        m_matHermite._13 = 1.
        m_matHermite._14 = 1.
        m_matHermite._21 = -3.
        m_matHermite._22 = 3.
        m_matHermite._23 = -2.
        m_matHermite._24 = -1.
        m_matHermite._31 = 0.
        m_matHermite._32 = 0.
        m_matHermite._33 = 1.
        m_matHermite._34 = 0.
        m_matHermite._41 = 1.
        m_matHermite._42 = 0.
        m_matHermite._43 = 0.
        m_matHermite._44 = 0.

        m_defNodeList.clear()
        m_defNodeList.reserve( 255 )

        m_fMaxDist = 0.

        m_bLastNodeInfoSetting = False

def IsLastNodeInfoSetting(self) -> "RwBool":
    return m_bLastNodeInfoSetting

def SetLastNodeInfoSetting(self, bLastNodeInfoSetting) -> None:
    m_bLastNodeInfoSetting = bLastNodeInfoSetting

def GetNodeSize(self) -> "int":
    return m_defNodeList.size()

def GetMaxDistance(self) -> "RwReal":
    return m_fMaxDist

def GetMoveDistRatio(self, fTime, eMoveType, fMoveDistRatio) -> None:
    nSize = m_defNodeList.size()
    if nSize < BUILD_MIN_NODE_SIZE:
        eMoveType = ERNS_MOVE_TYPE_INVALID
        fMoveDistRatio = 0.
        return

    fDist = fTime * m_fMaxDist
    fCurDist = 0.

    i = 0
    while fCurDist + m_defNodeList[i].fDist < fDist and i < nSize - 2:
        fCurDist += m_defNodeList[i].fDist
        i += 1

    t = (fDist - fCurDist) / m_defNodeList[i].fDist
    if t < 0.00001:
        t = 0.
    if t > 0.99999:
        t = 1.

    if i == nSize - 2:
        eMoveType = ERNS_MOVE_TYPE_SECOND_DEST
        fMoveDistRatio = t
    elif i == nSize - 3:
        eMoveType = ERNS_MOVE_TYPE_DEST
        fMoveDistRatio = t
    else:
        eMoveType = ERNS_MOVE_TYPE_PRE_DEST
        fMoveDistRatio = t

def GetPosition(self, fTime) -> "D3DXVECTOR3":
    nSize = m_defNodeList.size()
    if nSize < BUILD_MIN_NODE_SIZE:
        return D3DXVECTOR3( FLT_MAX, FLT_MAX, FLT_MAX )

    fDist = fTime * m_fMaxDist
    fCurDist = 0.

    i = 0
    while fCurDist + m_defNodeList[i].fDist < fDist and i < nSize - 2:
        fCurDist += m_defNodeList[i].fDist
        i += 1

    t = (fDist - fCurDist) / m_defNodeList[i].fDist
    if t < 0.00001:
        t = 0.
    if t > 0.99999:
        t = 1.

    # Linear interpolation between node i and i+1.
    # Cubic Hermite with Catmull-Rom tangents overshoots on sharp turns,
    # causing the bus position to drift from the server's straight-line path.
    # Linear interpolation guarantees the bus follows the exact same path as the
    # server, eliminating position drift and the resulting culling/desync.
    vResult = m_defNodeList[i].vPos + t * ( m_defNodeList[i+1].vPos - m_defNodeList[i].vPos )
    return vResult

def GetSegmentDir(self, fTime) -> "D3DXVECTOR3":
    nSize = m_defNodeList.size()
    if nSize < BUILD_MIN_NODE_SIZE:
        return D3DXVECTOR3( 0., 0., 1. )

    fDist = fTime * m_fMaxDist
    fCurDist = 0.

    i = 0
    while fCurDist + m_defNodeList[i].fDist < fDist and i < nSize - 2:
        fCurDist += m_defNodeList[i].fDist
        i += 1

    vDir = m_defNodeList[i+1].vPos - m_defNodeList[i].vPos
    D3DXVec3Normalize( vDir, vDir )
    return vDir

def AddNodePos(self, vPos) -> None:
    sSlplineData: "SSplineData" = None
    sSlplineData.vPos = vPos
    sSlplineData.vVel.x = sSlplineData.vVel.y = sSlplineData.vVel.z = 0.
    sSlplineData.fDist = 0.

    if m_defNodeList.empty():
        m_defNodeList.push_back( sSlplineData )
        m_fMaxDist = 0.
    else:
        nSize = m_defNodeList.size()

        vDistLen = m_defNodeList[nSize - 1].vPos - vPos
        fDistLen = D3DXVec3Length( vDistLen )

        if fDistLen > 0.:
            m_defNodeList[nSize-1].fDist = fDistLen
            m_fMaxDist += m_defNodeList[nSize-1].fDist

            m_defNodeList.push_back( sSlplineData )

def BuildSpline(self) -> None:
    nSize = m_defNodeList.size()
    if nSize < BUILD_MIN_NODE_SIZE:
        return

    for i in range(1, nSize - 1):
        vDistDir1 = m_defNodeList[i+1].vPos - m_defNodeList[i].vPos
        D3DXVec3Normalize( vDistDir1, vDistDir1 )
        vDistDir2 = m_defNodeList[i-1].vPos - m_defNodeList[i].vPos
        D3DXVec3Normalize( vDistDir2, vDistDir2 )

        m_defNodeList[i].vVel = vDistDir1 - vDistDir2
        D3DXVec3Normalize( m_defNodeList[i].vVel, m_defNodeList[i].vVel )

    m_defNodeList[0].vVel = GetStartVelocity( 0 )
    m_defNodeList[nSize-1].vVel = GetEndVelocity( nSize - 1 )

    # Zero all velocities to eliminate Catmull-Rom overshoot.
    # Full Catmull-Rom tangents produce Hermite curves that swing far off the
    # straight path when the angle between consecutive segments is large.
    # Zero tangents give a smooth ease-in-out cubic that closely follows
    # the straight line between waypoints (max 5.4% deviation from linear).
    for i in range(0, nSize):
        m_defNodeList[i].vVel.x = 0.
        m_defNodeList[i].vVel.y = 0.
        m_defNodeList[i].vVel.z = 0.

def GetPositionOnCubic(self, vStartPos, vStartVel, vEndPos, vEndVel, fTime) -> "D3DXVECTOR3":
    mat: "D3DXMATRIX" = None

    mat._11 = vStartPos.x
    mat._12 = vStartPos.y
    mat._13 = vStartPos.z
    mat._14 = 0.
    mat._21 = vEndPos.x
    mat._22 = vEndPos.y
    mat._23 = vEndPos.z
    mat._24 = 0.
    mat._31 = vStartVel.x
    mat._32 = vStartVel.y
    mat._33 = vStartVel.z
    mat._34 = 0.
    mat._41 = vEndVel.x
    mat._42 = vEndVel.y
    mat._43 = vEndVel.z
    mat._44 = 0.

    mat = m_matHermite * mat

    D3DXVECTOR4 vTimeVector( fTime * fTime * fTime, fTime * fTime, fTime, 1. )

    D3DXVec4Transform( vTimeVector, vTimeVector, mat )

    vResult: "D3DXVECTOR3" = None
    vResult.x = vTimeVector.x
    vResult.y = vTimeVector.y
    vResult.z = vTimeVector.z

    return vResult

def GetStartVelocity(self, nIndex) -> "D3DXVECTOR3":
    vTemp = 3. * (m_defNodeList[nIndex+1].vPos - m_defNodeList[nIndex].vPos) / m_defNodeList[nIndex].fDist
    return (vTemp - m_defNodeList[nIndex+1].vVel) * 0.5

def GetEndVelocity(self, nIndex) -> "D3DXVECTOR3":
    vTemp = 3. * (m_defNodeList[nIndex].vPos - m_defNodeList[nIndex-1].vPos) / m_defNodeList[nIndex-1].fDist
    return (vTemp - m_defNodeList[nIndex-1].vVel) * 0.5

def __init__(self):
    SetBehaviorId( NTL_BEID_CHAR_BUS_MOVE )
    SetBehaviorName( NTL_BENAME_CHAR_BUS_MOVE )

    m_bWalkMode = True
    m_fDefMoveSpeed = 0.

    m_RNSData.Init()
    m_fRNSMovingTime = 0.

    m_fRotSpeed = ROT_PER_SEC_MIN

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    CNtlBehaviorBase.Enter()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    m_sInputData.byFormFlag = pMoveStuff.byFormFlag

    m_sInputData.vCurPos.x = pMoveStuff.vCurrLoc.x
    m_sInputData.vCurPos.y = pMoveStuff.vCurrLoc.y
    m_sInputData.vCurPos.z = pMoveStuff.vCurrLoc.z

    m_sInputData.vDestPos.x = pMoveStuff.vDest.x
    m_sInputData.vDestPos.y = pMoveStuff.vDest.y
    m_sInputData.vDestPos.z = pMoveStuff.vDest.z

    m_sInputData.vSecondPos.x = pMoveStuff.vSendDest.x
    m_sInputData.vSecondPos.y = pMoveStuff.vSendDest.y
    m_sInputData.vSecondPos.z = pMoveStuff.vSendDest.z

    BuildData()

    SetAnim()

def Update(self, fElapsed) -> None:
    # Moving
    if m_RNSData.GetNodeSize() < BUILD_MIN_NODE_SIZE:
        RwV3d vCurPos, vCurDir
        UpdateActorDirPos( fElapsed, vCurDir, vCurPos )

        m_pActor.SetDirection( vCurDir )
        m_pActor.SetPosition( vCurPos )
    else:
        eMoveType: "RNS.ERNS_MOVE_TYPE" = None
        fMoveDistRatio: "RwReal" = None
        fTimeRatio: "RwReal" = None

        if not m_RNSData.IsLastNodeInfoSetting():
            fTimeRatio = m_fRNSMovingTime / ( m_RNSData.GetMaxDistance() / m_fDefMoveSpeed )

            m_RNSData.GetMoveDistRatio( fTimeRatio, eMoveType, fMoveDistRatio )

            match eMoveType:
                case RNS::
                    ERNS_MOVE_TYPE_PRE_DEST:
                        pass  # TODO(snake): port the rest of this
                    if fMoveDistRatio < 0.8:
                        fElapsed *= 1.2
                    else:
                        fElapsed *= 1.
                break
                case RNS::
                    ERNS_MOVE_TYPE_DEST:
                        pass  # TODO(snake): port the rest of this
                    # No slowdown needed with linear interpolation; keep speed matching the server.
                    fElapsed *= 1.
                break
                case RNS::
                    ERNS_MOVE_TYPE_SECOND_DEST:
                        pass  # TODO(snake): port the rest of this
                    fElapsed = 0.
                break

                case _:
                    fElapsed = 0.
                break
        else:
            fElapsed *= 1.35

        m_fRNSMovingTime += fElapsed
        fTimeRatio = m_fRNSMovingTime / ( m_RNSData.GetMaxDistance() / m_fDefMoveSpeed )

        m_vRNSCurPos = m_RNSData.GetPosition( fTimeRatio )

        RwV3d vCurPos, vCurDir
        UpdateActorDirPos( fElapsed, vCurDir, vCurPos )

        m_pActor.SetDirection( vCurDir )
        m_pActor.SetPosition( vCurPos )


def HandleEvents(self, pMsg) -> "RwUInt32":
    if g_EventSobSecondDestMove == pMsg.Id:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()

        m_sInputData.byFormFlag = pMoveStuff.byFormFlag

        m_sInputData.vCurPos.x = pMoveStuff.vCurrLoc.x
        m_sInputData.vCurPos.y = pMoveStuff.vCurrLoc.y
        m_sInputData.vCurPos.z = pMoveStuff.vCurrLoc.z

        m_sInputData.vDestPos.x = pMoveStuff.vDest.x
        m_sInputData.vDestPos.y = pMoveStuff.vDest.y
        m_sInputData.vDestPos.z = pMoveStuff.vDest.z

        m_sInputData.vSecondPos.x = pMoveStuff.vSendDest.x
        m_sInputData.vSecondPos.y = pMoveStuff.vSendDest.y
        m_sInputData.vSecondPos.z = pMoveStuff.vSendDest.z

        BuildData()

    return NTL_FSM_EVENTRES_PASS


def BuildData(self) -> None:
    # 이동 속도 계산
    m_bWalkMode = Logic_IsActorWalkMove( m_pActor, m_sInputData.byFormFlag )
    if m_bWalkMode:
        m_fDefMoveSpeed = Logic_GetFrontWalkSpeed( m_pActor )
    else:
        m_fDefMoveSpeed = Logic_GetFrontRunSpeed( m_pActor )

    D3DXVECTOR3 vPos1( m_sInputData.vCurPos.x, m_sInputData.vCurPos.y, m_sInputData.vCurPos.z )
    D3DXVECTOR3 vPos2( m_sInputData.vDestPos.x, m_sInputData.vDestPos.y, m_sInputData.vDestPos.z )
    D3DXVECTOR3 vPos3( m_sInputData.vSecondPos.x, m_sInputData.vSecondPos.y, m_sInputData.vSecondPos.z )

    if 0 == m_RNSData.GetNodeSize():
        m_fRNSMovingTime = 0.

        m_RNSData.Init()

        vDir = vPos2 - vPos1
        if D3DXVec3Length( vDir ) > 0.5:
            m_RNSData.AddNodePos( vPos1 )
            m_RNSData.AddNodePos( vPos2 )
            m_RNSData.AddNodePos( vPos3 )
        else:
            m_RNSData.AddNodePos( vPos2 )
            m_RNSData.AddNodePos( vPos3 )

        m_vRNSCurPos = vPos1

        m_fRotSpeed = ROT_PER_SEC_MIN
    else:
        vDir = vPos3 - vPos2
        if D3DXVec3Length( vDir ) > 0.5:
            m_RNSData.AddNodePos( vPos3 )
        else:
            m_RNSData.SetLastNodeInfoSetting( True )

    m_RNSData.BuildSpline()

def UpdateActorDirPos(self, fElapsed, vResultDir, vResultPos) -> None:
    fSrcDirY: "RwReal" = None
    RwV3d vBusCurPos, vBusCurDir

    # 위치
    vDestPos = *(RwV3d*)&m_vRNSCurPos
    vSrcPos = m_pActor.GetPosition(); vSrcPos.y = 0.

    vBusCurPos = vDestPos

    # 방향
    vSrcDir = m_pActor.GetDirection()
    fSrcDirY = vSrcDir.y
    vSrcDir.y = 0.
    if RwV3dNormalize( vSrcDir, vSrcDir ) < 0.00001:
        vSrcDir = m_pActor.GetDirection()

    # Use segment direction from the RNS path instead of frame-to-frame
    # position delta, which gives a wrong diagonal direction at waypoint
    # transitions and causes the bus to slide sideways on curves.
    fTime = m_fRNSMovingTime / ( m_RNSData.GetMaxDistance() / m_fDefMoveSpeed )
    vDestDir = *(RwV3d*)&m_RNSData.GetSegmentDir( fTime )
    if RwV3dNormalize( vDestDir, vDestDir ) < 0.00001:
        vDestDir = vSrcDir

    vRotDir = vDestDir - vSrcDir
    fRotDirLen = RwV3dNormalize( vRotDir, vRotDir )
    if fRotDirLen < 0.00001:
        vBusCurDir = vDestDir
    else:
        fRotSpeed = GetRotSpeed( fElapsed )

        if fRotDirLen - (fRotSpeed * fElapsed) < 0.00001:
            vBusCurDir = vDestDir
        else:
            vBusCurDir = vSrcDir + vRotDir * (fRotSpeed * fElapsed)

            if RwV3dNormalize( vBusCurDir, vBusCurDir ) < 0.0001:
                vBusCurDir = vDestDir

    Logic_GetWorldSlop( m_pActor, vBusCurPos, vBusCurDir, m_pActor.GetSobProxy().GetPLEntityDepth() / 2., vResultPos, vResultDir )

    HEIGHT_PER_SEC = (1.)

    fLerpY = vResultDir.y - fSrcDirY
    fSrcDirY += fLerpY * HEIGHT_PER_SEC * fElapsed

    if fLerpY > 0.0001 and fSrcDirY > vResultDir.y:
        fSrcDirY = vResultDir.y
    elif fLerpY < 0.0001 and fSrcDirY < vResultDir.y:
        fSrcDirY = vResultDir.y

    vResultDir.y = fSrcDirY

    if RwV3dNormalize( vResultDir, vResultDir ) < 0.00001:
        vResultDir = vDestDir

def GetRotSpeed(self, fElapsed) -> "RwReal":
    m_fRotSpeed += fElapsed * 0.9
    if m_fRotSpeed < ROT_PER_SEC_MIN:
        m_fRotSpeed = ROT_PER_SEC_MIN
    if m_fRotSpeed > ROT_PER_SEC_MAX:
        m_fRotSpeed = ROT_PER_SEC_MAX

    return m_fRotSpeed

def SetAnim(self) -> None:
    pSobProxy = CNtlSobCharProxy( m_pActor.GetSobProxy() )
    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    uiNextAnimKey = 0

    if m_bWalkMode:
        uiNextAnimKey = WALK_FRONT
    else:
        uiNextAnimKey = RUN_FRONT

    if uiCurrAnimKey != uiNextAnimKey:
        pSobProxy.SetBaseAnimation( uiNextAnimKey )
