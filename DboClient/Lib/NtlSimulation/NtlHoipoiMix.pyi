# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlHoipoiMix.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlHoipoiMix.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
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

class CNtlHoipoiMix(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def GetRecipeCount(self) -> "RwInt32": ...
    def GetRecipeData(self) -> "sRECIPE_DATA": ...
    def GetHoipoiMixData(self) -> "sHOIPOIMIX_DATA": ...

    # protected:  (we are all consenting adults here)
    self.m_asRecipeData = [None] * NTL_ITEM_RECIPE_MAX_COUNT  # was sRECIPE_DATA[NTL_ITEM_RECIPE_MAX_COUNT]
    self.m_byRecipeCount: "RwUInt8" = None

    self.m_sHoipoiMixData: "sHOIPOIMIX_DATA" = None

# #endif//__NTL_HOIPOI_MIX_H__
