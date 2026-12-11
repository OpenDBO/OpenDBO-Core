# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcollis/ctdata.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpcollis/ctdata.c` (560 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    ctdata.c
# Purpose: Collision split tree data management

#
# Include files

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpcollis.rpe import *  # noqa: F403 (it is fine)

from ctdata import *  # noqa: F403 (it is fine)

#
# Types

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    flags: "RwUInt32" = None
    inf: "RwV3d" = None
    sup: "RwV3d" = None
    numEntries: "RwUInt32" = None
    numSplits: "RwUInt32" = None


#
# Macros

rpCOLL_PRE36001_BRANCHNODEID = 2

ISALIGNED = lambda _mem, _alignment: (not (((_alignment)-1) & (_mem)))
ALIGN = lambda _mem, _alignment: None
(((_mem) + ((_alignment)-1)) & ~((_alignment)-1))

#
# Functions


# _rpCollTreeCreate
#
# numEntries   number of entries (eg triangles) in the tree (must be > 0)
# numSplits    number of divisions that hierarchically divide the entries
# (can be zero)
# bbox         bbox enclosing the set of triangles/objects
# flags        RpCollTreeFlags
#
# returns      tree, ready for initialization of RpCollSplit array and map
RpCollTree *
_rpCollTreeCreate(RwUInt16 numEntries, RwUInt16 numSplits, RwBBox *bbox, RwUInt32 flags)
    size: "RwUInt32" = None
    tree: "RpCollTree" = None
    mem: "RwUInt8" = None

    RWFUNCTION(RWSTRING("_rpCollTreeCreate"))
    RWASSERT(bbox)
    RWASSERT(numEntries > 0)

    # Get mem size for RpCollTree, splits array, and map
    size = len(RpCollTree)

    if numSplits > 0:
        size += numSplits * len(RpCollSplit) + rpCOLLSPLIT_ALIGNMENT - 1

    if rpCOLLTREE_USEMAP & flags:
        size += numEntries * len(RwUInt16) + 1

    # Allocate
    mem = RwMalloc(size, rwID_COLLTREE | rwMEMHINTDUR_EVENT)
    if not mem:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    # Init RpCollTree
    tree = mem
    tree.flags = flags
    tree.numEntries = numEntries
    tree.numSplits = numSplits
    tree.bbox = *bbox
    mem += len(RpCollTree)

    # Init Splits
    if numSplits > 0:
        mem = ALIGN(mem, rpCOLLSPLIT_ALIGNMENT)
        tree.splits = mem
        mem += numSplits * len(RpCollSplit)
    else:
        tree.splits = None

    # Init Map
    if rpCOLLTREE_USEMAP & flags:
        mem = ALIGN(mem, 2)
        tree.map = mem
    else:
        tree.map = None

    RWRETURN(tree)


void
_rpCollTreeDestroy(RpCollTree *tree)
    RWFUNCTION(RWSTRING("_rpCollTreeDestroy"))
    RWASSERT(tree)

    RwFree(tree)

    RWRETURNVOID()


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Streaming
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!




# _rpCollTreeStreamGetSize
#
# Get size in bytes of binary stream data for collision tree. This
# does not include the rwID_COLLTREE chunk header.
RwUInt32
_rpCollTreeStreamGetSize(const RpCollTree *tree)
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpCollTreeStreamGetSize"))
    RWASSERT(tree)

    # STRUCT header + rpStreamCollTree
    size = rwCHUNKHEADERSIZE + len(rpStreamCollTree)

    # Splits
    size += tree.numSplits * len(RpCollSplit)

    # Map
    if rpCOLLTREE_USEMAP & tree.flags:
        size += tree.numEntries * len(RwInt16)

    RWRETURN(size)


