# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboApplication.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBO_APPLICATION__  (preprocessor? i barely know her)
__DBO_APPLICATION__ = True

from NtlApplication import *  # noqa: F403 (it is fine)
from NtlLogic import *  # noqa: F403 (it is fine)
from NtlRender import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from NtlPLEventHandler import *  # noqa: F403 (it is fine)



CSoundManager = object  # forward declaration (python: "what is a forward declaration")
CFModSound = object  # forward declaration (python: "what is a forward declaration")
CNtlCamera = object  # forward declaration (python: "what is a forward declaration")
CNtlPLVisualManager = object  # forward declaration (python: "what is a forward declaration")
CStageManager = object  # forward declaration (python: "what is a forward declaration")
CDumpCmdManager = object  # forward declaration (python: "what is a forward declaration")
CDboEventHandler = object  # forward declaration (python: "what is a forward declaration")



class CDboApplication(CNtlApplication):
    # protected:  (we are all consenting adults here)

    self.m_pCamera: "CNtlCamera" = None

    self.m_pCharset: "RtCharset" = None
    self.m_BackgroundColor: "RwRGBA" = None
    self.m_ForegroundColor: "RwRGBA" = None

    self.m_pStageMgr: "CStageManager" = None
    self.m_pVisualManager: "CNtlPLVisualManager" = None
    self.m_PropContainter: "CNtlPLPropertyContainer" = None

    self.m_DboGlobal: "CDboGlobal" = None
    self.m_pPLEventHandler: "CNtlPLEventHandler" = None
    self.m_pDboEventHandler: "CDboEventHandler" = None
    self.m_pDumpManager: "CDumpCmdManager" = None

    self.m_pGamma: "CNtlGammaController" = None

    #
    self.m_dwPrevLMouseDownTime: "DWORD" = None
    self.m_dwPrevRMouseDownTime: "DWORD" = None
    RwChar m_OutputText[2][256]

    self.m_hInstance: "HANDLE" = None
    self.m_bMouseBackgroundCapture: "RwBool" = None

    # window changes made while the game loading thread runs, applied once it is gone
    self.m_bPendingResize: "RwBool" = None
    self.m_bPendingResizeRestore: "RwBool" = None
    self.m_bPendingToggleFullMode: "RwBool" = None

    self.m_fLastClientInfoUpdate: "float" = None
    self.m_lastClientInfoSent: "DBOTIME" = None


    # protected:  (we are all consenting adults here)

    def SetErrorReport(self) -> None: ...  #/< Error Report(Bug Trap)관련 설정을 한다.

    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...
    def PreTranslateMessage(self, window, message, wParam, lParam) -> "LRESULT": ...
    def Update(self, fTime, fElapsedTime) -> "RwBool": ...

    def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool": ...
    def ApplyPendingWindowChange(self) -> None: ...
    def SetApplicationMinMax(self, lpmmi) -> None: ...

    def DisplayInfo(self) -> None: ...
    def DisplayFps(self) -> None: ...
    def AttachPlugin(self) -> "RwBool": ...

    def RegisterMainWindowClass(self, processInstance) -> "bool": ...  #/< 윈도우 등록 함수를 오버라이딩 한다.
    def SetGammaRamp(self, fGamma) -> None: ...

    def CanExitApp(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def SetRenderEnable(self, bRender) -> None: ...

    def GetCamera(self) -> "CNtlCamera":
        NTL_ASSERT( m_pCamera != None, "m_pCamera == NULL")
        return m_pCamera

    def GetWinInstance(self) -> "HANDLE":
        return m_hInstance

    def Create(self, hInstance, posX, posY, sizeX, sizeY, bFullScreen) -> "RwBool": ...

# #endif
