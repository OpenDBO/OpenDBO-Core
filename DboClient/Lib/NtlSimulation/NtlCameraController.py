# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlCameraController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlCameraController.cpp` (4154 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

# framework
from NtlCamera import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)

# simulation
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlDTNode import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from DboTLDefine import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSlLuaGlue import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)


RwMatrix CNtlCameraController.m_matTrans  # camera trans matrix
RwReal CNtlCameraController.m_fTargetHeightRatio = 0.7
float CNtlCameraController.m_fHeightRatioBonus = 0.0

def __init__(self):
    m_bPause = False
    m_bFinish = False
    m_byFlags = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def UpdateCameraTrans(self, pCamPos, pLookAt, fDistOffset) -> None:
    fDist = GetNtlGameCameraManager().GetDist()
    fPitch = GetNtlGameCameraManager().GetPitch()
    fYaw = GetNtlGameCameraManager().GetYaw()

    fDist += fDistOffset

    RwMatrixSetIdentity(m_matTrans)

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, fDist)
    RwMatrixTranslate (m_matTrans, vPos, rwCOMBINEREPLACE)  # Position
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vXAxisV3, fPitch, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vYAxisV3, fYaw, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixUpdate(m_matTrans)

    *pCamPos = *pLookAt - m_matTrans.pos

def GetActorOffset(self, pActor) -> "RwReal":
    if pActor:
        # Height ratio does not reflect when swimming

        fOffset: "RwReal" = None
        vPos = pActor.GetPosition()

        sHStuff: "SWorldHeightStuff" = None
        if Logic_IsSwimmingActor( pActor, vPos, sHStuff ):
            fOffset = pActor.GetSobProxy().GetPLEntityHeight()
        else:
            fOffset = pActor.GetSobProxy().GetPLEntityHeight() * m_fTargetHeightRatio

        if fOffset < 1.1:
            fOffset = 1.1

        fOffset += m_fHeightRatioBonus

        return fOffset
    else:
        return 0.

def SetVisibleAllObject(self, bVisible) -> None:
    GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_NPC_SHOP, SLCLASS_PLAYER, bVisible)
    GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_NPC_SHOP, SLCLASS_AVATAR, bVisible)
    GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_NPC_SHOP, SLCLASS_PET, bVisible)
    GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_NPC_SHOP, SLCLASS_VEHICLE, bVisible)
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_byUpdateFlags = CAMERA_NORAML_NONE
    m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_NONE
    m_fSmoothTime = 0.0
    m_bSmoothLookAtEnable = False
    m_fDesiredDist = 0.0
    m_pActor = None
    SetType(CAMERA_CONTROL_NORMAL)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def EnableRotate(self, bEnable) -> None:
    if bEnable:
        m_byUpdateFlags |= CAMERA_NORAML_ROTATE
    else:
        m_byUpdateFlags &= ~CAMERA_NORAML_ROTATE

def EnableZoomInOut(self, bEnable) -> None:
    if bEnable:
        m_byUpdateFlags |= CAMERA_NORAML_ZOOM_INOUT
    else:
        m_byUpdateFlags &= ~CAMERA_NORAML_ZOOM_INOUT

def EnableSmoothingLerp(self, bEnable) -> None:
    if bEnable:
        m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_LERP
    else:
        m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_NONE

def GetLookAt(self, pActor) -> "RwV3d":
    vLookAt: "RwV3d" = None
    if m_pActor:
        vLookAt = m_pActor.GetPosition()
        CNtlMath.MathRwV3dAssign(vLookAt, vLookAt.x, vLookAt.y + GetActorOffset(pActor), vLookAt.z)
    else:
        CNtlMath.MathRwV3dAssign(vLookAt, 0.0, 0.0, 0.0)

    return vLookAt

def UpdateSmoothLookAt(self, vLookAt, fElapsed, fSpeed) -> "RwBool":
    vPos = m_pActor.GetPosition()
    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vPos, m_vPrevActorPos)
    fDeltaDist = RwV3dLength(vSub)
    fSpeedDist = Logic_GetFrontRunSpeed(m_pActor) * fElapsed
    fMulDist = fDeltaDist/fSpeedDist

    vLookAt = GetLookAt(m_pActor)

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vLookAt, m_vSmoothLookAt)

    fLen = RwV3dLength(vDir)

    fAdjustElapsed = fElapsed*fSpeed

    if fAdjustElapsed < fLen:
        if fSpeed > 1.0 and fMulDist:
            fAdjustElapsed = fElapsed*fSpeed*fMulDist

        RwV3dNormalize(vDir, vDir)
        m_vSmoothLookAt.x += vDir.x*fAdjustElapsed
        m_vSmoothLookAt.y += vDir.y*fAdjustElapsed
        m_vSmoothLookAt.z += vDir.z*fAdjustElapsed

        RwV3dAssignMacro(vLookAt, m_vSmoothLookAt)

        return False

    return True

def UpdateZoomInOut(self, fElapsed) -> None:
    #위치 갱신
    fCurrDist = GetNtlGameCameraManager().GetDist()
    fDeltaDist = m_fDeltaDist * fElapsed * 4.0
    if fabs(m_fDesiredDist - fCurrDist) <= fabs(fDeltaDist):
        fCurrDist = m_fDesiredDist
        m_fDeltaDist = 0.
        EnableZoomInOut(False)
    else:
        fCurrDist += fDeltaDist

    GetNtlGameCameraManager().SetDist(fCurrDist)

def UpdateSmoothSmoothNone(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None:
    vLookAt = GetLookAt(m_pActor)

def UpdateSmoothLerp(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None:
    vPos: "RwV3d" = None
    if m_pActor:
        vPos = m_pActor.GetPosition()
    else:
        CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    vDir = vPos - m_vLerpPos
    fCurrLen = RwV3dLength(vDir)
    RwV3dNormalize(vDir, vDir)
    vDelta = vDir * m_fLerpSpeed * fElapsed

    if fCurrLen > NTL_EPSILON:
        # delta time 동안 이동 거리를 구한다.
        if fCurrLen - RwV3dLength(vDelta) <= NTL_EPSILON:
            EnableSmoothingLerp(False)
        elif fCurrLen > GetNtlGameCameraManager().GetMaxDist() * 1.2:  #/ 갑자기 범위가 멀리 벌어지는 경우를 대비한 방어코드 (텔레포트 할때 버그가 생기는 경우가 있다) by agebreak 2009.05.06)
            m_vLerpPos = vPos + (vDir * -1.0 * GetNtlGameCameraManager().GetMaxDist())
            EnableSmoothingLerp(False)
        else:
            m_vLerpPos += vDelta
    else:
        EnableSmoothingLerp(False)

    CNtlMath.MathRwV3dAssign(vLookAt, m_vLerpPos.x, m_vLerpPos.y + GetActorOffset(m_pActor), m_vLerpPos.z)

def UpdateSmoothFollowStart(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None:
    vLookAt = GetLookAt(m_pActor)

    fDist = GetNtlGameCameraManager().GetDist()
    pCamPos = GetNtlGameCameraManager().GetCameraPos()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, m_vSmoothLookAt, pCamPos)
    fCurrLen = RwV3dLength(vSub)

    if fCurrLen >= fDist * 2.0:
        m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_NONE
        m_fSmoothTime = 0.0
        m_bSmoothLookAtEnable = False
    else:
        m_fSmoothTime += fElapsed
        m_fSmoothDist = m_fSmoothTime
        if m_fSmoothTime >= 0.2:
            m_fSmoothTime = 0.0
            m_fSmoothDist = 0.1
            m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_FOLLOW_ADJUST

        fSpeed = Logic_GetFrontRunSpeed(m_pActor)
        fSpeed = fSpeed*0.4

        fDistOffset = m_fSmoothDist

        UpdateSmoothLookAt(vLookAt, fElapsed, fSpeed)

def UpdateSmoothFollowAdjust(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None:
    fSpeed = Logic_GetFrontRunSpeed(m_pActor)
    fSpeed = fSpeed*1.2

    if UpdateSmoothLookAt(vLookAt, fElapsed, fSpeed):
        vLookAt = GetLookAt(m_pActor)
        m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_FOLLOW

    fDistOffset = m_fSmoothDist

def UpdateSmoothSmoothFollow(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None:
    m_bSmoothLookAtEnable = False
    fDistOffset = m_fSmoothDist
    vLookAt = GetLookAt(m_pActor)

def UpdateSmoothSmoothStop(self, vCamPos, vLookAt, fDistOffset, fElapsed) -> None:
    m_fSmoothTime += fElapsed

    if m_bSmoothLookAtEnable:
        fSpeed = Logic_GetFrontRunSpeed(m_pActor)
        fSpeed = fSpeed*1.2

        if UpdateSmoothLookAt(vLookAt, fElapsed, fSpeed):
            vLookAt = GetLookAt(m_pActor)
            m_bSmoothLookAtEnable = False
    else:
        vLookAt = GetLookAt(m_pActor)

    if not m_bSmoothLookAtEnable and m_fSmoothTime >= 0.2:
        m_fSmoothDist = 0.0
        m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_NONE
    else:
        m_fSmoothDist = (0.1 - 0.1*m_fSmoothTime/0.2)

    fDistOffset = m_fSmoothDist

def Update(self, fElapsed) -> None:
    if m_byUpdateFlags & CAMERA_NORAML_ZOOM_INOUT:
        UpdateZoomInOut(fElapsed)

    fDistOffset = 0.0
    RwV3d vLookAt, vCamPos

    # 현재 camera position 과 actor position 사이 초당 10미터로 보간을 한다.
    if m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_LERP:
        UpdateSmoothLerp(vCamPos, vLookAt, fDistOffset, fElapsed)
    elif m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_FOLLOW_START:
        UpdateSmoothFollowStart(vCamPos, vLookAt, fDistOffset, fElapsed)
    elif m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_FOLLOW_ADJUST:
        UpdateSmoothFollowAdjust(vCamPos, vLookAt, fDistOffset, fElapsed)
    elif m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_FOLLOW:
        UpdateSmoothSmoothFollow(vCamPos, vLookAt, fDistOffset, fElapsed)
    elif m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_STOP:
        UpdateSmoothSmoothStop(vCamPos, vLookAt, fDistOffset, fElapsed)

    if m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_NONE:
        UpdateSmoothSmoothNone(vCamPos, vLookAt, fDistOffset, fElapsed)

    if m_pActor:
        m_vPrevActorPos = m_pActor.GetPosition()

    UpdateCameraTrans(vCamPos, vLookAt, fDistOffset)
    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

def UpdateData(self, bUpdate=True*/) -> None:
    if not bUpdate:
        EnableSmoothingLerp(False)
        return

    vPos = m_pActor.GetPosition()
    vLookAt: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vLookAt, vPos.x, vPos.y + GetActorOffset(m_pActor), vPos.z)

    pCamPos = GetNtlGameCameraManager().GetCameraPos()

    RwV3d vUpdatePos, vOffset
    UpdateCameraTrans(vUpdatePos, vLookAt)
    RwV3dSubMacro(vOffset, pCamPos, vUpdatePos)
    RwV3dAdd(m_vLerpPos, vOffset, vPos)
    m_fLerpSpeed = RwV3dLength(vOffset)*10.0
    fRunSpeed = Logic_GetFrontRunSpeed(m_pActor)*1.3
    if m_fLerpSpeed < fRunSpeed:
        m_fLerpSpeed = fRunSpeed

    EnableSmoothingLerp(True)

def ZoomInOut(self, fDelta) -> None:
    fDist = GetNtlGameCameraManager().GetDist()
    m_fDesiredDist = fDist + fDelta
    m_fDeltaDist = fDelta

    fMinDist = GetNtlGameCameraManager().GetMinDist()
    fMaxDist = GetNtlGameCameraManager().GetMaxDist()

    if m_fDesiredDist < fMinDist:
        m_fDesiredDist = fMinDist
    if m_fDesiredDist > fMaxDist:
        m_fDesiredDist = fMaxDist

    EnableZoomInOut(True)

def MoveSmoothing(self, bEnable) -> None:
    if bEnable:
        m_vSmoothLookAt = m_pActor.GetPosition()
        m_vSmoothLookAt.y += GetActorOffset(m_pActor)

        m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_FOLLOW_START
        m_fSmoothTime = 0.0
        m_fSmoothDist = 0.0
        m_bSmoothLookAtEnable = True
    else:
        if m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_FOLLOW_START or m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_FOLLOW_ADJUST or m_bySmoothingFlag == CAMERA_NORAML_SMOOTHING_FOLLOW:
            m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_STOP
            m_fSmoothTime = 0.0
        else:
            m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_NONE

def ResetCamera(self) -> None:
    m_bySmoothingFlag = CAMERA_NORAML_SMOOTHING_NONE

    fDistOffset = 0.0
    RwV3d vLookAt, vCamPos

    UpdateSmoothSmoothNone( vCamPos, vLookAt, fDistOffset, 0. )

    if m_pActor:
        m_vPrevActorPos = m_pActor.GetPosition()

    UpdateCameraTrans( vCamPos, vLookAt, fDistOffset )

    GetNtlGameCameraManager().SetLookAt( vLookAt )

    GetNtlGameCameraManager().SetCameraPos( vCamPos )

def SetActiveActor(self, pActor) -> None:
    m_pActor = CNtlSobActor( pActor )

def GetActiveActor(self) -> "CNtlSobActor":
    return m_pActor
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

RwReal CNtlCameraShakeController.m_fShakeFactor = CAMERA_SHAKE_FACTOR
RwReal CNtlCameraShakeController.m_fShakeMaxHeightFactor = CAMERA_SHAKE_MAX_HEIGHT_FACTOR

def __init__(self):
    m_fShakeElapsedTime = 0.0
    SetType(CAMERA_CONTROL_SHAKE)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    fDeltaShake = cos(m_fShakeElapsedTime * 110.)*(exp(-m_fShakeElapsedTime * 110./m_fShakeFactor))*m_fShakeMaxHeightFactor
    m_fShakeElapsedTime += fElapsed

    vOffset: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vOffset, 0.0, fDeltaShake, 0.0)

    GetNtlGameCameraManager().AddCameraOffset(vOffset)
    GetNtlGameCameraManager().AddCameraLookAtOffset(vOffset)

    if fabs(fDeltaShake) < NTL_EPSILON:
        Finish()

def SetShakeFactor(self, fWeightValue, fHeightValue) -> None:
    m_fShakeFactor = fWeightValue
    m_fShakeMaxHeightFactor = fHeightValue


def GetShakeFactor(self, fWeightValue, fHeightValue) -> None:
    fWeightValue = m_fShakeFactor
    fHeightValue = m_fShakeMaxHeightFactor

def ResetShakeFactor(self) -> None:
    m_fShakeFactor = CAMERA_SHAKE_FACTOR
    m_fShakeMaxHeightFactor = CAMERA_SHAKE_MAX_HEIGHT_FACTOR

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

CAMERA_DASH_START_WEIGHT_TIME = 0.2
CAMERA_DASH_LOOP_WEIGHT_SPEED = 1.2
CAMERA_DASH_LOOP_DIST_LIMIT = 0.5
CAMERA_DASH_END_TIME = 0.5
CAMERA_DASH_END_WEIGHT_SPEED = 3.0

def __init__(self):
    m_pActor = None
    m_fDashSpeed = NTL_DASH_SPEED
    SetType(CAMERA_CONTROL_DASH)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ResetData(self) -> None:
    m_byCameraDashState = CAMERA_DASH_STATE_START
    m_fTime = 0.0
    m_bArrival = False

    vDelta: "RwV3d" = None
    RwV3dSubMacro(vDelta, m_vDestPos, m_vStartPos)
    fLen = RwV3dLength(vDelta)
    fTotTime = fLen/m_fDashSpeed
    m_fStartTime = fTotTime*CAMERA_DASH_START_WEIGHT_TIME

def CalcCameraTrans(self, fSpeed, fLimitLen, fElapsed) -> None:
    RwV3d vCamPos, vDir, vDelta

    vPos = m_pActor.GetPosition()
    RwV3dSubMacro(vDir, vPos, m_vStartPos)
    RwV3dAssignMacro(vDelta, vDir)
    fCurrLen = RwV3dLength(vDelta)
    RwV3dNormalize(vDir, vDir)

    CNtlMath.MathRwV3dAssign(vDelta, fSpeed*vDir.x, fSpeed*vDir.y, fSpeed*vDir.z)

    if fCurrLen > fLimitLen:
        # delta time 동안 이동 거리를 구한다.
        if fCurrLen - RwV3dLength(vDelta) <= fLimitLen:
            CNtlMath.MathRwV3dAssign(m_vStartPos, vPos.x-fLimitLen*vDir.x, vPos.y-fLimitLen*vDir.y, vPos.z-fLimitLen*vDir.z)
            if not m_bArrival:
                m_bArrival = True
        else:
            CNtlMath.MathRwV3dAddMul(m_vStartPos, vDir, fSpeed)
    else:
        if not m_bArrival:
            m_bArrival = True

    vLookAt: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vLookAt, m_vStartPos.x, m_vStartPos.y + GetActorOffset(m_pActor), m_vStartPos.z)
    UpdateCameraTrans(vCamPos, vLookAt)

    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

def CalcCameraEndTrans(self, fElapsed) -> None:
    RwV3d vCamPos, vDir, vDelta
    vPos = m_pActor.GetPosition()

    RwV3dSubMacro(vDir, vPos, m_vStartPos)
    RwV3dAssignMacro(vDelta, vDir)
    fCurrLen = RwV3dLength(vDelta)
    RwV3dNormalize(vDir, vDir)

    fSpeed = fElapsed/CAMERA_DASH_END_TIME * fCurrLen * CAMERA_DASH_END_WEIGHT_SPEED

    CNtlMath.MathRwV3dAssign(vDelta, fSpeed*vDir.x, fSpeed*vDir.y, fSpeed*vDir.z)

    if fCurrLen > NTL_EPSILON:
        # delta time 동안 이동 거리를 구한다.
        if fCurrLen - RwV3dLength(vDelta) <= NTL_EPSILON:
            m_vStartPos = vPos
        else:
            CNtlMath.MathRwV3dAddMul(m_vStartPos, vDir, fSpeed)

    vLookAt: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vLookAt, m_vStartPos.x, m_vStartPos.y + GetActorOffset(m_pActor), m_vStartPos.z)
    UpdateCameraTrans(vCamPos, vLookAt)

    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