# _rpCollTreeStreamWrite
#
# Serialise collision tree.
const RpCollTree *
_rpCollTreeStreamWrite(const RpCollTree *tree, RwStream *stream)
    size: "RwUInt32" = None
    streamCollTree: "rpStreamCollTree" = None

    RWFUNCTION(RWSTRING("_rpCollTreeStreamWrite"))
    RWASSERT(tree)
    RWASSERT(stream)

    # Main chunk header
    size = _rpCollTreeStreamGetSize(tree)
    if not RwStreamWriteChunkHeader(stream, rwID_COLLTREE, size):
        RWRETURN(None)

    # Wrap structure data
    size -= rwCHUNKHEADERSIZE
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, size):
        RWRETURN(None)

    # rpStreamCollTree
    streamCollTree.inf = tree.bbox.inf
    streamCollTree.sup = tree.bbox.sup
    streamCollTree.flags = tree.flags
    streamCollTree.numEntries = tree.numEntries
    streamCollTree.numSplits = tree.numSplits

    RwMemRealToFloat32(streamCollTree.inf, len(RwV3d))
    RwMemRealToFloat32(streamCollTree.sup, len(RwV3d))
    RwMemLittleEndian32(streamCollTree, len(rpStreamCollTree))

    if not RwStreamWrite(stream, streamCollTree, len(rpStreamCollTree)):
        RWRETURN(None)

    # Splits
    if tree.numSplits > 0:
        i: "RwUInt32" = None

        for i in range(0, tree.numSplits):
            temp: "RpCollSplit" = None

            temp = tree.splits[i]

            RwMemLittleEndian16(temp.leftSector.index, len(RwUInt16))
            RwMemLittleEndian16(temp.rightSector.index, len(RwUInt16))
            RwMemRealToFloat32(temp.leftSector.value, len(RwReal))
            RwMemLittleEndian32(temp.leftSector.value, len(RwReal))
            RwMemRealToFloat32(temp.rightSector.value, len(RwReal))
            RwMemLittleEndian32(temp.rightSector.value, len(RwReal))

            if not RwStreamWrite(stream, temp, len(RpCollSplit)):
                RWRETURN(None)

    # Map
    if rpCOLLTREE_USEMAP & tree.flags:
        if not RwStreamWriteInt16(stream, tree.map, tree.numEntries * len(RwInt16)):
            RWRETURN(None)

    RWRETURN(tree)


RpCollTree *
_rpCollTreeStreamRead(RwStream *stream)
    tree: "RpCollTree" = None
    version: "RwUInt32" = None
    streamCollTree: "rpStreamCollTree" = None
    bbox: "RwBBox" = None
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpCollTreeStreamRead"))
    RWASSERT(stream)

    # STRUCT header
    if not RwStreamFindChunk(stream, rwID_STRUCT, None, version):
        RWRETURN(None)

    # rpStreamCollTree
    size = len(rpStreamCollTree)
    if RwStreamRead(stream, streamCollTree, size) != size:
        RWRETURN(None)

    RwMemNative32(streamCollTree, len(rpStreamCollTree))
    RwMemFloat32ToReal(streamCollTree.inf, len(RwV3d))
    RwMemFloat32ToReal(streamCollTree.sup, len(RwV3d))

    bbox.inf = streamCollTree.inf
    bbox.sup = streamCollTree.sup

    tree = _rpCollTreeCreate( streamCollTree.numEntries, streamCollTree.numSplits, bbox, streamCollTree.flags)

    if not tree:
        RWRETURN(None)

    # Splits
    if tree.numSplits > 0:
        i: "RwUInt32" = None
        split: "RpCollSplit" = None

        size = tree.numSplits * len(RpCollSplit)
        if RwStreamRead(stream, tree.splits, size) != size:
            _rpCollTreeDestroy(tree)
            RWRETURN(None)

        # Convert to native memory (no effect on most platforms)
        while True:  # was: for(i=0, split=tree->splits; i<tree->numSplits; ++i, ++split)  TODO(snake): figure out what this loop does
            RwMemNative16(split.leftSector.index, len(RwUInt16))
            RwMemNative16(split.rightSector.index, len(RwUInt16))
            RwMemNative32(split.leftSector.value, len(RwReal))
            RwMemFloat32ToReal(split.leftSector.value, len(RwReal))
            RwMemNative32(split.rightSector.value, len(RwReal))
            RwMemFloat32ToReal(split.rightSector.value, len(RwReal))

    # Map
    if rpCOLLTREE_USEMAP & tree.flags:
        if not RwStreamReadInt16(stream, tree.map, tree.numEntries * len(RwInt16)):
            _rpCollTreeDestroy(tree)
            RWRETURN(None)

    RWRETURN(tree)


