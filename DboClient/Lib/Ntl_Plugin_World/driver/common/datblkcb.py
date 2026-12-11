# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/datblkcb.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/datblkcb.c` (310 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bacachd3.c                                                    *
# *
# Purpose : D3D texture cache handling                                    *
# *

#
# Includes

import stdlib  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)

# This file
from datblkcb import *  # noqa: F403 (it is fine)


#
# Global prototypes

#
# Local Defines

rwBLOCKOFFSETGRANULARITY = 5

#
# Local Types

#
# Local (Static) Prototypes

#
# Globals (across program)

#
# Local (static) Globals

#
# rwDataBlockMgrCreate
#
# On entry   : Nothing
# On exit    : Pointer to datablock callback manager if successful, NULL on failure

RwDataBlockMgr *
_rwDataBlockMgrCreate(void)
    blockMgr: "RwDataBlockMgr" = None

    RWFUNCTION(RWSTRING("_rwDataBlockMgrCreate"))

    blockMgr = RwDriverMalloc(len(RwDataBlockMgr), rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)
    if blockMgr:
        blockMgr.dataBlocks = None
        blockMgr.dataBlocksSize = 0
        blockMgr.dataBlocksLevel = 0

        blockMgr.dataBlockOffsets = None
        blockMgr.dataBlockOffsetSize = 0
        blockMgr.numDataBlockEntries = 0

        blockMgr.sampleNum = 0
        blockMgr.peakLevel = 0

        RWRETURN(blockMgr)

    RWERROR((E_RW_NOMEM, len(RwDataBlockMgr)))
    RWRETURN(None)

#
# rwDataBlockMgrDestroy
#
# On entry   : Datablock callback manager
# On exit    : TRUE on success

RwBool
_rwDataBlockMgrDestroy(RwDataBlockMgr *blockMgr)
    RWFUNCTION(RWSTRING("_rwDataBlockMgrDestroy"))
    RWASSERT(blockMgr)

    if blockMgr.dataBlocks:
        RwDriverFree(blockMgr.dataBlocks)
        blockMgr.dataBlocks = None
    blockMgr.dataBlocksSize = 0
    blockMgr.dataBlocksLevel = 0

    if blockMgr.dataBlockOffsets:
        RwDriverFree(blockMgr.dataBlockOffsets)
        blockMgr.dataBlockOffsets = None
    blockMgr.dataBlockOffsetSize = 0
    blockMgr.numDataBlockEntries = 0

    RwDriverFree(blockMgr)

    RWRETURN(True)

#
# rwDataBlockMgrCreateBlock
#
# On entry   : Datablock callback manager, size, callback
# On exit    : Pointer to datablock on success, NULL on failure

