# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlGameCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlGameCamera.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLCamera.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: NTl Camera
#
# Desc         :
#
# #ifndef __NTL_GAME_CAMERA__  (preprocessor? i barely know her)
__NTL_GAME_CAMERA__ = True


from NtlCamera import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlSLEventHandler import *  # noqa: F403 (it is fine)
from NtlWeController import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

_AXIS_X = [ 1.0, 0.0, 0.0 ]
_AXIS_Y = [ 0.0, 1.0, 0.0 ]
_AXIS_Z = [ 0.0, 0.0, 1.0 ]

CNtlPLWorldEntity = object  # forward declaration (python: "what is a forward declaration")

class CNtlGameCamera(CNtlPostEffectCamera, CNtlWeController, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class ECameraType(IntEnum):
        CAMERA_LOOK_AT = auto()
        CAMERA_FREE = auto()
        CAMERA_SPLINE = auto()

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_fDistance: "RwReal" = None  #Camera와 Target과의 거리

    self.m_fMaxDistance: "RwReal" = None
    self.m_fMinDistance: "RwReal" = None
    self.m_fSmoothDistance: "RwReal" = None
    self.m_fPrefDistance: "RwReal" = None

    self.m_fXAngle: "RwReal" = None
    self.m_fMaxXAngle: "RwReal" = None
    self.m_fMinXAngle: "RwReal" = None
    self.m_fSmoothXAngle: "RwReal" = None
    self.m_fPrefXAngle: "RwReal" = None

    self.m_fYAngle: "RwReal" = None
    self.m_fMaxYAngle: "RwReal" = None
    self.m_fMinYAngle: "RwReal" = None
    self.m_fSmoothYAngle: "RwReal" = None
    self.m_fPrefYAngle: "RwReal" = None

    self.m_pCachedMatrix: "RwMatrix" = None

    self.m_vLookAt: "RwV3d" = None
    self.m_fLookAtHeight: "RwReal" = None

    self.m_iCameraType: "ECameraType" = None

    self.m_handleMouseWheel: "INPUT_HANDLE" = None
    self.m_handleMouseMove: "INPUT_HANDLE" = None
    self.m_handleMouseDown: "INPUT_HANDLE" = None
    self.m_handleKeyDown: "INPUT_HANDLE" = None

    self.m_OldMouseMove: "RwV2d" = None
    self.m_bMouseMoveValidFlag: "bool" = None

    self.m_pTargetCharacter: "CNtlPLCharacter" = None

    # public:  (we are all consenting adults here)
    self.m_CameraFrontBackSpeed: "RwReal" = None
    self.m_CameraStrafeSpeed: "RwReal" = None
    self.m_CameraUpDownSpeed: "RwReal" = None
    self.m_fSpeed: "RwReal" = None
    # public:  (we are all consenting adults here)
    def Init(self) -> "VOID": ...
    def HandleMouse(self, fAngleX, fAngleY) -> None: ...
    def HandleMouse(self, fDeltaZ) -> None: ...
    def ClampTranslation(self, Pos, IsCamMoving=True) -> None: ...

    def MouseDownHandler(self, uiMouseData) -> "int": ...
    def MouseMoveHandler(self, uiMouseData) -> "int": ...
    def MouseWheelHandler(self, uiMouseData) -> "int": ...
    def KeyboardDownHandler(self, uiKeyData) -> "int": ...

    def HandleEvents(self, pMsg) -> None: ...
    def Translation(self, NewPos, pWorldEntity) -> None: ...

    def UpdateControl(self, fElasped) -> None: ...
    def DestroyControl(self) -> None:
        pass

    def SetFov(self, fFov) -> None: ...
    def SetSpeed(self, fSpeed) -> None: ...

    def SetZoomDist(self, fZoom) -> None:
        pass
    def GetZoomDist(self) -> "float":
        return 0.0

# #endif
