# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlGameCamera.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlGameCamera.cpp` (288 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlGameCamera import *  # noqa: F403 (it is fine)
from NtlCameraHelper import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlTimer import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)

import d3d9  # surely this is on PyPI

dEPSILON = 0.000001

def __init__(self):
    m_fDistance(100.),
m_fMaxDistance(35000.),
m_fMinDistance(200.),
m_fPrefDistance(10000.),
m_fSmoothDistance(0.025),
m_fXAngle(0.0),
m_fMaxXAngle(90.0),
m_fMinXAngle(-90.0),
#m_fPrefXAngle(45.0f),
m_fPrefXAngle(0.0),
m_fSmoothXAngle(0.025),
m_fYAngle(0.),
m_fMaxYAngle(180.),
m_fMinYAngle(-180.),
m_fPrefYAngle(0.),
m_fSmoothYAngle(0.025),
m_pTargetCharacter(None),
m_fLookAtHeight(140.),
m_CameraFrontBackSpeed(0.0),
m_CameraStrafeSpeed(0.0),
m_CameraUpDownSpeed(0.0),
m_fSpeed(10.)
    m_pCachedMatrix = RwMatrixCreate()
    m_vLookAt.x = 0.
    m_vLookAt.y = 0.0
    m_vLookAt.z = 0.

    m_OldMouseMove.x = 0
    m_OldMouseMove.y = 0

    m_iCameraType = CNtlGameCamera.CAMERA_LOOK_AT
    m_handleMouseWheel = CInputHandler.GetInstance().LinkMouseWheel(self, CNtlGameCamera.MouseWheelHandler)
    m_handleMouseMove = CInputHandler.GetInstance().LinkMouseMove(self, CNtlGameCamera.MouseMoveHandler)
    m_handleMouseDown = CInputHandler.GetInstance().LinkMouseDown(self, CNtlGameCamera.MouseDownHandler)
    m_handleKeyDown = CInputHandler.GetInstance().LinkKeyDown(self, CNtlGameCamera.KeyboardDownHandler)
    m_bMouseMoveValidFlag = False


def __del__(self):
    if m_pCachedMatrix != None:
        RwMatrixDestroy(m_pCachedMatrix)
        m_pCachedMatrix = None

    CInputHandler.GetInstance().UnLinkMouseWheel(m_handleMouseWheel)
    CInputHandler.GetInstance().UnLinkMouseMove(m_handleMouseMove)
    CInputHandler.GetInstance().UnLinkMouseDown(m_handleMouseDown)
    CInputHandler.GetInstance().UnLinkKeyDown(m_handleKeyDown)


def HandleMouse(self, fAngleX, fAngleY) -> None:
    m_fYAngle = fAngleY
    m_fXAngle = fAngleX

    if m_fPrefXAngle > m_fMaxXAngle:
        m_fPrefXAngle = m_fMaxXAngle
    if m_fPrefXAngle < m_fMinXAngle:
        m_fPrefXAngle = m_fMinXAngle


def HandleMouse(self, fDeltaZ) -> None:
    m_fPrefDistance = m_fPrefDistance + fDeltaZ
    if m_fPrefDistance > m_fMaxDistance:
        m_fPrefDistance = m_fMaxDistance
    if m_fPrefDistance < m_fMinDistance:
        m_fPrefDistance = m_fMinDistance

def MouseWheelHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    HandleMouse(-pData.zDelta*5.0)

    return True

def MouseMoveHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if not (pData.uiFlags & MK_RBUTTON):
        return 1


    if m_bMouseMoveValidFlag:
        delta: "RwV2d" = None
        delta.x = m_OldMouseMove.x - pData.iPosX
        delta.y = m_OldMouseMove.y - pData.iPosY
        HandleMouse(delta.y, delta.x)

        m_OldMouseMove.x = RwReal(pData.iPosX)
        m_OldMouseMove.y = RwReal(pData.iPosY)
    else:
        m_bMouseMoveValidFlag = True

    return True

def MouseDownHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.uiFlags & MK_RBUTTON:
        m_OldMouseMove.x = RwReal(pData.iPosX)
        m_OldMouseMove.y = RwReal(pData.iPosY)

    return True

def KeyboardDownHandler(self, uiKeyData) -> "int":
    pData = uiKeyData

    return True

def ClampTranslation(self, Pos, IsCamMoving) -> None:
    Max: "RwReal" = None
    Min: "RwReal" = None

    if IsCamMoving:
        #Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - RwCameraGetFarClipPlane(m_pCamera) - 1);
        #Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + RwCameraGetFarClipPlane(m_pCamera) + 1);
        Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1)
        Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1)
    else:
        Max = RwReal(dGET_WORLD_PARAM().WorldValueMax)
        Min = RwReal(dGET_WORLD_PARAM().WorldValueMin)

    CLAMP(Pos.x, Min, Max)
    #CLAMP(Pos.y, Min, Max);
    CLAMP(Pos.z, Min, Max)

def Translation(self, NewPos, pWorldEntity) -> None:
    CurHeight = pWorldEntity.GetWorldSectorHeight(NewPos)

    if NewPos.y < CurHeight + 10.0:
        NewPos.y = CurHeight + 10.0

    RwFrameTranslate(RwCameraGetFrame(m_pCamera), NewPos, rwCOMBINEREPLACE)

def HandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateControl(self, fElapsed) -> None:
    # reset poly counts;
    # dGET_WORLD_PARAM()->WorldPolyCnt = 0;

    CurSpeed = m_fSpeed * fElapsed

    # Critical exception could occur on Fields Block System
    CLAMP(CurSpeed, 0, dGET_WORLD_PARAM().WorldSectorSize)

    if dKEY(DIK_W):
        m_CameraFrontBackSpeed = CurSpeed
    if dKEY(DIK_S):
        m_CameraFrontBackSpeed = -CurSpeed
    if dKEY(DIK_A):
        m_CameraStrafeSpeed = CurSpeed
    if dKEY(DIK_D):
        m_CameraStrafeSpeed = -CurSpeed
    if dKEY(DIK_Q):
        m_CameraUpDownSpeed = CurSpeed
    if dKEY(DIK_E):
        m_CameraUpDownSpeed = -CurSpeed

    if m_iCameraType == CNtlGameCamera.CAMERA_LOOK_AT:
        pCameraFrame = RwCameraGetFrame(m_pCamera)
        pM = RwFrameGetMatrix(pCameraFrame)
        pRight = RwMatrixGetRight(pM)
        pUp = RwMatrixGetUp(pM)
        RwV3d pos, invPos

        # Translate the camera back to the rotation origin.
        pos = *RwMatrixGetPos(pM)

        deltaXAngle = (m_fPrefXAngle - m_fXAngle)
        deltaYAngle = (m_fPrefYAngle - m_fYAngle)

        if m_fXAngle > m_fMaxXAngle:
            m_fXAngle = m_fMaxXAngle
        if m_fXAngle < m_fMinXAngle:
            m_fXAngle = m_fMinXAngle

        #RwReal CurHeight = pWorldEntity->GetWorldSectorHeight(pos);

        if dOKEY(DIK_DIVIDE):
            #CNtlMath::MathRwV3dAssign(RwMatrixGetAt(pM), RwMatrixGetAt(pM)->x * 0.001f, -1.0f, RwMatrixGetAt(pM)->z * 0.001f);
            #RwV3dNormalize(RwMatrixGetAt(pM), RwMatrixGetAt(pM));

            CNtlMath.MathRwV3dAssign(RwMatrixGetAt(pM), 0.0, -1.0, 0.0)

            RwV3dCrossProduct(RwMatrixGetUp(pM), RwMatrixGetAt(pM), RwMatrixGetRight(pM))
            RwV3dNormalize(RwMatrixGetUp(pM), RwMatrixGetUp(pM))

            RwFrameUpdateObjects(pCameraFrame)
        elif dGET_MOUSE().GetWheelMovement() or m_CameraFrontBackSpeed != 0.0 or m_CameraStrafeSpeed != 0.0 or m_fXAngle != 0.0 or m_fYAngle != 0.0 or m_CameraUpDownSpeed != 0.0:
            # Translate the camera back to the rotation origin.
            pos = *RwMatrixGetPos(pM)
            RwV3dNegate(invPos, pos)
            RwFrameTranslate(pCameraFrame, invPos, rwCOMBINEPOSTCONCAT)

            # Rotate camera
            yAxis = [0.0, 1.0, 0.0]
            RwFrameRotate(pCameraFrame, pRight, -m_fXAngle / 10.0, rwCOMBINEPOSTCONCAT)
            RwFrameRotate(pCameraFrame, yAxis, m_fYAngle / 10.0, rwCOMBINEPOSTCONCAT)

            # Move along AT and translate back to orginal origin
            RwV3dIncrementScaled(pos, RwMatrixGetAt(pM), m_CameraFrontBackSpeed)
            RwV3dIncrementScaled(pos, RwMatrixGetRight(pM), m_CameraStrafeSpeed)
            RwV3dIncrementScaled(pos, CNtlPLGlobal.m_vYAxisV3, m_CameraUpDownSpeed)

            #if(pos.y < CurHeight + 10.0f)
            #	pos.y = CurHeight + 10.0f;
            ClampTranslation(pos)
            RwFrameTranslate(pCameraFrame, pos, rwCOMBINEPOSTCONCAT)

            m_fXAngle = 0.0
            m_fYAngle = 0.0
            m_CameraFrontBackSpeed = 0.0
            m_CameraStrafeSpeed = 0.0
            m_CameraUpDownSpeed = 0.0
    elif m_iCameraType == CNtlGameCamera.CAMERA_FREE:
        XAngleDelta = (m_fPrefXAngle - m_fXAngle) * m_fSmoothXAngle
        YAngleDelta = (m_fPrefYAngle - m_fYAngle) * m_fSmoothYAngle
        ZTransDelta = (m_fPrefDistance - m_fDistance) * m_fSmoothDistance

        CNtlCameraHelper.CameraRotation(m_pCamera, XAngleDelta, YAngleDelta)
        CNtlCameraHelper.CameraTranslateAt(m_pCamera, ZTransDelta)

    GetSceneManager().GetWorld().SetPlayerPosition(*RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(m_pCamera))))

def SetFov(self, fFov) -> None:
    SetCalcFov(fFov)

def SetSpeed(self, fSpeed) -> None:
    m_fSpeed = fSpeed
    dGET_WORLD_PARAM().WorldCamSpeedPerSec = fSpeed

def Init(self) -> "VOID":
    GetSceneManager().SetSoundListener(None)