void *
_rwDataBlockMgrCreateBlock(RwDataBlockMgr *blockMgr, RwUInt32 nSize, RwDataBlockCallBack callBack)
    realSizeWanted: "RwUInt32" = None
    newDataBlock: "RwDataBlockCallBack" = None

    RWFUNCTION(RWSTRING("_rwDataBlockMgrCreateBlock"))
    RWASSERT(blockMgr)
    RWASSERT(callBack)

    # Adjust for function pointer, and round to nearest 4 byte offset
    realSizeWanted = (nSize + len(RwDataBlockCallBack) + 3) & ~3

    # Make sure data block memory pool is big enough
    if (blockMgr.dataBlocksLevel + realSizeWanted) > blockMgr.dataBlocksSize:
        newDataBlocks = None
        memSize = (blockMgr.dataBlocksLevel + realSizeWanted)

        # Extend memory allocated
        if blockMgr.dataBlocks:
            newDataBlocks = RwDriverRealloc(blockMgr.dataBlocks, memSize, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
        else:
            newDataBlocks = RwDriverMalloc(memSize, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

        if newDataBlocks == None:
            RWERROR((E_RW_NOMEM, memSize))
            RWRETURN(None)

        blockMgr.dataBlocks = newDataBlocks
        blockMgr.dataBlocksSize = blockMgr.dataBlocksLevel + realSizeWanted

    # Make sure offset array is big enough
    if blockMgr.numDataBlockEntries >= blockMgr.dataBlockOffsetSize:
        newDataBlockOffsets = None
        memSize = (blockMgr.dataBlockOffsetSize + rwBLOCKOFFSETGRANULARITY) * len(RwUInt32)

        # Extend memory allocated
        if blockMgr.dataBlockOffsets:
            newDataBlockOffsets = RwDriverRealloc(blockMgr.dataBlockOffsets, memSize, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
        else:
            newDataBlockOffsets = RwDriverMalloc(memSize, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

        if newDataBlockOffsets == None:
            RWERROR((E_RW_NOMEM, memSize))
            RWRETURN(None)

        blockMgr.dataBlockOffsets = newDataBlockOffsets
        blockMgr.dataBlockOffsetSize += rwBLOCKOFFSETGRANULARITY

    # We now have all the memory we need, so do the biz

    blockMgr.dataBlockOffsets[blockMgr.numDataBlockEntries] = blockMgr.dataBlocksLevel
    newDataBlock = (blockMgr.dataBlocks + blockMgr.dataBlocksLevel)
    *newDataBlock += 1 = callBack

    blockMgr.numDataBlockEntries += 1
    blockMgr.dataBlocksLevel += realSizeWanted

    RWRETURN(newDataBlock)

#
# rwDataBlockMgrRecallBlocks
#
# On entry   : Datablock callback manager, direction to flush in
# On exit    : Pointer to datablock callback manager on success

RwDataBlockMgr *
_rwDataBlockMgrRecallBlocks(RwDataBlockMgr *blockMgr, RwRecallDirection direction)
    RWFUNCTION(RWSTRING("_rwDataBlockMgrRecallBlocks"))
    RWASSERT(blockMgr)

    # Call the callback for every data block entry
    if direction == rwDIRFIFO:
        dataBlockNum = blockMgr.numDataBlockEntries
        offsets = blockMgr.dataBlockOffsets

        while dataBlockNum -= 1:
            fppFunction: "RwDataBlockCallBack" = None

            fppFunction = (blockMgr.dataBlocks + *offsets)
            (*fppFunction)((fppFunction + 1))

            offsets += 1
    else:
        dataBlockNum = blockMgr.numDataBlockEntries
        offsets = blockMgr.dataBlockOffsets + (dataBlockNum-1)
        while dataBlockNum -= 1:
            fppFunction: "RwDataBlockCallBack" = None

            fppFunction = (blockMgr.dataBlocks + *offsets)
            (*fppFunction)((fppFunction + 1))

            offsets -= 1

    RWRETURN(blockMgr)

RwDataBlockMgr *
_rwDataBlockMgrEmptyBlocks(RwDataBlockMgr *blockMgr)
    RWFUNCTION(RWSTRING("_rwDataBlockMgrEmptyBlocks"))

    # We maintain a peak level over sample sizes of <n> samples.  If the
    # allocated memory is more than 1.5 times this peak, we allocate down
    # to the peak size.

    if blockMgr.dataBlocksLevel > blockMgr.peakLevel:
        blockMgr.peakLevel = blockMgr.dataBlocksLevel

    blockMgr.sampleNum = (blockMgr.sampleNum + 1) & 63

    if blockMgr.sampleNum == 0:
        # We must have just wrapped, we can proceed to check memory allocation
        if blockMgr.dataBlocksSize > (blockMgr.peakLevel + (blockMgr.peakLevel >> 1)):
            newDataBlocks = None

            # Data block is bigger than 1.5 times peak, so shrink it to peak level

            if blockMgr.peakLevel:
                newDataBlocks = RwDriverRealloc(blockMgr.dataBlocks, blockMgr.peakLevel, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
                if newDataBlocks != None:
                    blockMgr.dataBlocks = newDataBlocks
                    blockMgr.dataBlocksSize = blockMgr.peakLevel
            else:
                RwDriverFree(blockMgr.dataBlocks)
                blockMgr.dataBlocks = None
                blockMgr.dataBlocksSize = blockMgr.peakLevel

        # Reset stats
        blockMgr.peakLevel = 0

    # Just reset all the pointers
    blockMgr.dataBlocksLevel = 0
    blockMgr.numDataBlockEntries = 0

    RWRETURN(blockMgr)
