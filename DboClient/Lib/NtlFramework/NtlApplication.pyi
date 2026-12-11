# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlApplication.h` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLApplication
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: NTl Application
#
# Desc         :
#
# #ifndef __NTL_APPLICATION__  (preprocessor? i barely know her)
__NTL_APPLICATION__ = True

from NtlCamera import *  # noqa: F403 (it is fine)
from NtlTimer import *  # noqa: F403 (it is fine)
from NtlGammaController import *  # noqa: F403 (it is fine)

NTL_APP_SCREEN_WIDTH = 1024
NTL_APP_SCREEN_HEIGHT = 768
NTL_APP_BIT_DEPTH = 32

# TRUE : FULLSCREEN, FALSE : WINDOW
NTL_DEBUG_WINDOW_MODE = False

kMainWindowClassName = _T("DragonBall")
kMainWindowName = _T("OpenDBO")
def MainWndProc(hWnd, message, wParam, lParam) -> "LRESULT CALLBACK": ...

# typedef RwTexture*	(*CallTextureLoad)(const RwChar *pPath, const RwChar *pFileName, const RwChar *pMaskName)
#typedef RwBool		(*CallTextureLoadPath)(const RwChar* pInPath, RwChar** ppOutPath, RwInt32* pOutPathSize);

def LinkTextureLoad(fn, fnPath=None*/) -> None: ...
def UnLinkTextureLoad() -> None: ...

#
# \ingroup Toolkit
# Applicaton를 생성하기 위한 Base Class 이다.
#
#

# typedef void(*fpFuncErrorHandler)(const char *pError)

class CNtlApplication:
    # public:  (we are all consenting adults here)

    self.m_uiFrameRate: "RwUInt32" = None

    # protected:  (we are all consenting adults here)

    self.m_hWnd: "HWND" = None
    self.m_hAccel: "HACCEL" = None

    self.m_wndStyle: "DWORD" = None
    self.m_wndFlags: "UINT" = None
    self.m_hWndInsertAfter: "HWND" = None
    self.m_bMinimized: "RwBool" = None
    self.m_bFullScreen: "RwBool" = None
    self.m_iBitDepth: "RwInt32" = None
    self.m_iWindowPosX: "RwInt32" = None  # Window X
    self.m_iWindowPosY: "RwInt32" = None  # Window Y
    self.m_iWindowWidth: "RwInt32" = None  # Window Width
    self.m_iWindowHeight: "RwInt32" = None  # Window Height
    self.m_iScreenWidth: "RwInt32" = None  # Actual screen width
    self.m_iScreenHeight: "RwInt32" = None  # Actual screen height
    self.m_iUserWidth: "RwInt32" = None  # The width chosen by the user
    self.m_iUserHeight: "RwInt32" = None  # The height chosen by the user

    self.m_fTime: "RwReal" = None
    self.m_fElapsedTime: "RwReal" = None

    self.m_bQuit: "RwBool" = None

    self.m_bRenderEnable: "RwBool" = None  # Render가 가능 한지

    #The Unique Application Instance
    self.m_pInstance: "CNtlApplication" = None

    self.m_fFps: "RwReal" = None
    self.m_bShowFps: "bool" = None
    self.m_bVSync: "bool" = None

    self.m_pGammaController: "CNtlGammaController" = None

    # protected:  (we are all consenting adults here)

    def RegisterMainWindowClass(self, processInstance) -> "bool": ...
    def CreateMainWindow(self, processInstance, posX, posY, sizeX, sizeY, bFullScreen=False) -> "HWND": ...
    def Update(self) -> "RwBool": ...

    def SelectVideoMode(self) -> "RwBool": ...

    def RsInstallFileSystem(self) -> "RwBool": ...
    def SetChangeDefaultMode(self) -> "RwBool": ...

    def ChangeWindowStyle(self, bFullScreen) -> None: ...

    def IsDefaultWindowResolution(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, hInstance, posX, posY, sizeX, sizeY, bFullScreen=False) -> "RwBool": ...
    def Create(self, hHandle, bFullScreen=False) -> "RwBool": ...

    def MessagePump(self) -> "int": ...

    def WndProc(self, window, message, wParam, lParam) -> "LRESULT": ...

    def GetVideoMode(self, bFullScreen, iWidth, iHeight, iBitDepth) -> "RwInt32": ...
    def GetBestVideoMode(self, bFullScreen, iWidth, iHeight, iBitDepth) -> "RwInt32": ...
    def SetGammaRamp(self, fGamma) -> None: ...
    def ChangeVideoMode(self, iWidth, iHeight, iBitDepth) -> None: ...

    def ToggleFullMode(self) -> "RwBool": ...
    def SetShowFps(self, bFlag) -> None:
        m_bShowFps = bFlag
    def SetFrameRate(self, uiFrameRate) -> None:
        m_uiFrameRate = uiFrameRate
    def SetVSync(self, bVSync) -> None:
        m_bVSync = bVSync
    def IsVSync(self) -> "bool":
        return m_bVSync
    # flags for RwCameraShowRaster: the driver resets the device once when vsync changes
    def GetShowRasterFlags(self) -> "RwUInt32":
        return m_bVSync ? rwRASTERFLIPWAITVSYNC : 0

    def GetInstance(self) -> "CNtlApplication":
        return m_pInstance
    def GetHWnd(self) -> "HWND":
        return m_hWnd
    def GetFps(self) -> "RwReal":
        return m_fFps
    def GetWindowWidth(self) -> "RwInt32":
        return m_iWindowWidth
    def GetWindowHeight(self) -> "RwInt32":
        return m_iWindowHeight
    def GetScreenWidth(self) -> "RwInt32":
        return m_iScreenWidth
    def GetScreenHeight(self) -> "RwInt32":
        return m_iScreenHeight
    def GetUserWidth(self) -> "RwInt32":
        return m_iUserWidth
    def GetUserHeight(self) -> "RwInt32":
        return m_iUserHeight
    def GetBitDepth(self) -> "RwInt32":
        return m_iBitDepth
    def IsFullScreen(self) -> "RwBool":
        return m_bFullScreen
    def IsShowFPS(self) -> "bool":
        return m_bShowFps

    def GetWindowPosX(self) -> "RwInt32":
        return m_iWindowPosX
    def GetWindowPosY(self) -> "RwInt32":
        return m_iWindowPosY

    def SetQuit(self, quit=True) -> None:
        m_bQuit = quit

    def CanExitApp(self) -> "RwBool":
        return True

    def GetCamera(self) -> "CNtlCamera":
        return None

    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def Destroy(self) -> None: ...
    def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool": ...
    def SetApplicationMinMax(self, lpmmi) -> None: ...

    def SetRenderEnable(self, bRender) -> None:
        m_bRenderEnable = bRender
    def GetRenderEnable(self) -> "RwBool":
        return m_bRenderEnable

    # protected:  (we are all consenting adults here)

    def AttachPlugin(self) -> "RwBool": ...
    def RegisterImageLoader(self) -> "RwBool": ...
    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...
    def Update(self, fTime, fElapsedTime) -> "RwBool": ...
    def FixedWindowSizing(self, wParam, lParam) -> "RwBool": ...


    # public:  (we are all consenting adults here)

    def PreTranslateMessage(self, window, message, wParam, lParam) -> "LRESULT":
        return 0


# #endif
