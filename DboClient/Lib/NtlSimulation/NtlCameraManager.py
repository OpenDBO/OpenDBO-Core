# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlCameraManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlCameraManager.cpp` (1759 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_ntlsimulation.h"
from NtlCameraManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

# framework
from NtlCamera import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSlGlobal import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

CAMERA_DEFAULT_PITCH = 10.0
CAMERA_DERAULT_DIST = 15.0 // Old 10.0
CAMERA_MIN_DIST = 3.5
CAMERA_MAX_DIST = 30.0 // Old 20.0

CNtlGameCameraManager* CNtlGameCameraManager.m_pInstance = None


#////////////////////////////////////////////////////////////////////////
#
#	CAMInterpolation
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_fRadius( 0.f )
    def m_eCAMInterpType(eCAM_INTERP_TYPE_IDLE) -> ",":
        def m_fOriginOldCamDist(arg0) -> ",":
            def m_fOriginCurCamDist(arg0) -> ",":
                def m_fSourceCamDist(arg0) -> ",":
                    def m_fTargetCamDist(arg0) -> ",":
                        m_parStateFunc[eCAM_INTERP_TYPE_RUN_FRONT][eCAM_INTERP_TYPE_RUN_FRONT] = CNtlGameCameraManager.CCAMInterpolation.OnMoveFrontToFront
                        m_parStateFunc[eCAM_INTERP_TYPE_RUN_FRONT][eCAM_INTERP_TYPE_RUN_BACK] = CNtlGameCameraManager.CCAMInterpolation.OnMoveBack
                        m_parStateFunc[eCAM_INTERP_TYPE_RUN_FRONT][eCAM_INTERP_TYPE_IDLE] = CNtlGameCameraManager.CCAMInterpolation.OnMoveIdle

                        m_parStateFunc[eCAM_INTERP_TYPE_RUN_BACK][eCAM_INTERP_TYPE_RUN_FRONT] = CNtlGameCameraManager.CCAMInterpolation.OnMoveIdleToFront
                        m_parStateFunc[eCAM_INTERP_TYPE_RUN_BACK][eCAM_INTERP_TYPE_RUN_BACK] = CNtlGameCameraManager.CCAMInterpolation.OnMoveBack
                        m_parStateFunc[eCAM_INTERP_TYPE_RUN_BACK][eCAM_INTERP_TYPE_IDLE] = CNtlGameCameraManager.CCAMInterpolation.OnMoveIdle

                        m_parStateFunc[eCAM_INTERP_TYPE_IDLE][eCAM_INTERP_TYPE_RUN_FRONT] = CNtlGameCameraManager.CCAMInterpolation.OnMoveIdleToFront
                        m_parStateFunc[eCAM_INTERP_TYPE_IDLE][eCAM_INTERP_TYPE_RUN_BACK] = CNtlGameCameraManager.CCAMInterpolation.OnMoveBack
                        m_parStateFunc[eCAM_INTERP_TYPE_IDLE][eCAM_INTERP_TYPE_IDLE] = CNtlGameCameraManager.CCAMInterpolation.OnMoveIdle

def ChangeInterpState(self, eInterpType, fElapsed, vCamPos, vLookAt, fOriginCamDist) -> None:
    m_fOriginOldCamDist = m_fOriginCurCamDist
    m_fOriginCurCamDist = fOriginCamDist

    (self.*m_parStateFunc[m_eCAMInterpType][eInterpType])( fElapsed, vCamPos, vLookAt )

def Update(self, fElapsed, vCamPos, vLookAt) -> None:
    match m_eCAMInterpType:
        case eCAM_INTERP_TYPE_RUN_FRONT:
            Interpolation( fElapsed, vCamPos, vLookAt, 0.3 )

            GetNtlGameCameraManager().UpdateCameraForWorld( vCamPos, vLookAt, m_fRadius )
        break

        case eCAM_INTERP_TYPE_RUN_BACK:
            Interpolation( fElapsed, vCamPos, vLookAt, 0.15 )

            vNewPos: "RwV3d" = None
            if GetSceneManager().GetCameraCollision( vCamPos, vLookAt, m_fRadius, vNewPos ):
                vCamPos = vNewPos

            GetNtlGameCameraManager().UpdateCameraForWorld( vCamPos, vLookAt, m_fRadius )
        break

        case _:
            GetNtlGameCameraManager().UpdateCameraForWorld( vCamPos, vLookAt, m_fRadius )
        break

def OnMoveIdleToFront(self, fElapsed, vCamPos, vLookAt) -> None:
    m_eCAMInterpType = eCAM_INTERP_TYPE_RUN_FRONT

    fDist = CalCamDist( vCamPos, vLookAt )

    m_fSourceCamDist = fDist
    m_fTargetCamDist = fDist

def OnMoveFrontToFront(self, fElapsed, vCamPos, vLookAt) -> None:
    m_eCAMInterpType = eCAM_INTERP_TYPE_RUN_FRONT

    fDist = CalCamDist( vCamPos, vLookAt )

    m_fSourceCamDist = fDist
    m_fTargetCamDist = fDist

def OnMoveBack(self, fElapsed, vCamPos, vLookAt) -> None:
    m_eCAMInterpType = eCAM_INTERP_TYPE_RUN_BACK

    m_fSourceCamDist += (m_fOriginCurCamDist - m_fOriginOldCamDist)
    m_fTargetCamDist = m_fOriginCurCamDist

def OnMoveIdle(self, fElapsed, vCamPos, vLookAt) -> None:
    m_eCAMInterpType = eCAM_INTERP_TYPE_IDLE

    m_fSourceCamDist = m_fTargetCamDist
    m_fSourceCamDist += (m_fOriginCurCamDist - m_fOriginOldCamDist)

def CalCamDist(self, vCamPos, vLookAt) -> "RwReal":
    vDist: "RwV3d" = None
    RwV3dSubMacro( vDist, vCamPos, vLookAt )

    fDist = RwV3dLength( vDist )

    return fDist

