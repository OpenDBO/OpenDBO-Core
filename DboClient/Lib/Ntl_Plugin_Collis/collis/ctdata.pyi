# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Collis/collis/ctdata.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Collis/collis/ctdata.h` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    ctdata.h
# Purpose: Collision partition tree data management

# #ifndef CTDATA_H  (preprocessor? i barely know her)
CTDATA_H = True

# RWPUBLIC

#
# Defines

rpCOLLTREE_MAXDEPTH = 32

rpCOLLSPLIT_ALIGNMENT = 16

# Allow 16 special contents values
rpCOLLSECTOR_CONTENTS_MAXCOUNT = 0xef
rpCOLLSECTOR_CONTENTS_SPLIT = 0xff

rpCOLLSECTOR_TYPE_NEG = 0x01
rpCOLLSECTOR_TYPE_AXISMASK = (0x08 | 0x04)
rpCOLLSECTOR_TYPE_X = 0x00
rpCOLLSECTOR_TYPE_Y = 0x04
rpCOLLSECTOR_TYPE_Z = 0x08

#
# Types

#
# \ingroup rpcollis
# \struct  RpCollSector
# This opaque type represents a node of an \ref RpCollTree, and corresponds
# to a region of space within an axis aligned bounding box. A branch sector
# references a pair of overlapping sub-sectors, and a leaf sector references
# any entries that are contained within the region.
RpCollSector = struct RpCollSector


#
# \ingroup rpcollis
# \struct  RpCollTree
# This opaque type represents a collision tree, which uses overlapping
# sectors to recursively divide a set of 'entries' into smaller groups.
# The entries would normally be the triangles of a world
# sector or geometry, but in principle could be anything contained by a
# bounding box (hence the name 'entries' rather than 'triangles').
#
# The external entries may be sorted according to their location in the
# collision tree, such that any node of the tree corresponds to a contiguous
# block of the ordered set. Alternatively, a remapping array is stored with
# the tree (see \ref RpCollTreeGetEntryMap). The leaf nodes of the tree
# reference the external entries that they contain by specifying a slice of
# the ordered array.
#
# Functions are available for iterating over a collision tree to find all
# leaf sectors that intersect a given line or bounding box.
#
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionGeometryBuildData
# \see RpCollisionWorldSectorGetCollTree
# \see RpCollisionGeometryGetCollTree
# \see RpCollSectorLineItInit
# \see RpCollSectorBBoxItInit
# \see \ref rpcollisoverview
RpCollTree = struct RpCollTree


# #if !defined(DOXYGEN)

class RpCollTreeFlags(IntEnum):
    rpCOLLTREE_USEMAP = 0x01

    rpCOLLTREEFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpCollTreeFlags = enum RpCollTreeFlags

@dataclass  # was a struct
class RpCollSector:
    self.type: "RwUInt8" = None
    self.contents: "RwUInt8" = None
    self.index: "RwUInt16" = None
    self.value: "RwReal" = None

RpCollSplit = struct RpCollSplit
@dataclass  # was a struct
class RpCollSplit:
    self.leftSector: "RpCollSector" = None
    self.rightSector: "RpCollSector" = None

@dataclass  # was a struct
class RpCollTree:
    self.flags: "RwUInt32" = None
    self.bbox: "RwBBox" = None
    self.numEntries: "RwUInt16" = None
    self.numSplits: "RwUInt16" = None
    self.splits: "RpCollSplit" = None
    self.map: "RwUInt16" = None

# #endif /* !defined(DOXYGEN) */


#
# Macros

RpCollTreeGetEntryMapMacro = lambda _tree: ((_tree).map)

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
RpCollTreeGetEntryMap = lambda _tree: RpCollTreeGetEntryMapMacro(_tree)
# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# Functions

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RpCollTree *
    _rpCollTreeCreate(RwUInt16 numEntries, RwUInt16 numSplits, RwBBox *bbox, RwUInt32 flags)

    void: "extern" = None
    _rpCollTreeDestroy(RpCollTree *tree)

    #
    # Streaming
    RwUInt32: "extern" = None
    _rpCollTreeStreamGetSize(const RpCollTree *tree)

    extern const RpCollTree *
    _rpCollTreeStreamWrite(const RpCollTree *tree, RwStream *stream)

    extern RpCollTree *
    _rpCollTreeStreamRead(RwStream *stream)

    # RWPUBLICEND

    extern RpCollTree *
    _rpCollTreeStreamReadPre36001(RwStream *stream, RwUInt32 numEntries, RwUInt32 numSplits, RwBBox *bbox, RwBool *failConv)

    # RWPUBLIC

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    extern RwUInt16 *
    RpCollTreeGetEntryMap(RpCollTree *tree)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* CTDATA_H */
