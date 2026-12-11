# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldShadow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldShadow.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# pragma once: Python only imports a module once, so this is now a feature


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


dLIGHT_ELEVATION = (45.0)
dLIGHT_AZIMUTH = (60.0)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlWorldShadowManager import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


class CNtlWorldShadow:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_matLight: "RwMatrix" = None
    self.m_matTex: "RwMatrix" = None
    self.m_pTexShadow: "RwTexture" = None
    self.m_CamViewWindowX: "RwReal" = None
    self.m_rgbaShadow: "RwRGBA" = None

    # public:  (we are all consenting adults here)
    def Create(self, _NtlWorldDir) -> "RwBool": ...
    def Delete(self) -> "RwBool": ...
    def Update(self) -> None: ...

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

    # public:  (we are all consenting adults here)
    self.m_NtlWorldShadowParam: "sNTL_WORLD_SHADOW_PARAM" = None
    self.m_pNtlWorldShadowParam4Doodads: "sNTL_WORLD_SHADOW_PARAM" = None

    # public:  (we are all consenting adults here)
    def SaveSwapFile(self, _SectorIdx) -> None: ...
    def LoadSwapFile(self, _SectorIdx) -> None: ...
    def UpdateSParam(self, _NtlWorldShadowParam) -> None: ...
    def UpdateSParam4Doodads(self, _NtlWorldShadowParam) -> None: ...

    # #endif


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
