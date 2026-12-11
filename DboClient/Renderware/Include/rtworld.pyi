# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtworld.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtworld.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# World toolkit.
#
# *
# Module  : rtworld.h                                                     *
# *
# Purpose : World tool helper functions header                            *
# *

# #ifndef RTWORLD_H  (preprocessor? i barely know her)
RTWORLD_H = True

#
# \defgroup rtworld RtWorld
# \ingroup basicgeometry
#
# World Import Toolkit for RenderWare.

#
# Includes

from rpworld import *  # noqa: F403 (it is fine)

from rtworld.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global Types

# RWPUBLICEND

#
# Exported globals

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Get the number of various things in the world
    extern RwInt32 RtWorldGetNumWorldSectors(RpWorld *world)
    extern RwInt32 RtWorldGetNumVertices(RpWorld *world)
    extern RwInt32 RtWorldGetNumPolygons(RpWorld *world)

    # Find things out about materials in the world
    extern RwInt32 RtWorldFindMaterialNum(RpWorld *world, RpMaterial *material)
    extern RpMaterial *RtWorldFindMaterialWithTextureName(RpWorld *world, RwChar *name)

    # Optimisation functions in optimise.c
    extern RpClump *RtClumpOptimize(RpClump *clump, RwReal dist)
    extern RpAtomic *RtAtomicOptimize(RpAtomic *atomic, RwReal dist)

    #
    # This function has been removed, however it still exists as a stealth
    # function, _rtGeometryOptimize.
    RtGeometryOptimize = lambda geometry, dist: (geometry)

    extern RpGeometry *_rtGeometryOptimize(RpGeometry *geometry, RwReal dist)

    # Import utility functions from imputil.c
    extern RpGeometry *RtGeometryCalculateVertexNormals(RpGeometry *geometry)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWTLWRLD_H */
