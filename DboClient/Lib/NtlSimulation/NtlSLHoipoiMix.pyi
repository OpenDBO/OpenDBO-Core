# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLHoipoiMix.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLHoipoiMix.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlHoipoiMix.h
# Author		: HaeSung, Cho
# Copyright	: (주)NTL
# Date			: 2009. 1. 12
# Abstract		: Simulation HoipoiMix Recipe & Level data container
#
# Desc         :
#

# #ifndef __NTL_HOIPOI_MIX_H__  (preprocessor? i barely know her)
__NTL_HOIPOI_MIX_H__ = True

# shared
from NtlItem import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLServerDeclear import *  # noqa: F403 (it is fine)

class CNtlSLHoipoiMix(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    MAPDEF_RECIPEDATA = dict

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def AddRecipeData(self, idxTbl, byType) -> "RwBool": ...

    def GetRecipeCount(self) -> "RwInt32": ...
    def GetRecipeData(self) -> "MAPDEF_RECIPEDATA":
        return &m_mapRecipeData
    def GetHoipoiMixData(self) -> "sHOIPOIMIX_DATA": ...

    def GetMixLevel(self) -> "RwUInt8":
        return m_sHoipoiMixData.byLevel
    def GetMixExp(self) -> "RwUInt32":
        return m_sHoipoiMixData.dwExp

    # protected:  (we are all consenting adults here)

    def ClearRecipeData(self, byRecipeType) -> None: ...
    def ClearAllRecipeData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_mapRecipeData: "MAPDEF_RECIPEDATA" = None

    self.m_sHoipoiMixData: "sHOIPOIMIX_DATA" = None

# #endif//__NTL_HOIPOI_MIX_H__