def Interpolation(self, fElapsed, vCamPos, vLookAt, fSpeed) -> None:
    if m_fSourceCamDist == m_fTargetCamDist:
        m_eCAMInterpType = eCAM_INTERP_TYPE_IDLE
    else:
        fDist = abs( m_fTargetCamDist - m_fSourceCamDist )
        fAccum = ( fDist * 0.8 > 1. ? fDist * 0.8 : 1.) * fSpeed

        if m_fTargetCamDist - m_fSourceCamDist < 0.:
            m_fSourceCamDist -= fElapsed * fSpeed + fAccum / 2.

            if m_fSourceCamDist < m_fTargetCamDist:
                m_eCAMInterpType = eCAM_INTERP_TYPE_IDLE
                m_fSourceCamDist = m_fTargetCamDist
        elif m_fTargetCamDist - m_fSourceCamDist > 0.:
            m_fSourceCamDist += fElapsed * fSpeed + fAccum / 2.

            if m_fSourceCamDist > m_fTargetCamDist:
                m_eCAMInterpType = eCAM_INTERP_TYPE_IDLE
                m_fSourceCamDist = m_fTargetCamDist
        else:
            m_eCAMInterpType = eCAM_INTERP_TYPE_IDLE
            m_fSourceCamDist = m_fTargetCamDist

    vDist: "RwV3d" = None
    RwV3dSubMacro( vDist, vCamPos, vLookAt )

    if RwV3dNormalize( vDist, vDist ) > 0.0001:
        vCamPos.x = vLookAt.x + vDist.x * m_fSourceCamDist
        vCamPos.y = vLookAt.y + vDist.y * m_fSourceCamDist
        vCamPos.z = vLookAt.z + vDist.z * m_fSourceCamDist


#////////////////////////////////////////////////////////////////////////
#
#	GameCameraManager
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    NTL_ASSERT(m_pInstance == None, "CNtlGameCameraManager::CNtlGameCameraManager")

    m_pInstance = self

    m_pCamera = None

    m_fMinDist = CAMERA_MIN_DIST
    m_fMaxDist = CAMERA_MAX_DIST
    m_fDist = CAMERA_DERAULT_DIST

    m_fPitch = CAMERA_DEFAULT_PITCH
    m_fYaw = 0.0
    m_fRoll = 0.0

    m_fMinPitch = -89.0
    m_fMaxPitch = 75.0

    m_vCamPos.x = 0.0
    m_vCamPos.y = 0.0
    m_vCamPos.z = 0.0

    m_vLookAt.x = 0.0
    m_vLookAt.y = 0.0
    m_vLookAt.z = 0.0

    m_vUp.x = 0.0
    m_vUp.y = -1.0
    m_vUp.z = 0.0

    m_vOffset.x = 0.0
    m_vOffset.y = 0.0
    m_vOffset.z = 0.0

    m_vLookAtOffset.x = 0.0
    m_vLookAtOffset.y = 0.0
    m_vLookAtOffset.z = 0.0

    m_bDTNodeAttach = False
    m_bDTAttrRestore = True

    m_bCollisionCheck = True
    m_bInterpCheck = True

    m_bFinishLock = False
    m_bUpdateData = True
    m_bEnableCollisionObj = True

    m_bActorAlpha = False
    m_pActor = None
    m_fCollisionObjCheckTime = 0.0

    m_fHeightRatioBonus = 0.0

def __del__(self):
    m_pInstance = None

def GetInstance(self) -> "CNtlGameCameraManager":
    return m_pInstance


def AddController(self, pController) -> None:
    pController.Enter()

    m_listController.push_back(pController)

def RemoveController(self, byType) -> "RwBool":
    bSuccess = False

    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        if pController.GetType() == byType:
            bSuccess = True
            pController.Exit()

    return bSuccess

def FindController(self, byType) -> "CNtlCameraController":
    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        if pController.GetType() == byType:
            return pController

    return None

def CheckNormalControlPause(self) -> None:
    bPause = False

    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        if pController.GetFlags() & NTL_CAMERA_CONTROL_NORMAL_PAUSE:
            bPause = True

    if bPause:
        m_pBaseController = None
    else:
        if m_pBaseController == None:
            if m_eActiveCamera == ACTIVE_BASE_THIRD:
                m_pBaseController = m_pThirdController
            elif m_eActiveCamera == ACTIVE_BASE_FREE:
                m_pBaseController = m_pFreeController

            if m_pBaseController:
                m_pBaseController.UpdateData(m_bUpdateData)

            if not m_bUpdateData:
                m_bUpdateData = True

def CheckRotatePossible(self) -> "RwBool":
    bRotatePossible = False

    if m_pBaseController:
        if not (m_pBaseController.GetFlags() & NTL_CAMERA_CONTROL_NOT_ROTATE):
            bRotatePossible = True

    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        if not pController.IsPause():
            if not (pController.GetFlags() & NTL_CAMERA_CONTROL_NOT_ROTATE):
                bRotatePossible = True

    return bRotatePossible

def CheckZoomPossible(self) -> "RwBool":
    bZoomPossible = False

    if m_pBaseController:
        if not (m_pBaseController.GetFlags() & NTL_CAMERA_CONTROL_NOT_ZOOM):
            bZoomPossible = True

    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        if not pController.IsPause():
            if not (pController.GetFlags() & NTL_CAMERA_CONTROL_NOT_ZOOM):
                bZoomPossible = True

    return bZoomPossible

