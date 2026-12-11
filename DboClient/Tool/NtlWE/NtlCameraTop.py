# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlCameraTop.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlCameraTop.cpp` (295 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlCameraTop import *  # noqa: F403 (it is fine)
from NtlCameraHelper import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlTimer import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)
from NtlWe import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

import d3d9  # surely this is on PyPI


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
m_fSpeed(10.)
    m_vLookAt.x = 0.
    m_vLookAt.y = 0.0
    m_vLookAt.z = 0.

    m_OldMouseMove.x = 0
    m_OldMouseMove.y = 0

    m_iCameraType = CNtlCameraTop.CAMERA_LOOK_AT
    m_bMouseMoveValidFlag = False


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> "VOID":
    pCameraFrame = RwCameraGetFrame(m_pCamera)
    pM = RwFrameGetMatrix(pCameraFrame)
    pRight = RwMatrixGetRight(pM)
    pUp = RwMatrixGetUp(pM)
    RwV3d pos, invPos

    # Translate the camera back to the rotation origin.
    pos = *RwMatrixGetPos(pM)
    RwV3dNegate(invPos, pos)
    RwFrameTranslate(pCameraFrame, invPos, rwCOMBINEPOSTCONCAT)

    RwFrameSetIdentity(pCameraFrame)
    pRight = RwMatrixGetRight(RwFrameGetMatrix(pCameraFrame))
    RwFrameRotate(pCameraFrame, pRight, 90.0, rwCOMBINEREPLACE)

    vZUnit = [ 0.0, 0.0, 1.0 ]

    # Move along AT and translate back to orginal origin
    RwV3dIncrementScaled(pos, vZUnit, 0.0)
    RwV3dIncrementScaled(pos, RwMatrixGetRight(pM), 0.0)

    pos.y = dGETMGR().GetWorldSectorHeight(pos)

    RwV3dIncrementScaled(pos, RwMatrixGetAt(pM), -300.0)

    ClampTranslation(pos, False)
    RwFrameTranslate(pCameraFrame, pos, rwCOMBINEPOSTCONCAT)

    GetSceneManager().SetSoundListener(None)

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

def ClampTranslation(self, Pos, IsCamMoving) -> None:
    Max: "RwReal" = None
    Min: "RwReal" = None

    if IsCamMoving:
        # 		Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - (dGET_WORLD_PARAM()->WorldFieldSize * 2) - 1);
        # 		Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + (dGET_WORLD_PARAM()->WorldFieldSize * 2) + 1);
        Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1)
        Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1)

    else:
        Max = RwReal(dGET_WORLD_PARAM().WorldValueMax)
        Min = RwReal(dGET_WORLD_PARAM().WorldValueMin)

    CLAMP(Pos.x, Min, Max)
    CLAMP(Pos.y, (CNtlPLGlobal.m_RwCamera.farPlane * 0.5), -(CNtlPLGlobal.m_RwCamera.farPlane * 0.5))
    CLAMP(Pos.z, Min, Max)

def Translation(self, NewPos, pWorldEntity) -> None:
    CurHeight = pWorldEntity.GetWorldSectorHeight(NewPos)

    if NewPos.y < CurHeight + 10.0:
        NewPos.y = CurHeight + 10.0

    RwFrameTranslate(RwCameraGetFrame(m_pCamera), NewPos, rwCOMBINEREPLACE)

def Update(self) -> None:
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

    # Translate the camera back to the rotation origin.
    pos = *RwMatrixGetPos(pM)
    RwV3dNegate(invPos, pos)
    RwFrameTranslate(pCameraFrame, invPos, rwCOMBINEPOSTCONCAT)

    RwFrameSetIdentity(pCameraFrame)
    pRight = RwMatrixGetRight(RwFrameGetMatrix(pCameraFrame))
    RwFrameRotate(pCameraFrame, pRight, 90.0, rwCOMBINEREPLACE)

    vZUnit = [ 0.0, 0.0, 1.0 ]

    # Move along AT and translate back to orginal origin
    RwV3dIncrementScaled(pos, vZUnit, m_CameraFrontBackSpeed)
    RwV3dIncrementScaled(pos, RwMatrixGetRight(pM), m_CameraStrafeSpeed)
    RwV3dIncrementScaled(pos, RwMatrixGetAt(pM), (float(dGET_MOUSE().GetWheelMovement()) / 100.0))

    if CNtlPLGlobal.m_IsMinimapRendering:
        ClampTranslation(pos, False)
    else:
        ClampTranslation(pos, True)

    pos.y = 512.0
    RwFrameTranslate(pCameraFrame, pos, rwCOMBINEPOSTCONCAT)


    m_fXAngle = 0.0
    m_fYAngle = 0.0
    m_CameraFrontBackSpeed = 0.0
    m_CameraStrafeSpeed = 0.0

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

    if m_iCameraType == CNtlCameraTop.CAMERA_LOOK_AT:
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

        if dGET_MOUSE().GetWheelMovement() or m_CameraFrontBackSpeed != 0.0 or m_CameraStrafeSpeed != 0.0 or m_fXAngle != 0.0 or m_fYAngle != 0.0 or CNtlPLGlobal.m_IsMinimapRendering:
            # Translate the camera back to the rotation origin.
            pos = *RwMatrixGetPos(pM)
            RwV3dNegate(invPos, pos)
            RwFrameTranslate(pCameraFrame, invPos, rwCOMBINEPOSTCONCAT)

            RwFrameSetIdentity(pCameraFrame)
            pRight = RwMatrixGetRight(RwFrameGetMatrix(pCameraFrame))
            RwFrameRotate(pCameraFrame, pRight, 90.0, rwCOMBINEREPLACE)

            vZUnit = [ 0.0, 0.0, 1.0 ]

            # Move along AT and translate back to orginal origin
            RwV3dIncrementScaled(pos, vZUnit, m_CameraFrontBackSpeed)
            RwV3dIncrementScaled(pos, RwMatrixGetRight(pM), m_CameraStrafeSpeed)
            RwV3dIncrementScaled(pos, RwMatrixGetAt(pM), (float(dGET_MOUSE().GetWheelMovement()) / 100.0))

            if CNtlPLGlobal.m_IsMinimapRendering:
                ClampTranslation(pos, False)
            else:
                ClampTranslation(pos)

            pos.y = 512.0
            RwFrameTranslate(pCameraFrame, pos, rwCOMBINEPOSTCONCAT)


            m_fXAngle = 0.0
            m_fYAngle = 0.0
            m_CameraFrontBackSpeed = 0.0
            m_CameraStrafeSpeed = 0.0
    elif m_iCameraType == CNtlCameraTop.CAMERA_FREE:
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

def SetZoomDist(self, fZoom) -> None:
    dGET_MOUSE().SetWheelMovement(short(fZoom))
