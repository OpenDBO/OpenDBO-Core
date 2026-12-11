# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlOccluderManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlOccluderManager.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

COccluderProxy = object  # forward declaration (python: "what is a forward declaration")
CNtlPLOccluder_Base = object  # forward declaration (python: "what is a forward declaration")

class CNtlOccluderManager:
    # public:  (we are all consenting adults here)
    VEC_OCC = list
    VEC_OCC_IT = VEC_OCC.iterator

    PAIR_PROXY = std.pair<COccluderProxy, RwUInt32>
    VEC_PROXY = list
    VEC_PROXY_IT = VEC_PROXY.iterator

    MAP_OCC = dict
    MAP_OCC_IT = MAP_OCC.iterator

    # protected:  (we are all consenting adults here)
    self.g_pOccluderManager: "CNtlOccluderManager" = None

    self.m_mapOccluder: "MAP_OCC" = None
    self.m_vecOccluderVisibility: "VEC_OCC" = None

    self.m_fErrorPos: "RwV3d" = None
    self.m_fErrorTime: "RwReal" = None
    self.m_fErrorPoint: "RwReal" = None

    self.m_bActivation: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlOccluderManager":
        return g_pOccluderManager
    def CreateInstance(self) -> None: ...
    def DestroyInstance(self) -> None: ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> "RwBool": ...

    def RegisterOccluder(self, pPLOccluder) -> "RwBool": ...
    def UnRegisterOccluder(self, pPLOccluder) -> None: ...
    def ClearOccluderProxyList(self, pPLOccluder) -> None: ...
    def ClearAllOccluderProxyList(self) -> None: ...

    def RegisterProxyInOccluder(self, pPLOccluder, pOccluderProxy) -> None: ...
    def UnRegisterProxyInOccluder(self, pOccluderProxy) -> None: ...

    def OccluderQuery(self, pOccluderProxy, EOccluderQueryType, eFlag, pData, uiTestCnt) -> "RwBool": ...
    def OccluderQuery(self, eType, eFlag, pData, iNum) -> "RwBool": ...

    def AddOccluderVisiblity(self, pPLOccluder) -> None: ...

    def SetActivation(self, bActivation) -> None: ...
    def GetActivation(self) -> "RwBool":
        return m_bActivation
    def GetErrorPoint(self) -> "RwReal":
        return m_fErrorPoint

    def GetOccluderCulledNum(self, pPLOccluder) -> "RwInt32": ...