def WorldHeight(self, vCamPos, vLookAt) -> "RwBool":
    if None == m_pCamera:
        return False

    pCamera = m_pCamera.GetCamera()

    if None == pCamera:
        return False

    fX = 0, fY = 0, fZ = 0
    for i in range(0, 4):
        fX += pCamera.frustumCorners[i].x
        fY += pCamera.frustumCorners[i].y
        fZ += pCamera.frustumCorners[i].z

    fX /= 4.
    fX -= pCamera.frustumCorners[0].x
    fY /= 4.
    fY -= pCamera.frustumCorners[0].y
    fZ /= 4.
    fZ -= pCamera.frustumCorners[0].z

    fRadius = sqrtf( fX * fX + fY * fY + fZ * fZ )
    fRadius *= 2.

    if m_pActor == None:
        return False

    # camera 높이 구하기.
    vTempPos: "RwV3d" = None
    RwV3dAssignMacro(vTempPos, vCamPos)
    vActorPos = m_pActor.GetPosition()
    vTempPos.y = vActorPos.y

    sHStuff: "SWorldHeightStuff" = None
    if not Logic_GetWorldHeight(vTempPos, sHStuff):
        return False

    if vCamPos.y - fRadius <= sHStuff.fFinialHeight:
        vCamPos.y = sHStuff.fFinialHeight + fRadius
        return True

    return False

def UpdateCameraForWorld(self, vCamPos, vLookAt, fRadius) -> "RwBool":
    vCenterDir = vCamPos - vLookAt

    if RwV3dNormalize( vCenterDir, vCenterDir ) < 0.001:
        return False

    sPickInfo: "SWorldPickInfo" = None
    if GetSceneManager().PickTerrianAndWater( vLookAt, vCamPos, sPickInfo ):
        vCamPos = sPickInfo.vPickPos

    # Boundary ray 구성
    vRight: "RwV3d" = None
    RwV3dCrossProduct( vRight, CNtlPLGlobal.m_vYAxisV3, vCenterDir )
    if RwV3dNormalize( vRight, vRight ) < 0.0001:
        return False

    vUp: "RwV3d" = None
    RwV3dCrossProduct( vUp, vCenterDir, vRight )
    if RwV3dNormalize( vUp, vUp ) < 0.0001:
        return False

    vDestPos = [None] * 6  # was RwV3d[6]

    for x in range(0, 2):
        for y in range(-1, 2):
            vDestPos[x + 2 * (y+1)] = vCamPos + (vRight * ((0 == x) ? (RwReal)-fRadius : fRadius )) + (vUp * y * fRadius)

    fLastDist = RwRealMAXVAL
    vLastPos: "RwV3d" = None

    for i in range(0, 6):
        if GetSceneManager().PickTerrianAndWater( vLookAt, vDestPos[i], sPickInfo ):
            vDist = sPickInfo.vPickPos - vLookAt
            fDist = RwV3dDotProduct( vCenterDir, vDist ) - fRadius

            if fLastDist > fDist:
                if fDist < 0.0001:
                    fDist = 0.01

                fLastDist = fDist
                vLastPos = vLookAt + vCenterDir * fDist

    if fLastDist == RwRealMAXVAL:
        return False

    vCamPos = vLastPos

    #API_PL_CameraLookAt( m_pCamera->GetCamera(), &vCamPos, &vLookAt, &m_vUp, m_fRoll );
    #_rwFrameSyncDirty();

    return True

def CollisionActor(self, vCamPos, vLookAt) -> None:
    if m_pActor == None:
        return

    pPLChar = m_pActor.GetSobProxy().GetPLMainEntity()

    # 캐릭터와 카메라가 가까이 있을 때 캐릭터에 알파를 준다.
    if CNtlMath.GetLength(vLookAt, vCamPos) < pPLChar.GetAlphaDistance():
        if not m_bActorAlpha:
            m_pActor.EnableInput(False)
            m_pActor.GetSobProxy().SetAlpha(100)
            m_pActor.GetSobProxy().SetInkThickness(0.0)
            m_bActorAlpha = True
    else:
        # 캐릭터가 알파가 들어 있을 경우.
        if m_bActorAlpha:
            m_pActor.EnableInput(True)
            m_pActor.GetSobProxy().SetAlpha(255)
            m_pActor.GetSobProxy().SetInkThickness()
            m_bActorAlpha = False

#
# 아바타이외에 카메라가 가까워지면 알파 처리하는 객체들을 처리한다.
def CollisionObj(self) -> None:
    list vecSobGroups
    vecSobGroups.push_back(GetNtlSobManager().GetSobGroup(SLCLASS_MONSTER))
    vecSobGroups.push_back(GetNtlSobManager().GetSobGroup(SLCLASS_PLAYER))
    vecSobGroups.push_back(GetNtlSobManager().GetSobGroup(SLCLASS_NPC))
    vecSobGroups.push_back(GetNtlSobManager().GetSobGroup(SLCLASS_PET))

    vCameraPos = *Logic_GetCameraPos(m_pCamera.GetCamera())

    fLength = 0.0
    pSobObj = None
    pPLChar = None
    for each(CNtlSobGroup* pGroup in vecSobGroups)
        if not pGroup:
            continue

        it: "CNtlSobGroup.MapObject_Iter" = None
        for it in range(pGroup.Begin(), pGroup.End()):
            pSobObj = (*it).second

            fLength = CNtlMath.GetLength(vCameraPos, pSobObj.GetPosition())
            pPLChar = pSobObj.GetSobProxy().GetPLMainEntity()
            if fLength < pPLChar.GetAlphaDistance():
                pSobObj.GetSobProxy().EnableCameraAlpha(True)
            else:
                pSobObj.GetSobProxy().EnableCameraAlpha(False)


