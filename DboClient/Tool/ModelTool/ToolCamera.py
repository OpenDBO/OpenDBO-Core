# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ToolCamera.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/ToolCamera.cpp` (166 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
m_fMinDistance(0.),
m_fMaxDistance(30.),
m_fPrefDistance(3.),
m_fSmoothDistance(0.1),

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
m_fLookAtHeight(1.)
    m_pCachedMatrix = RwMatrixCreate()
    m_vLookAt.x = 0.
    m_vLookAt.y = m_fLookAtHeight
    m_vLookAt.z = 0.


    m_handleMouseWheel = CInputHandler.GetInstance().LinkMouseWheel(self, CNtlGameCamera.MouseWheelHandler)
    m_handleMouseMove = CInputHandler.GetInstance().LinkMouseMove(self, CNtlGameCamera.MouseMoveHandler)
    m_handleMouseDown = CInputHandler.GetInstance().LinkMouseDown(self, CNtlGameCamera.MouseDownHandler)
    m_handleMouseUp = CInputHandler.GetInstance().LinkMouseUp(self, CNtlGameCamera.MouseUpHandler)
    m_handleKeyDown = CInputHandler.GetInstance().LinkKeyDown(self, CNtlGameCamera.KeyboardDownHandler)
    m_bMouseMoveValidFlag = False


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
    HandleMouse(-pData.zDelta * 0.005)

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
    return True

def MouseDownHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    if pData.uiFlags & MK_LBUTTON:
        m_OldMouseMove.x = pData.iPosX
        m_OldMouseMove.y = pData.iPosY
        m_bMouseMoveValidFlag = True

    return True

def MouseUpHandler(self, uiMouseData) -> "int":
    m_bMouseMoveValidFlag = False

    return True

def KeyboardDownHandler(self, uiKeyData) -> "int":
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
    camPos.x = m_pCachedMatrix.pos.x + m_vLookAt.x
    camPos.y = m_pCachedMatrix.pos.y + m_vLookAt.y
    camPos.z = m_pCachedMatrix.pos.z + m_vLookAt.z

    eyeVector = [ 0., -1., 0. ]
    CNtlCamera.SetLookAt(m_pRwCamera, camPos, m_vLookAt, eyeVector)

    if m_pTarget:
        m_vLookAt = m_pTarget.GetPosition()
        m_vLookAt.y += m_fLookAtHeight
