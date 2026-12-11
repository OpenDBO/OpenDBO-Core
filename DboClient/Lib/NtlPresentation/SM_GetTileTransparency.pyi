# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_GetTileTransparency.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_GetTileTransparency.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from isectormethod import *  # noqa: F403 (it is fine)

class CSM_GetTileTransparency_RetContainer:
    # public:  (we are all consenting adults here)
    self.iFieldIndex: "RwInt32" = None
    self.vTranslation: "RwV3d" = None

class CSM_GetTileTransparency(ISectorMethod):
    # protected:  (we are all consenting adults here)
    self.m_RetContainer: "CSM_GetTileTransparency_RetContainer" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def CheckSector(self, _pFileMemPos) -> "RwBool": ...
    def DestroySelfRetMap(self) -> "RwBool": ...
    def Analyze(self, _SectorIdx) -> "RwBool": ...
    def GetAnalysis(self) -> "VOID": ...
    def Execute(self, _SMETI) -> "RwBool": ...
    def Report(self) -> "RwBool": ...