def Create(self) -> "RwBool":
    m_eActiveCamera = ACTIVE_BASE_THIRD
    m_pThirdController = NTL_NEW CNtlCameraNormalController
    m_pFreeController = NTL_NEW CNtlFreeCameraController
    m_pBaseController = m_pThirdController

    LinkMsg(g_EventCameraSmoothingMove)
    LinkMsg(g_EventCameraShake)
    LinkMsg(g_EventCameraDash)
    LinkMsg(g_EventCameraNpc)
    LinkMsg(g_EventCameraDB)
    LinkMsg(g_EventCameraDTClear)
    LinkMsg(g_EventCameraDTSplineNode)
    LinkMsg(g_EventCameraFree)
    LinkMsg(g_EventDBCScatter)
    LinkMsg(g_EventCameraTimeMachine)
    LinkMsg(g_EventCameraExplosion)
    LinkMsg(g_EventCameraTimeMachineArrive)
    LinkMsg(g_EventCameraKnockDownMatrix)
    LinkMsg(g_EventCameraFPS)
    LinkMsg(g_EventCameraBus)
    LinkMsg(g_EventTLPlayCamera)
    LinkMsg(g_EventCameraControlDelete)
    LinkMsg(g_EventKeyboardMove)
    LinkMsg(g_EventKeyboardMoveStop)
    LinkMsg(g_EventCameraObserver)

    return True

def Destroy(self) -> None:
    UnLinkMsg(g_EventCameraSmoothingMove)
    UnLinkMsg(g_EventCameraShake)
    UnLinkMsg(g_EventCameraDash)
    UnLinkMsg(g_EventCameraNpc)
    UnLinkMsg(g_EventCameraDB)
    UnLinkMsg(g_EventCameraDTClear)
    UnLinkMsg(g_EventCameraDTSplineNode)
    UnLinkMsg(g_EventCameraFree)
    UnLinkMsg(g_EventDBCScatter)
    UnLinkMsg(g_EventCameraTimeMachine)
    UnLinkMsg(g_EventCameraExplosion)
    UnLinkMsg(g_EventCameraTimeMachineArrive)
    UnLinkMsg(g_EventCameraKnockDownMatrix)
    UnLinkMsg(g_EventCameraFPS)
    UnLinkMsg(g_EventCameraBus)
    UnLinkMsg(g_EventTLPlayCamera)
    UnLinkMsg(g_EventCameraControlDelete)
    UnLinkMsg(g_EventKeyboardMove)
    UnLinkMsg(g_EventKeyboardMoveStop)
    UnLinkMsg(g_EventCameraObserver)

    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        NTL_DELETE( *it )
    m_listController.clear()

    NTL_DELETE( m_pThirdController )
    NTL_DELETE( m_pFreeController )

