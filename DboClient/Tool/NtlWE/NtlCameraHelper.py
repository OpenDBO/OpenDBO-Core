# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlCameraHelper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlCameraHelper.cpp` (134 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ..NtlCameraHelper import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

#
# Camera 자신을 좌,우 상,하로 움직인다.
# \param *pCamera 회전하고자 하는 Camera
# \param turn Yaw
# \param tilt Pitch
# \return 성공 유무
def CameraRotation(self, pCamera, turn, tilt) -> "RwBool":
    NTL_FUNCTION("CNtlCameraHelper::CameraRotation" )
    NTL_ASSERT( pCamera != None, "pCamera == NULL")

    if pCamera == None:
        NTL_RETURN(False)

    cameraFrame: "RwFrame" = None
    RwV3d delta, pos, *right

    totalTilt = 0.0
    Yaxis = [0.0, 1.0, 0.0]

    #
    # Limit the camera's tilt so that it never quite reaches
    # exactly +90 or -90 degrees...
    if totalTilt + tilt > 89.0:
        tilt = 89.0 - totalTilt

    elif totalTilt + tilt < -89.0:
        tilt = -89.0 - totalTilt

    totalTilt += tilt

    cameraFrame = RwCameraGetFrame(pCamera)

    #
    # Remember where the camera is...
    pos = *RwMatrixGetPos(RwFrameGetMatrix(cameraFrame))

    #
    # Remove the translation component...
    RwV3dScale(delta, pos, -1.0)
    RwFrameTranslate(cameraFrame, delta, rwCOMBINEPOSTCONCAT)

    #
    # Rotate to the new direction...
    right = RwMatrixGetRight(RwFrameGetMatrix(cameraFrame))
    RwFrameRotate(cameraFrame, right, tilt, rwCOMBINEPOSTCONCAT)
    RwFrameRotate(cameraFrame, Yaxis, -turn, rwCOMBINEPOSTCONCAT)

    #
    # Put the camera back to where it was...
    RwFrameTranslate(cameraFrame, pos, rwCOMBINEPOSTCONCAT)

    NTL_RETURN(True)



#
# Camera의 AtVector 방향으로 이동을 시킨다
# \param *pCamera 이동하고자 하는 Camera
# \param delta 회전 각도
# \return 성공유무
def CameraTranslateAt(self, pCamera, delta) -> "RwBool":
    NTL_FUNCTION("CNtlCameraHelper::CameraTranslateAt" )
    NTL_ASSERT( pCamera != None, "pCamera == NULL")

    if pCamera == None:
        return False

    frame: "RwFrame" = None
    at = [ 0, 0, 1]

    frame = RwCameraGetFrame(pCamera)
    at = *RwMatrixGetAt(RwFrameGetMatrix(frame))

    RwV3dScale(at, at, delta )
    RwFrameTranslate(frame, at, rwCOMBINEPOSTCONCAT)

    NTL_RETURN(True)


#
# Camera를 Vector만큼 이동을 시킨다.
# \param *pCamera 이동하고자 하는 Camera
# \param *pDelta Camera의 이동값.
# \return 성공유무
def CameraTranslate(self, pCamera, delta) -> "RwBool":
    NTL_FUNCTION("CNtlCameraHelper::CameraTranslate" )
    NTL_ASSERT( pCamera != None, "pCamera == NULL")
    NTL_ASSERT( delta != None, "delta == NULL")

    if pCamera == None or delta == None:
        return False

    offset: "RwV3d" = None
    cameraFrame: "RwFrame" = None
    cameraMatrix: "RwMatrix" = None
    RwV3d *at, *up, *right

    cameraFrame = RwCameraGetFrame(pCamera)
    cameraMatrix = RwFrameGetMatrix(cameraFrame)

    at = RwMatrixGetAt(cameraMatrix)
    up = RwMatrixGetUp(cameraMatrix)
    right = RwMatrixGetRight(cameraMatrix)

    offset.x = delta.x * right.x + delta.y * up.x + delta.z * at.x
    offset.y = delta.x * right.y + delta.y * up.y + delta.z * at.y
    offset.z = delta.x * right.z + delta.y * up.z + delta.z * at.z

    RwFrameTranslate(cameraFrame, offset, rwCOMBINEPOSTCONCAT)

    NTL_RETURN(True)
