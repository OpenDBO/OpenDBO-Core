# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWeAvatarController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWeAvatarController.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ceventhandler import *  # noqa: F403 (it is fine)
from NtlWeController import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

from InputHandler import *  # noqa: F403 (it is fine)

class CNtlWeAvatarController(CNtlWeController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class _SCameraAutoRotate:
        self.bActive: "RwBool" = None
        self.fDelta: "RwReal" = None
        self.fCurr: "RwReal" = None

    self.m_sRotCharBack: "SCameraAutoRotate" = None
    self.m_bLButtonMoveFlag: "RwBool" = None
    self.m_iOldLButtonMouseX: "RwInt32" = None
    self.m_iOldLButtonMouseY: "RwInt32" = None

    self.m_bRButtonMoveFlag: "RwBool" = None
    self.m_iOldRButtonMouseX: "RwInt32" = None
    self.m_iOldRButtonMouseY: "RwInt32" = None

    self.m_bChangeHeadingFlag: "RwBool" = None
    self.m_fChangeHeadingUpdateTime: "RwReal" = None

    self.m_handleMouseWheel: "INPUT_HANDLE" = None
    self.m_handleMouseMove: "INPUT_HANDLE" = None
    self.m_handleMouseDown: "INPUT_HANDLE" = None
    self.m_handleMouseUp: "INPUT_HANDLE" = None

    self.m_uiCurMoveFlags: "RwUInt32" = None

    self.m_pVisualManager: "CNtlPLVisualManager" = None
    self.m_pWeAvatar: "CNtlSobAvatar" = None
    self.m_pCamera: "CNtlCamera" = None

    self.m_bFirstCreate: "RwBool" = None
    self.m_bAvatarCreate: "RwBool" = None

    self.m_fZoomDist: "float" = None
    # private:  (we are all consenting adults here)
    def CalcCameraRotateSensitivity(self, iPosX, iPosY, iMouseDeltaX, iMouseDeltaY) -> None: ...
    def CalcCameraRotateToCharBack(self) -> None: ...
    def UpdateCameraRotateToCharBack(self, fElapsed) -> None: ...

    def MouseUpRBtnHandler(self, pData) -> None: ...
    def MouseMoveRBtnHandler(self, pData) -> None: ...

    def ActionMapKeyboardMove(self, uiMoveFlags) -> "int": ...
    def ActionJump(self, uiMoveFlags) -> "int": ...

    def MouseWheelHandler(self, uiMouseData) -> "int": ...
    def MouseMoveHandler(self, uiMouseData) -> "int": ...
    def MouseDownHandler(self, uiMouseData) -> "int": ...
    def MouseUpHandler(self, uiMouseData) -> "int": ...

    # public:  (we are all consenting adults here)
    def Init(self) -> "VOID": ...
    def CreateControl(self, pCamera, pVisualManager) -> None: ...
    def UpdateControl(self, fElapsed) -> None: ...
    def DestroyControl(self) -> None: ...

    def CreateWeAvatar(self) -> None: ...
    def SetVisibleWeAvatar(self, bFlag) -> None: ...

    def SetActive(self, bFlag) -> None: ...

    def SetFov(self, fFov) -> None: ...
    def SetSpeed(self, fSpeed) -> None: ...

    def SetZoomDist(self, fZoom) -> None: ...
    def SetPosition(self, pPos) -> None: ...

    def GetInstance(self) -> "CNtlWeAvatarController": ...
