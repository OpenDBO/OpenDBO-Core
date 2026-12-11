# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ToolCamera.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ToolCamera.cpp` (377 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
##include "NtlSharedCommon.h"
from NtlPLApi import *  # noqa: F403 (it is fine)
from ToolCamera import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)

def __init__(self):
    m_fDistance(3.),
m_fMinDistance(0.),
m_fMaxDistance(250.),
m_fPrefDistance(3.),
m_fSmoothDistance(0.1),
m_fRatioDistance(2.0),

m_fXAngle(-40.0),
m_fMinXAngle(-89.0),
m_fMaxXAngle(89.0),
m_fPrefXAngle(-40.0),
m_fSmoothXAngle(0.2),

m_fYAngle(0.),
m_fMinYAngle(-180.),
m_fMaxYAngle(180.),
m_fPrefYAngle(0.),
m_fSmoothYAngle(0.2),

m_pTarget(None),
m_fLookAtHeight(1.),
m_fStageAngle(0.),
m_bFreeCamera(False)
    m_pCachedMatrix = RwMatrixCreate()
    m_vLookAt.x = 0.
    m_vLookAt.y = m_fLookAtHeight
    m_vLookAt.z = 0.
    m_vStage = ZeroAxis

    m_vLookAtDelta = ZeroAxis
    m_vCamOffset = m_vLookAtOffset = ZeroAxis

    m_handleMouseWheel = CInputHandler.GetInstance().LinkMouseWheel(self, CNtlGameCamera.MouseWheelHandler)
    m_handleMouseMove = CInputHandler.GetInstance().LinkMouseMove(self, CNtlGameCamera.MouseMoveHandler)
    m_handleMouseDown = CInputHandler.GetInstance().LinkMouseDown(self, CNtlGameCamera.MouseDownHandler)
    m_handleMouseUp = CInputHandler.GetInstance().LinkMouseUp(self, CNtlGameCamera.MouseUpHandler)
    m_handleKeyDown = CInputHandler.GetInstance().LinkKeyDown(self, CNtlGameCamera.KeyboardDownHandler)
    m_bMouseMoveValidFlag = False
    m_bMouseMoveMButtonFlag = False


def __del__(self):
    if m_pCachedMatrix != None:
        RwMatrixDestroy(m_pCachedMatrix)
        m_pCachedMatrix = None

    CInputHandler.GetInstance().UnLinkMouseWheel(m_handleMouseWheel)
    CInputHandler.GetInstance().UnLinkMouseMove(m_handleMouseMove)
    CInputHandler.GetInstance().UnLinkMouseDown(m_handleMouseDown)
    CInputHandler.GetInstance().UnLinkMouseUp(m_handleMouseUp)

    CInputHandler.GetInstance().UnLinkKeyDown(m_handleKeyDown)

def HandleMouse(self, fAngleX, fAngleY) -> None:
    m_fPrefYAngle = m_fYAngle + fAngleY
    m_fPrefXAngle = m_fXAngle + fAngleX


def HandleMouse(self, fDeltaZ) -> None:
    m_fPrefDistance = m_fDistance + fDeltaZ

def MouseWheelHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.zDelta > 0:
        HandleMouse(-m_fSmoothDistance * m_fRatioDistance)
    else:
        HandleMouse(m_fSmoothDistance * m_fRatioDistance)


    return True

def MouseMoveHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    #if( !(pData->uiFlags & MK_LBUTTON) )
    #	return 1;

    if m_bMouseMoveValidFlag:
        delta: "RwV2d" = None
        delta.x = (m_OldMouseMove.x - pData.iPosX)
        delta.y = (m_OldMouseMove.y - pData.iPosY)
        HandleMouse(delta.y, delta.x)

        m_OldMouseMove.x = pData.iPosX
        m_OldMouseMove.y = pData.iPosY

    if m_bMouseMoveMButtonFlag:
        delta: "RwV2d" = None
        delta.x = (m_OldMouseMove.x - pData.iPosX)
        delta.y = (m_OldMouseMove.y - pData.iPosY)

        if delta.x < 0:
            OnPanning(MOVE_RIGHT)
        elif delta.x > 0:
            OnPanning(MOVE_LEFT)

        if delta.y > 0:
            OnPanning(MOVE_UP)
        elif delta.y < 0:
            OnPanning(MOVE_DOWN)

        m_OldMouseMove.x = pData.iPosX
        m_OldMouseMove.y = pData.iPosY

    return True

def MouseDownHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.uiFlags & MK_LBUTTON:
        m_OldMouseMove.x = pData.iPosX
        m_OldMouseMove.y = pData.iPosY
        m_bMouseMoveValidFlag = True
    elif pData.uiFlags & MK_MBUTTON:
        m_OldMouseMove.x = pData.iPosX
        m_OldMouseMove.y = pData.iPosY
        m_bMouseMoveMButtonFlag = True

    return True

def MouseUpHandler(self, uiMouseData) -> "int":
    m_bMouseMoveValidFlag = False
    m_bMouseMoveMButtonFlag = False

    return True

def KeyboardDownHandler(self, uiKeyData) -> "int":
    pData = uiKeyData

    match pData.uiChar:
        case 'W':
            if m_bFreeCamera:
                OnPanning(MOVE_FORWARD)
        else:
            HandleMouse(-m_fSmoothDistance * m_fRatioDistance)
        break
        case 'S':
            if m_bFreeCamera:
                OnPanning(MOVE_BACKWARD)
        else:
            HandleMouse(m_fSmoothDistance * m_fRatioDistance)
        break
        case 'A':
            OnPanning(MOVE_LEFT)
        break
        case 'D':
            OnPanning(MOVE_RIGHT)
        break
        case 'Q':
            OnPanning(MOVE_UP)
        break
        case 'E':
            OnPanning(MOVE_DOWN)
        break
    return True

