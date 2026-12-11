# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_SplatTexMaxBlend.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_SplatTexMaxBlend.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


dMAX_BLEND_DENSITY = (99.0)


from ISectorMethod import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)


class CSM_SplatTexMaxBlend_RetContainer:
    # public:  (we are all consenting adults here)
    self.m_AverageAlphaDensity = [None] * dNTL_SPLAT_LAYER_NUM  # was RwReal[dNTL_SPLAT_LAYER_NUM]


class CSM_SplatTexMaxBlend(ISectorMethod):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_RetContainer: "CSM_SplatTexMaxBlend_RetContainer" = None

    # public:  (we are all consenting adults here)
    def CheckSector(self, _pFileMemPos) -> "RwBool": ...
    def DestroySelfRetMap(self) -> "RwBool": ...
    def Analyze(self, _SectorIdx) -> "RwBool": ...
    def GetAnalysis(self) -> "VOID": ...
    def Execute(self, _SMETI) -> "RwBool": ...
    def Report(self) -> "RwBool": ...

    def RemoveSplatTex(self, _FieldIdx, _SectorIdx, _StartIdx2Del) -> "VOID": ...
