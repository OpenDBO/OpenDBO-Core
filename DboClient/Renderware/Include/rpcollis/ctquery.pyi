# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcollis/ctquery.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpcollis/ctquery.h` (869 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    ctquery.h
# Purpose: Collision partition tree queries

# #ifndef CTQUERY_H  (preprocessor? i barely know her)
CTQUERY_H = True

#
# Constants

rpCOLLISION_LINE_FEPS = 1e-6

#
# Types

# RWPUBLIC

# #if !defined(DOXYGEN)

# RpSector - BBox iterator

RpSectorBBoxItNodeInfo = struct RpSectorBBoxItNodeInfo
@dataclass  # was a struct
class RpSectorBBoxItNodeInfo:
    self.sector: "RpSector" = None

@dataclass  # was a struct
class RpSectorBBoxIt:
    self.bbox: "RwBBox" = None
    self.stack = [None] * rpWORLDMAXBSPDEPTH+1  # was RpSectorBBoxItNodeInfo[rpWORLDMAXBSPDEPTH+1]
    self.curr: "RpSectorBBoxItNodeInfo" = None

# RpCollSector - BBox iterator

RpCollSectorBBoxItNodeInfo = struct RpCollSectorBBoxItNodeInfo
@dataclass  # was a struct
class RpCollSectorBBoxItNodeInfo:
    self.sector: "RpCollSector" = None
    self.clipFlags: "RwUInt32" = None
    /* RpCollBBoxClipFlags */

@dataclass  # was a struct
class RpCollSectorBBoxIt:
    self.tree: "RpCollTree" = None
    self.bbox: "RwBBox" = None
    /* Used for rejection tests. Should be
    completely outside object. */
    self.clipBBox: "RwBBox" = None
    /* Used for setting clip flags. Should
    be completely inside object. */
    self.dummy: "RpCollSector" = None
    self.stack = [None] * rpCOLLTREE_MAXDEPTH+1  # was RpCollSectorBBoxItNodeInfo[rpCOLLTREE_MAXDEPTH+1]
    self.curr: "RpCollSectorBBoxItNodeInfo" = None

# RpSector - Line iterator

RpSectorLineItNodeInfo = struct RpSectorLineItNodeInfo
@dataclass  # was a struct
class RpSectorLineItNodeInfo:
    self.sector: "RpSector" = None
    self.pa: "RwReal" = None
    /* Start parameter for segment of line in sector */
    self.pb: "RwReal" = None
    /* End parameter for segment of line in sector */

@dataclass  # was a struct
class RpSectorLineIt:
    self.start: "RwV3d" = None
    self.delta: "RwV3d" = None
    self.recip: "RwV3d" = None
    self.padding: "RwV3d" = None
    self.stack = [None] * rpWORLDMAXBSPDEPTH+1  # was RpSectorLineItNodeInfo[rpWORLDMAXBSPDEPTH+1]
    self.curr: "RpSectorLineItNodeInfo" = None

# RpCollSector - Line iterator

RpCollSectorLineItNodeInfo = struct RpCollSectorLineItNodeInfo
@dataclass  # was a struct
class RpCollSectorLineItNodeInfo:
    self.sector: "RpCollSector" = None
    self.pa: "RwReal" = None
    /* Start parameter for segment of line in sector */
    self.pb: "RwReal" = None
    /* End parameter for segment of line in sector */

@dataclass  # was a struct
class RpCollSectorLineIt:
    self.tree: "RpCollTree" = None
    self.start: "RwV3d" = None
    self.delta: "RwV3d" = None
    self.recip: "RwV3d" = None
    self.padding: "RwV3d" = None
    self.dummy: "RpCollSector" = None
    self.stack = [None] * rpCOLLTREE_MAXDEPTH+1  # was RpCollSectorLineItNodeInfo[rpCOLLTREE_MAXDEPTH+1]
    self.curr: "RpCollSectorLineItNodeInfo" = None

# #endif /* !defined(DOXYGEN) */


