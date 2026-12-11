# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/ToolCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/ToolCamera.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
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
from NtlPLCharacter import *  # noqa: F403 (it is fine)

MIN_DELTA_EPLISION = 0.00000001

class CNtlGameCamera(CNtlCamera):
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
    self.m_fOldSmoothYAngle: "RwReal" = None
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
    self.m_bMouseMoveValidFlag: "RwBool" = None
    self.m_pTarget: "CNtlPLCharacter" = None
    # public:  (we are all consenting adults here)
    def HandleMouse(self, fAngleX, fAngleY) -> None: ...
    def HandleMouse(self, fDeltaZ) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def MouseDownHandler(self, uiMouseData) -> "int": ...
    def MouseMoveHandler(self, uiMouseData) -> "int": ...
    def MouseWheelHandler(self, uiMouseData) -> "int": ...
    def KeyboardDownHandler(self, uiKeyData) -> "int": ...

# #endif