def UpdateStart(self, fElapsed) -> None:
    if m_fTime >= m_fStartTime:
        m_byCameraDashState = CAMERA_DASH_STATE_LOOP

def UpdateLoop(self, fElapsed) -> None:
    if m_bArrival:
        CalcCameraTrans(fElapsed*m_fDashSpeed, CAMERA_DASH_LOOP_DIST_LIMIT, fElapsed)
    else:
        CalcCameraTrans(fElapsed*m_fDashSpeed*CAMERA_DASH_LOOP_WEIGHT_SPEED, CAMERA_DASH_LOOP_DIST_LIMIT, fElapsed)

def UpdateEnd(self, fElapsed) -> None:
    if m_fTime > CAMERA_DASH_END_TIME:
        m_fTime = CAMERA_DASH_END_TIME
        Finish()

    CalcCameraEndTrans(fElapsed)

def Enter(self) -> None:
    GetNtlSobElapsedControlManager().Reset()

    m_vStartPos = m_pActor.GetPosition()

    ResetData()

def Exit(self) -> None:
    if m_byCameraDashState != CAMERA_DASH_STATE_END:
        m_byCameraDashState = CAMERA_DASH_STATE_END
        m_fTime = 0.0

def Update(self, fElapsed) -> None:
    m_fTime += fElapsed

    if m_byCameraDashState == CAMERA_DASH_STATE_START:
        UpdateStart(fElapsed)
    elif m_byCameraDashState == CAMERA_DASH_STATE_LOOP:
        UpdateLoop(fElapsed)
    else:
        UpdateEnd(fElapsed)

def UpdateData(self, bUpdate) -> None:
    ResetData()

def SetActiveActor(self, pActor) -> None:
    m_pActor = CNtlSobActor( pActor )


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

CAMERA_NPC_CONTROLLER_SEQ_CNT = 10
CAMERA_NPC_CONTROLLER_SEQ_TIME = 0.5

def __init__(self):
    SetType(CAMERA_CONTROL_NPC)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)

    m_eState = CAMERA_NPC_STATE_NONE
    m_pSeq = None
    m_hLookAtSerialId = INVALID_SERIAL_ID
    m_fTime = 0.0

    arrTime = [ 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, CAMERA_NPC_CONTROLLER_SEQ_TIME]
    arrDistZ = [ 0.3, 0.5, 0.7, 0.8, 0.85, 0.90, 0.93, 0.96, 0.98, 1.0]
    arrDistY = [ 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

    pSeq = None
    pTempSeq = None

    for i in range(0, CAMERA_NPC_CONTROLLER_SEQ_CNT):
        pTempSeq = NTL_NEW CNtl2DTimeSequence
        pTempSeq.SetTime(arrTime[i])
        pTempSeq.SetDistance(arrDistZ[i], arrDistY[i])

        if i == 0:
            m_pSeq = pTempSeq
            pSeq = pTempSeq
        else:
            pSeq.Add(pTempSeq)
            pSeq = pTempSeq

def __del__(self):
    pTempSeq: "CNtlTimeSequence" = None
    pSeq = m_pSeq
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq

    m_pSeq = None


    # highlight enable
    pSobObj = GetNtlSobManager().GetSobObject(m_hLookAtSerialId)
    if pSobObj:
        uiFlags = pSobObj.GetFlags()
        pSobObj.SetFlags(uiFlags & ~SLFLAG_NOT_ALPHA_CAMERA_COLLI)
        pSobObj.GetSobProxy().EnableHighlight(True)

def Enter(self) -> None:
    SetVisibleAllObject(False)

def Exit(self) -> None:
    SetVisibleAllObject(True)

    ChangeState(CAMERA_NPC_STATE_END)

def Update(self, fElapsed) -> None:
    if m_eState == CAMERA_NPC_STATE_START:
        UpdateStart(fElapsed)
    elif m_eState == CAMERA_NPC_STATE_LOOP:
        UpdateLoop(fElapsed)
    elif m_eState == CAMERA_NPC_STATE_END:
        UpdateEnd(fElapsed)

    # It is called every time for objects created during camera application. (Do not worry about duplication) Do not worry.
    SetVisibleAllObject(False)

def UpdateData(self, bUpdate) -> None:
    pass  # TODO(snake): port the rest of this

def SetActiveActor(self, pActor) -> None:
    if pActor == None:
        Finish()
        return

    uiFlags = pActor.GetFlags()
    (pActor).SetFlags(uiFlags | SLFLAG_NOT_ALPHA_CAMERA_COLLI)

    # highlight disable
    pActor.GetSobProxy().EnableHighlight(False)

    m_hLookAtSerialId = pActor.GetSerialID()

    vPos = pActor.GetPosition()
    vDir = pActor.GetDirection()
    RwV3dScale(m_vDir, vDir, -1.0)

    fActorHeight = pActor.GetSobProxy().GetPLEntityHeight()
    fActorDepth = pActor.GetSobProxy().GetPLEntityDepth()

    fWeightFactor = 3.0 + (fActorDepth + fActorHeight)/2.0
    fStartDist = fActorDepth / 2.0 + fWeightFactor

    m_vStartPos.x = vPos.x + vDir.x * fStartDist
    m_vStartPos.y = vPos.y + fActorHeight * 0.7
    m_vStartPos.z = vPos.z + vDir.z * fStartDist

    vLookAt: "RwV3d" = None
    vLookAt.x = vPos.x
    vLookAt.y = m_vStartPos.y
    vLookAt.z = vPos.z

    fRotY = CNtlMath.LineToAngleY(m_vDir)

    RwMatrixSetIdentity(m_matRot)
    RwMatrixRotate (m_matRot, CNtlPLGlobal.m_vYAxisV3, fRotY, rwCOMBINEPOSTCONCAT)

    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(m_vStartPos)

    ChangeState(CAMERA_NPC_STATE_START)

def UpdateStart(self, fElapsed) -> None:
    m_fTime += fElapsed
    fTime = m_fTime

    if fTime >= CAMERA_NPC_CONTROLLER_SEQ_TIME:
        fTime = CAMERA_NPC_CONTROLLER_SEQ_TIME
        ChangeState(CAMERA_NPC_STATE_LOOP)

    s2DDist = *(CNtl2DTimeSequence.S2DDist(m_pSeq.GetData(fTime)))

    RwV3d vOffset, vAdd
    CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, s2DDist.fX)

    RwV3dTransformPoint(vAdd, vOffset, m_matRot)

    vCamPos: "RwV3d" = None
    RwV3dAdd(vCamPos, m_vStartPos, vAdd)

    vLookAt: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vLookAt, vCamPos.x + m_vDir.x*10.0, vCamPos.y + m_vDir.y*10.0, vCamPos.z + m_vDir.z*10.0)

    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

    if m_eState == CAMERA_NPC_STATE_LOOP:
        pSobObj = GetNtlSobManager().GetSobObject(m_hLookAtSerialId)
        if pSobObj == None:
            Finish()
            return

        vPos = pSobObj.GetPosition()
        RwV3dSubMacro(m_vIdleOffsetPos, vPos, vCamPos)

def UpdateLoop(self, fElapsed) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_hLookAtSerialId)
    if pSobObj == None:
        Finish()
        return

    vPos = pSobObj.GetPosition()
    RwV3d vCamPos, vLookAt

    RwV3dSubMacro(vCamPos, vPos, m_vIdleOffsetPos)

    CNtlMath.MathRwV3dAssign(vLookAt, vCamPos.x + m_vDir.x*10.0, vCamPos.y + m_vDir.y*10.0, vCamPos.z + m_vDir.z*10.0)

    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

def UpdateEnd(self, fElapsed) -> None:
    m_fTime += fElapsed

    Finish()

def ChangeState(self, iState) -> None:
    if iState == CAMERA_NPC_STATE_START:
        m_fTime = 0.0
    elif iState == CAMERA_NPC_STATE_LOOP:
        m_fTime = 0.0
    elif iState == CAMERA_NPC_STATE_END:
        m_fTime = 0.0

    m_eState = iState

#////////////////////////////////////////////////////////////////////////
def __init__(self):
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)
    m_fTime = 0.0
    m_pActor = None
    RwMatrixSetIdentity(m_matDir)
    m_ActPos = ZeroAxis
def __del__(self):
    pass  # TODO(snake): port the rest of this


def CreateSequenceData(self, ppSeqPos, ppSeqTarget, pVecCamaraData) -> None:
    pSeqPos = None
    pTempSeqPos = None
    pSeqTarget = None
    pTempSeqTarget = None

    for i in range(0, pVecCamaraData.size()):
        pTempSeqPos = NTL_NEW CNtl3DTimeSequence
        pTempSeqPos.SetTime(pVecCamaraData.at(i).fTime)
        pTempSeqPos.SetData(pVecCamaraData.at(i).vPos)

        pTempSeqTarget = NTL_NEW CNtl3DTimeSequence
        pTempSeqTarget.SetTime(pVecCamaraData.at(i).fTime)
        pTempSeqTarget.SetData(pVecCamaraData.at(i).vTargetPos)

        if i == 0:
            *ppSeqPos = pSeqPos = pTempSeqPos
            *ppSeqTarget = pSeqTarget = pTempSeqTarget
        else:
            pSeqPos.Add(pTempSeqPos)
            pSeqPos = pTempSeqPos

            pSeqTarget.Add(pTempSeqTarget)
            pSeqTarget = pTempSeqTarget

def UpdateCameraTrans(self, pCamPos, pLookAt, fDistOffset=0.0*/) -> None:
    RwV3d vPos, vTarget

    RwV3dTransformPoint(vPos, pCamPos, m_matDir)
    RwV3dTransformPoint(vTarget, pLookAt, m_matDir)

    vPos += m_ActPos
    vTarget += m_ActPos

    GetNtlGameCameraManager().SetCameraPos(vPos)
    GetNtlGameCameraManager().SetLookAt(vTarget)

def AddCameraData(self, fTime, posX, posY, posZ, targetX, targetY, targetZ, pVecCameraData) -> None:
    data: "SCameraData" = None
    data.fTime = fTime
    data.vPos.x = posX
    data.vPos.y = posY
    data.vPos.z = posZ
    data.vTargetPos.x = targetX
    data.vTargetPos.y = targetY
    data.vTargetPos.z = targetZ

    pVecCameraData.push_back(data)