#
# \ingroup rpcollis
# RpCollBBoxClipFlags are used to indicate the faces of an \ref RwBBox
# that clip a leaf sector of a collision tree (\ref RpCollTree). The shape
# of the leaf sector is also an axis aligned bounding box. If the flags are
# zero, then the sector is entirely inside the clip box.
#
# \see RpCollSectorBBoxIt
class RpCollBBoxClipFlags(IntEnum):
    rpCOLLBBOXCLIP_INFX = 0x01
    /**< Clipped by infimum  on x-axis */ = auto()
    rpCOLLBBOXCLIP_SUPX = 0x02
    /**< Clipped by supremum on x-axis */ = auto()
    rpCOLLBBOXCLIP_INFY = 0x04
    /**< Clipped by infimum  on y-axis */ = auto()
    rpCOLLBBOXCLIP_SUPY = 0x08
    /**< Clipped by supremum on y-axis */ = auto()
    rpCOLLBBOXCLIP_INFZ = 0x10
    /**< Clipped by infimum  on z-axis */ = auto()
    rpCOLLBBOXCLIP_SUPZ = 0x20
    /**< Clipped by supremum on z-axis */ = auto()

    rpCOLLBBOXCLIP_MASK = 0x3f

    rpCOLLBBOXCLIPFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpCollBBoxClipFlags = enum RpCollBBoxClipFlags


#
# \ingroup rpcollis
# \struct  RpSectorBBoxIt
# This opaque type is an iterator object used for traversing the RpSector
# tree of an \ref RpWorld to find each \ref RpWorldSector (a leaf
# node of the tree) that intersects a given \ref RwBBox.
#
# \see RpSectorBBoxItInit
# \see RpSectorBBoxItFinished
# \see RpSectorBBoxItFindNextWorldSector
RpSectorBBoxIt = struct RpSectorBBoxIt


#
# \ingroup rpcollis
# \struct  RpCollSectorBBoxIt
# This opaque type is an iterator object used for traversing the
# \ref RpCollSector nodes of an \ref RpCollTree to find the leaf nodes that
# intersect a given \ref RwBBox.
#
# \see RpCollSectorBBoxItInit
# \see RpCollSectorBBoxItFinished
# \see RpCollSectorBBoxItFindNextEntries
RpCollSectorBBoxIt = struct RpCollSectorBBoxIt


#
# \ingroup rpcollis
# \struct  RpSectorLineIt
# This opaque type is an iterator object used for traversing the
# RpSector tree of an \ref RpWorld to find each \ref RpWorldSector
# (a leaf node of the tree) that intersects a given line.
#
# \see RpSectorLineItInit
# \see RpSectorLineItFinished
# \see RpSectorLineItFindNextWorldSector
# \see RpSectorLineItSetFarClip
RpSectorLineIt = struct RpSectorLineIt


#
# \ingroup rpcollis
# \struct  RpCollSectorLineIt
# This opaque type is an iterator object used for traversing the
# \ref RpCollSector nodes of an \ref RpCollTree to find the leaf nodes
# that intersect a given line.
#
# \see RpCollSectorLineItInit
# \see RpCollSectorLineItInitFromSectorIt
# \see RpCollSectorLineItFinished
# \see RpCollSectorLineItFindNextEntries
# \see RpCollSectorLineItSetFarClip
RpCollSectorLineIt = struct RpCollSectorLineIt


#
# Macros

#
# Line and BBox Iterators - test for completion

_rpSectorLineItFinishedMacro = lambda _it: ((_it).curr <= (_it).stack)
_rpSectorBBoxItFinishedMacro = lambda _it: ((_it).curr <= (_it).stack)
_rpCollSectorLineItFinishedMacro = lambda _it: ((_it).curr <= (_it).stack)
_rpCollSectorBBoxItFinishedMacro = lambda _it: ((_it).curr <= (_it).stack)

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RpSectorLineItFinished = lambda _it: _rpSectorLineItFinishedMacro(_it)
RpSectorBBoxItFinished = lambda _it: _rpSectorBBoxItFinishedMacro(_it)
RpCollSectorLineItFinished = lambda _it: _rpCollSectorLineItFinishedMacro(_it)
RpCollSectorBBoxItFinished = lambda _it: _rpCollSectorBBoxItFinishedMacro(_it)

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

# RWPUBLICEND

#

