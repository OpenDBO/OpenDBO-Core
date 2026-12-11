# -*- coding: utf-8 -*-
"""
DboClient/Client/Camera/NtlGameCamera.py

Python module, lovingly hand-ported from `DboClient/Client/Camera/NtlGameCamera.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

from NtlGameCamera import *  # noqa: F403 (it is fine)
from NtlCameraHelper import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

def __init__(self):
    m_fDistance(10.),
m_fMinDistance(2.),
m_fMaxDistance(20.),
m_fPrefDistance(10.),
m_fSmoothDistance(0.025),

m_fXAngle(-10.0),
m_fMinXAngle(-89.0),
m_fMaxXAngle(89.0),
m_fPrefXAngle(-10.0),
m_fSmoothXAngle(0.05),

m_fYAngle(0.),
m_fMinYAngle(-180.),
m_fMaxYAngle(180.),
m_fPrefYAngle(0.),
m_fSmoothYAngle(0.05),

m_pTarget(None),
m_fLookAtHeight(1.4),
m_bCameraRotateFlag(False),
m_bTargetMoveFlag(False)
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

    RegisterMsg (g_EventAvatarMoveStart, "g_EventAvatarMoveStartStr", "SNtlEventAvatarMove")
    RegisterMsg (g_EventAvatarMoveEnd, "g_EventAvatarMoveEndStr", "SNtlEventAvatarMove")

    RegisterMsg (g_EventCameraMoveStart, "g_EventCameraMoveStartStr", "SNtlCameraMove")
    RegisterMsg (g_EventCameraMoveEnd, "g_EventCameraMoveEndStr", "SNtlCameraMove")

    LinkMsg(g_EventAvatarMoveStart, 0)
    LinkMsg(g_EventAvatarMoveEnd, 0)


def __del__(self):
    if m_pCachedMatrix != None:
        RwMatrixDestroy(m_pCachedMatrix)
        m_pCachedMatrix = None

    CInputHandler.GetInstance().UnLinkMouseWheel(m_handleMouseWheel)
    CInputHandler.GetInstance().UnLinkMouseMove(m_handleMouseMove)
    CInputHandler.GetInstance().UnLinkMouseDown(m_handleMouseDown)
    CInputHandler.GetInstance().UnLinkKeyDown(m_handleKeyDown)

    UnLinkMsg(g_EventAvatarMoveStart)
    UnLinkMsg(g_EventAvatarMoveEnd)

    UnRegisterMsg (g_EventAvatarMoveEnd)
    UnRegisterMsg (g_EventAvatarMoveStart)

    UnRegisterMsg (g_EventCameraMoveStart)
    UnRegisterMsg (g_EventCameraMoveEnd)


def HandleMouse(self, fAngleX, fAngleY) -> None:
    m_fPrefYAngle = m_fYAngle + fAngleY
    m_fPrefXAngle = m_fXAngle + fAngleX


def HandleMouse(self, fDeltaZ) -> None:
    m_fPrefDistance = m_fDistance + fDeltaZ

def MouseWheelHandler(self, uiMouseData) -> "int":
    pData = uiMouseData
    HandleMouse(-pData.zDelta * 0.05)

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
    pass  # TODO(snake): port the rest of this
    #
    # if(m_iCameraType == ECameraType::CAMERA_LOOK_AT)
    # {
    # float deltaDistance = (m_fPrefDistance - m_fDistance) * m_fSmoothDistance;
    # float deltaXAngle   = (m_fPrefXAngle - m_fXAngle) * m_fSmoothXAngle;
    # float deltaYAngle   = (m_fPrefYAngle - m_fYAngle) * m_fSmoothYAngle;
    #
    # m_fXAngle += deltaXAngle;
    # if (m_fXAngle > m_fMaxXAngle) m_fXAngle = m_fMaxXAngle;
    # if (m_fXAngle < m_fMinXAngle) m_fXAngle = m_fMinXAngle;
    #
    # m_fYAngle += deltaYAngle;
    #
    # m_fDistance += deltaDistance;
    # if (m_fDistance > m_fMaxDistance) m_fDistance = m_fMaxDistance;
    # if (m_fDistance < m_fMinDistance) m_fDistance = m_fMinDistance;
    #
    # RwV3d x_Axis = { 1.f, 0.f, 0.f};
    # RwV3d y_Axis = { 0.f, 1.f, 0.f};
    #
    # RwMatrixSetIdentity(m_pCachedMatrix);
    #
    # RwV3d camPos;
    # camPos.x = 0.f;
    # camPos.y = 0.f;
    # camPos.z = m_fDistance;
    # RwMatrixTranslate (m_pCachedMatrix, &camPos, rwCOMBINEREPLACE);			    // Position
    # RwMatrixRotate (m_pCachedMatrix, &x_Axis, m_fXAngle, rwCOMBINEPOSTCONCAT);	// Pitch
    # RwMatrixRotate (m_pCachedMatrix, &y_Axis, m_fYAngle, rwCOMBINEPOSTCONCAT);	// Heading
    #
    # RwMatrixUpdate(m_pCachedMatrix);
    # camPos.x = m_pCachedMatrix->pos.x + m_vLookAt.x;
    # camPos.y = m_pCachedMatrix->pos.y + m_vLookAt.y;
    # camPos.z = m_pCachedMatrix->pos.z + m_vLookAt.z;
    #
    # RwV3d eyeVector = { 0.f, -1.f, 0.f };
    # CNtlCamera::LookAt(m_pRwCamera, &camPos, &m_vLookAt, &eyeVector);
    #
    # if(m_pTarget)
    # {
    # m_vLookAt    = m_pTarget->GetPosition();
    # m_vLookAt.y += m_fLookAtHeight;
    #
    # if(m_bTargetMoveFlag)
    # {
    # m_fPrefYAngle = m_pTarget->GetAngleY()-180.f;
    # }
    # }
    # }
    # else if(m_iCameraType == ECameraType::CAMERA_FREE)
    # {
    # float XAngleDelta = (m_fPrefXAngle - m_fXAngle) * m_fSmoothXAngle;
    # float YAngleDelta = (m_fPrefYAngle - m_fYAngle) * m_fSmoothYAngle;
    # float ZTransDelta = (m_fPrefDistance - m_fDistance) * m_fSmoothDistance;
    #
    # CNtlCameraHelper::CameraRotation(m_pRwCamera, XAngleDelta, YAngleDelta);
    # CNtlCameraHelper::CameraTranslateAt(m_pRwCamera, ZTransDelta);
    # }

def HandleEvents(self, pMsg) -> None:

    if pMsg.Id == g_EventAvatarMoveStart:
        m_bTargetMoveFlag = True

        m_fOldSmoothYAngle = m_fSmoothYAngle
        m_fSmoothYAngle = m_fOldSmoothYAngle / 5.
    elif pMsg.Id == g_EventAvatarMoveEnd:
        m_bTargetMoveFlag = False

        #占쏙옙占쏙옙 占싱듸옙占쏙옙 Angle占쏙옙 占쏙옙占쏙옙占쏙옙 占싼댐옙.
        m_fPrefYAngle = m_fYAngle
        m_fSmoothYAngle = m_fOldSmoothYAngle

    #
    # else if(pMsg.Id == g_EventAvatarRotateStart)
    # {
    # SNtlEventAvatarRotate* pData = (SNtlEventAvatarRotate *)pMsg.pData;
    #
    # m_bTargetCharacterRotate = pData->bRotate;
    # }
    # else if(pMsg.Id == g_EventAvatarRotateEnd)
    # {
    # SNtlEventAvatarRotate* pData = (SNtlEventAvatarRotate *)pMsg.pData;
    # m_bTargetCharacterRotate = pData->bRotate;
    # }