def Update(self, fElapsed) -> None:
    if m_pCamera == None:
        return

    bDelete = False

    # 기본 camera control
    if m_pBaseController:
        m_pBaseController.Update(fElapsed)

    bCollisionCheck = m_pBaseController ? m_pBaseController.IsCollisionCheck() : True
    bInterpCheck = True

    # 확장 camera control
    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    while True:  # was: for(it = m_listController.begin(); it != m_listController.end();)  TODO(snake): figure out what this loop does
        pController = (*it)
        if not pController.IsPause():
            if not pController.IsCollisionCheck():
                bCollisionCheck = False

            if not pController.IsInterpCheck():
                bInterpCheck = False

            pController.Update(fElapsed)

        if pController.IsFinish():
            pController.Exit()

            NTL_DELETE( pController )

            it = m_listController.erase(it)
            bDelete = True
        else:
            it += 1

    if bDelete:
        CheckNormalControlPause()

    # ntl camera update
    vCamPos = m_vCamPos + m_vOffset
    vLookAt = m_vLookAt + m_vLookAtOffset

    if m_bCollisionCheck and bCollisionCheck:
        pCamera = m_pCamera.GetCamera()
        fX = 0, fY = 0, fZ = 0
        for i in range(0, 4):
            fX += pCamera.frustumCorners[i].x
            fY += pCamera.frustumCorners[i].y
            fZ += pCamera.frustumCorners[i].z
        fX /= 4.
        fX -= pCamera.frustumCorners[0].x
        fY /= 4.
        fY -= pCamera.frustumCorners[0].y
        fZ /= 4.
        fZ -= pCamera.frustumCorners[0].z

        fRadius = sqrtf( fX * fX + fY * fY + fZ * fZ )
        fRadius *= 2.

        #////////////////////////////////////////////////////////////////////////
        #
        #	카메라 충돌
        #
        #////////////////////////////////////////////////////////////////////////

        UpdateCameraForWorld( vCamPos, vLookAt, fRadius )

        # Camera와 지형 지물과의 충돌 처리에 따른 위치 보정
        vNewPos: "RwV3d" = None
        bCollision = GetSceneManager().GetCameraCollision( vCamPos, vLookAt, fRadius, vNewPos )

        #////////////////////////////////////////////////////////////////////////
        #
        #	카메라 보간
        #
        #////////////////////////////////////////////////////////////////////////

        #if ( bCollision )
        #{
        #	vCamPos = vNewPos;
        #}
        m_clCAMInterp.SetRadius( fRadius )

        if m_bInterpCheck and bInterpCheck:
            if bCollision:
                m_clCAMInterp.ChangeInterpState( CCAMInterpolation.eCAM_INTERP_TYPE_RUN_FRONT, fElapsed, vNewPos, vLookAt, GetDist() )
            else:
                m_clCAMInterp.ChangeInterpState( CCAMInterpolation.eCAM_INTERP_TYPE_RUN_BACK, fElapsed, vCamPos, vLookAt, GetDist() )

            m_clCAMInterp.Update( fElapsed, vCamPos, vLookAt )

        CollisionActor(vCamPos, vLookAt)

    vUpSub = vLookAt - vCamPos
    if RwV3dNormalize( vUpSub, vUpSub ):
        fUpDot = RwV3dDotProduct( vUpSub, m_vUp )
        if abs( fUpDot ) < 0.9999:
            API_PL_CameraLookAt(m_pCamera.GetCamera(), vCamPos, vLookAt, m_vUp, m_fRoll)

    # SobObj들의 카메라 거리 처리
    m_fCollisionObjCheckTime += fElapsed
    if m_fCollisionObjCheckTime > 0.2:

        if m_bEnableCollisionObj:
            CollisionObj()

        m_fCollisionObjCheckTime = 0.0

    CNtlMath.MathRwV3dAssign(m_vOffset, 0.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(m_vLookAtOffset, 0.0, 0.0, 0.0)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventCameraSmoothingMove:
        pSmoothingMove = SNtlEventCameraSmoothingMove( pMsg.pData )
        MoveSmoothing(pSmoothingMove.bEnable)
    elif pMsg.Id == g_EventCameraShake:
        pShakeController = NTL_NEW CNtlCameraShakeController
        AddController(pShakeController)
        CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraDash:
        # 넉다운 카메라가 있으면 해제한다.
        if FindController(CAMERA_CONTROL_KNOCKDOWN_MATRIX):
            RemoveController(CAMERA_CONTROL_KNOCKDOWN_MATRIX)

        if FindController(CAMERA_CONTROL_FPS):
            return

        pDashCamera = SNtlEventCameraDash( pMsg.pData )

        pDashController = CNtlCameraDashController( FindController(CAMERA_CONTROL_DASH) )
        if pDashController:
            pDashController.SetActiveActor(CNtlSobActor( pDashCamera.pActor ))
            pDashController.SetDashSpeed(pDashCamera.fDashSpeed)
            pDashController.SetDashDest(pDashCamera.vDest)
            pDashController.UpdateData()
        else:
            pDashController = NTL_NEW CNtlCameraDashController
            pDashController.SetActiveActor(CNtlSobActor( pDashCamera.pActor ))
            pDashController.SetDashSpeed(pDashCamera.fDashSpeed)
            pDashController.SetDashDest(pDashCamera.vDest)
            AddController(pDashController)

        CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraNpc:
        pNpcCamera = SNtlEventCameraNpc( pMsg.pData )

        pNpcController = CNtlCameraNpcController( FindController(CAMERA_CONTROL_NPC) )
        NTL_ASSERT(pNpcController == None, "CNtlGameCameraManager::HandleEvents => pMsg.Id == g_EventCameraNpc")

        pNpcController = NTL_NEW CNtlCameraNpcController
        pNpcController.SetActiveActor(CNtlSobActor( pNpcCamera.pActor ))
        AddController(pNpcController)

        CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraDB:
        pDBCamera = SNtlEventCameraDB( pMsg.pData )

        pDBController = CNtlCameraDragonBallController( FindController(CAMERA_CONTROL_DRAGONBALL) )
        NTL_ASSERT(pDBController == None, "CNtlGameCameraManager::HandleEvents => pMsg.Id == g_EventCameraDB")

        pDBController = NTL_NEW CNtlCameraDragonBallController
        pDBController.SetActiveActor(CNtlSobActor( pDBCamera.pActor ))
        AddController(pDBController)

        CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraTimeMachine:
        pEvent = SNtlEventCameraTimeMachine(pMsg.pData)

        if FindController(CAMERA_CONTROL_TIMEMACHINE):
            return

        pController = NTL_NEW CNtlCameraTimeMachineController()
        pController.SetActiveActor(CNtlSobActor(pEvent.pObject))
        AddController(pController)

        CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraExplosion:
        pExplosionCamera = SNtlEventCameraExplosion( pMsg.pData )

        # 기존에 Explosion이 동작 중에 있으면 해당 이벤트는 동작시키지 않는다
        if FindController(CAMERA_CONTROL_EXPLOSION):
            return

        # Explosion 객체 생성 및 등록
        pExplosionController = NTL_NEW CNtlSobCameraExplosion
        pExplosionController.SetActiveActor(CNtlSobActor(pExplosionCamera.pObject))
        AddController(pExplosionController)

        # Explosion lua script를 실행한다
        LuaExec_ExplosionCamera( pExplosionCamera.uiExplosionId )

        CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraTimeMachineArrive:
        pEvent = SNtlEventCameraTimeMachineArrive(pMsg.pData)

        if pEvent.bStart:
            if FindController(CAMERA_CONTROL_TIMEMACHINE_ARRIVE):
                return

            pController = NTL_NEW CNtlCameraTimeMachineArriveController()
            pController.SetActiveActor(CNtlSobActor(pEvent.pObject))
            pController.Start()

            AddController(pController)

            CheckNormalControlPause()
        else:
            pTMArriveCtr = CNtlCameraTimeMachineArriveController(FindController(CAMERA_CONTROL_TIMEMACHINE_ARRIVE))

            if pTMArriveCtr:
                pTMArriveCtr.End()
    elif pMsg.Id == g_EventCameraFree:
        m_eActiveCamera = ACTIVE_BASE_FREE
        m_pBaseController = m_pFreeController
        m_pFreeController.Enter()

    elif pMsg.Id == g_EventCameraDTSplineNode:
        pass  # TODO(snake): port the rest of this
        #
        # SNtlEventCameraDTSplineNode *pDTSplineNode = reinterpret_cast<SNtlEventCameraDTSplineNode*>( pMsg.pData );
        #
        # CNtlCameraDTController *pDTController = reinterpret_cast<CNtlCameraDTController*>( FindController(CAMERA_CONTROL_DT) );
        # if(pDTController == NULL)
        # {
        # pDTController = NTL_NEW CNtlCameraDTController;
        # AddController(pDTController);
        # }
        #
        # pDTController->AddSplineNode(pDTSplineNode->fDelayTime, pDTSplineNode->vStartPos, pDTSplineNode->vEndPos, pDTSplineNode->vLookAtPos, pDTSplineNode->byDirectLookAtType, pDTSplineNode->chKey, m_bDTNodeAttach);
        #
        # CheckNormalControlPause();
    elif pMsg.Id == g_EventCameraControlDelete:
        pControllerType = SNtlEventCameraControlDelete( pMsg.pData )
        if pControllerType.byControllerType == CAMERA_CONTROL_FREE:
            m_eActiveCamera = ACTIVE_BASE_THIRD
            m_pBaseController = m_pThirdController
        else:
            RemoveController(pControllerType.byControllerType)
            CheckNormalControlPause()
    elif pMsg.Id == g_EventDBCScatter:  # 드래곤볼 흩어지는 카메라 연출을 위한 이벤트
        pDBController = CNtlCameraDragonBallController( FindController(CAMERA_CONTROL_DRAGONBALL) )
        if not pDBController:
            return

        pDBController.ChangeState(CNtlCameraDragonBallController.CAMERA_DB_STATE_SCATTER)
    elif pMsg.Id == g_EventCameraKnockDownMatrix:
        pKDMatrix = SNtlEventCameraKnockDownMatrix( pMsg.pData )
        pKDMatrixController = CNtlCameraKnockDownMatrixController( FindController(CAMERA_CONTROL_KNOCKDOWN_MATRIX) )

        if pKDMatrixController == None:
            pKDMatrixController = NTL_NEW CNtlCameraKnockDownMatrixController
            pKDMatrixController.SetActiveActor(CNtlSobActor( pKDMatrix.pActor ))
            pKDMatrixController.SetData(pKDMatrix.fLifeTime)
            AddController(pKDMatrixController)

            CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraFPS:  # 1인칭 카메라
        if FindController(CAMERA_CONTROL_FPS):
            return

        pData = SNtlEventCameraFPS(pMsg.pData)
        pCameraFPS = NTL_NEW CNtlCameraFPSController()
        pCameraFPS.SetActiveActor(GetNtlSLGlobal().GetSobAvatar())
        pCameraFPS.SetLookAtDir(pData.vCurrLookAt, pData.vTargetLookAt)
        AddController(pCameraFPS)

        CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraDTClear:
        bSuccess = RemoveController(CAMERA_CONTROL_DT)

        if bSuccess:
            CheckNormalControlPause()
    elif pMsg.Id == g_EventCameraBus:
        pEvent = SNtlEventCameraControlBus( pMsg.pData )

        pCameraBus = NTL_NEW CNtlCameraBusController()
        pCameraBus.SetActiveActor(pEvent.pActor)
        AddController(pCameraBus)

        CheckNormalControlPause()
    elif pMsg.Id == g_EventTLPlayCamera:
        pEvent = SNtlEventTLPlayCamera( pMsg.pData )

        if FindController(CAMERA_CONTROL_TURORIAL):
            return

        pTutorialCtrl = NTL_NEW CNtlCameraTutorialController
        pTutorialCtrl.SetActiveActor(GetNtlSLGlobal().GetSobAvatar())
        pTutorialCtrl.SetData( pEvent.uiCameraType, pEvent.uiTblIdx, pEvent.vTargetPos )
        AddController(pTutorialCtrl)

        CheckNormalControlPause()
    elif pMsg.Id == g_EventKeyboardMove:
        # Change the Yaw from the keyboard in the first person camera (scout) (by agebreak)
        pFPSController = FindController(CAMERA_CONTROL_FPS)
        if not pFPSController:
            return

        pFPSController.HandleEvents(pMsg)

    elif pMsg.Id == g_EventKeyboardMoveStop:
        pFPSController = FindController(CAMERA_CONTROL_FPS)
        if not pFPSController:
            return

        pFPSController.HandleEvents(pMsg)
    elif pMsg.Id == g_EventCameraObserver:
        pEvent = pMsg.pData
        pCameraController = FindController(CAMERA_CONTROL_OBSERVER)
        if not pCameraController:
            pCameraController = NTL_NEW CNtlCameraObserver()
            AddController(pCameraController)

        CheckNormalControlPause()

        pCameraController.SetIndex(pEvent.eType, pEvent.nIndex)

def SetActiveCamera(self, pCamera) -> None:
    m_pCamera = CNtlCamera( pCamera )

def SetActiveActor(self, pSobActor) -> None:
    m_pActor = CNtlSobActor( pSobActor )

    m_fPitch = CAMERA_DEFAULT_PITCH
    m_fYaw = 0.0
    m_fRoll = 0.0

    if m_pActor:
        vDir = m_pActor.GetDirection()
        m_fYaw = CNtlMath.LineToAngleY(vDir)

    if m_pThirdController:
        m_pThirdController.SetActiveActor(pSobActor)
    if m_pFreeController:
        m_pFreeController.SetActiveActor(pSobActor)

    pController: "CNtlCameraController" = None

    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        pController.SetActiveActor(pSobActor)

def ZoomInOut(self, fDelta) -> None:
    if m_pBaseController:
        m_pBaseController.ZoomInOut(fDelta)

    pController: "CNtlCameraController" = None

    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        if not pController.IsPause():
            pController.ZoomInOut(fDelta)


def MoveSmoothing(self, bEnable) -> None:
    if m_pBaseController:
        m_pBaseController.MoveSmoothing(bEnable)

    pController: "CNtlCameraController" = None

    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        pController.MoveSmoothing(bEnable)

def EnableUpdateData(self, bUpdateData) -> None:
    m_bUpdateData = bUpdateData

    if not m_bUpdateData:
        MoveSmoothing(False)

def UserCameraControlEnable(self, bEnable) -> None:
    if m_pBaseController:
        m_pBaseController.UserCameraControlEnable(bEnable)

    pController: "CNtlCameraController" = None

    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        pController.UserCameraControlEnable(bEnable)

#
# Folder가 없을시 Folder 생성을 위해서 항상 CreateDirectoty()를 호출을 한다.
# png로 저장 할 경우 Edge가 흰색으로 저장되고 저장시 시간이 조금 걸린다.
# (by HoDong 2006. 8. 5)
def SetCaptureScreenShot(self) -> None:
    if m_pCamera:
        CreateDirectory("./ScreenShot",None)
        systemTime: "SYSTEMTIME" = None
        GetLocalTime(systemTime)

        szBuffer = [None] * 256  # was RwChar[256]
        sprintf_s(szBuffer, "./ScreenShot/%d-%02d-%02d-%02d-%02d-%02d.bmp", systemTime.wYear, systemTime.wMonth, systemTime.wDay, systemTime.wHour, systemTime.wMinute, systemTime.wSecond)

        pCamera = m_pCamera.GetMainCamera()
        if pCamera:
            pRaster = RwCameraGetRaster(pCamera)
            API_PL_RasterSaveImage(pRaster, szBuffer)
            CNtlSLEventGenerator.ActionScreenShot(szBuffer)

def SetDist(self, fDist) -> None:
    if not CheckZoomPossible():
        return

    m_fDist = fDist

def SetPitch(self, fPitch) -> None:
    if not CheckRotatePossible():
        return

    m_fPitch = fPitch

    if m_fPitch < m_fMinPitch:
        m_fPitch = m_fMinPitch

    if m_fPitch > m_fMaxPitch:
        m_fPitch = m_fMaxPitch

def SetYaw(self, fYaw) -> None:
    if not CheckRotatePossible():
        return

    m_fYaw = fYaw

    # 카메라 각도는 0 ~ 360 을 사용한다.
    if m_fYaw >= 360.0:
        m_fYaw -= 360.0

    if m_fYaw < 0.0:
        m_fYaw += 360.0

def SetRoll(self, fRoll) -> None:
    m_fRoll = fRoll

def AddPitch(self, fDeltaPitch) -> None:
    if not CheckRotatePossible():
        pFPSController = FindController(CAMERA_CONTROL_FPS)
        if pFPSController:
            pFPSController.AddPitch(fDeltaPitch)

        return

    m_fPitch += fDeltaPitch

    if m_fPitch < m_fMinPitch:
        m_fPitch = m_fMinPitch

    if m_fPitch > m_fMaxPitch:
        m_fPitch = m_fMaxPitch

def AddYaw(self, fDeltaYaw) -> None:
    if not CheckRotatePossible():
        pFPSController = FindController(CAMERA_CONTROL_FPS)
        if pFPSController:
            pFPSController.AddYaw(fDeltaYaw)

        return

    m_fYaw += fDeltaYaw

    # 카메라 각도는 0 ~ 360 을 사용한다.
    if m_fYaw >= 360.0:
        m_fYaw -= 360.0

    if m_fYaw < 0.0:
        m_fYaw += 360.0

def Reset(self) -> None:
    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)
        pController.Exit()

        NTL_DELETE( pController )

    m_listController.clear()

    m_pBaseController = m_pThirdController
    SetActiveActor(None)
    ResetAttribute()

