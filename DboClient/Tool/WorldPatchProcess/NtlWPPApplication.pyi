# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldPatchProcess/NtlWPPApplication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldPatchProcess/NtlWPPApplication.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlApplication import *  # noqa: F403 (it is fine)

CNtlPLEventHandler = object  # forward declaration (python: "what is a forward declaration")
CNtlPLVisualManager = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPropertyContainer = object  # forward declaration (python: "what is a forward declaration")

CNtlPLWorldEntity = object  # forward declaration (python: "what is a forward declaration")

CNtlPostEffectCamera = object  # forward declaration (python: "what is a forward declaration")

class CNtlWPPApplication(CNtlApplication):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # CNtlApplication
    def CreateSubSystem(self, iWidth, iHeight, zBuffer) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fTime, fElapsedTime) -> "RwBool": ...

    def AttachPlugin(self) -> "RwBool": ...

    # CNtlWPPApplication
    def TestWorldProject(self, pcWorldFullPath, pNtlWorldParam=None) -> "RwBool": ...
    def CreateWorldProject(self, pcWorldFullPath, pcLoadVersion, pcSaveVersion) -> "RwBool": ...
    def DestroyWorldProject(self) -> None: ...

    def GetWorldProjectFieldNum(self, pcWorldFullPath) -> "RwInt32": ...

    def InitPatchLog(self) -> None: ...
    def PrintPatchLog(self, format, *args) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pNtlPLEventHandler: "CNtlPLEventHandler" = None
    self.m_pNtlPLVisualManager: "CNtlPLVisualManager" = None
    self.m_pNtlPLPropertyContainer: "CNtlPLPropertyContainer" = None

    self.m_pNtlPLWorldEntity: "CNtlPLWorldEntity" = None
    self.m_pNtlPostEffectCamera: "CNtlPostEffectCamera" = None

    self.m_strLogFilePath: "str" = None
    self.m_strTraceFilePath: "str" = None
    self.m_strPatchFilePath: "str" = None