def SetActiveActor(self, pActor) -> None:
    m_pActor = CNtlSobActor(pActor)

    RwV3d vRight, vUp
    RwV3dCrossProduct(vRight, m_pActor.GetDirection(), YAxis)
    RwV3dCrossProduct(vUp, vRight, m_pActor.GetDirection())
    RwV3dNormalize(vRight, vRight)
    RwV3dNormalize(vUp, vUp)

    *RwMatrixGetAt(m_matDir) = m_pActor.GetDirection()
    *RwMatrixGetRight(m_matDir) = vRight
    *RwMatrixGetUp(m_matDir) = YAxis
    RwMatrixUpdate(m_matDir)
    m_ActPos = m_pActor.GetPosition()

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    SetType(CAMERA_CONTROL_DRAGONBALL)

    m_eState = CAMERA_DB_STATE_NONE
    m_pSeqPos = None
    m_pSeqTarget = None
    m_fOrgFov = 60.0

    AddCameraData(0.0, -7.402, 8.172, 24.871, -2.176, 6.381, 3.98, m_vecData)
    AddCameraData(1.1, -7.402, 8.172, 24.871, -2.176, 6.381, 3.98, m_vecData)
    AddCameraData(2.13,-7.402, 10.812,27.062, -2.176, 19.591, 6.003, m_vecData)
    AddCameraData(3.33, -7.402, 18.332, 31.755, -2.176, 27.136, 15.634, m_vecData)
    AddCameraData(5.00, -7.402, 31.249, 36.34, -2.176, 39.223, 22.991, m_vecData)
    AddCameraData(5.40, -13.216, 20.192, 77.251, -4.053, 34.289, 24.023, m_vecData)
    AddCameraData(5.46, -13.216, 20.192, 77.251, -4.053, 34.39, 24.023, m_vecData)
    AddCameraData(5.53, -13.216, 20.192, 77.251, -4.053, 34.19, 24.023, m_vecData)
    AddCameraData(5.60, -13.216, 20.192, 77.251, -4.053, 34.34, 24.023, m_vecData)
    AddCameraData(5.67, -13.216, 20.192, 77.251, -4.053, 34.29, 24.023, m_vecData)
    CreateSequenceData(m_pSeqPos, m_pSeqTarget, m_vecData)

    # Idle용 카메라
    m_DataIdle.fTime = 7.0
    m_DataIdle.vPos.x = -13.216
    m_DataIdle.vPos.y = 20.192
    m_DataIdle.vPos.z = 77.251
    m_DataIdle.vTargetPos.x = -4.053
    m_DataIdle.vTargetPos.y = 34.29
    m_DataIdle.vTargetPos.z = 24.023

    CreateScatterData()

def CreateScatterData(self) -> None:
    AddCameraData(0.0, -13.585, 6.0, 25.872, 0.0, 8.0, 0.0, m_vecScatterData)
    AddCameraData(0.3, -13.585, 6.0, 25.872, 0.0, 28.0, 0.0, m_vecScatterData)
    CreateSequenceData(m_pScatterSeqPos, m_pScatterSeqTarget, m_vecScatterData)

def __del__(self):
    pTempSeq: "CNtlTimeSequence" = None
    pSeq = m_pSeqPos
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq

    pSeq = m_pSeqTarget
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq

    pSeq = m_pScatterSeqPos
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq

    pSeq = m_pScatterSeqTarget
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq


    m_pSeqPos = None
    m_pSeqTarget = None
    m_pScatterSeqPos = None
    m_pScatterSeqTarget = None



def Enter(self) -> None:
    GetSceneManager().SetWorldPVSActivation(False)

def Exit(self) -> None:
    GetNtlGameCameraManager().SetFov(m_fOrgFov)
    GetSceneManager().SetWorldPVSActivation(True)

    ChangeState(CAMERA_DB_STATE_END)

def Update(self, fElapsed) -> None:
    m_fTime += fElapsed

    if m_eState == CAMERA_DB_STATE_START:
        UpdateStart(fElapsed)
    elif m_eState == CAMERA_DB_STATE_LOOP:
        UpdateLoop(fElapsed)
    elif m_eState == CAMERA_DB_STATE_SCATTER:
        UpdateScatter(fElapsed)
    elif m_eState == CAMERA_DB_STATE_END:
        UpdateEnd(fElapsed)

def SetActiveActor(self, pActor) -> None:
    if pActor == None:
        Finish()
        return

    m_fOrgFov = GetNtlGameCameraManager().GetFov()

    CNtlCameraFromArtData.SetActiveActor(pActor)

    # Idle Camera 위치 변환
    RwV3dTransformPoint(m_DataIdle.vPos, m_DataIdle.vPos, m_matDir)
    RwV3dTransformPoint(m_DataIdle.vTargetPos, m_DataIdle.vTargetPos, m_matDir)

    m_DataIdle.vPos += m_ActPos
    m_DataIdle.vTargetPos += m_ActPos

    ChangeState(CAMERA_DB_STATE_START)

def UpdateStart(self, fElapsed) -> None:
    if m_fTime >= m_DataIdle.fTime:
        ChangeState(CAMERA_DB_STATE_LOOP)
        return

    vPos = *m_pSeqPos.GetData(m_fTime)
    vTarget = *m_pSeqTarget.GetData(m_fTime)

    UpdateCameraTrans(vPos, vTarget)

def UpdateLoop(self, fElapsed) -> None:
    GetNtlGameCameraManager().SetLookAt(m_DataIdle.vTargetPos)
    GetNtlGameCameraManager().SetCameraPos(m_DataIdle.vPos)

def UpdateScatter(self, fElapsed) -> None:
    vPos = *m_pScatterSeqPos.GetData(m_fTime)
    vTarget = *m_pScatterSeqTarget.GetData(m_fTime)

    UpdateCameraTrans(vPos, vTarget)

def UpdateEnd(self, fElapsed) -> None:
    Finish()

def ChangeState(self, iState) -> None:
    if iState == CAMERA_DB_STATE_START:
        GetNtlGameCameraManager().SetFov(45.0)
        m_fTime = 0.0
    elif iState == CAMERA_DB_STATE_LOOP:
        m_fTime = 0.0
    elif iState == CAMERA_DB_STATE_SCATTER:  # 카메라 흩어지는 연출
        GetNtlGameCameraManager().SetFov(60.0)
        m_fTime = 0.0
    elif iState == CAMERA_DB_STATE_END:
        m_fTime = 0.0

    m_eState = iState

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_hCinematic = INVALID_CINEMATIC_ID


def __del__(self):
    pNode: "CNtlSobCameraNode" = None
    it: "ListChildNode.iterator" = None

    for it in range(m_listChildNode.begin(), m_listChildNode.end()):
        pNode = (*it)
        pNode.Exit()

        NTL_DELETE( pNode )

    m_listChildNode.clear()

    if m_hCinematic != INVALID_CINEMATIC_ID:
        CNtlPLEventGenerator.CinematicEcho(m_hCinematic)

        m_hCinematic = INVALID_CINEMATIC_ID

def Update(self, fElapsed) -> None:
    pNode: "CNtlSobCameraNode" = None
    it: "ListChildNode.iterator" = None

    while True:  # was: for(it = m_listChildNode.begin(); it != m_listChildNode.end();)  TODO(snake): figure out what this loop does
        pNode = (*it)
        pNode.Update(fElapsed)

        if pNode.IsFinish():
            pNode.Exit()

            NTL_DELETE( pNode )

            it = m_listChildNode.erase(it)
        else:
            it += 1

def Enter(self) -> None:
    it: "ListChildNode.iterator" = None

    for it in range(m_listChildNode.begin(), m_listChildNode.end()):
        (*it).Enter()

def IsFinish(self) -> "RwBool":
    if m_listChildNode.size() == 0:
        return True

    return False

def SetCinematicInstance(self, hCinematic) -> None:
    m_hCinematic = hCinematic

def AddChildNode(self, pChildNode) -> None:
    m_listChildNode.push_back(pChildNode)


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_fCurrTime = 0.0
    m_fLifeTime = 0.0
    m_fHeightOffset = 0.0

    m_bDynamicLookAt = False
    m_hLookAtSerialId = INVALID_SERIAL_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlSobCameraNode.Update(fElapsed)

    m_fCurrTime += fElapsed

    if m_bDynamicLookAt:
        pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hLookAtSerialId) )
        if pActor == None:
            return

        vLookAt = pActor.GetPosition()

        fCharHeight = pActor.GetSobProxy().GetPLEntityHeight()
        vLookAt.y += fCharHeight * m_fHeightOffset

        GetNtlGameCameraManager().SetLookAt(vLookAt)

def Enter(self) -> None:
    CNtlSobCameraNode.Enter()

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hLookAtSerialId) )
    if pActor == None:
        return

    vPos = pActor.GetPosition()
    vDir = pActor.GetDirection()

    fCurrAngleX = m_fAngleX
    fCurrAngleY = CNtlMath.LineToAngleY(vDir)
    fCurrAngleY += m_fAngleY

    pMat = RwMatrixCreate()

    RwMatrixSetIdentity(pMat)
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, fCurrAngleX, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, fCurrAngleY, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(pMat)

    vDir = pMat.at

    RwMatrixDestroy(pMat)

    fCharHeight = pActor.GetSobProxy().GetPLEntityHeight()
    vPos.y += fCharHeight * m_fHeightOffset

    vLookAt: "RwV3d" = None
    if m_bDynamicLookAt:
        vLookAt = vPos
    else:
        vLookAt = m_vLookAt

    vCamPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vCamPos, vPos.x+m_fDistance*vDir.x, vPos.y+m_fDistance*vDir.y, vPos.z+m_fDistance*vDir.z)

    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

def IsFinish(self) -> "RwBool":
    if not CNtlSobCameraNode.IsFinish():
        return False

    if m_fCurrTime >= m_fLifeTime:
        return True

    return False

def SetData(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt) -> None:
    m_fLifeTime = fLifeTime
    m_hLookAtSerialId = hSerialId
    m_fHeightOffset = fHeightOffset
    m_fAngleX = fAngleX
    m_fAngleY = fAngleY
    m_fDistance = fDistance
    m_vLookAt = vLookAt

def SetDynamicLookAtData(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime) -> None:
    m_fLifeTime = fLifeTime
    m_hLookAtSerialId = hSerialId
    m_fHeightOffset = fHeightOffset
    m_fAngleX = fAngleX
    m_fAngleY = fAngleY
    m_fDistance = fDistance

    m_bDynamicLookAt = True

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_byRotType = CAMERA_DT_AXIS_X_ROTATE

    m_fCurrTime = 0.0
    m_fInterTime = 0.0
    m_fLifeTime = 0.0

    m_fCurrAngleX = 0.0
    m_fCurrAngleY = 0.0
    m_fCurrAngleZ = 0.0

    m_fLastAngleX = 0.0
    m_fLastAngleY = 0.0
    m_fLastAngleZ = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlSobCameraNode.Update(fElapsed)

    m_fCurrTime += fElapsed

    if m_fCurrTime < m_fInterTime:
        if m_byRotType & CAMERA_DT_AXIS_X_ROTATE:
            m_fCurrAngleX += fElapsed*m_fIncAngleX
        if m_byRotType & CAMERA_DT_AXIS_Y_ROTATE:
            m_fCurrAngleY += fElapsed*m_fIncAngleY
        if m_byRotType & CAMERA_DT_AXIS_Z_ROTATE:
            m_fCurrAngleZ += fElapsed*m_fIncAngleZ
            GetNtlGameCameraManager().SetRoll(m_fCurrAngleZ)
    else:
        if m_byRotType & CAMERA_DT_AXIS_X_ROTATE:
            m_fCurrAngleX = m_fLastAngleX
        if m_byRotType & CAMERA_DT_AXIS_Y_ROTATE:
            m_fCurrAngleY = m_fLastAngleY
        if m_byRotType & CAMERA_DT_AXIS_Z_ROTATE:
            GetNtlGameCameraManager().SetRoll(m_fLastAngleZ)

    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, m_fCurrAngleX, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_fCurrAngleY, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate(pMat)

    vDir = pMat.at

    RwMatrixDestroy(pMat)

    pCamPos = GetNtlGameCameraManager().GetCameraPos()

    vLookAt: "RwV3d" = None

    CNtlMath.MathRwV3dAssign(vLookAt, pCamPos.x+vDir.x*10.0, pCamPos.y+vDir.y*10.0, pCamPos.z+vDir.z*10.0)

    GetNtlGameCameraManager().SetLookAt(vLookAt)

def Enter(self) -> None:
    CNtlSobCameraNode.Enter()

    if m_fLifeTime <= 0.0:
        return

    vDir: "RwV3d" = None
    RwV3dAssignMacro(vDir, GetNtlGameCameraManager().GetCameraDir())

    m_fCurrAngleX = CNtlMath.LineToAngleX(vDir)
    m_fCurrAngleY = CNtlMath.LineToAngleY(vDir)
    m_fCurrAngleZ = GetNtlGameCameraManager().GetRoll()

    if m_byRotType & CAMERA_DT_AXIS_X_ROTATE:
        m_fIncAngleX = (m_fLastAngleX - m_fCurrAngleX)/m_fInterTime

    if m_byRotType & CAMERA_DT_AXIS_Y_ROTATE:
        m_fIncAngleY = (m_fLastAngleY - m_fCurrAngleY)/m_fInterTime

    if m_byRotType & CAMERA_DT_AXIS_Z_ROTATE:
        m_fIncAngleZ = (m_fLastAngleZ - m_fCurrAngleZ)/m_fInterTime

def Exit(self) -> None:
    CNtlSobCameraNode.Exit()

    fLastAngleX = m_fCurrAngleX
    fLastAngleY = m_fCurrAngleY
    fLastAngleZ = m_fCurrAngleZ

    if m_byRotType & CAMERA_DT_AXIS_X_ROTATE:
        fLastAngleX = m_fLastAngleX
    if m_byRotType & CAMERA_DT_AXIS_Y_ROTATE:
        fLastAngleY = m_fLastAngleY
    if m_byRotType & CAMERA_DT_AXIS_Z_ROTATE:
        fLastAngleZ = m_fLastAngleZ

    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)

    RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, fLastAngleX, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, fLastAngleY, rwCOMBINEPOSTCONCAT)

    RwMatrixUpdate(pMat)

    vDir = pMat.at

    RwMatrixDestroy(pMat)

    pCamPos = GetNtlGameCameraManager().GetCameraPos()

    vLookAt: "RwV3d" = None

    CNtlMath.MathRwV3dAssign(vLookAt, pCamPos.x+vDir.x*10.0, pCamPos.y+vDir.y*10.0, pCamPos.z+vDir.z*10.0)

    GetNtlGameCameraManager().SetLookAt(vLookAt)

def IsFinish(self) -> "RwBool":
    if not CNtlSobCameraNode.IsFinish():
        return False

    if m_fCurrTime >= m_fLifeTime:
        return True

    return False

def SetAxisXData(self, fLastAngleX, fInterTime, fLifeTime) -> None:
    m_byRotType = CAMERA_DT_AXIS_X_ROTATE
    m_fLastAngleX = fLastAngleX
    m_fInterTime = fInterTime
    m_fLifeTime = fLifeTime

    NTL_ASSERT(m_fInterTime > 0.0, "CNtlSobCameraRotate::SetAxisXData")

def SetAxisYData(self, fLastAngleY, fInterTime, fLifeTime) -> None:
    m_byRotType = CAMERA_DT_AXIS_Y_ROTATE
    m_fLastAngleY = fLastAngleY
    m_fInterTime = fInterTime
    m_fLifeTime = fLifeTime

    NTL_ASSERT(m_fInterTime > 0.0, "CNtlSobCameraRotate::SetAxisYData")

