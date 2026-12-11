# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleApp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleApp.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _2DPARTICLE_APP_H_  (preprocessor? i barely know her)
_2DPARTICLE_APP_H_ = True

# renderware
from rtcharse import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)

# gui
from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)
from gui_particle_doc import *  # noqa: F403 (it is fine)
from gui_line_renderer import *  # noqa: F403 (it is fine)

# APP
from PathPoint import *  # noqa: F403 (it is fine)
from PathManager import *  # noqa: F403 (it is fine)

g_pGuiMgr: "gui.CGUIManager" = None  #/< Gui Manager

class C2DParticleApplication(CNtlApplication):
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

    def Load(self, groupname) -> None: ...
    def Play(self, bRepeat) -> None: ...

    # ParticleBox Offset
    def SetParticleBoxOffsetXY(self, nOffsetX, nOffsetY) -> None: ...
    def SetParticleBoxMoveXY(self, nMovedX, nMovedY) -> None: ...

    def GetPBOffsetX(self) -> "int": ...
    def GetPBOffsetY(self) -> "int": ...

    self.m_pInstance: "C2DParticleApplication" = None
    def GetInstance(self) -> "C2DParticleApplication":
        return m_pInstance

    # protected:  (we are all consenting adults here)

    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...

    def Update(self, fTime, fElapsedTime) -> "RwBool": ...

    def PreRender(self) -> None: ...
    def AfterRender(self) -> None: ...

    def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool": ...

    def AttachPlugin(self) -> "RwBool": ...

    def DisplayInfo(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pCharset: "RtCharset" = None  #/< Renderware chracter set
    self.m_BackgroundColor: "RwRGBA" = None  #/< Background color(배경색)
    self.m_ForegroundColor: "RwRGBA" = None  #/< Foreground color(전경색)

    self.m_pCamera: "CNtlCamera" = None  #/< Main Camera

    self.m_pResMgr: "gui.CResourceManager" = None  #/< Resource Manager
    self.m_pSurMgr: "gui.CSurfaceManager" = None  #/< Surface Manager

    self.m_pPbComp: "gui.CParticleBox" = None

    self.m_bRMouseDown: "RwBool" = None
    self.m_nOldX: "RwInt32" = None
    self.m_nOldY: "RwInt32" = None

    self.m_eSrcBlend: "RwBlendFunction" = None
    self.m_eDestBlend: "RwBlendFunction" = None

def GetParticleApp() -> "C2DParticleApplication":
    return C2DParticleApplication.GetInstance()

# #endif
