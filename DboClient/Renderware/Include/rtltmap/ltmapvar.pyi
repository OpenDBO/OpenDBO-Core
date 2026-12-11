# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/ltmapvar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/ltmapvar.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   ltmapvar.h                                                 -*
# -                                                                         -*
# -  Purpose :   RtLtMap toolkit                                            -*
# -                                                                         -*
# ===========================================================================

# #ifndef LTMAPVAR_H  (preprocessor? i barely know her)
LTMAPVAR_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpcollis import *  # noqa: F403 (it is fine)
from rtbary import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
# We need to use the non-INCGEN-d version of rpltmap.h
from rpltmap import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Local defines ---------------------------------------------------------*
# ===========================================================================

# If this is defined, RtLtMapLightMapsCreate() will colour
# in lightmaps to show usage and will print out statistics.
# Yellow denotes used space, green free and red wasted. Blue
# is uninitialised space and should not be seen.
SHOWLIGHTMAPUSAGEx = True


# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

LtMapCachedTriangle = struct LtMapCachedTriangle

@dataclass  # was a struct
class LtMapCachedTriangle:
    self.triangle: "RpCollisionTriangle" = None
    self.hit: "RwUInt32" = None
    self.sky: "RwBool" = None

rtLtMapGlobalVars = struct rtLtMapGlobalVars

@dataclass  # was a struct
class rtLtMapGlobalVars:
    # Polygon packing & UV allocation
    self.rightVector = [None] * 6  # was RwV3d[6]
    self.upVector = [None] * 6  # was RwV3d[6]
    self.sortVector: "RwV3d" = None
    self.ltMapSlots: "RwSList" = None

    # Visibility determination
    self.skyFlags: "RwUInt32" = None
    self.visCallBack: "RtLtMapIlluminateVisCallBack" = None
    self.visCallBackCollisionScalar: "RwReal" = None

    # Sampling
    self.lightWorld: "RpWorld" = None
    self.areaLights: "RtLtMapAreaLightGroup" = None
    self.lightObjectFlag: "RwUInt32" = None

    # Area lights
    self.areaLightDensity: "RwReal" = None

    # Post process
    self.ltMapProcessCallBack: "RtLtMapLightMapProcessCallBack" = None
    self.skyLumCalcCallBack: "RtLtMapSkyLumCalcCallBack" = None

    self.cachedTriangle: "LtMapCachedTriangle" = None

    # #if (defined(SHOWLIGHTMAPUSAGE))
    self.gLightMapUsageImage: "RwImage" = None
    # #endif /* (defined(SHOWLIGHTMAPUSAGE)) */


# ===========================================================================
# --- Global Variables ------------------------------------------------------*
# ===========================================================================

rtLtMapGlobals: "rtLtMapGlobalVars" = None


# #endif /* LTMAPVAR_H */