def ResetAttribute(self) -> None:
    m_fDist = CAMERA_DERAULT_DIST

    ResetRotate()

    m_vCamPos.x = 0.0
    m_vCamPos.y = 0.0
    m_vCamPos.z = 0.0

    m_vLookAt.x = 0.0
    m_vLookAt.y = 0.0
    m_vLookAt.z = 0.0

    m_vUp.x = 0.0
    m_vUp.y = -1.0
    m_vUp.z = 0.0

    m_vOffset.x = 0.0
    m_vOffset.y = 0.0
    m_vOffset.z = 0.0

    m_vLookAtOffset.x = 0.0
    m_vLookAtOffset.y = 0.0
    m_vLookAtOffset.z = 0.0

    m_bCollisionCheck = True

def ResetRotate(self) -> None:
    m_fPitch = CAMERA_DEFAULT_PITCH
    m_fYaw = 0.0
    m_fRoll = 0.0

    if m_pActor:
        vDir = m_pActor.GetDirection()
        m_fYaw = CNtlMath.LineToAngleY(vDir)

def ResetCamera(self) -> None:
    if m_pBaseController:
        m_pBaseController.ResetCamera()

    # 확장 camera control
    pController: "CNtlCameraController" = None
    it: "ListCameraController.iterator" = None
    for it in range(m_listController.begin(), m_listController.end()):
        pController = (*it)

        if pController:
            pController.ResetCamera()

    vCamPos = m_vCamPos + m_vOffset
    vLookAt = m_vLookAt + m_vLookAtOffset

    API_PL_CameraLookAt( m_pCamera.GetCamera(), vCamPos, vLookAt, m_vUp, m_fRoll )

    CNtlMath.MathRwV3dAssign( m_vOffset, 0.0, 0.0, 0.0 )
    CNtlMath.MathRwV3dAssign( m_vLookAtOffset, 0.0, 0.0, 0.0 )