#
# _rpCollSectorGetEntriesMacro
#
# Get entries contained within any RpCollSector. It can be a branch node
# with several leaf sectors below it, but the entries will be in a single
# contiguous slice of the collision ordered array.
_rpCollSectorGetEntriesMacro = lambda _tree, _sector, _start, _count: None
MACRO_START \
{ \
split = (_tree).splits + (_sector).index; \
RpCollSector *leftLeaf, *rightLeaf
\
\
# Get leftmost leaf sector
\
leftLeaf = split.leftSector
\
while leftLeaf.contents == rpCOLLSECTOR_CONTENTS_SPLIT:
    \
leftLeaf = &(_tree).splits[leftLeaf.index].leftSector; \
\
# Get rightmost leaf sector
\
rightLeaf = split.rightSector
\
while rightLeaf.contents == rpCOLLSECTOR_CONTENTS_SPLIT:
    \
rightLeaf = &(_tree).splits[rightLeaf.index].rightSector; \
\
*(_start) = leftLeaf.index; \
*(_count) = (RwUInt16) \
(rightLeaf.index + rightLeaf.contents - leftLeaf.index); \
\
MACRO_STOP

#
# Primitive intersection tests. (should be moved to rtintsec API)

_rpCollBBoxBBoxTestMacro = lambda _bb1, _bb2: None
( ((_bb1).inf.x <= (_bb2).sup.x) \ and ((_bb1).inf.y <= (_bb2).sup.y) \ and ((_bb1).inf.z <= (_bb2).sup.z) \ and ((_bb1).sup.x >= (_bb2).inf.x) \ and ((_bb1).sup.y >= (_bb2).inf.y) \ and ((_bb1).sup.z >= (_bb2).inf.z) )

_rpCollBBoxInBBoxClipFlagsMacro = lambda _bb, _clipbb: None
( (((_bb).inf.x < (_clipbb).inf.x) ? rpCOLLBBOXCLIP_INFX:0) \ | (((_bb).inf.y < (_clipbb).inf.y) ? rpCOLLBBOXCLIP_INFY:0) \ | (((_bb).inf.z < (_clipbb).inf.z) ? rpCOLLBBOXCLIP_INFZ:0) \ | (((_bb).sup.x > (_clipbb).sup.x) ? rpCOLLBBOXCLIP_SUPX:0) \ | (((_bb).sup.y > (_clipbb).sup.y) ? rpCOLLBBOXCLIP_SUPY:0) \ | (((_bb).sup.z > (_clipbb).sup.z) ? rpCOLLBBOXCLIP_SUPZ:0) )

#
# Test intersection of two intervals. (pa,pb) are parameters for
# the range of the first interval between start and end, and on completion
# give the range of the intersection.
_rpCollIntervalTestMacro = (_result, _start, _recip,
_inf, _sup, _pa, _pb) \
MACRO_START \
{ \
if (_recip) == 0.0:
    \
{ \
(_result) = ((_start) >= (_inf) and (_start) <= (_sup)); \
\
else:
    \
{ \
p0 = (_recip) * ((_inf) - (_start)); \
p1 = (_recip) * ((_sup) - (_start)); \
\
if p1 < p0:
    \
{ \
temp = p0
\
p0 = p1
\
p1 = temp
\
\
\
(_result) = (*(_pa) <= p1) and (*(_pb) >= p0); \
if _result:
    \
{ \
*(_pa) = RwRealMax2(*(_pa), p0); \
*(_pb) = RwRealMin2(*(_pb), p1); \
\
\
\
MACRO_STOP


#
# Test intersection of line and bbox. (pa,pb) are parameters for a line
# segment and should be initialized, usually to (0,1). On completion, they
# contain parameters for the intersection region.
_rpCollLineBBoxTestMacro = lambda _result, _start, _recip, _bb, _pa, _pb: None
MACRO_START \
{ \
_rpCollIntervalTestMacro(_result, (_start).x, (_recip).x, \ (_bb).inf.x, (_bb).sup.x, _pa, _pb); \
if _result:
    \
{ \
_rpCollIntervalTestMacro(_result, (_start).y, (_recip).y, \ (_bb).inf.y, (_bb).sup.y, _pa, _pb); \
if _result:
    \
{ \
_rpCollIntervalTestMacro(_result, (_start).z, (_recip).z, \ (_bb).inf.z, (_bb).sup.z, _pa, _pb); \
\
\
\
MACRO_STOP


#
# Generic iterator macros that are used for both RpSector and RpCollSector
# iterators.

# Set iterator for immediate termination
_rpCollItInitAsFinishedMacro = lambda _it: ((_it).curr = (_it).stack)


#
# Line iteration

_rwRealMaxAbs2 = lambda _a, _b: (RwRealMax2(RwRealAbs(_a), RwRealAbs(_b)))

#
# Initializing line params
#
# Reciprocal delta is defined in a slightly special way
# to allow the iterator step function to deal with axis aligned
# lines properly.
_rpCollLineItInitMacro = lambda _it, _root, _line, _padding: None
MACRO_START \
{ \
(_it).start = (_line).start; \
RwV3dSub(&(_it).delta, &(_line).end, &(_line).start); \
\
(_it).recip.x = ((_it).delta.x != 0) ? (1/(_it).delta.x) : 0; \
(_it).recip.y = ((_it).delta.y != 0) ? (1/(_it).delta.y) : 0; \
(_it).recip.z = ((_it).delta.z != 0) ? (1/(_it).delta.z) : 0; \
\
if _padding:
    \
{ \
RWASSERT( (_padding).x >= 0 \ and (_padding).y >= 0 \ and (_padding).z >= 0); \
(_it).padding = *(_padding); \
\
else:
    \
{ \
(_it).padding.x = _rwRealMaxAbs2((_line).start.x, (_line).end.x);\
(_it).padding.y = _rwRealMaxAbs2((_line).start.y, (_line).end.y);\
(_it).padding.z = _rwRealMaxAbs2((_line).start.z, (_line).end.z);\
RwV3dScale(&(_it).padding, &(_it).padding, rpCOLLISION_LINE_FEPS);\
\
\
(_it).stack[0].sector = (_root); \
(_it).stack[0].pa = 0; \
(_it).stack[0].pb = 1; \
(_it).curr = (_it).stack + 1; \
\
MACRO_STOP

_rpCollLineItInitRecursiveMacro = lambda _it, _root, _parentIt: None
MACRO_START \
{ \
(_it).start = (_parentIt).start; \
(_it).delta = (_parentIt).delta; \
(_it).recip = (_parentIt).recip; \
(_it).padding = (_parentIt).padding; \
(_it).stack[0].sector = (_root); \
(_it).stack[0].pa = (_parentIt).curr.pa; \
(_it).stack[0].pb = (_parentIt).curr.pb; \
(_it).curr = (_it).stack + 1; \
\
MACRO_STOP

_rpCollLineItClipBBoxMacro = lambda _it, _bbox: None
MACRO_START \
{ \
padbb: "RwBBox" = None
\
result: "RwBool" = None
\
\
RwV3dSub(padbb.inf, &(_bbox).inf, &(_it).padding); \
RwV3dAdd(padbb.sup, &(_bbox).sup, &(_it).padding); \
\
_rpCollLineBBoxTestMacro(result, &(_it).start, &(_it).recip, \ padbb, &(_it).stack[0].pa, &(_it).stack[0].pb); \
\
if not result:
    \
{ \
(_it).curr = (_it).stack; \
\
\
MACRO_STOP

#
# Macro for processing branch node of sector tree during line iteration
#
# _it                 pointer to RpSectorLineIt or RpCollSectorLineIt
# _axis               0,4,8 for x,y,z
# _left, _right       pointers to left and right sectors
# _leftHi, _rightLo   values for left and right sector boundaries
_rpCollLineItStepMacro = (_it, _axis, _left, _right,
_leftHi, _rightLo) \
MACRO_START \
{ \
RwReal del, sta, end, rec, pad, padLo, padHi
\
\
del = GETCOORD((_it).delta, (_axis)); \
sta = GETCOORD((_it).start, (_axis)); \
pad = GETCOORD((_it).padding, (_axis)); \
end = sta + (_it).curr.pb * del; \
sta = sta + (_it).curr.pa * del; \
padLo = (_rightLo) - pad; \
padHi = (_leftHi) + pad; \
\
if del > 0:
    \
{ \
# Line goes from left to right
\
if padLo > end:
    \
{ \
# Completely in left
\
(_it).curr.sector = (_left); \
\
elif padHi < sta:
    \
{ \
# Completely in right
\
(_it).curr.sector = (_right); \
\
else:
    \
{ \
(_it).curr += 1; \
rec = GETCOORD((_it).recip, (_axis)); \
\
# Go left (near sector)
\
(_it).curr.sector = (_left); \
(_it).curr.pa = ((_it).curr - 1).pa; \
(_it).curr.pb = ((_it).curr - 1).pb; \
if padHi < end:
    \
{ \
# Clip end for near line segment
\
(_it).curr.pb += rec * (padHi - end); \
\
\
# Stack right (far sector)
\
((_it).curr - 1).sector = (_right); \
if padLo > sta:
    \
{ \
# Clip start for far line segment
\
((_it).curr - 1).pa += rec * (padLo - sta); \
\
\
\
else:
    \
{ \
# Line goes from right to left
\
if padHi < end:
    \
{ \
# Completely in right
\
(_it).curr.sector = (_right); \
\
elif padLo > sta:
    \
{ \
# Completely in left
\
(_it).curr.sector = (_left); \
\
else:
    \
{ \
(_it).curr += 1; \
rec = GETCOORD((_it).recip, (_axis)); \
\
# Go right (near sector)
\
(_it).curr.sector = (_right); \
(_it).curr.pa = ((_it).curr - 1).pa; \
(_it).curr.pb = ((_it).curr - 1).pb; \
if padLo > end:
    \
{ \
# Clip end for near line segment
\
(_it).curr.pb += rec * (padLo - end); \
\
\
# Stack left (far sector)
\
((_it).curr - 1).sector = (_left); \
if padHi < sta:
    \
{ \
# Clip start for far line segment
\
((_it).curr - 1).pa += rec * (padHi - sta); \
\
\
\
\
MACRO_STOP

#
# Stripping sector nodes from stack that are further than a
# given distance:-
_rpCollLineItSetFarClipMacro = lambda _it, _val: None
MACRO_START \
{ \
RwUInt32 i, iKeep = 0
\
\
while True:  # was: for(i=0; (it->stack + i) < it->curr; i++)  TODO(snake): figure out what this loop does
    \
{ \
# Is the segment for this sector in range?
\
if it.stack[i].pa <= (_val):
    \
{ \
it.stack[iKeep] = it.stack[i]
\
if it.stack[iKeep].pb > (_val):
    \
{ \
it.stack[iKeep].pb = (_val); \
\
\
iKeep += 1
\
\
\
\
it.curr = it.stack + iKeep
\
\
MACRO_STOP

#
# Simple bbox iteration

_rpCollBBoxItInitMacro = lambda _it, _root, _bbox: None
MACRO_START \
{ \
(_it).bbox = *(_bbox); \
(_it).stack[0].sector = (_root); \
(_it).curr = (_it).stack + 1; \
\
MACRO_STOP

_rpCollBBoxItStepMacro = (_it, _axis, _left, _right,
_leftHi, _rightLo) \
MACRO_START \
{ \
if (_rightLo) > GETCOORD((_it).bbox.sup, _axis):
    \
{ \
(_it).curr.sector = (_left); \
\
else:
    \
{ \
(_it).curr.sector = (_right); \
if (_leftHi) >= GETCOORD((_it).bbox.inf, _axis):
    \
{ \
(_it).curr += 1; \
(_it).curr.sector = (_left); \
\
\
\
MACRO_STOP

#
# BBox with clip flags iteration

_rpCollBBoxClipItInitMacro = (
_it, _root, _rootBB, _testBB, _clipBB, _flags) \
MACRO_START \
{ \
(_it).bbox = *(_testBB); \
(_it).clipBBox = *(_clipBB); \
(_it).stack[0].sector = (_root); \
(_it).stack[0].clipFlags = \
_rpCollBBoxInBBoxClipFlagsMacro(_rootBB, _clipBB); \
(_it).curr = (_it).stack + 1; \
\
MACRO_STOP

_rpCollBBoxClipItStepMacro = (_it, _axis, _left, _right,
_leftHi, _rightLo) \
MACRO_START \
{ \
if (_rightLo) > GETCOORD((_it).bbox.sup, _axis):
    \
{ \
(_it).curr.sector = (_left); \
\
else:
    \
{ \
(_it).curr.sector = (_right); \
if (_leftHi) >= GETCOORD((_it).bbox.inf, _axis):
    \
{ \
(_it).curr += 1; \
\
(_it).curr.sector = (_left); \
(_it).curr.clipFlags = ((_it).curr - 1).clipFlags; \
if (_leftHi) <= GETCOORD((_it).clipBBox.sup, _axis):
    \
{ \
(_it).curr.clipFlags &= \
~(rpCOLLBBOXCLIP_SUPX << ((_axis)>>1)); \
\
\
if (_rightLo) >= GETCOORD((_it).clipBBox.inf, _axis):
    \
{ \
((_it).curr - 1).clipFlags &= \
~(rpCOLLBBOXCLIP_INFX << ((_axis)>>1)); \
\
\
\
\
MACRO_STOP


#
# RpSector Iterators

_rpSectorLineItInitMacro = lambda _it, _world, _line, _padding: None
_rpCollLineItInitMacro(_it, (_world).rootSector, _line, _padding)

_rpSectorLineItFindNextWorldSectorMacro = lambda _it, _sector: None
MACRO_START \
{ \
(_it).curr -= 1; \
while (_it).curr.sector.type >= 0:
    \
{ \
plane = (_it).curr.sector; \
_rpCollLineItStepMacro(_it, plane.type, plane.leftSubTree, \ plane.rightSubTree, plane.leftValue, plane.rightValue); \
\
\
*(_sector) = (_it).curr.sector; \
\
MACRO_STOP


_rpSectorBBoxItInitMacro = lambda _it, _world, _bbox: None
_rpCollBBoxItInitMacro(_it, (_world).rootSector, _bbox)

_rpSectorBBoxItFindNextWorldSectorMacro = lambda _it, _sector: None
MACRO_START \
{ \
(_it).curr -= 1; \
while (_it).curr.sector.type >= 0:
    \
{ \
plane = (_it).curr.sector; \
_rpCollBBoxItStepMacro(_it, plane.type, plane.leftSubTree, \ plane.rightSubTree, plane.leftValue, plane.rightValue); \
\
\
*(_sector) = (_it).curr.sector; \
\
MACRO_STOP


#
# RpCollSector iterators

_rpCollSectorItInitCollTreeMacro = lambda _it, _tree: None
{ \
(_it).tree = (_tree); \
(_it).dummy.index = 0; \
(_it).dummy.contents = rpCOLLSECTOR_CONTENTS_SPLIT; \
if (_tree).numSplits == 0:
    \
{ \
(_it).dummy.contents = (_tree).numEntries; \
\

_rpCollSectorLineItInitMacro = lambda _it, _tree, _line, _padding: None
MACRO_START \
{ \
_rpCollSectorItInitCollTreeMacro(_it, _tree); \
_rpCollLineItInitMacro(_it, &(_it).dummy, _line, _padding); \
_rpCollLineItClipBBoxMacro(_it, &(_tree).bbox); \
\
MACRO_STOP

_rpCollSectorLineItInitFromSectorItMacro = lambda _it, _tree, _sectIt: None
MACRO_START \
{ \
_rpCollSectorItInitCollTreeMacro(_it, _tree); \
_rpCollLineItInitRecursiveMacro(_it, &(_it).dummy, _sectIt); \
\
MACRO_STOP

_rpCollSectorLineItFindNextEntriesMacro = lambda _it, _start, _count: None
MACRO_START \
{ \
(_it).curr -= 1; \
while (_it).curr.sector.contents == rpCOLLSECTOR_CONTENTS_SPLIT:
    \
{ \
split: "RpCollSplit" = None
\
axis: "RwUInt32" = None
\
\
split = (_it).tree.splits + (_it).curr.sector.index; \
axis = split.leftSector.type & rpCOLLSECTOR_TYPE_AXISMASK
\
_rpCollLineItStepMacro(_it, axis, \ split.leftSector, split.rightSector, \ split.leftSector.value, split.rightSector.value); \
\
\
*(_start) = (_it).curr.sector.index; \
*(_count) = (_it).curr.sector.contents; \
\
MACRO_STOP

#
# BBoxes

_rpCollSectorBBoxItInitMacro = lambda _it, _tree, _bbox, _clipBBox: None
MACRO_START \
{ \
if _rpCollBBoxBBoxTestMacro(&(_tree).bbox, _bbox):
    \
{ \
_rpCollSectorItInitCollTreeMacro(_it, _tree); \
_rpCollBBoxClipItInitMacro( \ _it, &(_it).dummy, &(_tree).bbox, _bbox, _clipBBox, flags); \
\
else:
    \
{ \
_rpCollItInitAsFinishedMacro(_it); \
\
\
MACRO_STOP

_rpCollSectorBBoxItFindNextEntriesMacro = lambda _it, _start, _count, _clip: None
MACRO_START \
{ \
(_it).curr -= 1; \
while True:  # was: for(;;)  TODO(snake): figure out what this loop does
    \
{ \
sector = (_it).curr.sector; \
split: "RpCollSplit" = None
\
axis: "RwUInt32" = None
\
\
# Do we have a leaf sector?
\
if sector.contents != rpCOLLSECTOR_CONTENTS_SPLIT:
    \
{ \
*(_start) = sector.index; \
*(_count) = sector.contents; \
*(_clip) = (_it).curr.clipFlags; \
break
\
\
\
# Can do a shortcut if completely inside clip bbox
\
if (_it).curr.clipFlags == 0:
    \
{ \
_rpCollSectorGetEntriesMacro( \ (_it).tree, sector, _start, _count); \
*(_clip) = 0; \
break
\
\
\
# Deal with branch sector
\
split = (_it).tree.splits + sector.index; \
axis = split.leftSector.type & rpCOLLSECTOR_TYPE_AXISMASK
\
_rpCollBBoxClipItStepMacro(_it, axis, \ split.leftSector, split.rightSector, \ split.leftSector.value, split.rightSector.value); \
\
\
MACRO_STOP

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    RwBool: "extern" = None
    RpSectorBBoxItFinished(RpSectorBBoxIt *it)

    RwBool: "extern" = None
    RpSectorLineItFinished(RpSectorLineIt *it)

    RwBool: "extern" = None
    RpCollSectorBBoxItFinished(RpCollSectorBBoxIt *it)

    RwBool: "extern" = None
    RpCollSectorLineItFinished(RpCollSectorLineIt *it)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    #
    # RpSector iterators

    void: "extern" = None
    RpSectorBBoxItInit(RpSectorBBoxIt *it, RpWorld *world, RwBBox *bbox)

    extern RpWorldSector *
    RpSectorBBoxItFindNextWorldSector(RpSectorBBoxIt *it)

    void: "extern" = None
    RpSectorLineItInit(RpSectorLineIt *it, RpWorld *world, RwLine *line, RwV3d *padding)

    extern RpWorldSector *
    RpSectorLineItFindNextWorldSector(RpSectorLineIt *it)

    void: "extern" = None
    RpSectorLineItSetFarClip(RpSectorLineIt *it, RwReal value)

    #
    # RpCollSector iterators

    void: "extern" = None
    RpCollSectorBBoxItInit(RpCollSectorBBoxIt *it, RpCollTree *tree, RwBBox *outerBBox, RwBBox *innerBBox)

    void: "extern" = None
    RpCollSectorBBoxItFindNextEntries(RpCollSectorBBoxIt *it, RwUInt16 *start, RwUInt16 *count, RwUInt32 *clipFlags)

    void: "extern" = None
    RpCollSectorLineItInit(RpCollSectorLineIt *it, RpCollTree *tree, RwLine *line, RwV3d *padding)

    void: "extern" = None
    RpCollSectorLineItInitFromSectorIt(RpCollSectorLineIt *it, RpCollTree *tree, RpSectorLineIt *sectIt)

    void: "extern" = None
    RpCollSectorLineItFindNextEntries(RpCollSectorLineIt *it, RwUInt16 *start, RwUInt16 *count)

    void: "extern" = None
    RpCollSectorLineItSetFarClip(RpCollSectorLineIt *it, RwReal value)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* CTQUERY_H */