def Update(self, fElapsed) -> None:
    deltaDistance = (m_fPrefDistance - m_fDistance) * m_fSmoothDistance
    deltaXAngle = (m_fPrefXAngle - m_fXAngle) * m_fSmoothXAngle
    deltaYAngle = (m_fPrefYAngle - m_fYAngle) * m_fSmoothYAngle

    m_fXAngle += deltaXAngle
    if m_fXAngle > m_fMaxXAngle:
        m_fXAngle = m_fMaxXAngle
    if m_fXAngle < m_fMinXAngle:
        m_fXAngle = m_fMinXAngle

    m_fYAngle += deltaYAngle

    m_fDistance += deltaDistance
    if m_fDistance > m_fMaxDistance:
        m_fDistance = m_fMaxDistance
    if m_fDistance < m_fMinDistance:
        m_fDistance = m_fMinDistance

    x_Axis = [ 1., 0., 0.]
    y_Axis = [ 0., 1., 0.]

    RwMatrixSetIdentity(m_pCachedMatrix)

    camPos: "RwV3d" = None
    camPos.x = 0.
    camPos.y = -0.0
    camPos.z = m_fDistance
    RwMatrixTranslate (m_pCachedMatrix, camPos, rwCOMBINEREPLACE)  # Position
    RwMatrixRotate (m_pCachedMatrix, x_Axis, m_fXAngle, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (m_pCachedMatrix, y_Axis, m_fYAngle, rwCOMBINEPOSTCONCAT)  # Heading

    RwMatrixUpdate(m_pCachedMatrix)
    m_vLookAt = m_vLookAt + m_vLookAtDelta
    camPos = m_pCachedMatrix.pos + m_vLookAt
    m_vLookAtDelta.x = 0.0
    m_vLookAtDelta.y = 0.0
    m_vLookAtDelta.z = 0.0

    # 카메라 셰이크용 오프셋
    camPos += m_vCamOffset
    vLookAt = m_vLookAt + m_vLookAtOffset
    eyeVector = [ 0., -1., 0. ]

    API_PL_CameraLookAt(m_pCamera, camPos, vLookAt, eyeVector)

    if m_pTarget:
        m_vLookAt = m_pTarget.GetPosition()
        m_vLookAt.y += m_fLookAtHeight

def SetLeftView(self) -> None:
    m_fPrefXAngle = 0.0
    m_fPrefYAngle = m_fStageAngle + 90.0

def SetRightView(self) -> None:
    m_fPrefXAngle = 0.0
    m_fPrefYAngle = m_fStageAngle - 90.0

def SetFrontView(self) -> None:
    m_fPrefXAngle = 0.0
    m_fPrefYAngle = m_fStageAngle

def SetRearView(self) -> None:
    m_fPrefXAngle = 0.0
    m_fPrefYAngle = m_fStageAngle + 180.0

def SetTopView(self) -> None:
    m_fPrefXAngle = -90.0
    m_fPrefYAngle = m_fStageAngle

def SetBottomView(self) -> None:
    m_fPrefXAngle = 90.0
    m_fPrefYAngle = m_fStageAngle

def OnPanning(self, eMove) -> None:
    pCameraFrame = RwCameraGetFrame(m_pCamera)
    pCameraMatrix = RwFrameGetMatrix(pCameraFrame)
    rightVec = RwMatrixGetRight(pCameraMatrix)
    upVec = RwMatrixGetUp(pCameraMatrix)
    lookVec = RwMatrixGetAt(pCameraMatrix)

    fSmooth = m_fSmoothDistance * 0.5

    match eMove:
        case MOVE_LEFT:
            m_vLookAtDelta += (*rightVec * fSmooth * m_fRatioDistance)
        break
        case MOVE_RIGHT:
            m_vLookAtDelta -= (*rightVec * fSmooth * m_fRatioDistance)
        break
        case MOVE_UP:
            m_vLookAtDelta += (*upVec * fSmooth * m_fRatioDistance)
        break
        case MOVE_DOWN:
            m_vLookAtDelta -= (*upVec * fSmooth * m_fRatioDistance)
        break
        case MOVE_FORWARD:
            m_vLookAtDelta += (*lookVec * fSmooth * m_fRatioDistance)
        break
        case MOVE_BACKWARD:
            m_vLookAtDelta -= (*lookVec * fSmooth * m_fRatioDistance)
        break

def SetDistance(self, fDistance) -> None:
    m_fPrefDistance = fDistance
    m_vLookAtDelta = ZeroAxis
    m_vLookAt = m_vStage
    m_vLookAt.y += 1.0

def SetStage(self, vPos, fAngleY) -> None:
    # the look-at and the heading move with the stage, what the user set stays relative to it
    m_vLookAt.x += vPos.x - m_vStage.x
    m_vLookAt.y += vPos.y - m_vStage.y
    m_vLookAt.z += vPos.z - m_vStage.z
    m_vStage = vPos

    m_fYAngle += fAngleY - m_fStageAngle
    m_fPrefYAngle += fAngleY - m_fStageAngle
    m_fStageAngle = fAngleY

def SetEnableFreeCamera(self, bEnable) -> None:
    m_bFreeCamera = bEnable

    if not bEnable:
        m_vLookAt = m_vStage
        m_vLookAtDelta = ZeroAxis
def SetCameraOffset(self, vOffset) -> None:
    if CModelToolApplication.GetInstance().GetCameraShakeDisable():
        return

    m_vCamOffset = vOffset

def SetCameraLookAtOffset(self, vOffset) -> None:
    if CModelToolApplication.GetInstance().GetCameraShakeDisable():
        return

    m_vLookAtOffset = vOffset
