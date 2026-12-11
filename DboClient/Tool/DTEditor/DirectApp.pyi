# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectApp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectApp.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DIRECT_APP_H_  (preprocessor? i barely know her)
__DIRECT_APP_H_ = True

# renderware
from rtcharse import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)
from NtlLogic import *  # noqa: F403 (it is fine)

# presentation
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLEventHandler import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventHandler import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlFSMLookAtManager import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)

CNtlPLDummyWorld = object  # forward declaration (python: "what is a forward declaration")
CNtlGameCameraManager = object  # forward declaration (python: "what is a forward declaration")
CCinematicGui = object  # forward declaration (python: "what is a forward declaration")

class CDirectApplication(CNtlApplication):
    # protected:  (we are all consenting adults here)

    self.m_pCharset: "RtCharset" = None
    self.m_BackgroundColor: "RwRGBA" = None
    self.m_ForegroundColor: "RwRGBA" = None

    # woody1019
    self.m_pWorldEntity: "CNtlPLWorldEntity" = None
    self.m_pCamera: "CNtlCamera" = None

    self.m_pVisualManager: "CNtlPLVisualManager" = None
    self.m_pPropContainter: "CNtlPLPropertyContainer" = None
    self.m_pPLEventHandler: "CNtlPLEventHandler" = None

    self.m_pAvatar: "CNtlSobAvatar" = None

    #------------------------------------------------------
    # gui
    self.m_pCinematicGui: "CCinematicGui" = None

    #

    self.m_bFirstInWorld: "RwBool" = None
    self.m_uiMoveFlags: "RwUInt32" = None
    self.m_dwPrevLMouseDownTime: "DWORD" = None
    self.m_dwPrevRMouseDownTime: "DWORD" = None
    RwChar m_OutputText[2][256]


    # public:  (we are all consenting adults here)
    self.m_vAvatarInitPos: "RwV3d" = None


    # protected:  (we are all consenting adults here)

    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...

    def Update(self, fTime, fElapsedTime) -> "RwBool": ...
    def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool": ...

    def AttachPlugin(self) -> "RwBool": ...

    def CreateWorld(self, vAvatarPos, pWorldName) -> None: ...
    def CreteAvatarInfo(self, vPos) -> None: ...
    def CreateAvatar(self) -> None: ...
    def DeleteAvatar(self) -> None: ...

    def UpdateWorld(self) -> None: ...
    def UpdateSoundListener(self) -> None: ...

    def SplineRender(self) -> None: ...
    def RenderGrid(self) -> None: ...

    def DisplayInfo(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def PreTranslateMessage(self, window, message, wParam, lParam) -> "LRESULT": ...

    def OnIdle(self) -> None: ...
    def OnResize(self, uiWidth, uiHeight, zBuffer) -> None: ...

    def GetCamera(self) -> "CNtlCamera":
        NTL_ASSERT( m_pCamera != None, "m_pCamera == NULL")
        return m_pCamera

    def OnTeleport(self, fTeleportX, fTeleportZ) -> None: ...
    def OnWorldChange(self) -> None: ...
    def OnAvatarChange(self) -> None: ...
    def OnMobCreate(self) -> None: ...

    def GetMoveFlags(self) -> "RwUInt32":
        return m_uiMoveFlags

    # public:  (we are all consenting adults here)

    def ActionMapKeyboardMove(self, uiMoveFlags) -> "int": ...


# #endif