def SetAxisZData(self, fLastAngleZ, fInterTime, fLifeTime) -> None:
    m_byRotType = CAMERA_DT_AXIS_Z_ROTATE
    m_fLastAngleZ = fLastAngleZ
    m_fInterTime = fInterTime
    m_fLifeTime = fLifeTime

    NTL_ASSERT(m_fInterTime > 0.0, "CNtlSobCameraRotate::SetAxisZData")

def SetAxisXYZData(self, fLastAngleX, fLastAngleY, fLastAngleZ, fInterTime, fLifeTime) -> None:
    m_byRotType = CAMERA_DT_AXIS_X_ROTATE | CAMERA_DT_AXIS_Y_ROTATE | CAMERA_DT_AXIS_Z_ROTATE
    m_fLastAngleX = fLastAngleX
    m_fLastAngleY = fLastAngleY
    m_fLastAngleZ = fLastAngleZ
    m_fInterTime = fInterTime
    m_fLifeTime = fLifeTime

    NTL_ASSERT(m_fInterTime > 0.0, "CNtlSobCameraRotate::SetAxisXYZData")

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_fCurrTime = 0.0
    m_fInterTime = 0.0

    m_fCurrFov = 0.0
    m_fIncFov = 0.0
    m_fLastFov = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlSobCameraNode.Update(fElapsed)

    m_fCurrTime += fElapsed

    m_fCurrFov += fElapsed*m_fIncFov

    GetNtlGameCameraManager().SetFov(m_fCurrFov)

def Enter(self) -> None:
    m_fCurrFov = GetNtlGameCameraManager().GetFov()

    m_fIncFov = (m_fLastFov - m_fCurrFov)/m_fInterTime

    CNtlSobCameraNode.Enter()

def Exit(self) -> None:
    CNtlSobCameraNode.Exit()

def IsFinish(self) -> "RwBool":
    if not CNtlSobCameraNode.IsFinish():
        return False

    if m_fCurrTime >= m_fInterTime:
        return True

    return False

def SetFovData(self, fLastFov, fInterTime) -> None:
    m_fLastFov = fLastFov
    m_fInterTime = fInterTime

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_fCurrTime = 0.0
    m_fLifeTime = 0.0

    m_bLoop = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    CNtlSobCameraNode.Update(fElapsed)

    m_fCurrTime += fElapsed

def IsFinish(self) -> "RwBool":
    if not CNtlSobCameraNode.IsFinish():
        return False

    if m_bLoop:
        return False

    if m_fCurrTime >= m_fLifeTime:
        return True

    return False

def SetData(self, fLifeTime, bLoop=False*/) -> None:
    m_fLifeTime = fLifeTime
    m_bLoop = bLoop

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pDTNode = None
    m_pDTProp = None
    m_fCurrTime = 0.0
    m_fLifeTime = 0.0

    m_eMode = DT_SPLINE_POS_CAMERA_LOOKAT_ACTOR
    m_sLookAtActor.hLookAtSerialId = INVALID_SERIAL_ID
    m_sLookAtActor.fLookAtHeightOffset = 0.0

def __del__(self):
    NTL_DELETE( m_pDTNode )

def UpdateLookAtActorMode(self, fElapsed) -> None:
    if m_eMode == DT_SPLINE_POS_ACTOR_LOOKAT_TWO_ACTOR:
        if m_sLookAtActor.hLookAtSerialId != INVALID_SERIAL_ID:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hPosSerialId) )
            if pActor == None:
                return

            pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sLookAtActor.hLookAtSerialId) )
            if pTarActor == None:
                return

            vLookAt = pActor.GetPosition()
            vTarLookAt = pTarActor.GetPosition()

            vLookAt.x = ( vLookAt.x + vTarLookAt.x ) / 2.0
            vLookAt.y = ( vLookAt.y + vTarLookAt.y ) / 2.0
            vLookAt.z = ( vLookAt.z + vTarLookAt.z ) / 2.0

            fCharHeight = pActor.GetSobProxy().GetPLEntityHeight()
            vLookAt.y += fCharHeight * m_sLookAtActor.fLookAtHeightOffset

            GetNtlGameCameraManager().SetLookAt(vLookAt)
    else:
        if m_sLookAtActor.hLookAtSerialId != INVALID_SERIAL_ID:
            pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sLookAtActor.hLookAtSerialId) )
            if pActor == None:
                return

            vLookAt = pActor.GetPosition()

            fCharHeight = pActor.GetSobProxy().GetPLEntityHeight()
            vLookAt.y += fCharHeight * m_sLookAtActor.fLookAtHeightOffset

            GetNtlGameCameraManager().SetLookAt(vLookAt)

def Update(self, fElapsed) -> None:
    m_fCurrTime += fElapsed

    if m_pDTNode == None:
        return

    if m_pDTNode:
        m_pDTNode.Update(fElapsed)

    if m_eMode == DT_SPLINE_POS_CAMERA_LOOKAT_ACTOR or m_eMode == DT_SPLINE_POS_ACTOR_LOOKAT_ACTOR or m_eMode == DT_SPLINE_POS_LOOKAT_ACTOR or m_eMode == DT_SPLINE_POS_ACTOR_LOOKAT_TWO_ACTOR:
        UpdateLookAtActorMode(fElapsed)

def EnterPosCameraLookAtActorMode(self) -> None:
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sLookAtActor.hLookAtSerialId) )
    if pActor == None:
        return

    vStartPos: "RwV3d" = None
    RwV3dAssignMacro(vStartPos, GetNtlGameCameraManager().GetCameraPos())

    vActorPos = pActor.GetPosition()
    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vActorPos, vStartPos)
    RwV3dNormalize(vSub, vSub)

    pDTSplineNode = NTL_NEW CNtlDTSplineNode
    pDTSplineNode.SetData(m_pDTProp, self, vActorPos, vSub)
    m_pDTNode = pDTSplineNode

def EnterPosActorLookAtActorMode(self) -> None:
    pPosActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hPosSerialId) )
    if pPosActor == None:
        return

    pLookAtActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sLookAtActor.hLookAtSerialId) )
    if pLookAtActor == None:
        return

    vStartPos = pPosActor.GetPosition()
    vDir = pPosActor.GetDirection()
    m_fAngleY = CNtlMath.LineToAngleY(vDir)

    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)

    RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, m_fAngleX, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_fAngleY, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vZAxisV3, m_fAngleZ, rwCOMBINEPOSTCONCAT)  # Roll
    RwMatrixUpdate(pMat)

    vLookAtPos: "RwV3d" = None
    vLookAtPos.x = vStartPos.x + pMat.at.x*100.0
    vLookAtPos.y = vStartPos.y + pMat.at.y*100.0
    vLookAtPos.z = vStartPos.z + pMat.at.z*100.0

    pDTSplineNode = NTL_NEW CNtlDTSplineNode
    pDTSplineNode.SetData(m_pDTProp, self, vStartPos, vStartPos, vLookAtPos, DIRECT_LOOKAT_SELF_YAXIS)

    RwMatrixDestroy(pMat)

    m_pDTNode = pDTSplineNode

def EnterPosActorLookAtTwoActorMode(self) -> None:
    pPosActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hPosSerialId) )
    if pPosActor == None:
        return

    pLookAtActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sLookAtActor.hLookAtSerialId) )
    if pLookAtActor == None:
        return

    vStartPos = pPosActor.GetPosition()
    vDir = pPosActor.GetDirection()
    m_fAngleY = CNtlMath.LineToAngleY(vDir)

    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)

    RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, m_fAngleX, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_fAngleY, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vZAxisV3, m_fAngleZ, rwCOMBINEPOSTCONCAT)  # Roll
    RwMatrixUpdate(pMat)

    vLookAtPos: "RwV3d" = None
    vLookAtPos.x = vStartPos.x + pMat.at.x*100.0
    vLookAtPos.y = vStartPos.y + pMat.at.y*100.0
    vLookAtPos.z = vStartPos.z + pMat.at.z*100.0

    pDTSplineNode = NTL_NEW CNtlDTSplineNode
    pDTSplineNode.SetData(m_pDTProp, self, vStartPos, vStartPos, vLookAtPos, DIRECT_LOOKAT_SELF_YAXIS)

    RwMatrixDestroy(pMat)

    m_pDTNode = pDTSplineNode


def EnterPosLookAtActorMode(self) -> None:
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sLookAtActor.hLookAtSerialId) )
    if pActor == None:
        return

    vStartPos: "RwV3d" = None
    RwV3dAssignMacro(vStartPos, m_vStartPos)

    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)

    RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, m_fAngleX, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_fAngleY, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vZAxisV3, m_fAngleZ, rwCOMBINEPOSTCONCAT)  # Roll
    RwMatrixUpdate(pMat)

    vLookAtPos: "RwV3d" = None
    vLookAtPos.x = m_vStartPos.x + pMat.at.x*100.0
    vLookAtPos.y = m_vStartPos.y + pMat.at.y*100.0
    vLookAtPos.z = m_vStartPos.z + pMat.at.z*100.0

    pDTSplineNode = NTL_NEW CNtlDTSplineNode
    pDTSplineNode.SetData(m_pDTProp, self, vStartPos, vStartPos, vLookAtPos, DIRECT_LOOKAT_SELF_YAXIS)

    RwMatrixDestroy(pMat)

    m_pDTNode = pDTSplineNode

def EnterSelfMode(self) -> None:
    pDTSplineNode = NTL_NEW CNtlDTSplineNode
    if m_fAngleX == 0.0 and m_fAngleY == 0.0 and m_fAngleZ == 0.0:
        pDTSplineNode.SetData(m_pDTProp, self, m_vStartPos, m_vStartPos, m_vStartPos, DIRECT_LOOKAT_SELF)
    else:
        pMat = RwMatrixCreate()
        RwMatrixSetIdentity(pMat)

        RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, m_fAngleX, rwCOMBINEPOSTCONCAT)  # Pitch
        RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_fAngleY, rwCOMBINEPOSTCONCAT)  # Yaw
        RwMatrixRotate (pMat, CNtlPLGlobal.m_vZAxisV3, m_fAngleZ, rwCOMBINEPOSTCONCAT)  # Yaw
        RwMatrixUpdate(pMat)

        vLookAtPos: "RwV3d" = None
        vLookAtPos.x = m_vStartPos.x + pMat.at.x*100.0
        vLookAtPos.y = m_vStartPos.y + pMat.at.y*100.0
        vLookAtPos.z = m_vStartPos.z + pMat.at.z*100.0

        if m_fAngleX == 0.0 and m_fAngleZ == 0.0:
            pDTSplineNode.SetData(m_pDTProp, self, m_vStartPos, m_vStartPos, vLookAtPos, DIRECT_LOOKAT_SELF_YAXIS)
        else:
            pDTSplineNode.SetData(m_pDTProp, self, m_vStartPos, m_vStartPos, vLookAtPos, DIRECT_LOOKAT_SELF_ALLAXIS)

        RwMatrixDestroy(pMat)

    m_pDTNode = pDTSplineNode

def EnterSelfModeActorRef(self) -> None:
    m_pDTNode = None

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_sLookAtActor.hLookAtSerialId) )

    if pActor:
        m_vStartPos = pActor.GetPosition()
        vDir = pActor.GetDirection()
        m_fAngleY = CNtlMath.LineToAngleY(vDir)

    pDTSplineNode = NTL_NEW CNtlDTSplineNode

    pMat = RwMatrixCreate()
    RwMatrixSetIdentity(pMat)

    RwMatrixRotate (pMat, CNtlPLGlobal.m_vXAxisV3, m_fAngleX, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vYAxisV3, m_fAngleY, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixRotate (pMat, CNtlPLGlobal.m_vZAxisV3, m_fAngleZ, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixUpdate(pMat)

    vLookAtPos: "RwV3d" = None
    vLookAtPos.x = m_vStartPos.x + pMat.at.x*100.0
    vLookAtPos.y = m_vStartPos.y + pMat.at.y*100.0
    vLookAtPos.z = m_vStartPos.z + pMat.at.z*100.0

    pDTSplineNode.SetData(m_pDTProp, self, m_vStartPos, m_vStartPos, vLookAtPos, DIRECT_LOOKAT_SELF_YAXIS)

    RwMatrixDestroy(pMat)

    m_pDTNode = pDTSplineNode


def Enter(self) -> None:
    m_pDTProp = API_GetDTContainter().Find(m_strPropKey.c_str())
    if m_pDTProp == None:
        DBO_WARNING_MESSAGE("Could not find prop key: " << m_strPropKey.c_str())
        return

    if m_eMode == DT_SPLINE_POS_CAMERA_LOOKAT_ACTOR:
        EnterPosCameraLookAtActorMode()
    elif m_eMode == DT_SPLINE_POS_ACTOR_LOOKAT_ACTOR:
        EnterPosActorLookAtActorMode()
    elif m_eMode == DT_SPLINE_POS_ACTOR_LOOKAT_TWO_ACTOR:
        EnterPosActorLookAtTwoActorMode()
    elif m_eMode == DT_SPLINE_POS_LOOKAT_ACTOR:
        EnterPosLookAtActorMode()
    elif m_eMode == DT_SPLINE_SELF:
        EnterSelfMode()
    elif m_eMode == DT_SPLINE_ACTOR_REF:
        EnterSelfModeActorRef()

def IsFinish(self) -> "RwBool":
    if not CNtlSobCameraNode.IsFinish():
        return False

    if m_pDTNode == None:
        return True

    if m_fCurrTime < m_fLifeTime:
        return False

    return m_pDTNode.IsFinish()

def SetPosition(self, pPos) -> None:
    CNtlSob.SetPosition(pPos)

    GetNtlGameCameraManager().SetCameraPos(pPos)

def SetDirection(self, pDir) -> None:
    CNtlSob.SetDirection(pDir)

    vPos = CNtlSob.GetPosition()

    CNtlMath.MathRwV3dAddMul(vPos, pDir, 1000.0)

    GetNtlGameCameraManager().SetLookAt(vPos)


def SetDataPosCameraLookAtActor(self, hSerialId, fHeightOffset, pPropKey, fLifeTime) -> None:
    m_eMode = DT_SPLINE_POS_CAMERA_LOOKAT_ACTOR
    m_strPropKey = pPropKey
    m_sLookAtActor.hLookAtSerialId = hSerialId
    m_sLookAtActor.fLookAtHeightOffset = fHeightOffset
    m_fLifeTime = fLifeTime

def SetDataPosActorLookAtActor(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime) -> None:
    m_eMode = DT_SPLINE_POS_ACTOR_LOOKAT_ACTOR
    m_strPropKey = pPropKey
    m_hPosSerialId = hPosSerialId
    m_sLookAtActor.hLookAtSerialId = hLookAtSerialId
    m_sLookAtActor.fLookAtHeightOffset = fHeightOffset
    m_fLifeTime = fLifeTime

    m_fAngleX = 0.0
    m_fAngleY = 0.0
    m_fAngleZ = 0.0

def SetDataPosActorLookAtTwoActor(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime) -> None:
    m_eMode = DT_SPLINE_POS_ACTOR_LOOKAT_TWO_ACTOR
    m_strPropKey = pPropKey
    m_hPosSerialId = hPosSerialId
    m_sLookAtActor.hLookAtSerialId = hLookAtSerialId
    m_sLookAtActor.fLookAtHeightOffset = fHeightOffset
    m_fLifeTime = fLifeTime

    m_fAngleX = 0.0
    m_fAngleY = 0.0
    m_fAngleZ = 0.0


def SetDataPosLookAtActor(self, vPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime) -> None:
    m_eMode = DT_SPLINE_POS_LOOKAT_ACTOR
    m_strPropKey = pPropKey
    m_vStartPos = vPos
    m_sLookAtActor.hLookAtSerialId = hLookAtSerialId
    m_sLookAtActor.fLookAtHeightOffset = fHeightOffset
    m_fLifeTime = fLifeTime

    m_fAngleX = 0.0
    m_fAngleY = fAngleY
    m_fAngleZ = 0.0

def SetDataSelf(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, fLifeTime) -> None:
    m_eMode = DT_SPLINE_SELF
    m_strPropKey = pPropKey
    m_vStartPos = vPos
    m_fAngleX = fAngleX
    m_fAngleY = fAngleY
    m_fAngleZ = fAngleZ
    m_fLifeTime = fLifeTime

def SetDataSelfBeginActorRef(self, hSerialId, pPropKey, fLifeTime) -> None:
    m_eMode = DT_SPLINE_SELF
    m_strPropKey = pPropKey
    m_sLookAtActor.hLookAtSerialId = hSerialId
    m_fAngleX = 0.0
    m_fAngleY = 0.0
    m_fAngleZ = 0.0
    m_fLifeTime = fLifeTime

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hSerialId) )
    if pActor:
        m_vStartPos = pActor.GetPosition()
        vDir = pActor.GetDirection()
        m_fAngleY = CNtlMath.LineToAngleY(vDir)

