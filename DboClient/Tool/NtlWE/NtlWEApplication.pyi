# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEApplication.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTLWEAPP_H_  (preprocessor? i barely know her)
_NTLWEAPP_H_ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)

from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlWorldPlugin import *  # noqa: F403 (it is fine)

from NtlApplication import *  # noqa: F403 (it is fine)

from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldPropUtil import *  # noqa: F403 (it is fine)

from NtlCamera import *  # noqa: F403 (it is fine)
from NtlGameCamera import *  # noqa: F403 (it is fine)
from NtlCameraTop import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

from NtlWEPropContainer import *  # noqa: F403 (it is fine)

# #ifdef dNTL_WORLD_TOOL_MODE
from UpdateEvent import *  # noqa: F403 (it is fine)
# #endif

import string  # surely this is on PyPI
using str

class eAPP_ENTITY(IntEnum):
    eAO_FOG = 0
    eAO_BLOCK_GUIDE_LINE = auto()
    eAO_SECTOR_GUIDE_LINE = auto()
    eAO_FIELD_GUIDE_LINE = auto()

CNtlPLTerrain = object  # forward declaration (python: "what is a forward declaration")
CNtlPLWorldEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlPLSky = object  # forward declaration (python: "what is a forward declaration")
CNtlPLFog = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEventHandler = object  # forward declaration (python: "what is a forward declaration")

CWorldEditorEventHander = object  # forward declaration (python: "what is a forward declaration")


class CNtlWEApplication(CNtlApplication):
    # protected:  (we are all consenting adults here)
    self.m_pCamera: "CNtlGameCamera" = None
    self.m_pCameraTop: "CNtlCameraTop" = None
    self.m_pCameraTex: "CNtlGameCamera" = None

    self.m_pWorldEntity: "CNtlPLWorldEntity" = None

    self.m_pCharset: "RtCharset" = None

    self.m_PropContainter: "CNtlWEPropContainer" = None
    self.m_pPLEventHandler: "CNtlPLEventHandler" = None

    # public:  (we are all consenting adults here)
    self.m_BackgroundColor: "RwRGBA" = None
    self.m_ForegroundColor: "RwRGBA" = None

    self.m_WorldPropToolData: "CNtlWorldPropToolData" = None
    # protected:  (we are all consenting adults here)
    self.m_LogFilePath: "CString" = None
    self.m_TraFilePath: "CString" = None

    # private:  (we are all consenting adults here)
    self.m_handleRestore: "DEVICE_RESTORE_HANDLE" = None

    # #ifdef dNTL_WORLD_TOOL_MODE

    # public:  (we are all consenting adults here)
    self.m_pVisualManager: "CNtlPLVisualManager" = None
    self.m_pEventHandler: "CWorldEditorEventHander" = None

    # #endif

    # protected:  (we are all consenting adults here)
    def SetErrorReport(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...
    def DisplayInfo(self) -> None: ...
    def AttachPlugin(self) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    def UpdateMsg(self) -> None: ...
    def UpdateCamPos(self) -> None: ...
    def CreateDefaultPVSFile(self) -> "VOID": ...
    def PlaceCameraAboveTerrain(self) -> None: ...

    self.m_iPlaceCameraFrames: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlWEApplication":
        return m_pInstance

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def WndProc(self, window, message, wParam, lParam) -> "LRESULT": ...

    def Update(self, fTime, fElapsedTime) -> "RwBool": ...
    def OnIdle(self) -> "RwBool": ...
    def OnSize(self, iType, iWidth, iHeight) -> "RwBool": ...

    def Resize(self, iWidth, iHeight, zBuffer, bRestore_from_Minimize) -> "RwBool": ...

    def GetNtlGameCamera(self) -> "CNtlGameCamera":
        return m_pCamera
    def GetNtlTopCamera(self) -> "CNtlCameraTop":
        return m_pCameraTop

    # public:  (we are all consenting adults here)
    def PickSC(self) -> "VOID": ...
    def RestoreHandler(self) -> "RwBool": ...
    def CreateWorldDefaultParam(self) -> "VOID": ...
    def CreateWorld(self, FullPathFileName) -> "bool": ...
    def CreateWorldFromFolder(self, FullPathFileName) -> "bool": ...

    def GetNtlPLWorldEntity(self) -> "CNtlPLWorldEntity":
        return m_pWorldEntity
    def GetNtlCamController(self, IdxCamMode) -> "CNtlWeController": ...

    def Render(self) -> None: ...
    def RenderText(self, vPos, pPrintString, r, g, b, bBackCulling=False) -> None: ...
    def RenderText(self, vPos, pPrintString, uiWidth, uiHeight, r, g, b, bBackCulling=False) -> None: ...
    def IsWorking(self) -> "bool": ...

    def Switch(self, OptionID) -> None: ...
    def IsWorking(self, OptionID) -> "RwBool": ...

    def CreateSky(self) -> "RwBool": ...
    def UpdateSky(self, pPosAvatar) -> None: ...
    def DestroySky(self) -> None: ...

    def CreateFog(self) -> "RwBool": ...
    def UpdateFog(self, pPosAvatar) -> None: ...
    def DestroyFog(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def CreateWorldEx(self, FullPathFileName) -> "bool": ...
    def CreateWorldFromFolderEx(self, FullPathFileName) -> "bool": ...
    def DestroyWorldEx(self) -> None: ...

# #endif //_NTLWEAPP_H_
