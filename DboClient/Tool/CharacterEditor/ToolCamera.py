# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/ToolCamera.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/ToolCamera.cpp` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
##include "NtlSharedCommon.h"
from ToolCamera import *  # noqa: F403 (it is fine)

def __init__(self):
    m_fDistance(3.),
m_fMinDistance(2.),
m_fMaxDistance(20.),
m_fPrefDistance(3.),
m_fSmoothDistance(0.015),

m_fXAngle(-40.0),
m_fMinXAngle(-89.0),
m_fMaxXAngle(89.0),
m_fPrefXAngle(-40.0),
m_fSmoothXAngle(0.05),

m_fYAngle(0.),
m_fMinYAngle(-180.),
m_fMaxYAngle(180.),
m_fPrefYAngle(0.),
m_fSmoothYAngle(0.05),

m_pTarget(None),
m_fLookAtHeight(0.7)
    m_pCachedMatrix = RwMatrixCreate()
    m_vLookAt.x = 0.
    m_vLookAt.y = m_fLookAtHeight
    m_vLookAt.z = 0.

    m_iCameraType = ECameraType.CAMERA_LOOK_AT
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
    m_fPrefYAngle = m_fYAngle + fAngleY
    m_fPrefXAngle = m_fXAngle + fAngleX


def HandleMouse(self, fDeltaZ) -> None:
    m_fPrefDistance = m_fDistance + fDeltaZ

def MouseWheelHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    HandleMouse(-pData.zDelta * 0.01)

    return True

def MouseMoveHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if not (pData.uiFlags & MK_LBUTTON):
        return 1

    if m_bMouseMoveValidFlag:
        delta: "RwV2d" = None
        delta.x = (m_OldMouseMove.x - pData.iPosX)
        delta.y = (m_OldMouseMove.y - pData.iPosY)
        HandleMouse(delta.y, delta.x)

        m_OldMouseMove.x = pData.iPosX
        m_OldMouseMove.y = pData.iPosY
    else:
        m_bMouseMoveValidFlag = True

    return True

def MouseDownHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.uiFlags & MK_LBUTTON:
        m_OldMouseMove.x = pData.iPosX
        m_OldMouseMove.y = pData.iPosY

    return True

def KeyboardDownHandler(self, uiKeyData) -> "int":
    return True

def Update(self, fElapsed) -> None:
    if m_iCameraType == ECameraType.CAMERA_LOOK_AT:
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
        camPos.y = 0.
        camPos.z = m_fDistance
        RwMatrixTranslate (m_pCachedMatrix, camPos, rwCOMBINEREPLACE)  # Position
        RwMatrixRotate (m_pCachedMatrix, x_Axis, m_fXAngle, rwCOMBINEPOSTCONCAT)  # Pitch
        RwMatrixRotate (m_pCachedMatrix, y_Axis, m_fYAngle, rwCOMBINEPOSTCONCAT)  # Heading

        RwMatrixUpdate(m_pCachedMatrix)
        camPos.x = m_pCachedMatrix.pos.x + m_vLookAt.x
        camPos.y = m_pCachedMatrix.pos.y + m_vLookAt.y
        camPos.z = m_pCachedMatrix.pos.z + m_vLookAt.z

        eyeVector = [ 0., -1., 0. ]
        CNtlCamera.LookAt(m_pRwCamera, camPos, m_vLookAt, eyeVector)

        if m_pTarget:
            m_vLookAt = m_pTarget.GetPosition()
            m_vLookAt.y += m_fLookAtHeight
    elif m_iCameraType == ECameraType.CAMERA_FREE:
        XAngleDelta = (m_fPrefXAngle - m_fXAngle) * m_fSmoothXAngle
        YAngleDelta = (m_fPrefYAngle - m_fYAngle) * m_fSmoothYAngle
        ZTransDelta = (m_fPrefDistance - m_fDistance) * m_fSmoothDistance

        #CNtlCameraHelper::CameraRotation(m_pRwCamera, XAngleDelta, YAngleDelta);
        #CNtlCameraHelper::CameraTranslateAt(m_pRwCamera, ZTransDelta);