def SetDataSelfActorRef(self, hSerialId, pPropKey, fLifeTime) -> None:
    m_eMode = DT_SPLINE_ACTOR_REF
    m_strPropKey = pPropKey
    m_sLookAtActor.hLookAtSerialId = hSerialId
    m_fAngleX = 0.0
    m_fAngleY = 0.0
    m_fAngleZ = 0.0
    m_fLifeTime = fLifeTime

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hSerialId) )
    if pActor:
        m_vStartPos = pActor.GetPosition()
        vDir = pActor.GetDirection()
        m_fAngleY = CNtlMath.LineToAngleY(vDir)


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    SetType(CAMERA_CONTROL_DT)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE | NTL_CAMERA_CONTROL_NOT_ROTATE)

    m_fCurrFov = GetNtlGameCameraManager().GetFov()
    m_bAttributeRestore = True

def __del__(self):
    pNode: "CNtlSobCameraNode" = None

    it: "ListNode.iterator" = None
    for it in range(m_listNode.begin(), m_listNode.end()):
        pNode = (*it)

        NTL_DELETE( pNode )
    m_listNode.clear()

    if m_bAttributeRestore:
        GetNtlGameCameraManager().SetRoll(0.0)
        GetNtlGameCameraManager().SetFov(m_fCurrFov)


def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this

def Exit(self) -> None:
    Finish()

def Update(self, fElapsed) -> None:
    if m_listNode.size() == 0:
        if not GetNtlGameCameraManager().IsFinishLock():
            Finish()

        return

    it = m_listNode.begin()
    pNode = (*it)

    pNode.Update(fElapsed)

    if pNode.IsFinish():
        pNode.Exit()

        NTL_DELETE( pNode )

        m_listNode.erase(it)

        if m_listNode.size() == 0:
            if not GetNtlGameCameraManager().IsFinishLock():
                Finish()
        else:
            it = m_listNode.begin()
            pNode = (*it)
            pNode.Enter()

def UpdateData(self, bUpdate=True*/) -> None:
    pass  # TODO(snake): port the rest of this

def SetActiveActor(self, pActor) -> None:
    pass  # TODO(snake): port the rest of this

def AddListNode(self, pNode, AttachNode) -> None:
    if m_listNode.size() == 0:
        pNode.Enter()
        m_listNode.push_back(pNode)
    else:
        if AttachNode:
            it = m_listNode.rbegin()
            pParentNode = (*it)
            if m_listNode.size() == 1:
                pNode.Enter()

            pParentNode.AddChildNode(pNode)
        else:
            m_listNode.push_back(pNode)

def SetAttributeRestore(self, bRestore) -> None:
    m_bAttributeRestore = bRestore

def AddDTSoftActorDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, bAttachNode, hCinematic) -> None:
    pSobActorDistNode = NTL_NEW CNtlSobCameraActorDist
    pSobActorDistNode.SetCinematicInstance(hCinematic)
    pSobActorDistNode.SetData(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt)

    AddListNode(pSobActorDistNode, bAttachNode)

def AddDTSoftActorDynamicLookAtDistNode(self, hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, bAttachNode, hCinematic) -> None:
    pSobActorDistNode = NTL_NEW CNtlSobCameraActorDist
    pSobActorDistNode.SetCinematicInstance(hCinematic)
    pSobActorDistNode.SetDynamicLookAtData(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime)

    AddListNode(pSobActorDistNode, bAttachNode)

def AddDTSoftCurrentRotateX(self, fLastAngle, fInterTime, fLifeTime, bAttachNode, hCinematic) -> None:
    pSobRotateNode = NTL_NEW CNtlSobCameraRotate
    pSobRotateNode.SetCinematicInstance(hCinematic)
    pSobRotateNode.SetAxisXData(fLastAngle, fInterTime, fLifeTime)

    AddListNode(pSobRotateNode, bAttachNode)

def AddDTSoftCurrentRotateY(self, fLastAngle, fInterTime, fLifeTime, bAttachNode, hCinematic) -> None:
    pSobRotateNode = NTL_NEW CNtlSobCameraRotate
    pSobRotateNode.SetCinematicInstance(hCinematic)
    pSobRotateNode.SetAxisYData(fLastAngle, fInterTime, fLifeTime)

    AddListNode(pSobRotateNode, bAttachNode)

def AddDTSoftCurrentRotateZ(self, fLastAngle, fInterTime, fLifeTime, bAttachNode, hCinematic) -> None:
    pSobRotateNode = NTL_NEW CNtlSobCameraRotate
    pSobRotateNode.SetCinematicInstance(hCinematic)
    pSobRotateNode.SetAxisZData(fLastAngle, fInterTime, fLifeTime)

    AddListNode(pSobRotateNode, bAttachNode)

def AddDTSoftCurrentRotateXYZ(self, fLastAngleX, fLastAngleY, fLastAngleZ, fInterTime, fLifeTime, bAttachNode, hCinematic) -> None:
    pSobRotateNode = NTL_NEW CNtlSobCameraRotate
    pSobRotateNode.SetCinematicInstance(hCinematic)
    pSobRotateNode.SetAxisXYZData(fLastAngleX, fLastAngleY, fLastAngleZ, fInterTime, fLifeTime)

    AddListNode(pSobRotateNode, bAttachNode)

def AddDTSoftCurrentFov(self, fLastFov, fInterTime, bAttachNode, hCinematic) -> None:
    pSobFovNode = NTL_NEW CNtlSobCameraFov
    pSobFovNode.SetCinematicInstance(hCinematic)
    pSobFovNode.SetFovData(fLastFov, fInterTime)

    AddListNode(pSobFovNode, bAttachNode)


def AddDTSoftPauseNode(self, fLifeTime, bLoop, AttachNode, hCinematic) -> None:
    pSobPauseNode = NTL_NEW CNtlSobCameraPauseNode
    pSobPauseNode.SetCinematicInstance(hCinematic)
    pSobPauseNode.SetData(fLifeTime, bLoop)

    AddListNode(pSobPauseNode, AttachNode)

    if bLoop:
        m_listLoopPause.push_back(pSobPauseNode)


