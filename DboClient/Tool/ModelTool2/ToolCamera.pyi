# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ToolCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ToolCamera.h` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLCamera.h
# Author		: agebreak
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
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

MIN_DELTA_EPLISION = 0.00000001

class CNtlGameCamera(CNtlPostEffectCamera):
    # public:  (we are all consenting adults here)
    class ECameraMove(IntEnum):
        MOVE_UP = auto()
        MOVE_DOWN = auto()
        MOVE_LEFT = auto()
        MOVE_RIGHT = auto()
        MOVE_FORWARD = auto()
        MOVE_BACKWARD = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def HandleMouse(self, fAngleX, fAngleY) -> None: ...
    def HandleMouse(self, fDeltaZ) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def MouseDownHandler(self, uiMouseData) -> "int": ...
    def MouseUpHandler(self, uiMouseData) -> "int": ...
    def MouseMoveHandler(self, uiMouseData) -> "int": ...
    def OnPanning(self, eMove) -> None: ...
    def MouseWheelHandler(self, uiMouseData) -> "int": ...
    def KeyboardDownHandler(self, uiKeyData) -> "int": ...

    def SetLeftView(self) -> None: ...  #/< 모델의 왼쪽을 비춘다.
    def SetFrontView(self) -> None: ...  #/< 모델의 정면을 비춘다.
    def SetTopView(self) -> None: ...  #/< 모델의 위쪽을 비춘다.
    def SetRightView(self) -> None: ...  #/< 모델의 오른쪽을 비춘다.
    def SetRearView(self) -> None: ...  #/< 모델의 뒤쪽을 비춘다.
    def SetBottomView(self) -> None: ...  #/< 모델의 밑을 비춘다.
    def SetEnableFreeCamera(self, bEnable) -> None: ...  #/< 프리 카메라 On/Off
    def GetEnableFreeCamera(self) -> "RwBool":
        return m_bFreeCamera

    def SetDistance(self, fDistance) -> None: ...  #/< 거리를 설정한다.
    def GetDistance(self) -> "RwReal":
        return m_fDistance

    def SetStage(self, vPos, fAngleY) -> None: ...  #/< where the models stand and the way they face: the camera looks there, its presets turn with them

    def GetRatioDistance(self) -> "RwReal":  #/< 거리 비율을 반환한다.
        return m_fRatioDistance
    def SetRatioDistance(self, fRatioDistance) -> None:  #/< 거리 비율을 설정한다
        m_fRatioDistance = fRatioDistance

    def SetCameraOffset(self, vOffset) -> None: ...
    def SetCameraLookAtOffset(self, vOffset) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_fDistance: "RwReal" = None  #Camera와 Target과의 거리
    self.m_bFreeCamera: "RwBool" = None  # 프리 카메라 플래그

    self.m_fMaxDistance: "RwReal" = None
    self.m_fMinDistance: "RwReal" = None
    self.m_fSmoothDistance: "RwReal" = None
    self.m_fPrefDistance: "RwReal" = None
    self.m_fRatioDistance: "RwReal" = None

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
    self.m_vLookAtDelta: "RwV3d" = None
    self.m_fLookAtHeight: "RwReal" = None
    self.m_vStage: "RwV3d" = None  #/< foot of the models, on the ground of the world
    self.m_fStageAngle: "RwReal" = None  #/< the way the models face, the camera presets are measured from it
    # 카메라 셰이크 적용
    self.m_vCamOffset: "RwV3d" = None
    self.m_vLookAtOffset: "RwV3d" = None

    self.m_handleMouseWheel: "INPUT_HANDLE" = None
    self.m_handleMouseMove: "INPUT_HANDLE" = None
    self.m_handleMouseDown: "INPUT_HANDLE" = None
    self.m_handleMouseUp: "INPUT_HANDLE" = None
    self.m_handleKeyDown: "INPUT_HANDLE" = None

    self.m_OldMouseMove: "RwV2d" = None
    self.m_bMouseMoveValidFlag: "RwBool" = None
    self.m_bMouseMoveMButtonFlag: "RwBool" = None
    self.m_pTarget: "CNtlPLCharacter" = None


# #endif