def SetFov(self, fFov) -> None:
    NTL_ASSERT(m_pCamera, "CNtlGameCameraManager::SetFov => camera instance is invalid")
    m_pCamera.SetCalcFov(fFov)


def GetFov(self) -> "RwReal":
    return m_pCamera.GetFov()

def SetHeightRatioBonus(self, fBonus) -> None:
    m_fHeightRatioBonus = fBonus * 0.06
    CNtlCameraController.SetTargetHeightRatioBonus(m_fHeightRatioBonus)

def GetHeightRatioBonus(self) -> "float":
    return m_fHeightRatioBonus

def SetCameraPos(self, pPos) -> None:
    RwV3dAssignMacro(m_vCamPos, pPos)

def GetCameraPos(self) -> "RwV3d":
    return &m_vCamPos

def GetCameraDir(self) -> "RwV3d":
    pRwCamera = m_pCamera.GetCamera()

    pFrame = RwCameraGetFrame( pRwCamera )
    pMatrix = RwFrameGetMatrix( pFrame )

    return &pMatrix.at

def SetCollisionCheck(self, bCollisionCheck) -> None:
    m_bCollisionCheck = bCollisionCheck

def SetInterpCheck(self, bInterpCheck) -> None:
    m_bInterpCheck = bInterpCheck