def AddDTSplineCurrentDynamicLookAtNode(self, hSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None:
    pSobSplineNode = NTL_NEW CNtlSobCameraSplineNode
    pSobSplineNode.SetCinematicInstance(hCinematic)
    pSobSplineNode.SetDataPosCameraLookAtActor(hSerialId, fHeightOffset, pPropKey, fLifeTime)

    AddListNode(pSobSplineNode, bAttach)

def AddDTSplineActorPositionDynamicLookAtNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None:
    pSobSplineNode = NTL_NEW CNtlSobCameraSplineNode
    pSobSplineNode.SetCinematicInstance(hCinematic)
    pSobSplineNode.SetDataPosActorLookAtActor(hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime)

    AddListNode(pSobSplineNode, bAttach)

def AddDTSplineActorPositionDynamicLookAtCenterNode(self, hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None:
    pSobSplineNode = NTL_NEW CNtlSobCameraSplineNode
    pSobSplineNode.SetCinematicInstance(hCinematic)
    pSobSplineNode.SetDataPosActorLookAtTwoActor(hPosSerialId, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime)

    AddListNode(pSobSplineNode, bAttach)

def AddDTSplinePositionDynamicLookAtNode(self, vPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime, bAttach, hCinematic) -> None:
    pSobSplineNode = NTL_NEW CNtlSobCameraSplineNode
    pSobSplineNode.SetCinematicInstance(hCinematic)
    pSobSplineNode.SetDataPosLookAtActor(vPos, fAngleY, hLookAtSerialId, fHeightOffset, pPropKey, fLifeTime)

    AddListNode(pSobSplineNode, bAttach)

def AddSplineSelfNode(self, vPos, fAngleX, fAngleY, fAngleZ, pPropKey, bAttach, hCinematic) -> None:
    pSobSplineNode = NTL_NEW CNtlSobCameraSplineNode
    pSobSplineNode.SetCinematicInstance(hCinematic)
    pSobSplineNode.SetDataSelf(vPos, fAngleX, fAngleY, fAngleZ, pPropKey, 0.0)

    AddListNode(pSobSplineNode, bAttach)


def AddSplineSelfNodeBeginActorRef(self, hSerialId, pPropKey, bAttach, hCinematic) -> None:
    pSobSplineNode = NTL_NEW CNtlSobCameraSplineNode
    pSobSplineNode.SetCinematicInstance(hCinematic)
    pSobSplineNode.SetDataSelfBeginActorRef(hSerialId, pPropKey, 0.0)

    AddListNode(pSobSplineNode, bAttach)

def AddSplineSelfNodeActorRef(self, hSerialId, pPropKey, bAttach, hCinematic) -> None:
    pSobSplineNode = NTL_NEW CNtlSobCameraSplineNode
    pSobSplineNode.SetCinematicInstance(hCinematic)
    pSobSplineNode.SetDataSelfActorRef(hSerialId, pPropKey, 0.0)

    AddListNode(pSobSplineNode, bAttach)


def ClearLoopPauseNode(self) -> None:
    it: "ListPauseNode.iterator" = None
    for it in range(m_listLoopPause.begin(), m_listLoopPause.end()):
        (*it).SetData(0.0, False)

    m_listLoopPause.clear()

#////////////////////////////////////////////////////////////////////////
RwReal CNtlFreeCameraController.m_fMoveSpeed = 0.2

def __init__(self):
    SetType(CAMERA_CONTROL_FREE)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)

    m_vPrevMoveFlag = NTL_MOVE_NONE
    m_fPrevSpeed = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    pWorldTblData = API_GetTableContainer().GetWorldTable().FindData(Logic_GetActiveWorldTableId())
    m_box.sup.x = pWorldTblData.vStart.x
    m_box.sup.z = pWorldTblData.vStart.z
    m_box.sup.y = pWorldTblData.fFreeCamera_Height
    m_box.inf.x = pWorldTblData.vEnd.x
    m_box.inf.z = pWorldTblData.vEnd.z
    m_box.inf.y = -RwRealMAXVAL

def Exit(self) -> None:
    Finish()

def Update(self, fElapsed) -> None:
    vCamPos = *GetNtlGameCameraManager().GetCameraPos()
    UpdateRotate(vCamPos)

    if m_vPrevMoveFlag != NTL_MOVE_NONE:
        Move(m_vPrevMoveFlag, m_fPrevSpeed)

def Move(self, moveType, fSpeed) -> None:
    vCamPos = *GetNtlGameCameraManager().GetCameraPos()
    vCamLookAt = GetNtlGameCameraManager().GetLookAt()
    vCamLookVec = vCamLookAt - vCamPos
    RwV3dNormalize(vCamLookVec, vCamLookVec)

    # do we have to do something here? by daneos
    match moveType:
        case NTL_MOVE_F:
            vCamPos += vCamLookVec * fSpeed
        vCamLookAt += vCamLookVec * fSpeed
        break
        case NTL_MOVE_B:
            vCamPos -= vCamLookVec * fSpeed
        vCamLookAt -= vCamLookVec * fSpeed
        break
        case NTL_MOVE_TURN_L:
            vLeft: "RwV3d" = None
            RwV3dCrossProduct(vLeft, YAxis, & vCamLookVec)
            RwV3dNormalize(vLeft, vLeft)
            vCamPos += vLeft * fSpeed
            vCamLookAt += vLeft * fSpeed
        break
        case NTL_MOVE_TURN_R:
            vLeft: "RwV3d" = None
            RwV3dCrossProduct(vLeft, YAxis, & vCamLookVec)
            RwV3dNormalize(vLeft, vLeft)
            vCamPos -= vLeft * fSpeed
            vCamLookAt -= vLeft * fSpeed
        break

    if not RwBBoxContainsPoint(m_box, vCamPos):
        vCamPos = *GetNtlGameCameraManager().GetCameraPos()

    m_vPrevMoveFlag = moveType
    m_fPrevSpeed = fSpeed

    GetNtlGameCameraManager().SetCameraPos(vCamPos)
    GetNtlGameCameraManager().SetLookAt(vCamLookAt)

def Stop(self) -> None:
    m_fPrevSpeed = 0.0
    m_vPrevMoveFlag = NTL_MOVE_NONE

def UpdateRotate(self, vCamPos) -> None:
    fPitch = GetNtlGameCameraManager().GetPitch()
    fYaw = GetNtlGameCameraManager().GetYaw()
    vLookAtVec = ZAxis

    RwMatrixSetIdentity(m_matTrans)
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vXAxisV3, fPitch, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vYAxisV3, fYaw, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixUpdate(m_matTrans)

    RwV3dTransformVector(vLookAtVec, vLookAtVec, m_matTrans)

    vLookAt = vCamPos + vLookAtVec

    GetNtlGameCameraManager().SetLookAt(vLookAt)

#////////////////////////////////////////////////////////////////////////
def __init__(self):
    SetType(CAMERA_CONTROL_TIMEMACHINE)

    m_eState = CAMERA_TM_STATE_NONE
    m_pSeqPos = None
    m_pSeqTarget = None

    AddCameraData(0.0, -7.848, 5.08, 10.895, 0.0, 1.982, 0.0, m_vecCameraData)
    AddCameraData(6.2, -7.335, 9.102, 29.443, 0.0, 1.982, 0.0, m_vecCameraData)
    AddCameraData(6.21, 8.5, 2.874, 13.144, 0.0, 6.741, 0.0, m_vecCameraData)
    AddCameraData(7.83, 8.5, 2.874, 13.144, 0.0, 10.465, 0.0, m_vecCameraData)
    AddCameraData(7.84, -22.86, 2.925, 16.757, 0.0, 11.239, -1.236, m_vecCameraData)
    AddCameraData(12.23, -17.172, 4.017, 16.413, 0.0, 11.239, -3.782, m_vecCameraData)
    CreateSequenceData(m_pSeqPos, m_pSeqTarget, m_vecCameraData)

def __del__(self):
    pTempSeq: "CNtlTimeSequence" = None
    pSeq = m_pSeqPos
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq

    pSeq = m_pSeqTarget
    while pSeq:
        pTempSeq = pSeq.GetNext()

        NTL_DELETE( pSeq )

        pSeq = pTempSeq

    m_pSeqPos = None
    m_pSeqTarget = None

def Enter(self) -> None:
    CNtlPLEventGenerator.CinematicViewShow(True)

def Exit(self) -> None:
    CNtlPLEventGenerator.CinematicViewShow(False)
    ChangeState(CAMERA_TM_STATE_END)

def Update(self, fElapsed) -> None:
    m_fTime += fElapsed

    if m_eState == CAMERA_TM_STATE_START:
        UpdateStart(fElapsed)
    elif m_eState == CAMERA_TM_STATE_END:
        UpdateEnd(fElapsed)

def SetActiveActor(self, pActor) -> None:
    if pActor == None:
        Finish()
        return

    CNtlCameraFromArtData.SetActiveActor(pActor)

    ChangeState(CAMERA_TM_STATE_START)

def UpdateStart(self, fElapsed) -> None:
    vPos = *m_pSeqPos.GetData(m_fTime)
    vTarget = *m_pSeqTarget.GetData(m_fTime)

    UpdateCameraTrans(vPos, vTarget)

def UpdateEnd(self, fElspase) -> None:
    Finish()

def ChangeState(self, iState) -> None:
    m_eState = iState
    m_fTime = 0.0

#////////////////////////////////////////////////////////////////////////
def __init__(self):
    SetType(CAMERA_CONTROL_EXPLOSION)

    m_pActor = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetActiveActor(self, pActor) -> None:
    m_pActor = pActor

def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this

def Exit(self) -> None:
    m_defAlgorithmLayerList.clear()

    Finish()

def Update(self, fElapsed) -> None:
    if m_defAlgorithmLayerList.empty():
        Exit()
    else:
        itBegin = m_defAlgorithmLayerList.begin()
        clLayer = itBegin.second

        bActive = clLayer.Update( fElapsed )

        matResult: "RwMatrix" = None
        RwMatrixSetIdentity( matResult )

        clLayer.GetResult( matResult )

        RwMatrixUpdate( matResult )

        UpdateCamera( matResult )

        if not bActive:
            m_defAlgorithmLayerList.erase( itBegin )


def AddSinExplosionAlgorithm_X(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None:
    if m_defAlgorithmLayerList.find( uiExcuteID ) == m_defAlgorithmLayerList.end():
        m_defAlgorithmLayerList.insert( mapdef_AlgorithmLayerList.value_type( uiExcuteID, CExplosionAlgorithm_Layer() ) )

    clLayer = m_defAlgorithmLayerList[uiExcuteID]

    pAlgorithm = NTL_NEW CExplosionAlgorithm_Sin( EXPLOSION_AXIS_TYPE_X )
    pAlgorithm.fLifeTime = fLifeTime
    pAlgorithm.fFrequancy = fFrequancy
    pAlgorithm.fPhase = fPhase
    pAlgorithm.fAmp = fAmp
    pAlgorithm.fDescFactor = fDescFactor

    clLayer.AddAlgorithm( pAlgorithm )


def AddSinExplosionAlgorithm_Y(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None:
    if m_defAlgorithmLayerList.find( uiExcuteID ) == m_defAlgorithmLayerList.end():
        m_defAlgorithmLayerList.insert( mapdef_AlgorithmLayerList.value_type( uiExcuteID, CExplosionAlgorithm_Layer() ) )

    clLayer = m_defAlgorithmLayerList[uiExcuteID]

    pAlgorithm = NTL_NEW CExplosionAlgorithm_Sin( EXPLOSION_AXIS_TYPE_Y )
    pAlgorithm.fLifeTime = fLifeTime
    pAlgorithm.fFrequancy = fFrequancy
    pAlgorithm.fPhase = fPhase
    pAlgorithm.fAmp = fAmp
    pAlgorithm.fDescFactor = fDescFactor

    clLayer.AddAlgorithm( pAlgorithm )


def AddSinExplosionAlgorithm_Z(self, uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor) -> None:
    if m_defAlgorithmLayerList.find( uiExcuteID ) == m_defAlgorithmLayerList.end():
        m_defAlgorithmLayerList.insert( mapdef_AlgorithmLayerList.value_type( uiExcuteID, CExplosionAlgorithm_Layer() ) )

    clLayer = m_defAlgorithmLayerList[uiExcuteID]

    pAlgorithm = NTL_NEW CExplosionAlgorithm_Sin( EXPLOSION_AXIS_TYPE_Z )
    pAlgorithm.fLifeTime = fLifeTime
    pAlgorithm.fFrequancy = fFrequancy
    pAlgorithm.fPhase = fPhase
    pAlgorithm.fAmp = fAmp
    pAlgorithm.fDescFactor = fDescFactor

    clLayer.AddAlgorithm( pAlgorithm )


def UpdateCamera(self, matResult) -> None:
    if None == m_pActor:
        return

    pCameraFrame = RwCameraGetFrame( GetNtlGameCameraManager().GetCamera().GetCamera() )
    if None == pCameraFrame:
        return

    pCameraMatrix = RwFrameGetMatrix( pCameraFrame )
    if None == pCameraMatrix:
        return

    v3AvatarPos: "RwV3d" = None
    pAvatar = CNtlSLGlobal.GetInstance().GetSobAvatar()
    if None != pAvatar:
        v3AvatarPos = pAvatar.GetPosition()
    else:
        v3AvatarPos = pCameraMatrix.pos

    v3ActorPos = m_pActor.GetPosition()
    v3CamPos = pCameraMatrix.pos

    # 폭발 영향 반경 밖에 존재하는 경우 폭발 시키지 않는다
    fDist = sqrtf( (v3AvatarPos.x - v3ActorPos.x) * (v3AvatarPos.x - v3ActorPos.x) + (v3AvatarPos.z - v3ActorPos.z) * (v3AvatarPos.z - v3ActorPos.z) )

    fDistFactor = 1.

    if not GetNtlGameCameraManager().FindController( CAMERA_CONTROL_DT ):
        if fDist <= EXPLOSION_MIN_DISTANCE:
            # 최소 영역 안에 존재하는 경우는 최대로 폭발시킨다
            fDistFactor = 1.
        elif fDist >= EXPLOSION_MAX_DISTANCE:
            # 최대 영역 밖에 존재하는 경우는 폭발시키지 않는다
            return
        else:
            fDistFactor = 1. - (fDist - EXPLOSION_MIN_DISTANCE) / (EXPLOSION_MAX_DISTANCE - EXPLOSION_MIN_DISTANCE )

    # 회전 매트릭스 계산
    matRotate: "RwMatrix" = None
    RwMatrixSetIdentity( matRotate )

    v3Dir: "RwV3d" = None
    v3Dir.x = v3CamPos.x - v3ActorPos.x
    v3Dir.y = 0.
    v3Dir.z = v3CamPos.z - v3ActorPos.z
    RwV3dNormalize( matRotate.at, v3Dir )

    RwV3dCrossProduct( matRotate.right, matRotate.up, matRotate.at )

    # Explosion offset 값 회전
    v3Offset: "RwV3d" = None
    RwV3dTransformPoint( v3Offset, matResult.pos, matRotate )

    # 폭발 거리에 따른 가감
    RwV3dScale( v3Offset, v3Offset, fDistFactor )

    GetNtlGameCameraManager().AddCameraOffset( v3Offset )
    GetNtlGameCameraManager().AddCameraLookAtOffset( v3Offset )


#////////////////////////////////////////////////////////////////////////
def __init__(self):
    SetType( CAMERA_CONTROL_TIMEMACHINE_ARRIVE )
    SetFlags( NTL_CAMERA_CONTROL_NORMAL_PAUSE )

    m_eState = eTMARRIVE_STATE_INVALID
    m_pTimemachineActor = None

    m_fOldFOV = 60.

    m_v3Pos.x = m_v3Pos.y = m_v3Pos.z = 0.
    m_v3Target.x = m_v3Target.y = m_v3Target.z = 0.
    m_fFOV = 60.


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    SetVisibleAllObject(False)


def Exit(self) -> None:
    SetVisibleAllObject(True)
    Finish()


def Update(self, fElapsed) -> None:
    SetVisibleAllObject(False)

    match m_eState:
        case eTMARRIVE_STATE_START:
            pAvatar = CNtlSLGlobal.GetInstance().GetSobAvatar()
            if None == pAvatar:
                return

            if None == m_pTimemachineActor:
                return

            # Backup //////////////////////////////////////////////////////////////////////////
            m_fOldFOV = GetNtlGameCameraManager().GetFov()

            # Setting /////////////////////////////////////////////////////////////////////////
            m_v3Pos.x = 26.471
            m_v3Pos.y = 16.915
            m_v3Pos.z = 14.553

            m_v3Target.x = 0.
            m_v3Target.y = 6.421
            m_v3Target.z = 4.3

            m_fFOV = 50.

            # Calculate ///////////////////////////////////////////////////////////////////////

            v3TMDir = m_pTimemachineActor.GetDirection()
            v3TMPos = m_pTimemachineActor.GetPosition()

            # Time machine의 메트릭스 계산
            matTMRotate: "RwMatrix" = None
            CNtlMath.MathRwMatrixAssign( matTMRotate, v3TMPos, v3TMDir )

            # 로컬 카메라 위치 및 방향 정보 회전
            v3Temp: "RwV3d" = None

            v3Temp = m_v3Pos
            RwV3dTransformPoint( v3Temp, m_v3Pos, matTMRotate )
            m_v3Pos = v3Temp

            v3Temp = m_v3Target
            RwV3dTransformPoint( v3Temp, m_v3Target, matTMRotate )
            m_v3Target = v3Temp

            Run()
        break

        case eTMARRIVE_STATE_RUN:
            GetNtlGameCameraManager().SetCameraPos( m_v3Pos )
            GetNtlGameCameraManager().SetLookAt( m_v3Target )
            GetNtlGameCameraManager().SetFov( m_fFOV )
        break

        case eTMARRIVE_STATE_END:
            GetNtlGameCameraManager().SetFov( m_fOldFOV )

            Exit()
        break


def SetActiveActor(self, pActor) -> None:
    m_pTimemachineActor = CNtlSobActor( pActor )


def Start(self) -> None:
    m_eState = eTMARRIVE_STATE_START


def End(self) -> None:
    m_eState = eTMARRIVE_STATE_END


def Run(self) -> None:
    m_eState = eTMARRIVE_STATE_RUN


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_hTargetSerialId = INVALID_SERIAL_ID
    m_fTargetHeight = 1.0
    m_fTargetRound = 1.0
    m_fZoomSpeed = 50.0
    m_fCurrTime = 0.0
    m_fLifeTime = 1.0

    m_byBlurState = ECKDM_BLUR_NONE
    m_fBlurTime = 0.0

    SetType(CAMERA_CONTROL_KNOCKDOWN_MATRIX)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)

def __del__(self):
    GetNtlGameCameraManager().GetCamera().SetEnableBlur(False)
    GetNtlGameCameraManager().SetCollisionCheck(True)

def UpdateZoom(self, fElapsed) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_hTargetSerialId)
    if pSobObj == None:
        Finish()
        return

    vCamPos: "RwV3d" = None
    vLookAt: "RwV3d" = None

    pCamPos = GetNtlGameCameraManager().GetCameraPos()
    vTarPos = pSobObj.GetPosition()
    vTarPos.y += m_fTargetHeight

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vTarPos, pCamPos)
    fCurrLen = RwV3dLength(vSub)

    vDir: "RwV3d" = None
    RwV3dNormalize(vDir, vSub)

    vDelta: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDelta, vDir.x * m_fZoomSpeed, vDir.y * m_fZoomSpeed, vDir.z * m_fZoomSpeed)

    fNextLen = RwV3dLength(vDelta)

    if fCurrLen - m_fTargetRound <= fNextLen:
        CNtlMath.MathRwV3dAssign(vCamPos, vTarPos.x - vDir.x * m_fTargetRound, vTarPos.y - vDir.y * m_fTargetRound, vTarPos.z - vDir.z * m_fTargetRound)

        m_eState = ECKDM_STATE_LOOK
    else:
        CNtlMath.MathRwV3dAssign(vCamPos, pCamPos.x + vDelta.x, pCamPos.y + vDelta.y, pCamPos.z + vDelta.z)

    RwV3dSubMacro(vSub, vTarPos, vCamPos)
    RwV3dNormalize(vDir, vSub)

    CNtlMath.MathRwV3dAssign(vLookAt, vCamPos.x * vDir.x * 100.0 , vCamPos.y * vDir.y * 100.0, vCamPos.z * vDir.z * 100.0)

    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

def UpdateLook(self, fElasped) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_hTargetSerialId)
    if pSobObj == None:
        Finish()
        return

    RwV3d vDir, vLookAt

    pCamPos = GetNtlGameCameraManager().GetCameraPos()
    vTarPos = pSobObj.GetPosition()
    vTarPos.y += m_fTargetHeight

    RwV3dSubMacro(vDir, vTarPos, pCamPos)
    RwV3dNormalize(vDir, vDir)

    CNtlMath.MathRwV3dAssign(vLookAt, pCamPos.x + vDir.x * 100.0 , pCamPos.y + vDir.y * 100.0, pCamPos.z + vDir.z * 100.0)

    GetNtlGameCameraManager().SetLookAt(vLookAt)

def Update(self, fElapsed) -> None:
    m_fCurrTime += fElapsed
    if m_fCurrTime >= m_fLifeTime:
        Finish()
        return

    if m_byBlurState == ECKDM_BLUR_ENTER:
        GetNtlGameCameraManager().GetCamera().SetEnableBlur(True, 0.3)
        m_byBlurState = ECKDM_BLUR_LOOP
    elif m_byBlurState == ECKDM_BLUR_LOOP:
        m_fBlurTime += fElapsed
        if m_fBlurTime > 0.5:
            GetNtlGameCameraManager().GetCamera().SetEnableBlur(False)
            m_byBlurState = ECKDM_BLUR_END

    if m_eState == ECKDM_STATE_ZOOM:
        UpdateZoom(fElapsed)
    else:
        UpdateLook(fElapsed)