# _rpCollTreeStreamReadPre36001
#
# Read collision tree from pre 36001 data stream
#
# This function may fail in rare cases for incompatibility reasons (the old
# data format supported >256 entries per leaf node). An error is raised in
# these circumstances, and failConv is set (streaming should continue so that
# the app has a chance of reading all data and doing a rebuild of collision).
#
RpCollTree *
_rpCollTreeStreamReadPre36001(RwStream *stream, RwUInt32 numEntries, RwUInt32 numSplits, RwBBox *bbox, RwBool *failConv)
    tree: "RpCollTree" = None

    # #if rwLIBRARYBASEVERSION >= 0x36001  (preprocessor? i barely know her)
    # #error "_rpCollTreeStreamReadPre36001 should now be removed."
    # #endif

    RWFUNCTION(RWSTRING("_rpCollTreeStreamReadPre36001"))
    RWASSERT(stream)
    RWASSERT((numEntries > 0) and (numEntries < 0x10000))
    RWASSERT(numSplits < 0x10000)
    RWASSERT(bbox)
    RWASSERT(failConv)

    *failConv = False

    # Create the tree
    tree = _rpCollTreeCreate( numEntries, numSplits, bbox, rpCOLLTREE_USEMAP)
    if not tree:
        RWRETURN(None)

    # Splits
    if tree.numSplits > 0:
        split: "RpCollSplit" = None
        RwUInt32 i, numLeafNodes

        # Data for branches - allows for zero branches
        split = tree.splits
        while True:  # was: for(i=0; i<tree->numSplits; ++i, ++split)  TODO(snake): figure out what this loop does
            RwUInt32 types, indices, leftType, rightType

            if not ( RwStreamReadInt(stream, (RwInt32 *) types, len(types)) and RwStreamReadInt(stream, (RwInt32 *) indices, len(indices)) and RwStreamReadReal(stream, split.leftSector.value, len(RwReal)) and RwStreamReadReal(stream, split.rightSector.value, len(RwReal))):
                _rpCollTreeDestroy(tree)
                RWRETURN(None)

            split.rightSector.type = ((types >> 16) & 0xff)
            split.leftSector.type =
            (split.rightSector.type | rpCOLLSECTOR_TYPE_NEG)
            split.rightSector.index = (indices & 0xffff)
            split.leftSector.index = ((indices >> 16) & 0xffff)

            leftType = (types >> 8) & 0xff
            if leftType == rpCOLL_PRE36001_BRANCHNODEID:
                split.leftSector.contents = rpCOLLSECTOR_CONTENTS_SPLIT
            else:
                split.leftSector.contents = 0

            rightType = types & 0xff
            if rightType == rpCOLL_PRE36001_BRANCHNODEID:
                split.rightSector.contents = rpCOLLSECTOR_CONTENTS_SPLIT
            else:
                split.rightSector.contents = 0

        # Leaf data
        if True:  # scoped block (python does not have those, so here is an if)
            start: "RpCollSector" = None
            RpCollSector *curr, *stack[rpCOLLTREE_MAXDEPTH+1]
            nStack: "RwUInt32" = None

            start.contents = rpCOLLSECTOR_CONTENTS_SPLIT
            start.index = 0
            curr = start
            nStack = 1
            numLeafNodes = 0
            while nStack > 0:
                if curr.contents != rpCOLLSECTOR_CONTENTS_SPLIT:
                    count: "RwUInt16" = None
                    data: "RwUInt32" = None

                    RWASSERT(curr.index == numLeafNodes)
                    if not RwStreamReadInt(stream, (RwInt32 *)&data, len(data)):
                        _rpCollTreeDestroy(tree)
                        RWRETURN(None)

                    count = (data >> 16)

                    # We now only allow 8bits for the count, this should always
                    # be enough, but we must check.
                    if count > rpCOLLSECTOR_CONTENTS_MAXCOUNT:
                        *failConv = True
                        _rpCollTreeDestroy(tree)

                        RWMESSAGE((RWSTRING("Unable to convert pre 3.6001 ") RWSTRING("collision data. Requires re-building via API or ") RWSTRING("re-exporting.")))

                        RWERROR((E_RP_COLLIS_STREAM_FAILURE))
                        RWRETURN(None)

                    curr.contents = count
                    curr.index = (data & 0xffff)
                    numLeafNodes += 1
                    curr = stack[nStack -= 1]
                else:
                    stack[nStack += 1] = tree.splits[curr.index].rightSector
                    curr = tree.splits[curr.index].leftSector

        RWASSERT(numLeafNodes == (tree.numSplits + 1))
    else:
        # Single leaf node - we can skip it since data is redundant
        if not RwStreamSkip(stream, len(RwInt32)):
            _rpCollTreeDestroy(tree)
            RWRETURN(None)

    # Map
    if rpCOLLTREE_USEMAP & tree.flags:
        i: "RwUInt32" = None

        for i in range(0, tree.numEntries):
            index: "RwInt32" = None

            if not RwStreamReadInt32(stream, index, len(RwInt32)):
                _rpCollTreeDestroy(tree)
                RWRETURN(None)

            tree.map[i] = index

    RWRETURN(tree)

#


# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rpcollis
# \ref RpCollTreeGetEntryMap retrieves the mapping table of entries
# (ie triangles of a world sector or geometry) in a collision tree.
#
# \param tree   Pointer to the collision tree.
#
# \return Pointer to an array of entry indices, or NULL if the collision
# tree has no mapping table.
#
# The collision tree relies on a specific order of entries where any
# \ref RpCollSector node of the tree contains a contiguous block of the
# entries. Where it is possible to re-order the entries after generation
# of the collision tree, a mapping table is not required
# (see \ref RpCollisionBuildParam).
#
# \see \ref rpcollisoverview
RwUInt16 *
def RpCollTreeGetEntryMap(tree):
    RWAPIFUNCTION(RWSTRING("RpCollTreeGetEntryMap"))
    RWRETURN(tree.map)

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */
