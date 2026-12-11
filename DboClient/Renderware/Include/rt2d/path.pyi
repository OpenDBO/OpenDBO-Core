# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/path.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/path.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : path.h                                                        *
# *
# Purpose :                                                               *
# *

# #ifndef PATH_H  (preprocessor? i barely know her)
PATH_H = True

#
# Defines
RT2DSTREAMPATHFLAGCLOSED = 0x01
RT2DSTREAMPATHFLAGFLAT = 0x02
RT2DSTREAMPATHFLAGGOTSUBPATH = 0x04

_rt2dPathIsLocked = lambda path: (path.numSegment == -1)

_rt2dPathGetNumSegment = lambda path: None
(_rt2dPathIsLocked(path) ? rwSListGetNumEntries((path).segments) : path.numSegment)

_rt2dPathGetSegmentArray = lambda path: None
((_rt2dPathIsLocked(path) ? rwSListGetArray((path).segments) : path.segments))

#
# Global Types
class rt2dLinetype(IntEnum):
    rt2dMOVE = 0
    rt2dLINE = 1
    rt2dCURVE = 2
    rt2DLINETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
rt2dLinetype = enum rt2dLinetype

rt2dPathNode = struct rt2dPathNode
@dataclass  # was a struct
class rt2dPathNode:
    self.type: "rt2dLinetype" = None
    RwV2d pos, normal
    self.dist: "RwReal" = None

from rt2d import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class Rt2dPath:
    self.segments: "void" = None
    self.numSegment: "RwInt32" = None
    self.closed: "RwBool" = None
    self.flat: "RwBool" = None
    self.inset: "RwReal" = None
    self.next: "Rt2dPath" = None
    self.curr: "Rt2dPath" = None

_rt2streamPath = struct _rt2streamPath
@dataclass  # was a struct
class _rt2streamPath:
    self.version: "RwUInt32" = None
    self.numSegment: "RwInt32" = None
    self.flag: "RwInt32" = None
    self.inset: "RwReal" = None

#
# Types for building a RpAtomic from a set of Rt2dPath and Rt2dBrush

_rt2dPathMeshNode = struct _rt2dPathMeshNode

@dataclass  # was a struct
class _rt2dPathMeshNode:
    self.path: "Rt2dPath" = None
    self.numTri: "RwUInt32" = None
    self.numVert: "RwUInt32" = None
    self.numIdx: "RwUInt32" = None
    self.flag: "RwUInt32" = None
    self.brush: "Rt2dBrush" = None

_rt2dPathMeshHeader = struct _rt2dPathMeshHeader

@dataclass  # was a struct
class _rt2dPathMeshHeader:
    self.node: "_rt2dPathMeshNode" = None
    self.numNode: "RwUInt32" = None
    self.numTri: "RwUInt32" = None
    self.numVert: "RwUInt32" = None
    self.numIdx: "RwUInt32" = None


#
# Function prototypes
def _rt2dScratchPath() -> "Rt2dPath": ...
def _rt2dSubPathFlatten(flatpath, path) -> "Rt2dPath": ...
def _rt2dFlatSubPathExtendBBox(path, bbox) -> "Rt2dBBox": ...
def _rt2dPathOptimize(path) -> "Rt2dPath": ...

def _rt2dPathClose() -> None: ...
def _rt2dPathOpen() -> "RwBool": ...

def _rt2dPathStreamReadTo(path, stream) -> "Rt2dPath": ...

# #endif /* PATH_H */