def Enter(self) -> None:
    m_eState = ECKDM_STATE_ZOOM

    GetNtlGameCameraManager().SetCollisionCheck(False)
    CNtlSoundEventGenerator.SendKnockdown(True)

def Exit(self) -> None:
    CNtlSoundEventGenerator.SendKnockdown(False)

def SetActiveActor(self, pActor) -> None:
    if pActor:
        pSobProxy = pActor.GetSobProxy()
        m_hTargetSerialId = pActor.GetSerialID()
        m_fTargetHeight = pSobProxy.GetPLEntityHeight() * 0.45
        m_fTargetRound = (pSobProxy.GetPLEntityWidth() + pSobProxy.GetPLEntityDepth()) / 2.0 + 3.0

        pSobObj = GetNtlSobManager().GetSobObject(m_hTargetSerialId)
        if pSobObj:
            pCamPos = GetNtlGameCameraManager().GetCameraPos()
            vTarPos = pSobObj.GetPosition()
            vTarPos.y += m_fTargetHeight

            vSub: "RwV3d" = None
            RwV3dSubMacro(vSub, vTarPos, pCamPos)
            fCurrLen = RwV3dLength(vSub)

            if fCurrLen < m_fTargetRound:
                m_eState = ECKDM_STATE_LOOK

            m_byBlurState = ECKDM_BLUR_ENTER
            m_fZoomSpeed += fCurrLen

def SetData(self, fLifeTime) -> None:
    m_fLifeTime = fLifeTime

#////////////////////////////////////////////////////////////////////////
def __init__(self):
    SetType(CAMERA_CONTROL_FPS)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE | NTL_CAMERA_CONTROL_NOT_ROTATE)

    m_pActor = None
    m_bEnableZoom = False

    m_vStartPos = m_vTargetPos = ZeroAxis
    m_vCurrLookAt = m_vTargetLookAt = ZeroAxis
    m_bInter = True
    m_fInterTime = 0.0
    m_fOrgPitch = m_fOrgYaw = 0.0
    m_uiMoveFlag = NTL_MOVE_NONE

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    m_vStartPos = *GetNtlGameCameraManager().GetCameraPos()
    m_fOldDist = GetNtlGameCameraManager().GetDist()
    #m_fOrgPitch = GetNtlGameCameraManager()->GetPitch();
    #m_fOrgYaw = GetNtlGameCameraManager()->GetYaw();
    m_bInter = True
    m_uiMoveFlag = NTL_MOVE_NONE

    # 카메라 위치
    m_vTargetPos = m_pActor.GetPosition()
    if m_pActor.GetSobProxy().GetBaseAnimationKey() == SWIM_IDLE:
        # NOTE: 물속에서는 카메라가 낮으면 물이 렌더링안된다. 그래서 높이를 좀더 높였다(by agebreak)
        m_vTargetPos.y += m_pActor.GetSobProxy().GetPLEntityHeight() * 1.3
    else:
        m_vTargetPos.y += m_pActor.GetSobProxy().GetPLEntityHeight() * 0.8

def Exit(self) -> None:
    Finish()

    GetNtlGameCameraManager().SetDist( m_fOldDist )

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    if not m_pActor:
        return

    match m_uiMoveFlag:
        case NTL_MOVE_TURN_L:
            AddYaw(2.0)
        break
        case NTL_MOVE_TURN_R:
            AddYaw(-2.0)
        break

    RwV3d vCamPos, vLookAt

    if m_bInter:
        m_fInterTime += fElapsed

        if m_fInterTime >= FPS_INTERPOLATION_TIME:
            m_fInterTime = 0.0
            m_bInter = False

            vCamPos = m_vTargetPos
            vLookAt = m_vTargetLookAt
        else:
            fDeltaTime = min(m_fInterTime / FPS_INTERPOLATION_TIME, 1.0)

            # 위치 보간
            vCamPos = CNtlMath.Interpolation(m_vStartPos, m_vTargetPos, fDeltaTime)

            # LookAt 보간
            vLookAt = CNtlMath.Interpolation(m_vCurrLookAt, m_vTargetLookAt, fDeltaTime)
    else:
        vCamPos = m_vTargetPos
        vLookAt = m_vTargetLookAt - vCamPos
        RwV3dNormalize(vLookAt, vLookAt)
        vLookAt.y = -tan(NTL_DEG2RAD(m_fOrgPitch))


        # Look At
        RwMatrixSetIdentity(m_matTrans)
        RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vYAxisV3, m_fOrgYaw, rwCOMBINEPOSTCONCAT)  # Yaw
        RwMatrixUpdate(m_matTrans)
        RwV3dTransformVector(vLookAt, vLookAt, m_matTrans)
        vLookAt += vCamPos

    # Distance
    vDist = vCamPos - m_vTargetPos
    fCurDist = RwV3dLength( vDist )

    GetNtlGameCameraManager().SetDist( fCurDist )
    GetNtlGameCameraManager().SetLookAt(vLookAt)
    GetNtlGameCameraManager().SetCameraPos(vCamPos)

def SetActiveActor(self, pActor) -> None:
    if not pActor:
        return

    m_pActor = pActor

def ZoomInOut(self, fDelta) -> None:
    if not m_bEnableZoom:
        return

    if fDelta > 0:
        CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_FPS)  # 줌을 시키면 FPS카메라에서 빠진다.
        GetNtlGameCameraManager().SetDist(GetNtlGameCameraManager().GetMinDist() + 0.1)

def EnableZoomInOut(self, bEnable) -> None:
    m_bEnableZoom = bEnable
    m_bInter = not bEnable

def SetLookAtDir(self, vCurrLookAt, vTargetLookAt) -> None:
    m_vCurrLookAt = vCurrLookAt
    m_vTargetLookAt = vTargetLookAt

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventKeyboardMove:

        pData = pMsg.pData
        match pData.byMoveFlags:
            case NTL_MOVE_TURN_L:
                case NTL_MOVE_TURN_R:
                    m_uiMoveFlag = pData.byMoveFlags
            break
            case _:
                m_uiMoveFlag = NTL_MOVE_NONE
            break
    elif pMsg.Id == g_EventKeyboardMoveStop:
        m_uiMoveFlag = NTL_MOVE_NONE

def AddPitch(self, fDeltaPitch) -> None:
    m_fOrgPitch += fDeltaPitch

    m_fOrgPitch = max(-89.0, m_fOrgPitch)
    m_fOrgPitch = min(75.0, m_fOrgPitch)

def AddYaw(self, fDeltaYaw) -> None:
    m_fOrgYaw += fDeltaYaw

    if m_fOrgYaw >= 360.0:
        m_fOrgYaw -= 360.0

    if m_fOrgYaw < 0.0:
        m_fOrgYaw += 360.0

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

CAMERA_BUS_GET_ON_TIME = 1.5
CAMERA_BUS_GET_ON_ANGLE_X = 35.

CAMERA_BUS_TRACE_ANGLE_X = 18.
CAMERA_BUS_TRACE_DELAY_TIME = .8f
CAMERA_BUS_TRACE_ROTATE_Y_SPEED = 20.

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_eState(EBS_STATE_NONE)
    SetType(CAMERA_CONTROL_BUS)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    ChangeState(EBS_STATE_START)

    m_BusStartCamera.fInterpolationElaped = 0.

    m_BusStartCamera.fOriginalMinDist = GetNtlGameCameraManager().GetMinDist()
    m_BusStartCamera.fOriginalMaxDist = GetNtlGameCameraManager().GetMaxDist()
    m_BusStartCamera.fOriginalCurDist = GetNtlGameCameraManager().GetDist()
    m_BusStartCamera.fOriginalAngleX = GetNtlGameCameraManager().GetPitch()
    m_BusStartCamera.fOriginalAngleY = GetNtlGameCameraManager().GetYaw()
    m_BusStartCamera.fOriginalFov = GetNtlGameCameraManager().GetFov()

    m_BusStartCamera.fDestAngleY = GetDeltaYaw(m_BusStartCamera.fOriginalAngleY)

    GetNtlGameCameraManager().SetMinDist( 20. )
    GetNtlGameCameraManager().SetMaxDist( 30. )
    GetNtlGameCameraManager().SetFov( 75. )
    GetSceneManager().SetWorldPVSActivation(False)

def Exit(self) -> None:
    ChangeState(EBS_STATE_NONE)

    GetNtlGameCameraManager().SetMinDist( m_BusStartCamera.fOriginalMinDist )
    GetNtlGameCameraManager().SetMaxDist( m_BusStartCamera.fOriginalMaxDist )
    GetNtlGameCameraManager().SetDist( m_BusStartCamera.fOriginalCurDist )
    GetNtlGameCameraManager().SetFov( m_BusStartCamera.fOriginalFov )
    GetSceneManager().SetWorldPVSActivation(True)

    Finish()

def Update(self, fElapsed) -> None:
    if m_eState == EBS_STATE_START:
        Update_Start(fElapsed)
    elif m_eState == EBS_STATE_USER_CONTROLL:
        Update_UserCamera(fElapsed)
    elif m_eState == EBS_STATE_TRACE_BUSBACK:
        Update_TraceBusBack(fElapsed)
    else:
        return

    CNtlCameraNormalController.Update(fElapsed)

def UserCameraControlEnable(self, bEnable) -> None:
    if m_eState == EBS_STATE_START:
        return

    if bEnable:
        ChangeState(EBS_STATE_USER_CONTROLL)
    elif m_eState == EBS_STATE_USER_CONTROLL:
        m_UserCamera.bChange = True

def InitTraceCamera(self) -> None:
    bLeftTurn: "RwBool" = None

    m_BusTraceInfo.fOriginalAngleX = GetNtlGameCameraManager().GetPitch()
    m_BusTraceInfo.fOriginalAngleY = GetNtlGameCameraManager().GetYaw()
    m_BusTraceInfo.fDestAngleY = GetDeltaYaw(m_BusTraceInfo.fOriginalAngleY, bLeftTurn)
    m_BusTraceInfo.fInterpolationElaped = 0.
    m_BusTraceInfo.v3BusDir = GetActiveActor().GetDirection()


    if bLeftTurn:
        fAngleAdjust = m_BusTraceInfo.fOriginalAngleY - m_BusTraceInfo.fDestAngleY

        if fAngleAdjust < 10.:
            m_BusTraceInfo.fInterpolationTime = .5f
        else:
            m_BusTraceInfo.fInterpolationTime = fAngleAdjust/CAMERA_BUS_TRACE_ROTATE_Y_SPEED
    else:
        fAngleAdjust = m_BusTraceInfo.fDestAngleY - m_BusTraceInfo.fOriginalAngleY

        if fAngleAdjust < 10.:
            m_BusTraceInfo.fInterpolationTime = .5f
        else:
            m_BusTraceInfo.fInterpolationTime = fAngleAdjust/CAMERA_BUS_TRACE_ROTATE_Y_SPEED

def ChangeState(self, eState) -> None:
    m_eState = eState

    match m_eState:
        case EBS_STATE_START:
            break
        case EBS_STATE_USER_CONTROLL:
            m_UserCamera.bChange = False
            m_UserCamera.fChangeDelayTime = 0.
            break
        case EBS_STATE_TRACE_BUSBACK:
            InitTraceCamera()
            m_BusTraceInfo.bTracing = False
            break

def Update_Start(self, fElapsed) -> None:
    m_BusStartCamera.fInterpolationElaped += fElapsed

    if m_BusStartCamera.fInterpolationElaped > CAMERA_BUS_GET_ON_TIME:
        m_BusStartCamera.fInterpolationElaped = CAMERA_BUS_GET_ON_TIME

    fDelta = m_BusStartCamera.fInterpolationElaped/CAMERA_BUS_GET_ON_TIME
    fCurDist = CNtlMath.Interpolation(m_BusStartCamera.fOriginalCurDist, 25., fDelta)
    fCurAngleX = CNtlMath.Interpolation(m_BusStartCamera.fOriginalAngleX, CAMERA_BUS_GET_ON_ANGLE_X, fDelta)
    fCurAngleY = CNtlMath.Interpolation(m_BusStartCamera.fOriginalAngleY, m_BusStartCamera.fDestAngleY, fDelta)

    GetNtlGameCameraManager().SetDist(fCurDist)
    GetNtlGameCameraManager().SetPitch(fCurAngleX)
    GetNtlGameCameraManager().SetYaw(fCurAngleY)

    if m_BusStartCamera.fInterpolationElaped == CAMERA_BUS_GET_ON_TIME:
        ChangeState(EBS_STATE_TRACE_BUSBACK)

def Update_UserCamera(self, fElapsed) -> None:
    if not m_UserCamera.bChange:
        return

    m_UserCamera.fChangeDelayTime += fElapsed

    if m_UserCamera.fChangeDelayTime >= CAMERA_BUS_TRACE_DELAY_TIME:
        ChangeState(EBS_STATE_TRACE_BUSBACK)

def Update_TraceBusBack(self, fElapsed) -> None:
    v3BusDir = GetActiveActor().GetDirection()

    if not m_BusTraceInfo.bTracing:
        # 버스의 방향이 바뀌었는지 체크
        if v3BusDir.x != m_BusTraceInfo.v3BusDir.x or v3BusDir.y != m_BusTraceInfo.v3BusDir.y or v3BusDir.z != m_BusTraceInfo.v3BusDir.z:
            ChangeState(EBS_STATE_TRACE_BUSBACK)
            m_BusTraceInfo.bTracing = True
            return

    m_BusTraceInfo.bTracing = True

    m_BusTraceInfo.fInterpolationElaped += fElapsed

    if m_BusTraceInfo.fInterpolationTime == 0.:
        ChangeState(EBS_STATE_TRACE_BUSBACK)
        return

    if m_BusTraceInfo.fInterpolationElaped > m_BusTraceInfo.fInterpolationTime:
        m_BusTraceInfo.fInterpolationElaped = m_BusTraceInfo.fInterpolationTime

    fDelta = m_BusTraceInfo.fInterpolationElaped/m_BusTraceInfo.fInterpolationTime
    fCurAngleX = CNtlMath.Interpolation(m_BusTraceInfo.fOriginalAngleX, CAMERA_BUS_TRACE_ANGLE_X, fDelta)
    fCurAngleY = CNtlMath.Interpolation(m_BusTraceInfo.fOriginalAngleY, m_BusTraceInfo.fDestAngleY, fDelta)

    GetNtlGameCameraManager().SetPitch(fCurAngleX)
    GetNtlGameCameraManager().SetYaw(fCurAngleY)

    if m_BusTraceInfo.fInterpolationElaped == m_BusTraceInfo.fInterpolationTime:
        ChangeState(EBS_STATE_TRACE_BUSBACK)