def SetDTNodeAttach(self, bAttach) -> None:
    m_bDTNodeAttach = bAttach

def SetDTAttributeRestore(self, bRestore) -> None:
    m_bDTAttrRestore = bRestore

def AddDTSoftActorDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSoftActorDistNode(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()


def AddDTSoftActorDynamicLookAtDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSoftActorDynamicLookAtDistNode(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()

def AddDTSoftCurrentRotateX(self, fLastAngle, fInterTime, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSoftCurrentRotateX(fLastAngle, fInterTime, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()

def AddDTSoftCurrentRotateY(self, fLastAngle, fInterTime, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSoftCurrentRotateY(fLastAngle, fInterTime, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()


def AddDTSoftCurrentRotateZ(self, fLastAngle, fInterTime, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSoftCurrentRotateZ(fLastAngle, fInterTime, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()

def AddDTSoftCurrentFov(self, fLastFov, fInterTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSoftCurrentFov(fLastFov, fInterTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()

def AddDTSoftPauseNode(self, fLifeTime, bLoop, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSoftPauseNode(fLifeTime, bLoop, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()

def AddDTSplineSelfNode(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_OBSERVER) )
    if not pDTController:
        pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
        if pDTController == None:
            pDTController = NTL_NEW CNtlCameraDTController
            pDTController.SetAttributeRestore(m_bDTAttrRestore)
            AddController(pDTController)

    pDTController.AddSplineSelfNode(vPos, fAngleX, fAngleY, fAngleZ, pPropKey, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()

def AddDTSplineSelfNodeBeginActor(self, hSerialId, pPropKey, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddSplineSelfNodeBeginActorRef(hSerialId, pPropKey, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()


def AddDTSplineSelfNodeActor(self, hSerialId, pPropKey, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddSplineSelfNodeActorRef(hSerialId, pPropKey, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()


def AddDTSplineCurrentDynamicLookAtNode(self, hSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        pDTController = NTL_NEW CNtlCameraDTController
        pDTController.SetAttributeRestore(m_bDTAttrRestore)
        AddController(pDTController)

    pDTController.AddDTSplineCurrentDynamicLookAtNode(hSerialId, fHeightOffset, pPropKey, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()


def AddDTSplineActorPositionDynamicLookAtNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_OBSERVER) )
    if not pDTController:
        pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
        if pDTController == None:
            pDTController = NTL_NEW CNtlCameraDTController
            pDTController.SetAttributeRestore(m_bDTAttrRestore)
            AddController(pDTController)

    pDTController.AddDTSplineActorPositionDynamicLookAtNode(hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()

def AddDTSplineActorPositionDyncmicLookAtCenterNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_OBSERVER) )
    if not pDTController:
        pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
        if pDTController == None:
            pDTController = NTL_NEW CNtlCameraDTController
            pDTController.SetAttributeRestore(m_bDTAttrRestore)
            AddController(pDTController)


    pDTController.AddDTSplineActorPositionDynamicLookAtCenterNode(hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()


def AddDTSplinePositionDynamicLookAtNode(self, vStartPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, hCinematic=INVALID_CINEMATIC_ID*/) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_OBSERVER) )
    if not pDTController:
        pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
        if pDTController == None:
            pDTController = NTL_NEW CNtlCameraDTController
            pDTController.SetAttributeRestore(m_bDTAttrRestore)
            AddController(pDTController)

    pDTController.AddDTSplinePositionDynamicLookAtNode(vStartPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, m_bDTNodeAttach, hCinematic)

    CheckNormalControlPause()


def ClearLoopPauseNode(self) -> None:
    pDTController = CNtlCameraDTController( FindController(CAMERA_CONTROL_DT) )
    if pDTController == None:
        return

    pDTController.ClearLoopPauseNode()

def FinishLock(self) -> None:
    m_bFinishLock = True

def FinishUnLock(self) -> None:
    m_bFinishLock = False

def IsFinishLock(self) -> "RwBool":
    return m_bFinishLock

def FreeCameraMove(self, moveType, fSpeed) -> None:
    if m_pBaseController != m_pFreeController:
        return

    if fSpeed == 0.0:
        fSpeed = CNtlFreeCameraController.GetMoveSpeed()

    pFreeCamera = CNtlFreeCameraController(m_pBaseController)
    if pFreeCamera:
        pFreeCamera.Move(moveType, fSpeed)

def IsActiveFreeCamera(self) -> "RwBool":
    if m_pBaseController == m_pFreeController:
        return True

    return False

def FreeCameraMoveStop(self) -> None:
    if m_pBaseController != m_pFreeController:
        return

    pFreeCamera = CNtlFreeCameraController(m_pBaseController)
    if pFreeCamera:
        pFreeCamera.Stop()


def AddSinExplosionAlgorithm_XAxis(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None:
    pCameraExplosion = CNtlSobCameraExplosion( FindController( CAMERA_CONTROL_EXPLOSION ) )

    if pCameraExplosion:
        pCameraExplosion.AddSinExplosionAlgorithm_X( uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor )


def AddSinExplosionAlgorithm_YAxis(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None:
    pCameraExplosion = CNtlSobCameraExplosion( FindController( CAMERA_CONTROL_EXPLOSION ) )

    if pCameraExplosion:
        pCameraExplosion.AddSinExplosionAlgorithm_Y( uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor )


def AddSinExplosionAlgorithm_ZAxis(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None:
    pCameraExplosion = CNtlSobCameraExplosion( FindController( CAMERA_CONTROL_EXPLOSION ) )

    if pCameraExplosion:
        pCameraExplosion.AddSinExplosionAlgorithm_Z( uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor )

def FreeCameraGetMoveSpeed(self) -> "RwReal":
    return CNtlFreeCameraController.GetMoveSpeed()

def FreeCameraSetMoveSpeed(self, fSpeed) -> None:
    CNtlFreeCameraController.SetMoveSpeed(fSpeed)
