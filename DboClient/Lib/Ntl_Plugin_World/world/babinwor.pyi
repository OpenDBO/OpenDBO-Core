# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/babinwor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/babinwor.h` (173 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : babinwor.h                                                    *
# *
# Purpose : Binary world handling functions.                              *
# *

# #ifndef RWBINWOR_H  (preprocessor? i barely know her)
RWBINWOR_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from baworld import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global types

# Binary Representation
#
RpWorldSectorChunkInfo = struct RpWorldChunkInfoSector
_rpWorldSector = struct RpWorldChunkInfoSector

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpWorldChunkInfoSector:
    self.matListWindowBase: "RwInt32" = None
    self.numTriangles: "RwInt32" = None
    self.numVertices: "RwInt32" = None
    self.inf: "RwV3d" = None
    self.sup: "RwV3d" = None
    self.collSectorPresent: "RwBool" = None
    /* unused but retains same struct size */
    self.unused: "RwBool" = None


RpPlaneSectorChunkInfo = struct RpPlaneSectorChunkInfo
_rpPlaneSector = struct RpPlaneSectorChunkInfo

@dataclass  # was a struct
class RpPlaneSectorChunkInfo:
    self.type: "RwInt32" = None
    self.value: "RwReal" = None
    self.leftIsWorldSector: "RwBool" = None
    self.rightIsWorldSector: "RwBool" = None
    self.leftValue: "RwReal" = None
    self.rightValue: "RwReal" = None

RpWorldChunkInfo = struct RpWorldChunkInfo
_rpWorld = struct RpWorldChunkInfo

@dataclass  # was a struct
class RpWorldChunkInfo:
    self.rootIsWorldSector: "RwBool" = None

    self.invWorldOrigin: "RwV3d" = None

    self.numTriangles: "RwInt32" = None
    self.numVertices: "RwInt32" = None
    self.numPlaneSectors: "RwInt32" = None
    self.numWorldSectors: "RwInt32" = None
    self.colSectorSize: "RwInt32" = None

    self.format: "RwInt32" = None
    /* Flags about the world */

    # Added in 34003
    self.boundingBox: "RwBBox" = None

rpWorldChunkInfo34000 = struct rpWorldChunkInfo34000

@dataclass  # was a struct
class rpWorldChunkInfo34000:
    self.rootIsWorldSector: "RwBool" = None

    self.invWorldOrigin: "RwV3d" = None

    self.surfaceProps: "RwSurfaceProperties" = None

    self.numTriangles: "RwInt32" = None
    self.numVertices: "RwInt32" = None
    self.numPlaneSectors: "RwInt32" = None
    self.numWorldSectors: "RwInt32" = None
    self.colSectorSize: "RwInt32" = None

    self.format: "RwInt32" = None
    /* Flags about the world */
# #endif /* (!defined(DOXYGEN)) */

# RWPUBLICEND

#
# Global Variables

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # RWPUBLICEND
    # Initialisation/termination
    extern void *_rpBinaryWorldOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rpBinaryWorldClose(void *instance, RwInt32 offset, RwInt32 size)

    extern RwStream *_rpReadWorldRights(RwStream *s, RwInt32 len, void *obj, RwInt32 off, RwInt32 size)
    extern RwStream *_rpWriteWorldRights(RwStream *s, RwInt32 len, const void *obj, RwInt32 off, RwInt32 size)
    extern RwInt32 _rpSizeWorldRights(const void *obj, RwInt32 off, RwInt32 size)

    extern RwStream *_rpReadSectRights(RwStream *s, RwInt32 len, void *obj, RwInt32 off, RwInt32 size)
    extern RwStream *_rpWriteSectRights(RwStream *s, RwInt32 len, const void *obj, RwInt32 off, RwInt32 size)
    extern RwInt32 _rpSizeSectRights(const void *obj, RwInt32 off, RwInt32 size)

    # RWPUBLIC
    # Binary format
    extern RwUInt32 RpWorldStreamGetSize(const RpWorld *world)
    extern RpWorld *RpWorldStreamRead(RwStream *stream)
    extern const RpWorld *RpWorldStreamWrite(const RpWorld *world, RwStream *stream)
    extern RpWorldSectorChunkInfo *
    _rpWorldSectorChunkInfoRead(RwStream *stream, RpWorldSectorChunkInfo *worldSectorChunkInfo, RwInt32 *bytesRead)
    extern RpPlaneSectorChunkInfo *
    _rpPlaneSectorChunkInfoRead(RwStream *stream, RpPlaneSectorChunkInfo *planeSectorChunkInfo, RwInt32 *bytesRead)
    extern RpWorldChunkInfo *
    _rpWorldChunkInfoRead(RwStream *stream, RpWorldChunkInfo *worldChunkInfo, RwInt32 *bytesRead)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

RpWorldSectorChunkInfoRead = lambda stream, worldSectorChunkInfo, bytesRead: None
_rpWorldSectorChunkInfoRead(stream, worldSectorChunkInfo, bytesRead)

RpPlaneSectorChunkInfoRead = lambda stream, planeSectorChunkInfo, bytesRead: None
_rpPlaneSectorChunkInfoRead(stream, planeSectorChunkInfo, bytesRead)

RpWorldChunkInfoRead = lambda stream, worldChunkInfo, bytesRead: None
_rpWorldChunkInfoRead(stream, worldChunkInfo, bytesRead)

# RWPUBLICEND

# #endif /* RWBINWOR_H */