def GetDeltaYaw(self, fOriginalAngleY, pbLeftTurn=None */) -> "RwReal":
    dCOSINE_LIMIT_EPSION = (1. - NTL_EPSILON)

    RwReal fAngle, fDestAngle, fTemp
    bLeftTurn: "RwBool" = None
    v3BusOppositeDir = GetActiveActor().GetDirection() * -1.
    v3CameraDir = *GetNtlGameCameraManager().GetCameraDir()


    v3BusOppositeDir.y = 0.; RwV3dNormalize(v3BusOppositeDir, v3BusOppositeDir)
    v3CameraDir.y = 0.; RwV3dNormalize(v3CameraDir, v3CameraDir)


    fTemp = RwV3dDotProduct(v3BusOppositeDir, ZAxis)

    if fTemp < -dCOSINE_LIMIT_EPSION:
        fTemp = -1.
    elif fTemp > dCOSINE_LIMIT_EPSION:
        fTemp = 1.


    fBusOppositeAngle = NTL_RAD2DEG( acos(fTemp) )
    fOppositeDirCameraAngle = fOriginalAngleY + 180.

    if v3BusOppositeDir.x < 0.:
        fBusOppositeAngle = 360. - fBusOppositeAngle

    if fOppositeDirCameraAngle >= 360.:
        fOppositeDirCameraAngle -= 360.

    if fOriginalAngleY >= 180:
        if fOppositeDirCameraAngle <= fBusOppositeAngle and fBusOppositeAngle <= fOriginalAngleY:
            bLeftTurn = False
        else:
            bLeftTurn = True
    else:
        if fOriginalAngleY <= fBusOppositeAngle and fBusOppositeAngle <= fOppositeDirCameraAngle:
            bLeftTurn = True
        else:
            bLeftTurn = False


    v3CameraDir *= -1.

    fTemp = RwV3dDotProduct(v3BusOppositeDir, v3CameraDir)

    if fTemp < -dCOSINE_LIMIT_EPSION:
        fTemp = -1.
    elif fTemp > dCOSINE_LIMIT_EPSION:
        fTemp = 1.

    fAngle = NTL_RAD2DEG( acos(fTemp) )


    if bLeftTurn:
        fDestAngle = fOriginalAngleY - fAngle
    else:
        fDestAngle = fOriginalAngleY + fAngle

    if pbLeftTurn:
        *pbLeftTurn = bLeftTurn

    return fDestAngle

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    SetType(CAMERA_CONTROL_TURORIAL)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)

    m_pActor = None

    m_uiType = 0xffffffff
    m_uiTblIdx = 0xffffffff

    m_vTargetPos.x = m_vTargetPos.y = m_vTargetPos.z = 0.

    m_byFinishFlag = 0


def __del__(self):
    Exit()


def Enter(self) -> None:
    UpdateTargetPos()

    vCamDir = *GetNtlGameCameraManager().GetCameraDir()

    m_fOldYaw = CNtlMath.LineToAngleY( vCamDir )
    m_fCurYaw = m_fOldYaw
    m_fOffsetYaw = 0.

    m_fOldPitch = CNtlMath.LineToAngleX( vCamDir )
    m_fCurPitch = m_fOldPitch
    m_fOffsetPitch = 0.


def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    UpdateTargetPos()

    vDistDir = m_pActor.GetPosition() - m_vTargetPos; vDistDir.y = 0.
    if RwV3dLength( vDistDir ) < 0.5:
        Finish()
        return

    if (m_byFinishFlag & EYAW_FINISH) and (m_byFinishFlag & EPITCH_FINISH):
        Finish()
        return

    m_fOffsetYaw = 0.
    m_fOffsetPitch = 0.

    if (m_byFinishFlag & EYAW_FINISH) != EYAW_FINISH:
        UpdateYaw( fElapsed )
    if (m_byFinishFlag & EPITCH_FINISH) != EPITCH_FINISH:
        UpdatePitch( fElapsed )

    pFPSCtrl = GetNtlGameCameraManager().FindController( CAMERA_CONTROL_FPS )

    if pFPSCtrl:
        pFPSCtrl.AddPitch( m_fOffsetPitch )
        pFPSCtrl.AddYaw( m_fOffsetYaw )
    else:
        GetNtlGameCameraManager().SetPitch( m_fCurPitch )
        GetNtlGameCameraManager().SetYaw( m_fCurYaw )

        matTrans: "RwMatrix" = None
        RwMatrixSetIdentity( matTrans )

        vPos: "RwV3d" = None
        CNtlMath.MathRwV3dAssign( vPos, 0.0, 0.0, GetNtlGameCameraManager().GetDist() )
        RwMatrixTranslate( matTrans, vPos, rwCOMBINEREPLACE )
        RwMatrixRotate( matTrans, CNtlPLGlobal.m_vXAxisV3, GetNtlGameCameraManager().GetPitch(), rwCOMBINEPOSTCONCAT )
        RwMatrixRotate( matTrans, CNtlPLGlobal.m_vYAxisV3, GetNtlGameCameraManager().GetYaw(), rwCOMBINEPOSTCONCAT )
        RwMatrixUpdate( matTrans )

        vLookAt = m_pActor.GetPosition()
        vLookAt.y += GetActorOffset()

        vCamPos = vLookAt - matTrans.pos

        GetNtlGameCameraManager().SetLookAt( vLookAt )
        GetNtlGameCameraManager().SetCameraPos( vCamPos )


def SetActiveActor(self, pActor) -> None:
    m_pActor = pActor


def SetData(self, uiType, uiTblIdx, vTargetPos) -> None:
    m_uiType = uiType
    m_uiTblIdx = uiTblIdx

    if m_uiType == ETL_CAMERA_TYPE_POSITION:
        m_vTargetPos = vTargetPos

        fHeight: "RwReal" = None
        GetSceneManager().GetWorldHeight( m_vTargetPos, fHeight, None)
        m_vTargetPos.y = fHeight
    else:
        m_vTargetPos.x = RwRealMAXVAL
        m_vTargetPos.y = RwRealMAXVAL
        m_vTargetPos.z = RwRealMAXVAL


def UpdateTargetPos(self) -> None:
    match m_uiType:
        case ETL_CAMERA_TYPE_MOB:
            pGroup = GetNtlSobManager().GetSobGroup( SLCLASS_MONSTER )
            if None == pGroup:
                Finish()
                return

            pSobObj = None
            pAttr = None

            it = pGroup.Begin()
            itEnd = pGroup.End()

            while True:  # was: for(; it != itEnd; ++it)  TODO(snake): figure out what this loop does
                pAttr = it.second.GetSobAttr()

                if pAttr.GetMobTbl().tblidx == m_uiTblIdx:
                    pSobObj = it.second
                    m_vTargetPos = pSobObj.GetPosition()
                    break

            if None == pSobObj:
                Finish()
                return
        break

        case ETL_CAMERA_TYPE_NPC:
            hHandle = GetNtlSobManager().GetNpcTriggerSerialFromId( m_uiTblIdx )

            pSobObj = GetNtlSobManager().GetSobObject( hHandle )

            if None != pSobObj:
                m_vTargetPos = pSobObj.GetPosition()
            else:
                Finish()
                return
        break

        case ETL_CAMERA_TYPE_POSITION:
            pass  # TODO(snake): port the rest of this
        break

        case _:
            Finish()
        break


def UpdateYaw(self, fElapsed) -> None:
    ROT_SPEED = (0.30)

    vResultDir: "RwV3d" = None

    vSrcDir = *GetNtlGameCameraManager().GetCameraDir(); vSrcDir.y = 0.
    RwV3dNormalize( vSrcDir, vSrcDir )

    vDestDir = m_vTargetPos - m_pActor.GetPosition(); vDestDir.y = 0.
    RwV3dNormalize( vDestDir, vDestDir )

    vDistDir = vDestDir - vSrcDir
    fDistDirLen = RwV3dNormalize( vDistDir, vDistDir )
    if fDistDirLen < 0.01:
        vResultDir = vDestDir

        m_byFinishFlag |= EYAW_FINISH
    else:
        fAccum = fDistDirLen * ROT_SPEED
        fRotSpeed = ROT_SPEED * fElapsed + fAccum

        if fDistDirLen < fRotSpeed:
            vResultDir = vDestDir

            m_byFinishFlag |= EYAW_FINISH
        else:
            vDistDir = vDistDir * fRotSpeed
            vResultDir = vSrcDir + vDistDir
            RwV3dNormalize( vResultDir, vResultDir )

    fCurYaw = CNtlMath.LineToAngleY( vResultDir )
    m_fOffsetYaw = fCurYaw - m_fCurYaw
    m_fCurYaw = fCurYaw


def UpdatePitch(self, fElapsed) -> None:
    HEIGHT_SPEED = (0.28)

    vResultDir: "RwV3d" = None

    fSrcY = GetNtlGameCameraManager().GetCameraDir().y

    vActorPos = m_pActor.GetPosition(); vActorPos.y += GetActorOffset()
    vDestDir = m_vTargetPos - vActorPos
    if RwV3dNormalize( vDestDir, vDestDir ) < 0.0001:
        m_byFinishFlag |= EPITCH_FINISH
        return

    fDestY = vDestDir.y

    if abs( fSrcY - fDestY ) < 0.01:
        fSrcY = fDestY
        m_byFinishFlag |= EPITCH_FINISH
    else:
        fAccum = (abs( fSrcY - fDestY ) > 1.0001 ? abs( fSrcY - fDestY ) : 1.) * HEIGHT_SPEED
        fVec = HEIGHT_SPEED * fElapsed + fAccum / 4.

        if fSrcY < fDestY:
            if fSrcY + fVec > fDestY:
                fSrcY = fDestY
                m_byFinishFlag |= EPITCH_FINISH
            else:
                fSrcY += fVec
        elif fSrcY > fDestY:
            if fSrcY - fVec < fDestY:
                fSrcY = fDestY
                m_byFinishFlag |= EPITCH_FINISH
            else:
                fSrcY -= fVec
        else:
            fSrcY = fDestY
            m_byFinishFlag |= EPITCH_FINISH

    vResultDir = *GetNtlGameCameraManager().GetCameraDir()
    vResultDir.y = fSrcY

    fCurPitch = CNtlMath.LineToAngleX( vResultDir )
    m_fOffsetPitch = fCurPitch - m_fCurPitch
    m_fCurPitch = fCurPitch


def GetActorOffset(self) -> "RwReal":
    if m_pActor:
        # 수영 중인 경우는 Height ratio 를 반영하지 않는다

        fOffset: "RwReal" = None
        vPos = m_pActor.GetPosition()

        sHStuff: "SWorldHeightStuff" = None
        if Logic_IsSwimmingActor( m_pActor, vPos, sHStuff ):
            fOffset = m_pActor.GetSobProxy().GetPLEntityHeight()
        else:
            fOffset = m_pActor.GetSobProxy().GetPLEntityHeight() * m_fTargetHeightRatio

        if fOffset < 1.1:
            fOffset = 1.1

        fOffset += m_fHeightRatioBonus

        return fOffset
    else:
        return 0.

#////////////////////////////////////////////////////////////////////////
OBSERVER_XML = ".\\script\\ObserverCamera.xml"
OBSERVER_NODE_CAMERA = "OBSERVER/CAMERA"

def __init__(self):
    SetType(CAMERA_CONTROL_OBSERVER)
    SetFlags(NTL_CAMERA_CONTROL_NORMAL_PAUSE)

    m_nIndex = -1

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    __super.Enter()

    if not LoadObserverCameraData():
        Finish()

def Exit(self) -> None:
    m_mapPos.clear()

    __super.Exit()

def Update(self, fElapsed) -> None:
    __super.Update(fElapsed)

    if IsFinish():
        vPos = *GetNtlGameCameraManager().GetCameraPos()
        vTarget = GetNtlGameCameraManager().GetLookAt()

        # 프리 카메라를 위해서 Pitch와 Yaw를 저장한다.
        vLookAt = vTarget - vPos
        RwV3dNormalize(vLookAt, vLookAt)
        GetNtlGameCameraManager().SetPitch(CNtlMath.LineToAngleX(vLookAt))
        GetNtlGameCameraManager().SetYaw(CNtlMath.LineToAngleY(vLookAt))

        return


    if m_nIndex == -1:
        return

def SetIndex(self, nType, nIndex) -> None:
    if nType == E_OBSERVER_TYPE_STATIC:
        if m_mapPos.find(nIndex) == m_mapPos.end():
            return

        m_nIndex = nIndex

        GetNtlGameCameraManager().SetCameraPos(m_mapPos[m_nIndex].vPos)
        GetNtlGameCameraManager().SetLookAt(m_mapPos[m_nIndex].vTarget)

        #// 프리 카메라를 위해서 Pitch와 Yaw를 저장한다.
        #RwV3d vLookAt = m_mapPos[m_nIndex].vTarget - m_mapPos[m_nIndex].vPos;
        #RwV3dNormalize(&vLookAt, &vLookAt);
        #GetNtlGameCameraManager()->SetPitch(CNtlMath::LineToAngleX(&vLookAt));
        #GetNtlGameCameraManager()->SetYaw(CNtlMath::LineToAngleY(&vLookAt));
    elif nType == E_OBSERVER_TYPE_NODE:
        LuaExec_ObserverCamera(nIndex)

def LoadObserverCameraData(self) -> "RwBool":
    doc: "CNtlXMLDoc" = None
    if not doc.Create():
        return False

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pData = None
        nSize = 0

        GetNtlResourcePackManager().LoadScript(OBSERVER_XML, (void**)&pData, nSize)
        if pData == None:
            return False

        # 버퍼 + 1 생성
        pBuffer = NTL_NEW char[nSize + 1]
        memcpy(pBuffer, pData, len(char) * nSize)
        pBuffer[nSize] = '\0'
        if not doc.LoadXML(pBuffer):
            return False
    else:
        if not doc.Load(OBSERVER_XML):
            return False

    m_mapPos.clear()
    pNodeList = doc.SelectNodeList(OBSERVER_NODE_CAMERA)
    if pNodeList:
        listLen = 0
        pNodeList.get_length(listLen)
        pNode = None
        for i in range(0, listLen):
            pNodeList.get_item(i, pNode)
            if pNode:
                szIndex = [0,]
                szPos = [0,]
                szTarget = [0,]

                doc.GetTextWithAttributeName(pNode, "INDEX", szIndex, len(szIndex))
                doc.GetTextWithAttributeName(pNode, "POS", szPos, len(szPos))
                doc.GetTextWithAttributeName(pNode, "TARGET", szTarget, len(szTarget))

                data: "SObserverCameraData" = None
                data.nIndex = atoi(szIndex)
                data.vPos = Helper_String2V3D(szPos)
                data.vTarget = Helper_String2V3D(szTarget)

                m_mapPos[data.nIndex] = data

                pNode.Release()

        pNodeList.Release()

    doc.Destroy()

    return True
