# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldPathEngineManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldPathEngineManager.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ntlworldcommon import *  # noqa: F403 (it is fine)

CNtlWorldPathEngineManager = object  # forward declaration (python: "what is a forward declaration")

class CNtlWorldPathEngineManager:
    # protected:  (we are all consenting adults here)
    self.g_pNtlWorldPathEngineManager: "CNtlWorldPathEngineManager" = None

    # protected:  (we are all consenting adults here)
    self.m_iChunkSize: "RwInt32" = None
    self.m_iChunkNum: "RwInt32" = None
    self.m_bPathEngineMode: "RwBool" = None
    self.m_bNeedUpdate: "RwBool" = None
    self.m_pIm3dVertices: "RwIm3DVertex" = None
    self.m_RenderVerticesNum: "RwInt32" = None

    self.m_iSLmtX: "RwInt32" = None
    self.m_iELmtX: "RwInt32" = None
    self.m_iSLmtZ: "RwInt32" = None
    self.m_iELmtZ: "RwInt32" = None

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlWorldPathEngineManager":
        return g_pNtlWorldPathEngineManager
    def CreateInstance(self) -> None: ...
    def DestroyInstance(self) -> None: ...

    def GetPathEngineMode(self) -> "RwBool":
        return m_bPathEngineMode
    def SetPathEngineMode(self, bMode) -> None:
        m_bPathEngineMode = bMode

    def SetChunkSize(self, iChunkSize) -> None: ...
    def GetChunkSize(self) -> "RwInt32":
        return m_iChunkSize
    def GetChunkNum(self) -> "RwInt32":
        return m_iChunkNum

    def LoadSwapFile(self, iSectorIdx, pPEData) -> "RwBool": ...
    def SaveSwapFile(self, iSectorIdx, pPEData) -> "RwBool": ...

    def GetHeight(self, vPos) -> "RwReal": ...
    def GetPathEngineData(self, vPos) -> "RwReal": ...
    def SetPathEngineData(self, vPos, fHeight) -> None: ...

    def RenderLmt(self, iSLmtX, iELmtX, iSLmtZ, iELmtZ) -> None: ...
    def Render(self) -> None: ...
