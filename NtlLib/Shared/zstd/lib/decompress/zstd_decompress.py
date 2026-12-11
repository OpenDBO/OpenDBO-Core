# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/decompress/zstd_decompress.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/decompress/zstd_decompress.c` (2512 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.


#
# Tuning parameters
# !
# HEAPMODE :
# Select how default decompression function ZSTD_decompress() allocates its context,
# on stack (0), or into heap (1, default; requires malloc()).
# Note that functions with explicit context such as ZSTD_decompressDCtx() are unaffected.
# #ifndef ZSTD_HEAPMODE  (preprocessor? i barely know her)
ZSTD_HEAPMODE = 1
# #endif

# !
# LEGACY_SUPPORT :
# if set to 1+, ZSTD_decompress() can decode older formats (v0.1+)
# #ifndef ZSTD_LEGACY_SUPPORT
ZSTD_LEGACY_SUPPORT = 0
# #endif

# !
# MAXWINDOWSIZE_DEFAULT :
# maximum window size accepted by DStream __by default__.
# Frames requiring more memory will be rejected.
# It's possible to set a different limit using ZSTD_DCtx_setMaxWindowSize().
# #ifndef ZSTD_MAXWINDOWSIZE_DEFAULT
ZSTD_MAXWINDOWSIZE_DEFAULT = (((U32)1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT) + 1)
# #endif

# !
# NO_FORWARD_PROGRESS_MAX :
# maximum allowed nb of calls to ZSTD_decompressStream()
# without any forward progress
# (defined as: no byte read from input, and no byte flushed to output)
# before triggering an error.
# #ifndef ZSTD_NO_FORWARD_PROGRESS_MAX
ZSTD_NO_FORWARD_PROGRESS_MAX = 16
# #endif


# -
# Dependencies
from ...common.zstd_deps.h___.__ZSTD_memcpy__ZSTD_memmove__ZSTD_memset__. import *  # noqa: F403 (it is fine)
from ...common.allocations.h__.__ZSTD_customMalloc__ZSTD_customCalloc__ZSTD_customFree__. import *  # noqa: F403 (it is fine)
from ...common.bmi2 import *  # noqa: F403 (it is fine)
from ...common.error_private import *  # noqa: F403 (it is fine)
from ...common.zstd_internal.h__.__blockProperties_t__. import *  # noqa: F403 (it is fine)
from ...common.mem.h_________.__low_level_memory_routines__. import *  # noqa: F403 (it is fine)
from ...common.bits.h__.__ZSTD_highbit32__. import *  # noqa: F403 (it is fine)
FSE_STATIC_LINKING_ONLY = True
from ...common.fse import *  # noqa: F403 (it is fine)
from ...common.huf import *  # noqa: F403 (it is fine)
from ...common.xxhash.h_.__XXH64_reset__XXH64_update__XXH64_digest__XXH64__. import *  # noqa: F403 (it is fine)
from zstd_decompress_internal.h___.__ZSTD_DCtx__. import *  # noqa: F403 (it is fine)
from zstd_ddict.h__.__ZSTD_DDictDictContent__. import *  # noqa: F403 (it is fine)
from zstd_decompress_block.h___.__ZSTD_decompressBlock_internal__. import *  # noqa: F403 (it is fine)

# #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT>=1)
from ...legacy.zstd_legacy import *  # noqa: F403 (it is fine)
# #endif



#
# Multiple DDicts Hashset internals *

DDICT_HASHSET_MAX_LOAD_FACTOR_COUNT_MULT = 4
DDICT_HASHSET_MAX_LOAD_FACTOR_SIZE_MULT = 3 /* These two constants represent SIZE_MULT/COUNT_MULT load factor without using a float.
* Currently, that means a 0.75 load factor.
* So, if count * COUNT_MULT >= size * SIZE_MULT, then we've reached
* the load factor of the ddict hash set.
*/

DDICT_HASHSET_TABLE_BASE_SIZE = 64
DDICT_HASHSET_RESIZE_FACTOR = 2

# Hash function to determine starting position of dict insertion within the table
# Returns an index between [0, hashSet->ddictPtrTableSize]
def ZSTD_DDictHashSet_getIndex(hashSet, dictID) -> "size_t":
    hash = XXH64(dictID, len(U32), 0)
    # DDict ptr table size is a multiple of 2, use size - 1 as mask to get index within [0, hashSet->ddictPtrTableSize)
    return hash & (hashSet.ddictPtrTableSize - 1)

# Adds DDict to a hashset without resizing it.
# If inserting a DDict with a dictID that already exists in the set, replaces the one in the set.
# Returns 0 if successful, or a zstd error code if something went wrong.
def ZSTD_DDictHashSet_emplaceDDict(hashSet, ddict) -> "size_t":
    dictID = ZSTD_getDictID_fromDDict(ddict)
    idx = ZSTD_DDictHashSet_getIndex(hashSet, dictID)
    idxRangeMask = hashSet.ddictPtrTableSize - 1
    RETURN_ERROR_IF(hashSet.ddictPtrCount == hashSet.ddictPtrTableSize, GENERIC, "Hash set is full!")
    DEBUGLOG(4, "Hashed index: for dictID: %u is %zu", dictID, idx)
    while hashSet.ddictPtrTable[idx] != None:
        # Replace existing ddict if inserting ddict with same dictID
        if ZSTD_getDictID_fromDDict(hashSet.ddictPtrTable[idx]) == dictID:
            DEBUGLOG(4, "DictID already exists, replacing rather than adding")
            hashSet.ddictPtrTable[idx] = ddict
            return 0
        idx = (idx + 1) & idxRangeMask
    DEBUGLOG(4, "Final idx after probing for dictID %u is: %zu", dictID, idx)
    hashSet.ddictPtrTable[idx] = ddict
    hashSet.ddictPtrCount += 1
    return 0

# Expands hash table by factor of DDICT_HASHSET_RESIZE_FACTOR and
# rehashes all values, allocates new table, frees old table.
# Returns 0 on success, otherwise a zstd error code.
def ZSTD_DDictHashSet_expand(hashSet, customMem) -> "size_t":
    newTableSize = hashSet.ddictPtrTableSize * DDICT_HASHSET_RESIZE_FACTOR
    newTable = ZSTD_customCalloc(len(ZSTD_DDict*) * newTableSize, customMem)
    oldTable = hashSet.ddictPtrTable
    oldTableSize = hashSet.ddictPtrTableSize
    i: "size_t" = None

    DEBUGLOG(4, "Expanding DDict hash table! Old size: %zu new size: %zu", oldTableSize, newTableSize)
    RETURN_ERROR_IF(not newTable, memory_allocation, "Expanded hashset allocation failed!")
    hashSet.ddictPtrTable = newTable
    hashSet.ddictPtrTableSize = newTableSize
    hashSet.ddictPtrCount = 0
    for i in range(0, oldTableSize):
        if oldTable[i] != None:
            FORWARD_IF_ERROR(ZSTD_DDictHashSet_emplaceDDict(hashSet, oldTable[i]), "")
    ZSTD_customFree(oldTable, customMem)
    DEBUGLOG(4, "Finished re-hash")
    return 0

# Fetches a DDict with the given dictID
# Returns the ZSTD_DDict* with the requested dictID. If it doesn't exist, then returns NULL.
def ZSTD_DDictHashSet_getDDict(hashSet, dictID) -> "ZSTD_DDict":
    idx = ZSTD_DDictHashSet_getIndex(hashSet, dictID)
    idxRangeMask = hashSet.ddictPtrTableSize - 1
    DEBUGLOG(4, "Hashed index: for dictID: %u is %zu", dictID, idx)
    while hashSet.ddictPtrTable[idx] != None:
        if ZSTD_getDictID_fromDDict(hashSet.ddictPtrTable[idx]) == dictID:
            break
        # ID 0 is valid for raw-content dictionaries, not an empty slot.
        idx = (idx + 1) & idxRangeMask
    DEBUGLOG(4, "Final idx after probing for dictID %u is: %zu", dictID, idx)
    return hashSet.ddictPtrTable[idx]

# Allocates space for and returns a ddict hash set
# The hash set's ZSTD_DDict* table has all values automatically set to NULL to begin with.
# Returns NULL if allocation failed.
def ZSTD_createDDictHashSet(customMem) -> "ZSTD_DDictHashSet":
    ret = ZSTD_customMalloc(len(ZSTD_DDictHashSet), customMem)
    DEBUGLOG(4, "Allocating new hash set")
    if not ret:
        return None
    ret.ddictPtrTable = ZSTD_customCalloc(DDICT_HASHSET_TABLE_BASE_SIZE * len(ZSTD_DDict*), customMem)
    if not ret.ddictPtrTable:
        ZSTD_customFree(ret, customMem)
        return None
    ret.ddictPtrTableSize = DDICT_HASHSET_TABLE_BASE_SIZE
    ret.ddictPtrCount = 0
    return ret

# Frees the table of ZSTD_DDict* within a hashset, then frees the hashset itself.
# Note: The ZSTD_DDict* within the table are NOT freed.
def ZSTD_freeDDictHashSet(hashSet, customMem) -> None:
    DEBUGLOG(4, "Freeing ddict hash set")
    if hashSet and hashSet.ddictPtrTable:
        ZSTD_customFree(hashSet.ddictPtrTable, customMem)
    if hashSet:
        ZSTD_customFree(hashSet, customMem)

# Public function: Adds a DDict into the ZSTD_DDictHashSet, possibly triggering a resize of the hash set.
# Returns 0 on success, or a ZSTD error.
def ZSTD_DDictHashSet_addDDict(hashSet, ddict, customMem) -> "size_t":
    DEBUGLOG(4, "Adding dict ID: %u to hashset with - Count: %zu Tablesize: %zu", ZSTD_getDictID_fromDDict(ddict), hashSet.ddictPtrCount, hashSet.ddictPtrTableSize)
    if hashSet.ddictPtrCount * DDICT_HASHSET_MAX_LOAD_FACTOR_COUNT_MULT >= hashSet.ddictPtrTableSize * DDICT_HASHSET_MAX_LOAD_FACTOR_SIZE_MULT:
        FORWARD_IF_ERROR(ZSTD_DDictHashSet_expand(hashSet, customMem), "")
    FORWARD_IF_ERROR(ZSTD_DDictHashSet_emplaceDDict(hashSet, ddict), "")
    return 0

# -
# Context management
def ZSTD_sizeof_DCtx(dctx) -> "size_t":
    if dctx==None:
        return 0
        /* support sizeof None */
    return len(*dctx)
    + ZSTD_sizeof_DDict(dctx.ddictLocal)
    + dctx.inBuffSize + dctx.outBuffSize

def ZSTD_estimateDCtxSize() -> "size_t":
    return len(ZSTD_DCtx)


def ZSTD_startingInputLength(format) -> "size_t":
    size_t const startingInputLength = ZSTD_FRAMEHEADERSIZE_PREFIX(format)
    # only supports formats ZSTD_f_zstd1 and ZSTD_f_zstd1_magicless
    assert( (format == ZSTD_f_zstd1) or (format == ZSTD_f_zstd1_magicless) )
    return startingInputLength

def ZSTD_DCtx_resetParameters(dctx) -> None:
    assert(dctx.streamStage == zdss_init)
    dctx.format = ZSTD_f_zstd1
    dctx.maxWindowSize = ZSTD_MAXWINDOWSIZE_DEFAULT
    dctx.outBufferMode = ZSTD_bm_buffered
    dctx.forceIgnoreChecksum = ZSTD_d_validateChecksum
    dctx.refMultipleDDicts = ZSTD_rmd_refSingleDDict
    dctx.disableHufAsm = 0
    dctx.maxBlockSizeParam = 0

def ZSTD_initDCtx_internal(dctx, customMem) -> None:
    dctx.customMem = customMem
    dctx.staticSize = 0
    dctx.ddict = None
    dctx.ddictLocal = None
    dctx.dictEnd = None
    dctx.ddictIsCold = 0
    dctx.dictUses = ZSTD_dont_use
    dctx.inBuff = None
    dctx.inBuffSize = 0
    dctx.outBuffSize = 0
    dctx.streamStage = zdss_init
    dctx.stage = ZSTDds_getFrameHeaderSize
    dctx.expected = 0; /* ZSTD_decompressContinue() requires ZSTD_decompressBegin() first */
    # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT>=1)
    dctx.legacyContext = None
    dctx.previousLegacyVersion = 0
    # #endif
    dctx.noForwardProgress = 0
    dctx.oversizedDuration = 0
    dctx.isFrameDecompression = 1
    # #if DYNAMIC_BMI2
    ZSTD_SET_BMI2(dctx.bmi2, ZSTD_cpuSupportsBmi2())
    # #endif
    dctx.ddictSet = None
    ZSTD_DCtx_resetParameters(dctx)
    # #ifdef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
    dctx.dictContentEndForFuzzing = None
    # #endif

def ZSTD_initStaticDCtx(workspace, workspaceSize) -> "ZSTD_DCtx":
    ZSTD_DCtx* const dctx = workspace

    if workspace & 7:
        return None
        /* 8-aligned */
    if workspaceSize < len(ZSTD_DCtx):
        return None
        /* minimum size */

    ZSTD_initDCtx_internal(dctx, ZSTD_defaultCMem)
    dctx.staticSize = workspaceSize
    dctx.inBuff = (dctx+1)
    return dctx

def ZSTD_createDCtx_internal(customMem) -> "ZSTD_DCtx":
    if (not customMem.customAlloc) ^ (not customMem.customFree):
        return None

    { ZSTD_DCtx* const dctx = ZSTD_customMalloc(len(*dctx), customMem)
    if not dctx:
        return None
    ZSTD_initDCtx_internal(dctx, customMem)
    return dctx

def ZSTD_createDCtx_advanced(customMem) -> "ZSTD_DCtx":
    return ZSTD_createDCtx_internal(customMem)

def ZSTD_createDCtx() -> "ZSTD_DCtx":
    DEBUGLOG(3, "ZSTD_createDCtx")
    return ZSTD_createDCtx_internal(ZSTD_defaultCMem)

def ZSTD_clearDict(dctx) -> None:
    ZSTD_freeDDict(dctx.ddictLocal)
    dctx.ddictLocal = None
    dctx.ddict = None
    dctx.dictUses = ZSTD_dont_use

# Abandon any active or failed streaming session.
# This is the implementation of ZSTD_reset_session_only.
# Single-shot entry points call it first, so that a DCtx left mid-stream
# (or in an undefined state after a streaming error) can be reused, and
# so that it is returned to a clean streaming state afterwards.
def ZSTD_DCtx_resetSession(dctx) -> None:
    # A prefix is only used once : if a frame was started, it is abandoned now,
    # so the prefix must not leak into the next frame
    if dctx.streamStage != zdss_init and dctx.dictUses == ZSTD_use_once:
        ZSTD_clearDict(dctx)
    dctx.streamStage = zdss_init
    dctx.noForwardProgress = 0
    dctx.isFrameDecompression = 1

# Discard borrowed dictionary references without freeing the DDicts.
def ZSTD_clearDDictSet(dctx) -> None:
    if dctx.ddictSet != None:
        assert(not dctx.staticSize)
        ZSTD_freeDDictHashSet(dctx.ddictSet, dctx.customMem)
        dctx.ddictSet = None

def ZSTD_freeDCtx(dctx) -> "size_t":
    if dctx==None:
        return 0
        /* support free on None */
    RETURN_ERROR_IF(dctx.staticSize, memory_allocation, "not compatible with static DCtx")
    { ZSTD_customMem const cMem = dctx.customMem
    ZSTD_clearDict(dctx)
    ZSTD_customFree(dctx.inBuff, cMem)
    dctx.inBuff = None
    # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT >= 1)
    if dctx.legacyContext:
        ZSTD_freeLegacyStreamContext(dctx.legacyContext, dctx.previousLegacyVersion)
    # #endif
    ZSTD_clearDDictSet(dctx)
    ZSTD_customFree(dctx, cMem)
    return 0

# Look up the DDict for a complete, valid Zstandard frame header.
# The result is for this frame only; it does not change the single-DDict state.
#
# Returns dictionary_wrong if the set does not contain a requested nonzero ID.
# For ID 0, returns the registered DDict, or NULL to use no dictionary.
#
# Must be called before installing the dictionary's decoding state.
# ZSTD_d_refMultipleDDicts must be enabled for this function to be called.
def ZSTD_DCtx_getFrameDDict(dctx, dictID, ddict) -> "size_t":
    frameDDict: "ZSTD_DDict" = None
    assert(dctx.refMultipleDDicts and dctx.ddictSet)
    assert(dctx.ddictLocal == None and dctx.ddict == None)
    assert(dctx.dictUses == ZSTD_dont_use)
    DEBUGLOG(4, "Looking up requested dict ID from frame")
    frameDDict = ZSTD_DDictHashSet_getDDict(dctx.ddictSet, dictID)
    RETURN_ERROR_IF(frameDDict == None and dictID != 0, dictionary_wrong, "No matching DDict in the set")
    DEBUGLOG(4, "DDict lookup complete")
    assert(frameDDict == None or ZSTD_getDictID_fromDDict(frameDDict) == dictID)
    *ddict = frameDDict
    return 0


# -
# Frame header decoding

# ! ZSTD_isFrame() :
# Tells if the content of `buffer` starts with a valid Frame Identifier.
# Note : Frame Identifier is 4 bytes. If `size < 4`, @return will always be 0.
# Note 2 : Legacy Frame Identifiers are considered valid only if Legacy Support is enabled.
# Note 3 : Skippable Frame Identifiers are considered valid.
def ZSTD_isFrame(buffer, size):
    if size < ZSTD_FRAMEIDSIZE:
        return 0
    { U32 const magic = MEM_readLE32(buffer)
    if magic == ZSTD_MAGICNUMBER:
        return 1
    if (magic & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
        return 1
# #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT >= 1)
if ZSTD_isLegacy(buffer, size):
    return 1
# #endif
return 0

# ! ZSTD_isSkippableFrame() :
# Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.
# Note : Frame Identifier is 4 bytes. If `size < 4`, @return will always be 0.
def ZSTD_isSkippableFrame(buffer, size):
    if size < ZSTD_FRAMEIDSIZE:
        return 0
    { U32 const magic = MEM_readLE32(buffer)
    if (magic & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
        return 1
return 0

# ZSTD_frameHeaderSize_internal() :
# srcSize must be large enough to reach header size fields.
# note : only works for formats ZSTD_f_zstd1 and ZSTD_f_zstd1_magicless.
# @return : size of the Frame Header
# or an error code, which can be tested with ZSTD_isError()
def ZSTD_frameHeaderSize_internal(src, srcSize, format) -> "size_t":
    size_t const minInputSize = ZSTD_startingInputLength(format)
    RETURN_ERROR_IF(srcSize < minInputSize, srcSize_wrong, "")

    { BYTE const fhd = (src)[minInputSize-1]
    U32 const dictID= fhd & 3
    U32 const singleSegment = (fhd >> 5) & 1
    U32 const fcsId = fhd >> 6
    return minInputSize + not singleSegment
    + ZSTD_did_fieldSize[dictID] + ZSTD_fcs_fieldSize[fcsId]
    + (singleSegment and not fcsId)

# ZSTD_frameHeaderSize() :
# srcSize must be >= ZSTD_frameHeaderSize_prefix.
# @return : size of the Frame Header,
# or an error code (if srcSize is too small)
def ZSTD_frameHeaderSize(src, srcSize) -> "size_t":
    return ZSTD_frameHeaderSize_internal(src, srcSize, ZSTD_f_zstd1)


# ZSTD_getFrameHeader_advanced() :
# decode Frame Header, or require larger `srcSize`.
# note : only works for formats ZSTD_f_zstd1 and ZSTD_f_zstd1_magicless
# @return : 0, `zfhPtr` is correctly filled,
# >0, `srcSize` is too small, value is wanted `srcSize` amount,
# or an error code, which can be tested using ZSTD_isError()
def ZSTD_getFrameHeader_advanced(zfhPtr, src, srcSize, format) -> "size_t":
    ip = src
    size_t const minInputSize = ZSTD_startingInputLength(format)

    DEBUGLOG(5, "ZSTD_getFrameHeader_advanced: minInputSize = %zu, srcSize = %zu", minInputSize, srcSize)

    if srcSize > 0:
        # note : technically could be considered an assert(), since it's an invalid entry
        RETURN_ERROR_IF(src==None, GENERIC, "invalid parameter : src==NULL, but srcSize>0")
    if srcSize < minInputSize:
        if srcSize > 0 and format != ZSTD_f_zstd1_magicless:
            # when receiving less than @minInputSize bytes,
            # control these bytes at least correspond to a supported magic number
            # in order to error out early if they don't.
            size_t const toCopy = MIN(4, srcSize)
            unsigned char hbuf[4]; MEM_writeLE32(hbuf, ZSTD_MAGICNUMBER)
            assert(src != None)
            ZSTD_memcpy(hbuf, src, toCopy)
            if MEM_readLE32(hbuf) != ZSTD_MAGICNUMBER:
                # not a zstd frame : let's check if it's a skippable frame
                MEM_writeLE32(hbuf, ZSTD_MAGIC_SKIPPABLE_START)
                ZSTD_memcpy(hbuf, src, toCopy)
                if (MEM_readLE32(hbuf) & ZSTD_MAGIC_SKIPPABLE_MASK) != ZSTD_MAGIC_SKIPPABLE_START:
                    RETURN_ERROR(prefix_unknown, "first bytes don't correspond to any supported magic number")
        return minInputSize

    ZSTD_memset(zfhPtr, 0, len(*zfhPtr)); /* not strictly necessary, but static analyzers may not understand that zfhPtr will be read only if return value is zero, since they are 2 different signals */
    if (format != ZSTD_f_zstd1_magicless) and (MEM_readLE32(src) != ZSTD_MAGICNUMBER):
        if (MEM_readLE32(src) & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
            # skippable frame
            if srcSize < ZSTD_SKIPPABLEHEADERSIZE:
                return ZSTD_SKIPPABLEHEADERSIZE
                /* magic number + frame length */
            ZSTD_memset(zfhPtr, 0, len(*zfhPtr))
            zfhPtr.frameType = ZSTD_skippableFrame
            zfhPtr.dictID = MEM_readLE32(src) - ZSTD_MAGIC_SKIPPABLE_START
            zfhPtr.headerSize = ZSTD_SKIPPABLEHEADERSIZE
            zfhPtr.frameContentSize = MEM_readLE32(src + ZSTD_FRAMEIDSIZE)
            return 0
        RETURN_ERROR(prefix_unknown, "")

    # ensure there is enough `srcSize` to fully read/decode frame header
    { size_t const fhsize = ZSTD_frameHeaderSize_internal(src, srcSize, format)
    if srcSize < fhsize:
        return fhsize
    zfhPtr.headerSize = fhsize

{ BYTE const fhdByte = ip[minInputSize-1]
pos = minInputSize
U32 const dictIDSizeCode = fhdByte&3
U32 const checksumFlag = (fhdByte>>2)&1
U32 const singleSegment = (fhdByte>>5)&1
U32 const fcsID = fhdByte>>6
windowSize = 0
dictID = 0
frameContentSize = ZSTD_CONTENTSIZE_UNKNOWN
def RETURN_ERROR_IF(x08=0, frameParameter_unsupported, bits, zero): ...

if not singleSegment:
    BYTE const wlByte = ip[pos += 1]
    U32 const windowLog = (wlByte >> 3) + ZSTD_WINDOWLOG_ABSOLUTEMIN
    RETURN_ERROR_IF(windowLog > ZSTD_WINDOWLOG_MAX, frameParameter_windowTooLarge, "")
    windowSize = (1 << windowLog)
    windowSize += (windowSize >> 3) * (wlByte&7)
match dictIDSizeCode:
    case _:
        assert(0); /* impossible */
    ZSTD_FALLTHROUGH
    case 0:
        break
    case 1:
        dictID = ip[pos]
        pos += 1
        break
    case 2:
        dictID = MEM_readLE16(ip+pos)
        pos+=2
        break
    case 3:
        dictID = MEM_readLE32(ip+pos)
        pos+=4
        break
match fcsID:
    case _:
        assert(0); /* impossible */
    ZSTD_FALLTHROUGH
    case 0:
        if frameContentSize = ip[pos]
        break
    case 1:
        frameContentSize = MEM_readLE16(ip+pos)+256
        break
    case 2:
        frameContentSize = MEM_readLE32(ip+pos)
        break
    case 3:
        frameContentSize = MEM_readLE64(ip+pos)
        break
if singleSegment:
    windowSize = frameContentSize

zfhPtr.frameType = ZSTD_frame
zfhPtr.frameContentSize = frameContentSize
zfhPtr.windowSize = windowSize
zfhPtr.blockSizeMax = MIN(windowSize, ZSTD_BLOCKSIZE_MAX)
zfhPtr.dictID = dictID
zfhPtr.checksumFlag = checksumFlag
return 0

# ZSTD_getFrameHeader() :
# decode Frame Header, or require larger `srcSize`.
# note : this function does not consume input, it only reads it.
# @return : 0, `zfhPtr` is correctly filled,
# >0, `srcSize` is too small, value is wanted `srcSize` amount,
# or an error code, which can be tested using ZSTD_isError()
def ZSTD_getFrameHeader(zfhPtr, src, srcSize) -> "size_t":
    return ZSTD_getFrameHeader_advanced(zfhPtr, src, srcSize, ZSTD_f_zstd1)

# ZSTD_getFrameContentSize() :
# compatible with legacy mode
# @return : decompressed size of the single frame pointed to be `src` if known, otherwise
# - ZSTD_CONTENTSIZE_UNKNOWN if the size cannot be determined
# - ZSTD_CONTENTSIZE_ERROR if an error occurred (e.g. invalid magic number, srcSize too small)
def ZSTD_getFrameContentSize(src, srcSize) -> "long long":
    # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT >= 1)
    if ZSTD_isLegacy(src, srcSize):
        unsigned long long const ret = ZSTD_getDecompressedSize_legacy(src, srcSize)
        return ret == 0 ? ZSTD_CONTENTSIZE_UNKNOWN : ret
    # #endif
    { ZSTD_FrameHeader zfh
    if ZSTD_getFrameHeader(zfh, src, srcSize) != 0:
        return ZSTD_CONTENTSIZE_ERROR
    if zfh.frameType == ZSTD_skippableFrame:
        return 0
    else:
        return zfh.frameContentSize

def readSkippableFrameSize(src, srcSize) -> "size_t":
    size_t const skippableHeaderSize = ZSTD_SKIPPABLEHEADERSIZE
    sizeU32: "U32" = None

    RETURN_ERROR_IF(srcSize < ZSTD_SKIPPABLEHEADERSIZE, srcSize_wrong, "")

    sizeU32 = MEM_readLE32((BYTE const*)src + ZSTD_FRAMEIDSIZE)
    RETURN_ERROR_IF((sizeU32 + ZSTD_SKIPPABLEHEADERSIZE) < sizeU32, frameParameter_unsupported, "")
    { size_t const skippableSize = skippableHeaderSize + sizeU32
    RETURN_ERROR_IF(skippableSize > srcSize, srcSize_wrong, "")
    return skippableSize

# ! ZSTD_readSkippableFrame() :
# Retrieves content of a skippable frame, and writes it to dst buffer.
#
# The parameter magicVariant will receive the magicVariant that was supplied when the frame was written,
# i.e. magicNumber - ZSTD_MAGIC_SKIPPABLE_START.  This can be NULL if the caller is not interested
# in the magicVariant.
#
# Returns an error if destination buffer is not large enough, or if this is not a valid skippable frame.
#
# @return : number of bytes written or a ZSTD error.
def ZSTD_readSkippableFrame(dst, dstCapacity, magicVariant, optional, src, srcSize) -> "size_t":
    RETURN_ERROR_IF(srcSize < ZSTD_SKIPPABLEHEADERSIZE, srcSize_wrong, "")

    { U32 const magicNumber = MEM_readLE32(src)
    skippableFrameSize = readSkippableFrameSize(src, srcSize)
    skippableContentSize = skippableFrameSize - ZSTD_SKIPPABLEHEADERSIZE

    # check input validity
    RETURN_ERROR_IF(not ZSTD_isSkippableFrame(src, srcSize), frameParameter_unsupported, "")
    RETURN_ERROR_IF(skippableFrameSize < ZSTD_SKIPPABLEHEADERSIZE or skippableFrameSize > srcSize, srcSize_wrong, "")
    RETURN_ERROR_IF(skippableContentSize > dstCapacity, dstSize_tooSmall, "")

    # deliver payload
    if skippableContentSize > 0 and dst != None:
        ZSTD_memcpy(dst, src + ZSTD_SKIPPABLEHEADERSIZE, skippableContentSize)
    if magicVariant != None:
        *magicVariant = magicNumber - ZSTD_MAGIC_SKIPPABLE_START
    return skippableContentSize

# ZSTD_findDecompressedSize() :
# `srcSize` must be the exact length of some number of ZSTD compressed and/or
# skippable frames
# note: compatible with legacy mode
# @return : decompressed size of the frames contained
def ZSTD_findDecompressedSize(src, srcSize) -> "long long":
    unsigned long long totalDstSize = 0

    while srcSize >= ZSTD_startingInputLength(ZSTD_f_zstd1):
        U32 const magicNumber = MEM_readLE32(src)

        if (magicNumber & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
            size_t const skippableSize = readSkippableFrameSize(src, srcSize)
            if ZSTD_isError(skippableSize):
                return ZSTD_CONTENTSIZE_ERROR
            assert(skippableSize <= srcSize)

            src = src + skippableSize
            srcSize -= skippableSize
            continue

        { unsigned long long const fcs = ZSTD_getFrameContentSize(src, srcSize)
        if fcs >= ZSTD_CONTENTSIZE_ERROR:
            return fcs

        if totalDstSize + fcs < totalDstSize:
            return ZSTD_CONTENTSIZE_ERROR
            /* check for overflow */
        totalDstSize += fcs
    # skip to next frame
    { size_t const frameSrcSize = ZSTD_findFrameCompressedSize(src, srcSize)
    if ZSTD_isError(frameSrcSize):
        return ZSTD_CONTENTSIZE_ERROR
    assert(frameSrcSize <= srcSize)

    src = src + frameSrcSize
    srcSize -= frameSrcSize
/* while (srcSize >= ZSTD_frameHeaderSize_prefix) */

if srcSize:
    return ZSTD_CONTENTSIZE_ERROR

return totalDstSize

# ZSTD_getDecompressedSize() :
# compatible with legacy mode
# @return : decompressed size if known, 0 otherwise
# note : 0 can mean any of the following :
# - frame content is empty
# - decompressed size field is not present in frame header
# - frame header unknown / not supported
# - frame header not complete (`srcSize` too small)
def ZSTD_getDecompressedSize(src, srcSize) -> "long long":
    unsigned long long const ret = ZSTD_getFrameContentSize(src, srcSize)
    ZSTD_STATIC_ASSERT(ZSTD_CONTENTSIZE_ERROR < ZSTD_CONTENTSIZE_UNKNOWN)
    return (ret >= ZSTD_CONTENTSIZE_ERROR) ? 0 : ret


# ZSTD_decodeFrameHeader() :
# `headerSize` must be the size provided by ZSTD_frameHeaderSize().
# The dictionary's decoding state must already be installed.
# @return : 0 if success, or an error code, which can be tested using ZSTD_isError()
def ZSTD_decodeFrameHeader(dctx, src, headerSize) -> "size_t":
    size_t const result = ZSTD_getFrameHeader_advanced(&(dctx.fParams), src, headerSize, dctx.format)
    if ZSTD_isError(result):
        return result
        /* invalid header */
    RETURN_ERROR_IF(result>0, srcSize_wrong, "headerSize too small")

    # #ifndef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
    # Skip the dictID check in fuzzing mode, because it makes the search
    # harder.
    RETURN_ERROR_IF(dctx.fParams.dictID and (dctx.dictID != dctx.fParams.dictID), dictionary_wrong, "")
    # #endif
    dctx.validateChecksum = (dctx.fParams.checksumFlag and not dctx.forceIgnoreChecksum) ? 1 : 0
    if dctx.validateChecksum:
        XXH64_reset(dctx.xxhState, 0)
    return 0

def ZSTD_errorFrameSizeInfo(ret) -> "ZSTD_frameSizeInfo":
    frameSizeInfo: "ZSTD_frameSizeInfo" = None
    frameSizeInfo.compressedSize = ret
    frameSizeInfo.decompressedBound = ZSTD_CONTENTSIZE_ERROR
    return frameSizeInfo

def ZSTD_findFrameSizeInfo(src, srcSize, format) -> "ZSTD_frameSizeInfo":
    frameSizeInfo: "ZSTD_frameSizeInfo" = None
    ZSTD_memset(frameSizeInfo, 0, len(ZSTD_frameSizeInfo))

    # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT >= 1)
    if format == ZSTD_f_zstd1 and ZSTD_isLegacy(src, srcSize):
        return ZSTD_findFrameSizeInfoLegacy(src, srcSize)
    # #endif

    if format == ZSTD_f_zstd1 and (srcSize >= ZSTD_SKIPPABLEHEADERSIZE) and (MEM_readLE32(src) & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
        frameSizeInfo.compressedSize = readSkippableFrameSize(src, srcSize)
        assert(ZSTD_isError(frameSizeInfo.compressedSize) or frameSizeInfo.compressedSize <= srcSize)
        return frameSizeInfo
    else:
        ip = src
        const BYTE* const ipstart = ip
        remainingSize = srcSize
        nbBlocks = 0
        zfh: "ZSTD_FrameHeader" = None

        # Extract Frame Header
        { size_t const ret = ZSTD_getFrameHeader_advanced(zfh, src, srcSize, format)
        if ZSTD_isError(ret):
            return ZSTD_errorFrameSizeInfo(ret)
        if ret > 0:
            return ZSTD_errorFrameSizeInfo(ERROR(srcSize_wrong))

    ip += zfh.headerSize
    remainingSize -= zfh.headerSize

    # Iterate over each block
    while 1:
        blockProperties: "blockProperties_t" = None
        size_t const cBlockSize = ZSTD_getcBlockSize(ip, remainingSize, blockProperties)
        if ZSTD_isError(cBlockSize):
            return ZSTD_errorFrameSizeInfo(cBlockSize)

        if ZSTD_blockHeaderSize + cBlockSize > remainingSize:
            return ZSTD_errorFrameSizeInfo(ERROR(srcSize_wrong))

        ip += ZSTD_blockHeaderSize + cBlockSize
        remainingSize -= ZSTD_blockHeaderSize + cBlockSize
        nbBlocks += 1

        if blockProperties.lastBlock:
            break

    # Final frame content checksum
    if zfh.checksumFlag:
        if remainingSize < 4:
            return ZSTD_errorFrameSizeInfo(ERROR(srcSize_wrong))
        ip += 4

    frameSizeInfo.nbBlocks = nbBlocks
    frameSizeInfo.compressedSize = (ip - ipstart)
    frameSizeInfo.decompressedBound = (zfh.frameContentSize != ZSTD_CONTENTSIZE_UNKNOWN)
    ? zfh.frameContentSize
    super().__init__()  # was a C++ initializer list: (unsigned long long)nbBlocks * zfh.blockSizeMax
    return frameSizeInfo

def ZSTD_findFrameCompressedSize_advanced(src, srcSize, format) -> "size_t":
    ZSTD_frameSizeInfo const frameSizeInfo = ZSTD_findFrameSizeInfo(src, srcSize, format)
    return frameSizeInfo.compressedSize

# ZSTD_findFrameCompressedSize() :
# See docs in zstd.h
# Note: compatible with legacy mode
def ZSTD_findFrameCompressedSize(src, srcSize) -> "size_t":
    return ZSTD_findFrameCompressedSize_advanced(src, srcSize, ZSTD_f_zstd1)

# ZSTD_decompressBound() :
# compatible with legacy mode
# `src` must point to the start of a ZSTD frame or a skippable frame
# `srcSize` must be at least as large as the frame contained
# @return : the maximum decompressed size of the compressed source
def ZSTD_decompressBound(src, srcSize) -> "long long":
    unsigned long long bound = 0
    # Iterate over each frame
    while srcSize > 0:
        ZSTD_frameSizeInfo const frameSizeInfo = ZSTD_findFrameSizeInfo(src, srcSize, ZSTD_f_zstd1)
        size_t const compressedSize = frameSizeInfo.compressedSize
        unsigned long long const decompressedBound = frameSizeInfo.decompressedBound
        if ZSTD_isError(compressedSize) or decompressedBound == ZSTD_CONTENTSIZE_ERROR:
            return ZSTD_CONTENTSIZE_ERROR
        # Invariant: bound < ZSTD_CONTENTSIZE_ERROR, so this subtraction
        # cannot underflow. Keep the sum below both reserved values, which
        # also prevents unsigned overflow.
        if decompressedBound >= ZSTD_CONTENTSIZE_ERROR - bound:
            return ZSTD_CONTENTSIZE_ERROR
        assert(srcSize >= compressedSize)
        src = src + compressedSize
        srcSize -= compressedSize
        bound += decompressedBound
    return bound

def ZSTD_decompressionMargin(src, srcSize) -> "size_t":
    margin = 0
    maxBlockSize = 0

    # Iterate over each frame
    while srcSize > 0:
        ZSTD_frameSizeInfo const frameSizeInfo = ZSTD_findFrameSizeInfo(src, srcSize, ZSTD_f_zstd1)
        size_t const compressedSize = frameSizeInfo.compressedSize
        unsigned long long const decompressedBound = frameSizeInfo.decompressedBound
        zfh: "ZSTD_FrameHeader" = None

        FORWARD_IF_ERROR(ZSTD_getFrameHeader(zfh, src, srcSize), "")
        if ZSTD_isError(compressedSize) or decompressedBound == ZSTD_CONTENTSIZE_ERROR:
            return ERROR(corruption_detected)

        if zfh.frameType == ZSTD_frame:
            # Add the frame header to our margin
            margin += zfh.headerSize
            # Add the checksum to our margin
            margin += zfh.checksumFlag ? 4 : 0
            # Add 3 bytes per block
            margin += 3 * frameSizeInfo.nbBlocks

            # Compute the max block size
            maxBlockSize = MAX(maxBlockSize, zfh.blockSizeMax)
        else:
            assert(zfh.frameType == ZSTD_skippableFrame)
            # Add the entire skippable frame size to our margin.
            margin += compressedSize

        assert(srcSize >= compressedSize)
        src = src + compressedSize
        srcSize -= compressedSize

    # Add the max block size back to the margin.
    margin += maxBlockSize

    return margin

# -
# Frame decoding

# ZSTD_insertBlock() :
# insert `src` block into `dctx` history. Useful to track uncompressed blocks.
def ZSTD_insertBlock(dctx, blockStart, blockSize) -> "size_t":
    DEBUGLOG(5, "ZSTD_insertBlock: %u bytes", blockSize)
    ZSTD_checkContinuity(dctx, blockStart, blockSize)
    # An empty insertion must not replace the current history endpoint.
    if blockSize != 0:
        dctx.previousDstEnd = blockStart + blockSize
    return blockSize


def ZSTD_copyRawBlock(dst, dstCapacity, src, srcSize) -> "size_t":
    DEBUGLOG(5, "ZSTD_copyRawBlock")
    RETURN_ERROR_IF(srcSize > dstCapacity, dstSize_tooSmall, "")
    if dst == None:
        if srcSize == 0:
            return 0
        RETURN_ERROR(dstBuffer_null, "")
    ZSTD_memmove(dst, src, srcSize)
    return srcSize

def ZSTD_setRleBlock(dst, dstCapacity, b, regenSize) -> "size_t":
    RETURN_ERROR_IF(regenSize > dstCapacity, dstSize_tooSmall, "")
    if dst == None:
        if regenSize == 0:
            return 0
        RETURN_ERROR(dstBuffer_null, "")
    ZSTD_memset(dst, b, regenSize)
    return regenSize

def ZSTD_DCtx_trace_end(dctx, uncompressedSize, compressedSize, streaming) -> None:
    # #if ZSTD_TRACE
    if dctx.traceCtx and ZSTD_trace_decompress_end != None:
        trace: "ZSTD_Trace" = None
        ZSTD_memset(trace, 0, len(trace))
        trace.version = ZSTD_VERSION_NUMBER
        trace.streaming = streaming
        if dctx.traceDictSize != 0:
            trace.dictionaryID = dctx.dictID
            trace.dictionarySize = dctx.traceDictSize
            trace.dictionaryIsCold = dctx.ddictIsCold
        trace.uncompressedSize = uncompressedSize
        trace.compressedSize = compressedSize
        trace.dctx = dctx
        ZSTD_trace_decompress_end(dctx.traceCtx, trace)
    # #else
    dctx
    uncompressedSize
    compressedSize
    streaming
    # #endif


# ! ZSTD_decompressFrame() :
# @dctx must be properly initialized
# will update *srcPtr and *srcSizePtr,
# to make *srcPtr progress by one frame.
def ZSTD_decompressFrame(dctx, dst, dstCapacity, srcPtr, srcSizePtr) -> "size_t":
    const BYTE* const istart = (*srcPtr)
    ip = istart
    BYTE* const ostart = dst
    BYTE* const oend = dstCapacity != 0 ? ostart + dstCapacity : ostart
    op = ostart
    remainingSrcSize = *srcSizePtr

    DEBUGLOG(4, "ZSTD_decompressFrame (srcSize:%i)", (int)*srcSizePtr)

    # check
    RETURN_ERROR_IF( remainingSrcSize < ZSTD_FRAMEHEADERSIZE_MIN(dctx.format)+ZSTD_blockHeaderSize, srcSize_wrong, "")

    # Frame Header
    { size_t const frameHeaderSize = ZSTD_frameHeaderSize_internal( ip, ZSTD_FRAMEHEADERSIZE_PREFIX(dctx.format), dctx.format)
    if ZSTD_isError(frameHeaderSize):
        return frameHeaderSize
    RETURN_ERROR_IF(remainingSrcSize < frameHeaderSize+ZSTD_blockHeaderSize, srcSize_wrong, "")
    FORWARD_IF_ERROR( ZSTD_decodeFrameHeader(dctx, ip, frameHeaderSize) , "")
    ip += frameHeaderSize
    remainingSrcSize -= frameHeaderSize

# Shrink the blockSizeMax if enabled
if dctx.maxBlockSizeParam != 0:
    dctx.fParams.blockSizeMax = MIN(dctx.fParams.blockSizeMax, dctx.maxBlockSizeParam)

# Loop on each block
while 1:
    oBlockEnd = oend
    decodedSize: "size_t" = None
    blockProperties: "blockProperties_t" = None
    size_t const cBlockSize = ZSTD_getcBlockSize(ip, remainingSrcSize, blockProperties)
    if ZSTD_isError(cBlockSize):
        return cBlockSize

    ip += ZSTD_blockHeaderSize
    remainingSrcSize -= ZSTD_blockHeaderSize
    RETURN_ERROR_IF(cBlockSize > remainingSrcSize, srcSize_wrong, "")

    if ip >= op and ip < oBlockEnd:
        # We are decompressing in-place. Limit the output pointer so that we
        # don't overwrite the block that we are currently reading. This will
        # fail decompression if the input & output pointers aren't spaced
        # far enough apart.
        #
        # This is important to set, even when the pointers are far enough
        # apart, because ZSTD_decompressBlock_internal() can decide to store
        # literals in the output buffer, after the block it is decompressing.
        # Since we don't want anything to overwrite our input, we have to tell
        # ZSTD_decompressBlock_internal to never write past ip.
        #
        # See ZSTD_allocateLiteralsBuffer() for reference.
        oBlockEnd = op + (ip - op)

    match blockProperties.blockType:
        case bt_compressed:
            assert(dctx.isFrameDecompression == 1)
        decodedSize = ZSTD_decompressBlock_internal(dctx, op, (oBlockEnd-op), ip, cBlockSize, not_streaming)
        break
        case bt_raw:
            # Use oend instead of oBlockEnd because this function is safe to overlap. It uses memmove.
            decodedSize = ZSTD_copyRawBlock(op, (oend-op), ip, cBlockSize)
        break
        case bt_rle:
            decodedSize = ZSTD_setRleBlock(op, (oBlockEnd-op), *ip, blockProperties.origSize)
        break
        case bt_reserved:
            case _:
                RETURN_ERROR(corruption_detected, "invalid block type")
    FORWARD_IF_ERROR(decodedSize, "Block decompression failure")
    RETURN_ERROR_IF(decodedSize > dctx.fParams.blockSizeMax, corruption_detected, "Decompressed Block Size Exceeds Maximum")
    DEBUGLOG(5, "Decompressed block of dSize = %u", decodedSize)
    if dctx.validateChecksum:
        XXH64_update(dctx.xxhState, op, decodedSize)
    if decodedSize:
        /* support dst = None,0 */
        op += decodedSize
    assert(ip != None)
    ip += cBlockSize
    remainingSrcSize -= cBlockSize
    if blockProperties.lastBlock:
        break

if dctx.fParams.frameContentSize != ZSTD_CONTENTSIZE_UNKNOWN:
    RETURN_ERROR_IF((op-ostart) != dctx.fParams.frameContentSize, corruption_detected, "")
if dctx.fParams.checksumFlag:
    { /* Frame content checksum verification */
def RETURN_ERROR_IF(checksum_wrong): ...
if not dctx.forceIgnoreChecksum:
    U32 const checkCalc = XXH64_digest(dctx.xxhState)
    checkRead: "U32" = None
    checkRead = MEM_readLE32(ip)
    RETURN_ERROR_IF(checkRead != checkCalc, checksum_wrong, "")
ip += 4
remainingSrcSize -= 4
def ZSTD_DCtx_trace_end(dctx, ostart, istart, streaming): ...
# Allow caller to get size read
def DEBUGLOG(i, input, ostart, srcPtr): ...
*srcPtr = ip
*srcSizePtr = remainingSrcSize
return (op-ostart)

static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_decompressMultiFrame(dctx, dst, dstCapacity, src, srcSize, dict, dictSize, ddict, useDDictSet) -> "size_t":
    void* const dststart = dst
    moreThan1Frame = 0

    DEBUGLOG(5, "ZSTD_decompressMultiFrame")
    assert(dict==None or ddict==None); /* either dict or ddict set, not both */

    assert(not useDDictSet or (dctx.refMultipleDDicts and dctx.ddictSet and dctx.ddictLocal == None and dctx.ddict == None and dict == None and ddict == None))

    while srcSize >= ZSTD_startingInputLength(dctx.format):
        frameDDict = ddict

        # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT >= 1)
        if dctx.format == ZSTD_f_zstd1 and ZSTD_isLegacy(src, srcSize):
            decodedSize: "size_t" = None
            const void* const legacyDict = ddict ? ZSTD_DDict_dictContent(ddict) : dict
            size_t const legacyDictSize = ddict ? ZSTD_DDict_dictSize(ddict) : dictSize
            frameSize: "size_t" = None
            RETURN_ERROR_IF(useDDictSet, parameter_unsupported, "DDict-set selection is not supported for legacy frames")
            frameSize = ZSTD_findFrameCompressedSizeLegacy(src, srcSize)
            if ZSTD_isError(frameSize):
                return frameSize
            RETURN_ERROR_IF(dctx.staticSize, memory_allocation, "legacy support is not compatible with static dctx")

            decodedSize = ZSTD_decompressLegacy(dst, dstCapacity, src, frameSize, legacyDict, legacyDictSize)
            if ZSTD_isError(decodedSize):
                return decodedSize

                unsigned long long const expectedSize = ZSTD_getFrameContentSize(src, srcSize)
                RETURN_ERROR_IF(expectedSize == ZSTD_CONTENTSIZE_ERROR, corruption_detected, "Corrupted frame header!")
                if expectedSize != ZSTD_CONTENTSIZE_UNKNOWN:
                    RETURN_ERROR_IF(expectedSize != decodedSize, corruption_detected, "Frame header size does not match decoded size!")

            assert(decodedSize <= dstCapacity)
            dst = dst + decodedSize
            dstCapacity -= decodedSize

            src = src + frameSize
            srcSize -= frameSize

            continue
        # #endif

        if dctx.format == ZSTD_f_zstd1 and srcSize >= 4:
            U32 const magicNumber = MEM_readLE32(src)
            DEBUGLOG(5, "reading magic number %08X", magicNumber)
            if (magicNumber & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
                # skippable frame detected : skip it
                size_t const skippableSize = readSkippableFrameSize(src, srcSize)
                FORWARD_IF_ERROR(skippableSize, "invalid skippable frame")
                assert(skippableSize <= srcSize)

                src = src + skippableSize
                srcSize -= skippableSize
                continue
                /* check next frame */

        if useDDictSet:
            zfh: "ZSTD_FrameHeader" = None
            size_t const hSize = ZSTD_getFrameHeader_advanced(zfh, src, srcSize, dctx.format)
            # Invalid/incomplete headers must not change dictionary selection.
            # ZSTD_decompressFrame() will report the header error.
            if hSize == 0 and zfh.frameType == ZSTD_frame:
                FORWARD_IF_ERROR(ZSTD_DCtx_getFrameDDict(dctx, zfh.dictID, frameDDict), "")
        if frameDDict:
            # Use either the explicit DDict or the one selected from the set.
            FORWARD_IF_ERROR(ZSTD_decompressBegin_usingDDict(dctx, frameDDict), "")
        else:
            # this will initialize correctly with no dict if dict == NULL, so
            # use this in all cases but ddict
            FORWARD_IF_ERROR(ZSTD_decompressBegin_usingDict(dctx, dict, dictSize), "")
        ZSTD_checkContinuity(dctx, dst, dstCapacity)

        { const size_t res = ZSTD_decompressFrame(dctx, dst, dstCapacity, src, srcSize)
        RETURN_ERROR_IF( (ZSTD_getErrorCode(res) == ZSTD_error_prefix_unknown) and (moreThan1Frame==1), srcSize_wrong, "At least one frame successfully completed, " "but following bytes are garbage: " "it's more likely to be a srcSize error, " "specifying more input bytes than size of frame(s). " "Note: one could be unlucky, it might be a corruption error instead, " "happening right at the place where we expect zstd magic bytes. " "But this is _much_ less likely than a srcSize field error.")
        if ZSTD_isError(res):
            return res
        assert(res <= dstCapacity)
        if res != 0:
            dst = dst + res
        dstCapacity -= res
    moreThan1Frame = 1
/* while (srcSize >= ZSTD_frameHeaderSize_prefix) */

def RETURN_ERROR_IF(srcSize, srcSize_wrong, consumed): ...

return (dst - dststart)

def ZSTD_decompress_usingDict(dctx, dst, dstCapacity, src, srcSize, dict, dictSize) -> "size_t":
    ZSTD_DCtx_resetSession(dctx)
    return ZSTD_decompressMultiFrame(dctx, dst, dstCapacity, src, srcSize, dict, dictSize, None, 0)


def ZSTD_getDDict(dctx) -> "ZSTD_DDict const":
    assert(dctx.ddictSet == None)
    match dctx.dictUses:
        case _:
            assert(0 /* Impossible */)
        ZSTD_FALLTHROUGH
        case ZSTD_dont_use:
            ZSTD_clearDict(dctx)
        return None
        case ZSTD_use_indefinitely:
            return dctx.ddict
        case ZSTD_use_once:
            dctx.dictUses = ZSTD_dont_use
        return dctx.ddict

def ZSTD_decompressDCtx(dctx, dst, dstCapacity, src, srcSize) -> "size_t":
    # Reset first: this may discard a prefix abandoned by an unfinished
    # stream, which must happen before the dictionary is resolved.
    ZSTD_DCtx_resetSession(dctx)
    if dctx.refMultipleDDicts and dctx.ddictSet:
        return ZSTD_decompressMultiFrame(dctx, dst, dstCapacity, src, srcSize, None, 0, None, 1)
    # Preserve the single-dictionary behavior: resolve once for the entire
    # call, including concatenated frames and single-use prefixes.
    return ZSTD_decompressMultiFrame(dctx, dst, dstCapacity, src, srcSize, None, 0, ZSTD_getDDict(dctx), 0)


def ZSTD_decompress(dst, dstCapacity, src, srcSize) -> "size_t":
    # #if defined(ZSTD_HEAPMODE) && (ZSTD_HEAPMODE>=1)
    regenSize: "size_t" = None
    ZSTD_DCtx* const dctx = ZSTD_createDCtx_internal(ZSTD_defaultCMem)
    RETURN_ERROR_IF(dctx==None, memory_allocation, "NULL pointer!")
    regenSize = ZSTD_decompressDCtx(dctx, dst, dstCapacity, src, srcSize)
    ZSTD_freeDCtx(dctx)
    return regenSize
    # #else   /* stack mode */
    dctx: "ZSTD_DCtx" = None
    ZSTD_initDCtx_internal(dctx, ZSTD_defaultCMem)
    return ZSTD_decompressDCtx(dctx, dst, dstCapacity, src, srcSize)
    # #endif


# -
# Advanced Streaming Decompression API
# Bufferless and synchronous
def ZSTD_nextSrcSizeToDecompress(dctx) -> "size_t":
    return dctx.expected

#
# Similar to ZSTD_nextSrcSizeToDecompress(), but when a block input can be streamed, we
# allow taking a partial block as the input. Currently only raw uncompressed blocks can
# be streamed.
#
# For blocks that can be streamed, this allows us to reduce the latency until we produce
# output, and avoid copying the input.
#
# @param inputSize - The total amount of input that the caller currently has.
def ZSTD_nextSrcSizeToDecompressWithInputSize(dctx, inputSize) -> "size_t":
    if not (dctx.stage == ZSTDds_decompressBlock or dctx.stage == ZSTDds_decompressLastBlock):
        return dctx.expected
    if dctx.bType != bt_raw:
        return dctx.expected
    return BOUNDED(1, inputSize, dctx.expected)

def ZSTD_nextInputType(dctx) -> "ZSTD_nextInputType_e":
    match dctx.stage:
        case _:
            /* should not happen */
        assert(0)
        ZSTD_FALLTHROUGH
        case ZSTDds_getFrameHeaderSize:
            ZSTD_FALLTHROUGH
        case ZSTDds_decodeFrameHeader:
            return ZSTDnit_frameHeader
        case ZSTDds_decodeBlockHeader:
            return ZSTDnit_blockHeader
        case ZSTDds_decompressBlock:
            return ZSTDnit_block
        case ZSTDds_decompressLastBlock:
            return ZSTDnit_lastBlock
        case ZSTDds_checkChecksum:
            return ZSTDnit_checksum
        case ZSTDds_decodeSkippableHeader:
            ZSTD_FALLTHROUGH
        case ZSTDds_skipFrame:
            return ZSTDnit_skippableFrame

def ZSTD_isSkipFrame(dctx) -> "int":
    return dctx.stage == ZSTDds_skipFrame

# ZSTD_decompressContinue() :
# The frame must first be initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants.
# ZSTD_DCtx_reset() does not replace this initialization.
# srcSize : must be the exact nb of bytes expected (see ZSTD_nextSrcSizeToDecompress())
# @return : nb of bytes generated into `dst` (necessarily <= `dstCapacity)
# or an error code, which can be tested using ZSTD_isError()
def ZSTD_decompressContinue(dctx, dst, dstCapacity, src, srcSize) -> "size_t":
    DEBUGLOG(5, "ZSTD_decompressContinue (srcSize:%u)", srcSize)
    # The previous frame is finished, or the context was never initialized
    RETURN_ERROR_IF(dctx.stage == ZSTDds_getFrameHeaderSize and dctx.expected == 0, stage_wrong, "missing init (ZSTD_decompressBegin)")
    # Sanity check
    RETURN_ERROR_IF(srcSize != ZSTD_nextSrcSizeToDecompressWithInputSize(dctx, srcSize), srcSize_wrong, "not allowed")
    ZSTD_checkContinuity(dctx, dst, dstCapacity)

    dctx.processedCSize += srcSize

    match dctx.stage:
        case ZSTDds_getFrameHeaderSize:
            assert(src != None)
        if dctx.format == ZSTD_f_zstd1:
            { /* allows header */
        assert(srcSize >= ZSTD_FRAMEIDSIZE); /* to read skippable magic number */
        if (MEM_readLE32(src) & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
            { /* skippable frame */
        ZSTD_memcpy(dctx.headerBuffer, src, srcSize)
        dctx.expected = ZSTD_SKIPPABLEHEADERSIZE - srcSize
        /* remaining to load to get full skippable frame header */
        dctx.stage = ZSTDds_decodeSkippableHeader
        return 0
dctx.headerSize = ZSTD_frameHeaderSize_internal(src, srcSize, dctx.format)
if ZSTD_isError(dctx.headerSize):
    return dctx.headerSize
def ZSTD_memcpy(srcSize): ...
dctx.expected = dctx.headerSize - srcSize
dctx.stage = ZSTDds_decodeFrameHeader
return 0

case ZSTDds_decodeFrameHeader:
    assert(src != None)
def ZSTD_memcpy(srcSize): ...
def FORWARD_IF_ERROR(headerBuffer, headerSize): ...
dctx.expected = ZSTD_blockHeaderSize
dctx.stage = ZSTDds_decodeBlockHeader
return 0

case ZSTDds_decodeBlockHeader:
    { blockProperties_t bp
size_t const cBlockSize = ZSTD_getcBlockSize(src, ZSTD_blockHeaderSize, bp)
if ZSTD_isError(cBlockSize):
    return cBlockSize
def RETURN_ERROR_IF(Maximum): ...
dctx.expected = cBlockSize
dctx.bType = bp.blockType
dctx.rleSize = bp.origSize
if cBlockSize:
    dctx.stage = bp.lastBlock ? ZSTDds_decompressLastBlock : ZSTDds_decompressBlock
    return 0
def RETURN_ERROR_IF(blockType=bt_raw, corruption_detected, payload): ...
# empty block
if bp.lastBlock:
    # An empty last block ends the frame here, so the content size
    # check that normally runs in ZSTDds_decompressLastBlock must
    # be performed at this point as well.
    RETURN_ERROR_IF( dctx.fParams.frameContentSize != ZSTD_CONTENTSIZE_UNKNOWN and dctx.decodedSize != dctx.fParams.frameContentSize, corruption_detected, "")
    if dctx.fParams.checksumFlag:
        dctx.expected = 4
        dctx.stage = ZSTDds_checkChecksum
    else:
        ZSTD_DCtx_trace_end(dctx, dctx.decodedSize, dctx.processedCSize, /* streaming */ 1)
        dctx.expected = 0
        /* end of frame */
        dctx.stage = ZSTDds_getFrameHeaderSize
else:
    dctx.expected = ZSTD_blockHeaderSize
    /* jump to next header */
    dctx.stage = ZSTDds_decodeBlockHeader
return 0

case ZSTDds_decompressLastBlock:
    case ZSTDds_decompressBlock:
        def DEBUGLOG(ZSTDds_decompressBlock): ...
{ size_t rSize
match dctx.bType:
    case bt_compressed:
        DEBUGLOG(5, "ZSTD_decompressContinue: case bt_compressed")
    assert(dctx.isFrameDecompression == 1)
    rSize = ZSTD_decompressBlock_internal(dctx, dst, dstCapacity, src, srcSize, is_streaming)
    dctx.expected = 0
    /* Streaming not supported */
    break
    case bt_raw:
        assert(srcSize <= dctx.expected)
    rSize = ZSTD_copyRawBlock(dst, dstCapacity, src, srcSize)
    FORWARD_IF_ERROR(rSize, "ZSTD_copyRawBlock failed")
    assert(rSize == srcSize)
    dctx.expected -= rSize
    break
    case bt_rle:
        rSize = ZSTD_setRleBlock(dst, dstCapacity, *src, dctx.rleSize)
    dctx.expected = 0
    /* Streaming not supported */
    break
    case bt_reserved:
        /* should never happen */
    case _:
        RETURN_ERROR(corruption_detected, "invalid block type")
def FORWARD_IF_ERROR(rSize): ...
def RETURN_ERROR_IF(Maximum): ...
def DEBUGLOG(u, rSize): ...
dctx.decodedSize += rSize
if dctx.validateChecksum:
    def XXH64_update(rSize): ...
# No output means no new history; dst may be NULL.
if rSize != 0:
    dctx.previousDstEnd = dst + rSize

# Stay on the same stage until we are finished streaming the block.
if dctx.expected > 0:
    return rSize

if dctx.stage == ZSTDds_decompressLastBlock:
    { /* end of frame */
def DEBUGLOG(u, decodedSize): ...
def RETURN_ERROR_IF(frameContentSize=ZSTD_CONTENTSIZE_UNKNOWN and dctx.decodedSize != dctx.fParams.frameContentSize, corruption_detected, ""): ...
if dctx.fParams.checksumFlag:
    { /* another round for frame checksum */
dctx.expected = 4
dctx.stage = ZSTDds_checkChecksum
else:
    ZSTD_DCtx_trace_end(dctx, dctx.decodedSize, dctx.processedCSize, /* streaming */ 1)
    dctx.expected = 0
    /* ends here */
    dctx.stage = ZSTDds_getFrameHeaderSize
else:
    dctx.stage = ZSTDds_decodeBlockHeader
    dctx.expected = ZSTD_blockHeaderSize
return rSize

case ZSTDds_checkChecksum:
    assert(srcSize == 4); /* guaranteed by dctx.expected */
    if dctx.validateChecksum:
        U32 const h32 = XXH64_digest(dctx.xxhState)
        U32 const check32 = MEM_readLE32(src)
        DEBUGLOG(4, "ZSTD_decompressContinue: checksum : calculated %08X :: %08X read", h32, check32)
        RETURN_ERROR_IF(check32 != h32, checksum_wrong, "")
    ZSTD_DCtx_trace_end(dctx, dctx.decodedSize, dctx.processedCSize, /* streaming */ 1)
    dctx.expected = 0
    dctx.stage = ZSTDds_getFrameHeaderSize
    return 0

case ZSTDds_decodeSkippableHeader:
    assert(src != None)
assert(srcSize <= ZSTD_SKIPPABLEHEADERSIZE)
assert(dctx.format != ZSTD_f_zstd1_magicless)
ZSTD_memcpy(dctx.headerBuffer + (ZSTD_SKIPPABLEHEADERSIZE - srcSize), src, srcSize); /* complete skippable header */
dctx.expected = MEM_readLE32(dctx.headerBuffer + ZSTD_FRAMEIDSIZE); /* note : dctx.expected can grow seriously large, beyond local buffer size */
dctx.stage = ZSTDds_skipFrame
return 0

case ZSTDds_skipFrame:
    dctx.expected = 0
dctx.stage = ZSTDds_getFrameHeaderSize
return 0

case _:
    assert(0); /* impossible */
RETURN_ERROR(GENERIC, "impossible to reach"); /* some compilers require default to do something */


def ZSTD_refDictContent(dctx, dict, dictSize) -> "size_t":
    dctx.dictEnd = dctx.previousDstEnd
    dctx.virtualStart = dict - ((dctx.previousDstEnd) - (dctx.prefixStart))
    dctx.prefixStart = dict
    dctx.previousDstEnd = dict + dictSize
    # #ifdef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
    dctx.dictContentBeginForFuzzing = dctx.prefixStart
    dctx.dictContentEndForFuzzing = dctx.previousDstEnd
    # #endif
    return 0

# ! ZSTD_loadDEntropy() :
# dict : must point at beginning of a valid zstd dictionary.
# @return : size of entropy tables read
size_t
def ZSTD_loadDEntropy(entropy, dict, dictSize):
    dictPtr = dict
    const BYTE* const dictEnd = dictPtr + dictSize

    RETURN_ERROR_IF(dictSize <= 8, dictionary_corrupted, "dict is too small")
    assert(MEM_readLE32(dict) == ZSTD_MAGIC_DICTIONARY); /* dict must be valid */
    dictPtr += 8
    /* skip header = magic + dictID */

    ZSTD_STATIC_ASSERT(offsetof(ZSTD_entropyDTables_t, OFTable) == offsetof(ZSTD_entropyDTables_t, LLTable) + len(entropy.LLTable))
    ZSTD_STATIC_ASSERT(offsetof(ZSTD_entropyDTables_t, MLTable) == offsetof(ZSTD_entropyDTables_t, OFTable) + len(entropy.OFTable))
    ZSTD_STATIC_ASSERT(len(entropy.LLTable) + len(entropy.OFTable) + len(entropy.MLTable) >= HUF_DECOMPRESS_WORKSPACE_SIZE)
    { void* const workspace = entropy.LLTable
    /* use fse tables as temporary workspace
    implies fse tables are grouped together */
    size_t const workspaceSize = len(entropy.LLTable) + len(entropy.OFTable) + len(entropy.MLTable)
    # #ifdef HUF_FORCE_DECOMPRESS_X1
    # in minimal huffman, we always use X1 variants
    size_t const hSize = HUF_readDTableX1_wksp(entropy.hufTable, dictPtr, dictEnd - dictPtr, workspace, workspaceSize, /* flags */ 0)
    # #else
    size_t const hSize = HUF_readDTableX2_wksp(entropy.hufTable, dictPtr, (dictEnd - dictPtr), workspace, workspaceSize, /* flags */ 0)
    # #endif
    RETURN_ERROR_IF(HUF_isError(hSize), dictionary_corrupted, "")
    dictPtr += hSize

{ short offcodeNCount[MaxOff+1]
offcodeMaxValue = MaxOff, offcodeLog
size_t const offcodeHeaderSize = FSE_readNCount(offcodeNCount, offcodeMaxValue, offcodeLog, dictPtr, (dictEnd-dictPtr))
def RETURN_ERROR_IF(offcodeHeaderSize, dictionary_corrupted): ...
def RETURN_ERROR_IF(dictionary_corrupted): ...
def RETURN_ERROR_IF(dictionary_corrupted): ...
def ZSTD_buildFSETable(bmi2): ...
dictPtr += offcodeHeaderSize

{ short matchlengthNCount[MaxML+1]
matchlengthMaxValue = MaxML, matchlengthLog
size_t const matchlengthHeaderSize = FSE_readNCount(matchlengthNCount, matchlengthMaxValue, matchlengthLog, dictPtr, (dictEnd-dictPtr))
def RETURN_ERROR_IF(matchlengthHeaderSize, dictionary_corrupted): ...
def RETURN_ERROR_IF(dictionary_corrupted): ...
def RETURN_ERROR_IF(dictionary_corrupted): ...
def ZSTD_buildFSETable(bmi2): ...
dictPtr += matchlengthHeaderSize

{ short litlengthNCount[MaxLL+1]
litlengthMaxValue = MaxLL, litlengthLog
size_t const litlengthHeaderSize = FSE_readNCount(litlengthNCount, litlengthMaxValue, litlengthLog, dictPtr, (dictEnd-dictPtr))
def RETURN_ERROR_IF(litlengthHeaderSize, dictionary_corrupted): ...
def RETURN_ERROR_IF(dictionary_corrupted): ...
def RETURN_ERROR_IF(dictionary_corrupted): ...
def ZSTD_buildFSETable(bmi2): ...
dictPtr += litlengthHeaderSize

def RETURN_ERROR_IF(dictionary_corrupted): ...
{ int i
size_t const dictContentSize = (dictEnd - (dictPtr+12))
for i in range(0, 3):
    U32 const rep = MEM_readLE32(dictPtr); dictPtr += 4
    RETURN_ERROR_IF(rep==0 or rep > dictContentSize, dictionary_corrupted, "")
    entropy.rep[i] = rep

return (dictPtr - dict)

def ZSTD_decompress_insertDictionary(dctx, dict, dictSize) -> "size_t":
    if dictSize < 8:
        return ZSTD_refDictContent(dctx, dict, dictSize)
    { U32 const magic = MEM_readLE32(dict)
    if magic != ZSTD_MAGIC_DICTIONARY:
        return ZSTD_refDictContent(dctx, dict, dictSize); /* pure content mode */
dctx.dictID = MEM_readLE32(dict + ZSTD_FRAMEIDSIZE)

# load entropy tables
{ size_t const eSize = ZSTD_loadDEntropy(dctx.entropy, dict, dictSize)
def RETURN_ERROR_IF(eSize, dictionary_corrupted): ...
dict = dict + eSize
dictSize -= eSize
dctx.litEntropy = dctx.fseEntropy = 1

# reference dictionary content
return ZSTD_refDictContent(dctx, dict, dictSize)

def ZSTD_decompressBegin(dctx) -> "size_t":
    assert(dctx != None)
    # #if ZSTD_TRACE
    dctx.traceCtx = (ZSTD_trace_decompress_begin != None) ? ZSTD_trace_decompress_begin(dctx) : 0
    dctx.traceDictSize = 0
    # #endif
    dctx.expected = ZSTD_startingInputLength(dctx.format); /* dctx.format must be properly set */
    dctx.stage = ZSTDds_getFrameHeaderSize
    dctx.processedCSize = 0
    dctx.decodedSize = 0
    dctx.previousDstEnd = None
    dctx.prefixStart = None
    dctx.virtualStart = None
    dctx.dictEnd = None
    dctx.entropy.hufTable[0] = ((ZSTD_HUFFDTABLE_CAPACITY_LOG)*0x1000001); /* cover both little and big endian */
    dctx.litEntropy = dctx.fseEntropy = 0
    dctx.dictID = 0
    dctx.bType = bt_reserved
    dctx.isFrameDecompression = 1
    ZSTD_STATIC_ASSERT(len(dctx.entropy.rep) == len(repStartValue))
    ZSTD_memcpy(dctx.entropy.rep, repStartValue, len(repStartValue)); /* initial repcodes */
    dctx.LLTptr = dctx.entropy.LLTable
    dctx.MLTptr = dctx.entropy.MLTable
    dctx.OFTptr = dctx.entropy.OFTable
    dctx.HUFptr = dctx.entropy.hufTable
    return 0

def ZSTD_decompressBegin_usingDict(dctx, dict, dictSize) -> "size_t":
    FORWARD_IF_ERROR( ZSTD_decompressBegin(dctx) , "")
    if dict and dictSize:
        RETURN_ERROR_IF( ZSTD_isError(ZSTD_decompress_insertDictionary(dctx, dict, dictSize)), dictionary_corrupted, "")
    # #if ZSTD_TRACE
    dctx.traceDictSize = dict ? dictSize : 0
    # #endif
    return 0


# ======   ZSTD_DDict   ======

def ZSTD_decompressBegin_usingDDict(dctx, ddict) -> "size_t":
    DEBUGLOG(4, "ZSTD_decompressBegin_usingDDict")
    assert(dctx != None)
    if ddict:
        const char* const dictStart = ZSTD_DDict_dictContent(ddict)
        size_t const dictSize = ZSTD_DDict_dictSize(ddict)
        # An empty DDict may have NULL content.
        const void* const dictEnd = dictSize != 0 ? dictStart + dictSize : dictStart
        dctx.ddictIsCold = (dctx.dictEnd != dictEnd)
        DEBUGLOG(4, "DDict is %s", dctx.ddictIsCold ? "~cold~" : "hot!")
    FORWARD_IF_ERROR( ZSTD_decompressBegin(dctx) , "")
    if ddict:
        { /* None ddict is equivalent to no dictionary */
    ZSTD_copyDDictParameters(dctx, ddict)
    # #if ZSTD_TRACE
    dctx.traceDictSize = ZSTD_DDict_dictSize(ddict)
    # #endif
return 0

# ! ZSTD_getDictID_fromDict() :
# Provides the dictID stored within dictionary.
# if @return == 0, the dictionary is not conformant with Zstandard specification.
# It can still be loaded, but as a content-only dictionary.
def ZSTD_getDictID_fromDict(dict, dictSize):
    if dictSize < 8:
        return 0
    if MEM_readLE32(dict) != ZSTD_MAGIC_DICTIONARY:
        return 0
    return MEM_readLE32(dict + ZSTD_FRAMEIDSIZE)

# ! ZSTD_getDictID_fromFrame() :
# Provides the dictID required to decompress frame stored within `src`.
# If @return == 0, the dictID could not be decoded.
# This could for one of the following reasons :
# - The frame does not require a dictionary (most common case).
# - The frame was built with dictID intentionally removed.
# Needed dictionary is a hidden piece of information.
# Note : this use case also happens when using a non-conformant dictionary.
# - `srcSize` is too small, and as a result, frame header could not be decoded.
# Note : possible if `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`.
# - This is not a Zstandard frame.
# When identifying the exact failure cause, it's possible to use
# ZSTD_getFrameHeader(), which will provide a more precise error code.
def ZSTD_getDictID_fromFrame(src, srcSize):
    zfp = [ 0, 0, 0, ZSTD_frame, 0, 0, 0, 0, 0 ]
    size_t const hError = ZSTD_getFrameHeader(zfp, src, srcSize)
    if ZSTD_isError(hError):
        return 0
    return zfp.dictID


# ! ZSTD_decompress_usingDDict() :
# Decompression using a pre-digested Dictionary
# Use dictionary without significant overhead.
def ZSTD_decompress_usingDDict(dctx, dst, dstCapacity, src, srcSize, ddict) -> "size_t":
    ZSTD_DCtx_resetSession(dctx)
    return ZSTD_decompressMultiFrame(dctx, dst, dstCapacity, src, srcSize, None, 0, ddict, 0)


# =====================================
# Streaming decompression
# ====================================

def ZSTD_createDStream() -> "ZSTD_DStream":
    DEBUGLOG(3, "ZSTD_createDStream")
    return ZSTD_createDCtx_internal(ZSTD_defaultCMem)

def ZSTD_initStaticDStream(workspace, workspaceSize) -> "ZSTD_DStream":
    return ZSTD_initStaticDCtx(workspace, workspaceSize)

def ZSTD_createDStream_advanced(customMem) -> "ZSTD_DStream":
    return ZSTD_createDCtx_internal(customMem)

def ZSTD_freeDStream(zds) -> "size_t":
    return ZSTD_freeDCtx(zds)


# Initialization

def ZSTD_DStreamInSize() -> "size_t":
    return ZSTD_BLOCKSIZE_MAX + ZSTD_blockHeaderSize
def ZSTD_DStreamOutSize() -> "size_t":
    return ZSTD_BLOCKSIZE_MAX

def ZSTD_DCtx_loadDictionary_advanced(dctx, dict, dictSize, dictLoadMethod, dictContentType) -> "size_t":
    RETURN_ERROR_IF(dctx.streamStage != zdss_init, stage_wrong, "")
    ZSTD_clearDict(dctx)
    ZSTD_clearDDictSet(dctx)
    if dict and dictSize != 0:
        RETURN_ERROR_IF(dctx.staticSize, memory_allocation, "static DCtx can't allocate an internal DDict")
        FORWARD_IF_ERROR(ZSTD_createDDict_advanced_internal(dctx.ddictLocal, dict, dictSize, dictLoadMethod, dictContentType, dctx.customMem), "")
        dctx.ddict = dctx.ddictLocal
        dctx.dictUses = ZSTD_use_indefinitely
    return 0

def ZSTD_DCtx_loadDictionary_byReference(dctx, dict, dictSize) -> "size_t":
    return ZSTD_DCtx_loadDictionary_advanced(dctx, dict, dictSize, ZSTD_dlm_byRef, ZSTD_dct_auto)

def ZSTD_DCtx_loadDictionary(dctx, dict, dictSize) -> "size_t":
    return ZSTD_DCtx_loadDictionary_advanced(dctx, dict, dictSize, ZSTD_dlm_byCopy, ZSTD_dct_auto)

def ZSTD_DCtx_refPrefix_advanced(dctx, prefix, prefixSize, dictContentType) -> "size_t":
    FORWARD_IF_ERROR(ZSTD_DCtx_loadDictionary_advanced(dctx, prefix, prefixSize, ZSTD_dlm_byRef, dictContentType), "")
    dctx.dictUses = ZSTD_use_once
    return 0

def ZSTD_DCtx_refPrefix(dctx, prefix, prefixSize) -> "size_t":
    return ZSTD_DCtx_refPrefix_advanced(dctx, prefix, prefixSize, ZSTD_dct_rawContent)


# ZSTD_initDStream_usingDict() :
# return : expected size, aka ZSTD_startingInputLength().
# this function cannot fail
def ZSTD_initDStream_usingDict(zds, dict, dictSize) -> "size_t":
    DEBUGLOG(4, "ZSTD_initDStream_usingDict")
    FORWARD_IF_ERROR( ZSTD_DCtx_reset(zds, ZSTD_reset_session_only) , "")
    FORWARD_IF_ERROR( ZSTD_DCtx_loadDictionary(zds, dict, dictSize) , "")
    return ZSTD_startingInputLength(zds.format)

# note : this variant can't fail
def ZSTD_initDStream(zds) -> "size_t":
    DEBUGLOG(4, "ZSTD_initDStream")
    FORWARD_IF_ERROR(ZSTD_DCtx_reset(zds, ZSTD_reset_session_only), "")
    FORWARD_IF_ERROR(ZSTD_DCtx_refDDict(zds, None), "")
    return ZSTD_startingInputLength(zds.format)

# ZSTD_initDStream_usingDDict() :
# ddict will just be referenced, and must outlive decompression session
# this function cannot fail
def ZSTD_initDStream_usingDDict(dctx, ddict) -> "size_t":
    DEBUGLOG(4, "ZSTD_initDStream_usingDDict")
    FORWARD_IF_ERROR( ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only) , "")
    FORWARD_IF_ERROR( ZSTD_DCtx_refDDict(dctx, ddict) , "")
    return ZSTD_startingInputLength(dctx.format)

# ZSTD_resetDStream() :
# return : expected size, aka ZSTD_startingInputLength().
# this function cannot fail
def ZSTD_resetDStream(dctx) -> "size_t":
    DEBUGLOG(4, "ZSTD_resetDStream")
    FORWARD_IF_ERROR(ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only), "")
    return ZSTD_startingInputLength(dctx.format)


def ZSTD_DCtx_refDDict(dctx, ddict) -> "size_t":
    RETURN_ERROR_IF(dctx.streamStage != zdss_init, stage_wrong, "")
    ZSTD_clearDict(dctx)
    if ddict:
        if dctx.refMultipleDDicts == ZSTD_rmd_refMultipleDDicts:
            if dctx.ddictSet == None:
                dctx.ddictSet = ZSTD_createDDictHashSet(dctx.customMem)
                if not dctx.ddictSet:
                    RETURN_ERROR(memory_allocation, "Failed to allocate memory for hash set!")
            assert(not dctx.staticSize); /* Impossible: ddictSet cannot have been allocated if static dctx */
            FORWARD_IF_ERROR(ZSTD_DDictHashSet_addDDict(dctx.ddictSet, ddict, dctx.customMem), "")
        else:
            assert(dctx.ddictSet == None)
            dctx.ddict = ddict
            dctx.dictUses = ZSTD_use_indefinitely
    else:
        ZSTD_clearDDictSet(dctx)
    return 0

# ZSTD_DCtx_setMaxWindowSize() :
# note : no direct equivalence in ZSTD_DCtx_setParameter,
# since this version sets windowSize, and the other sets windowLog
def ZSTD_DCtx_setMaxWindowSize(dctx, maxWindowSize) -> "size_t":
    ZSTD_bounds const bounds = ZSTD_dParam_getBounds(ZSTD_d_windowLogMax)
    size_t const min = (size_t)1 << bounds.lowerBound
    size_t const max = (size_t)1 << bounds.upperBound
    RETURN_ERROR_IF(dctx.streamStage != zdss_init, stage_wrong, "")
    RETURN_ERROR_IF(maxWindowSize < min, parameter_outOfBound, "")
    RETURN_ERROR_IF(maxWindowSize > max, parameter_outOfBound, "")
    dctx.maxWindowSize = maxWindowSize
    return 0

def ZSTD_DCtx_setFormat(dctx, format) -> "size_t":
    return ZSTD_DCtx_setParameter(dctx, ZSTD_d_format, format)

def ZSTD_dParam_getBounds(dParam) -> "ZSTD_bounds":
    bounds = [ 0, 0, 0 ]
    match dParam:
        case ZSTD_d_windowLogMax:
            bounds.lowerBound = ZSTD_WINDOWLOG_ABSOLUTEMIN
        bounds.upperBound = ZSTD_WINDOWLOG_MAX
        return bounds
        case ZSTD_d_format:
            bounds.lowerBound = ZSTD_f_zstd1
        bounds.upperBound = ZSTD_f_zstd1_magicless
        ZSTD_STATIC_ASSERT(ZSTD_f_zstd1 < ZSTD_f_zstd1_magicless)
        return bounds
        case ZSTD_d_stableOutBuffer:
            bounds.lowerBound = ZSTD_bm_buffered
        bounds.upperBound = ZSTD_bm_stable
        return bounds
        case ZSTD_d_forceIgnoreChecksum:
            bounds.lowerBound = ZSTD_d_validateChecksum
        bounds.upperBound = ZSTD_d_ignoreChecksum
        return bounds
        case ZSTD_d_refMultipleDDicts:
            bounds.lowerBound = ZSTD_rmd_refSingleDDict
        bounds.upperBound = ZSTD_rmd_refMultipleDDicts
        return bounds
        case ZSTD_d_disableHuffmanAssembly:
            bounds.lowerBound = 0
        bounds.upperBound = 1
        return bounds
        case ZSTD_d_maxBlockSize:
            bounds.lowerBound = ZSTD_BLOCKSIZE_MAX_MIN
        bounds.upperBound = ZSTD_BLOCKSIZE_MAX
        return bounds

        case _:
            pass  # TODO(snake): port the rest of this
        bounds.error = ERROR(parameter_unsupported)
    return bounds

# ZSTD_dParam_withinBounds:
# @return 1 if value is within dParam bounds,
# 0 otherwise
def ZSTD_dParam_withinBounds(dParam, value) -> "int":
    ZSTD_bounds const bounds = ZSTD_dParam_getBounds(dParam)
    if ZSTD_isError(bounds.error):
        return 0
    if value < bounds.lowerBound:
        return 0
    if value > bounds.upperBound:
        return 0
    return 1

CHECK_DBOUNDS = lambda p,v: {
RETURN_ERROR_IF(not ZSTD_dParam_withinBounds(p, v), parameter_outOfBound, ""); \

def ZSTD_DCtx_getParameter(dctx, param, value) -> "size_t":
    match param:
        case ZSTD_d_windowLogMax:
            *value = ZSTD_highbit32(dctx.maxWindowSize)
        return 0
        case ZSTD_d_format:
            *value = dctx.format
        return 0
        case ZSTD_d_stableOutBuffer:
            *value = dctx.outBufferMode
        return 0
        case ZSTD_d_forceIgnoreChecksum:
            *value = dctx.forceIgnoreChecksum
        return 0
        case ZSTD_d_refMultipleDDicts:
            *value = dctx.refMultipleDDicts
        return 0
        case ZSTD_d_disableHuffmanAssembly:
            *value = dctx.disableHufAsm
        return 0
        case ZSTD_d_maxBlockSize:
            *value = dctx.maxBlockSizeParam
        return 0
        case _:
            pass  # TODO(snake): port the rest of this
        RETURN_ERROR(parameter_unsupported, "")

def ZSTD_DCtx_setParameter(dctx, dParam, value) -> "size_t":
    RETURN_ERROR_IF(dctx.streamStage != zdss_init, stage_wrong, "")
    match dParam:
        case ZSTD_d_windowLogMax:
            if value == 0:
                value = ZSTD_WINDOWLOG_LIMIT_DEFAULT
        CHECK_DBOUNDS(ZSTD_d_windowLogMax, value)
        dctx.maxWindowSize = ((size_t)1) << value
        return 0
        case ZSTD_d_format:
            CHECK_DBOUNDS(ZSTD_d_format, value)
        dctx.format = value
        return 0
        case ZSTD_d_stableOutBuffer:
            CHECK_DBOUNDS(ZSTD_d_stableOutBuffer, value)
        dctx.outBufferMode = value
        return 0
        case ZSTD_d_forceIgnoreChecksum:
            CHECK_DBOUNDS(ZSTD_d_forceIgnoreChecksum, value)
        dctx.forceIgnoreChecksum = value
        return 0
        case ZSTD_d_refMultipleDDicts:
            CHECK_DBOUNDS(ZSTD_d_refMultipleDDicts, value)
        if dctx.staticSize != 0:
            RETURN_ERROR(parameter_unsupported, "Static dctx does not support multiple DDicts!")
        if value == ZSTD_rmd_refSingleDDict and dctx.ddictSet != None:
            # No dictionary from the set is inherited by single-DDict mode.
            assert(dctx.ddict == None and dctx.ddictLocal == None)
            assert(dctx.dictUses == ZSTD_dont_use)
            ZSTD_clearDDictSet(dctx)
        dctx.refMultipleDDicts = value
        return 0
        case ZSTD_d_disableHuffmanAssembly:
            CHECK_DBOUNDS(ZSTD_d_disableHuffmanAssembly, value)
        dctx.disableHufAsm = value != 0
        return 0
        case ZSTD_d_maxBlockSize:
            if value != 0:
                CHECK_DBOUNDS(ZSTD_d_maxBlockSize, value)
        dctx.maxBlockSizeParam = value
        return 0
        case _:
            pass  # TODO(snake): port the rest of this
        RETURN_ERROR(parameter_unsupported, "")

def ZSTD_DCtx_reset(dctx, reset) -> "size_t":
    if (reset == ZSTD_reset_session_only) or (reset == ZSTD_reset_session_and_parameters):
        ZSTD_DCtx_resetSession(dctx)
    if (reset == ZSTD_reset_parameters) or (reset == ZSTD_reset_session_and_parameters):
        RETURN_ERROR_IF(dctx.streamStage != zdss_init, stage_wrong, "")
        ZSTD_clearDict(dctx)
        ZSTD_clearDDictSet(dctx)
        ZSTD_DCtx_resetParameters(dctx)
    return 0


def ZSTD_sizeof_DStream(dctx) -> "size_t":
    return ZSTD_sizeof_DCtx(dctx)

def ZSTD_decodingBufferSize_internal(windowSize, frameContentSize, blockSizeMax) -> "size_t":
    size_t const blockSize = MIN(MIN(windowSize, ZSTD_BLOCKSIZE_MAX), blockSizeMax)
    # We need blockSize + WILDCOPY_OVERLENGTH worth of buffer so that if a block
    # ends at windowSize + WILDCOPY_OVERLENGTH + 1 bytes, we can start writing
    # the block at the beginning of the output buffer, and maintain a full window.
    #
    # We need another blockSize worth of buffer so that we can store split
    # literals at the end of the block without overwriting the extDict window.
    unsigned long long const neededRBSize = windowSize + (blockSize * 2) + (WILDCOPY_OVERLENGTH * 2)
    unsigned long long const neededSize = MIN(frameContentSize, neededRBSize)
    size_t const minRBSize = neededSize
    RETURN_ERROR_IF((unsigned long long)minRBSize != neededSize, frameParameter_windowTooLarge, "")
    return minRBSize

def ZSTD_decodingBufferSize_min(windowSize, frameContentSize) -> "size_t":
    return ZSTD_decodingBufferSize_internal(windowSize, frameContentSize, ZSTD_BLOCKSIZE_MAX)

def ZSTD_estimateDStreamSize(windowSize) -> "size_t":
    size_t const blockSize = MIN(windowSize, ZSTD_BLOCKSIZE_MAX)
    size_t const inBuffSize = blockSize
    /* no block can be larger */
    size_t const outBuffSize = ZSTD_decodingBufferSize_min(windowSize, ZSTD_CONTENTSIZE_UNKNOWN)
    return ZSTD_estimateDCtxSize() + inBuffSize + outBuffSize

def ZSTD_estimateDStreamSize_fromFrame(src, srcSize) -> "size_t":
    U32 const windowSizeMax = 1 << ZSTD_WINDOWLOG_MAX; /* note : should be user-selectable, but requires an additional parameter (or a dctx) */
    zfh: "ZSTD_FrameHeader" = None
    size_t const err = ZSTD_getFrameHeader(zfh, src, srcSize)
    if ZSTD_isError(err):
        return err
    RETURN_ERROR_IF(err>0, srcSize_wrong, "")
    RETURN_ERROR_IF(zfh.windowSize > windowSizeMax, frameParameter_windowTooLarge, "")
    return ZSTD_estimateDStreamSize(zfh.windowSize)


# Decompression

def ZSTD_DCtx_isOverflow(zds, neededInBuffSize, neededOutBuffSize) -> "int":
    return (zds.inBuffSize + zds.outBuffSize) >= (neededInBuffSize + neededOutBuffSize) * ZSTD_WORKSPACETOOLARGE_FACTOR

def ZSTD_DCtx_updateOversizedDuration(zds, neededInBuffSize, neededOutBuffSize) -> None:
    if ZSTD_DCtx_isOverflow(zds, neededInBuffSize, neededOutBuffSize):
        zds.oversizedDuration += 1
    else:
        zds.oversizedDuration = 0

def ZSTD_DCtx_isOversizedTooLong(zds) -> "int":
    return zds.oversizedDuration >= ZSTD_WORKSPACETOOLARGE_MAXDURATION

# Checks that the output buffer hasn't changed if ZSTD_obm_stable is used.
def ZSTD_checkOutBuffer(zds, output) -> "size_t":
    ZSTD_outBuffer const expect = zds.expectedOutBuffer
    # No requirement when ZSTD_obm_stable is not enabled.
    if zds.outBufferMode != ZSTD_bm_stable:
        return 0
    # Any buffer is allowed in zdss_init, this must be the same for every other call until
    # the context is reset.
    if zds.streamStage == zdss_init:
        return 0
    # The buffer must match our expectation exactly.
    if expect.dst == output.dst and expect.pos == output.pos and expect.size == output.size:
        return 0
    RETURN_ERROR(dstBuffer_wrong, "ZSTD_d_stableOutBuffer enabled but output differs!")

# Calls ZSTD_decompressContinue() with the right parameters for ZSTD_decompressStream()
# and updates the stage and the output buffer state. This call is extracted so it can be
# used both when reading directly from the ZSTD_inBuffer, and in buffered input mode.
# NOTE: You must break after calling this function since the streamStage is modified.
def ZSTD_decompressContinueStream(zds, op, oend, src, srcSize) -> "size_t":
    int const isSkipFrame = ZSTD_isSkipFrame(zds)
    if zds.outBufferMode == ZSTD_bm_buffered:
        size_t const dstSize = isSkipFrame ? 0 : zds.outBuffSize - zds.outStart
        size_t const decodedSize = ZSTD_decompressContinue(zds, zds.outBuff + zds.outStart, dstSize, src, srcSize)
        FORWARD_IF_ERROR(decodedSize, "")
        if not decodedSize and not isSkipFrame:
            zds.streamStage = zdss_read
        else:
            zds.outEnd = zds.outStart + decodedSize
            zds.streamStage = zdss_flush
    else:
        # Write directly into the output buffer
        size_t const dstSize = isSkipFrame ? 0 : (oend - *op)
        size_t const decodedSize = ZSTD_decompressContinue(zds, *op, dstSize, src, srcSize)
        FORWARD_IF_ERROR(decodedSize, "")
        *op = ZSTD_maybeNullPtrAdd(*op, decodedSize)
        # Flushing is not needed.
        zds.streamStage = zdss_read
        assert(*op <= oend)
        assert(zds.outBufferMode == ZSTD_bm_stable)
    return 0

def ZSTD_decompressStream(zds, output, input) -> "size_t":
    frameDDict = None
    int const useDDictSet = zds.refMultipleDDicts and zds.ddictSet != None
    const char* const src = input.src
    const char* const istart = input.pos != 0 ? src + input.pos : src
    const char* const iend = input.size != 0 ? src + input.size : src
    ip = istart
    char* const dst = output.dst
    char* const ostart = output.pos != 0 ? dst + output.pos : dst
    char* const oend = output.size != 0 ? dst + output.size : dst
    op = ostart
    someMoreWork = 1

    DEBUGLOG(5, "ZSTD_decompressStream")
    assert(zds != None)
    RETURN_ERROR_IF( input.pos > input.size, srcSize_wrong, "forbidden. in: pos: %u   vs size: %u", input.pos, input.size)
    RETURN_ERROR_IF( output.pos > output.size, dstSize_tooSmall, "forbidden. out: pos: %u   vs size: %u", output.pos, output.size)
    DEBUGLOG(5, "input size : %u", (input.size - input.pos))
    FORWARD_IF_ERROR(ZSTD_checkOutBuffer(zds, output), "")

    while someMoreWork:
        match zds.streamStage:
            case zdss_init:
                DEBUGLOG(5, "stage zdss_init => transparent reset ")
            zds.streamStage = zdss_loadHeader
            zds.lhSize = zds.inPos = zds.outStart = zds.outEnd = 0
            # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT>=1)
            zds.legacyVersion = 0
            # #endif
            zds.hostageByte = 0
            zds.expectedOutBuffer = *output
            ZSTD_FALLTHROUGH

            case zdss_loadHeader:
                # Legacy dispatch and the one-shot decoder both start at istart.
                # Equality means no header bytes came from an earlier call.
                # Check istart first to avoid subtracting NULL on empty input.
                int const headerFromThisCall = istart != None
                and (ip - istart) == zds.lhSize
                DEBUGLOG(5, "stage zdss_loadHeader (srcSize : %u)", (iend - ip))
                # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT>=1)
                if zds.legacyVersion:
                    RETURN_ERROR_IF(zds.staticSize, memory_allocation, "legacy support is incompatible with static dctx")
                    { size_t const hint = ZSTD_decompressLegacyStream(zds.legacyContext, zds.legacyVersion, output, input)
                    if hint==0:
                        zds.streamStage = zdss_init
                    return hint
            # #endif
            { size_t const hSize = ZSTD_getFrameHeader_advanced(zds.fParams, zds.headerBuffer, zds.lhSize, zds.format)
            if ZSTD_isError(hSize):
                # #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT>=1)
                U32 const legacyVersion = headerFromThisCall
                ? ZSTD_isLegacy(istart, (iend-istart)) : 0
                if legacyVersion:
                    ZSTD_DDict const* const ddict = useDDictSet ? None : ZSTD_getDDict(zds)
                    const void* const dict = ddict ? ZSTD_DDict_dictContent(ddict) : None
                    size_t const dictSize = ddict ? ZSTD_DDict_dictSize(ddict) : 0
                    RETURN_ERROR_IF(useDDictSet, parameter_unsupported, "DDict-set selection is not supported for legacy frames")
                    DEBUGLOG(5, "ZSTD_decompressStream: detected legacy version v0.%u", legacyVersion)
                    RETURN_ERROR_IF(zds.staticSize, memory_allocation, "legacy support is incompatible with static dctx")
                    FORWARD_IF_ERROR(ZSTD_initLegacyStream(zds.legacyContext, zds.previousLegacyVersion, legacyVersion, dict, dictSize), "")
                    zds.legacyVersion = zds.previousLegacyVersion = legacyVersion
                    { size_t const hint = ZSTD_decompressLegacyStream(zds.legacyContext, legacyVersion, output, input)
                    if hint==0:
                        zds.streamStage = zdss_init
                        /* or stay in stage zdss_loadHeader */
                    return hint
            # #endif
            return hSize
            /* error */
        if hSize != 0:
            { /* need more input */
        size_t const toLoad = hSize - zds.lhSize
        /* if hSize!=0, hSize > zds.lhSize */
        size_t const remainingInput = (iend-ip)
        assert(iend >= ip)
        if toLoad > remainingInput:
            { /* not enough input to load full header */
        if remainingInput > 0:
            ZSTD_memcpy(zds.headerBuffer + zds.lhSize, ip, remainingInput)
            zds.lhSize += remainingInput
        input.pos = input.size
        # check first few bytes
        FORWARD_IF_ERROR( ZSTD_getFrameHeader_advanced(zds.fParams, zds.headerBuffer, zds.lhSize, zds.format), "First few bytes detected incorrect" )
        # return hint input size
        return (MAX(ZSTD_FRAMEHEADERSIZE_MIN(zds.format), hSize) - zds.lhSize) + ZSTD_blockHeaderSize; /* remaining header bytes + next block header */
    assert(ip != None)
    ZSTD_memcpy(zds.headerBuffer + zds.lhSize, ip, toLoad); zds.lhSize = hSize; ip += toLoad
    break

# Select only after a complete ordinary frame header is available,
# before any dictionary-backed decoding state is installed.
frameDDict = None
if useDDictSet and zds.fParams.frameType == ZSTD_frame:
    FORWARD_IF_ERROR(ZSTD_DCtx_getFrameDDict(zds, zds.fParams.dictID, frameDDict), "")

# A split header needs buffered decoding even if the rest of
# the frame is contiguous in this input.
if headerFromThisCall and zds.fParams.frameContentSize != ZSTD_CONTENTSIZE_UNKNOWN and zds.fParams.frameType != ZSTD_skippableFrame and (oend-op) >= zds.fParams.frameContentSize:
    size_t const cSize = ZSTD_findFrameCompressedSize_advanced(istart, (iend-istart), zds.format)
    if cSize <= (iend-istart):
        # shortcut : using single-pass mode
        # Not ZSTD_decompress_usingDDict(), which resets the streaming session
        size_t const decompressedSize = ZSTD_decompressMultiFrame(zds, op, (oend-op), istart, cSize, None, 0, useDDictSet ? frameDDict : ZSTD_getDDict(zds), 0)
        if ZSTD_isError(decompressedSize):
            return decompressedSize
        DEBUGLOG(4, "shortcut to single-pass ZSTD_decompressMultiFrame()")
        ip = istart + cSize
        op = op ? op + decompressedSize : op; /* can occur if frameContentSize = 0 (empty frame) */
        zds.expected = 0
        zds.streamStage = zdss_init
        someMoreWork = 0
        break

# Check output buffer is large enough for ZSTD_odm_stable.
if zds.outBufferMode == ZSTD_bm_stable and zds.fParams.frameType != ZSTD_skippableFrame and zds.fParams.frameContentSize != ZSTD_CONTENTSIZE_UNKNOWN and (oend-op) < zds.fParams.frameContentSize:
    RETURN_ERROR(dstSize_tooSmall, "ZSTD_obm_stable passed but ZSTD_outBuffer is too small")

# Consume header (see ZSTDds_decodeFrameHeader)
def DEBUGLOG(header): ...
def FORWARD_IF_ERROR(zds): ...

if zds.format == ZSTD_f_zstd1 and (MEM_readLE32(zds.headerBuffer) & ZSTD_MAGIC_SKIPPABLE_MASK) == ZSTD_MAGIC_SKIPPABLE_START:
    { /* skippable frame */
zds.expected = MEM_readLE32(zds.headerBuffer + ZSTD_FRAMEIDSIZE)
zds.stage = ZSTDds_skipFrame
else:
    FORWARD_IF_ERROR(ZSTD_decodeFrameHeader(zds, zds.headerBuffer, zds.lhSize), "")
    # Unlike the bufferless API, this path reads the frame header
    # without passing it through ZSTD_decompressContinue().
    zds.processedCSize = zds.lhSize
    zds.expected = ZSTD_blockHeaderSize
    zds.stage = ZSTDds_decodeBlockHeader

# control buffer memory usage
def DEBUGLOG(KB=max %u KB)", (zds.fParams.windowSize >>10), (zds.maxWindowSize >> 10)): ...
zds.fParams.windowSize = MAX(zds.fParams.windowSize, 1 << ZSTD_WINDOWLOG_ABSOLUTEMIN)
def RETURN_ERROR_IF(frameParameter_windowTooLarge): ...
if zds.maxBlockSizeParam != 0:
    zds.fParams.blockSizeMax = MIN(zds.fParams.blockSizeMax, zds.maxBlockSizeParam)

# Adapt buffer sizes to frame header instructions
{ size_t const neededInBuffSize = MAX(zds.fParams.blockSizeMax, 4 /* frame checksum */)
size_t const neededOutBuffSize = zds.outBufferMode == ZSTD_bm_buffered
? ZSTD_decodingBufferSize_internal(zds.fParams.windowSize, zds.fParams.frameContentSize, zds.fParams.blockSizeMax)
super().__init__()  # was a C++ initializer list: 0

def ZSTD_DCtx_updateOversizedDuration(zds, neededInBuffSize, neededOutBuffSize): ...

{ int const tooSmall = (zds.inBuffSize < neededInBuffSize) or (zds.outBuffSize < neededOutBuffSize)
int const tooLarge = ZSTD_DCtx_isOversizedTooLong(zds)

if tooSmall or tooLarge:
    size_t const bufferSize = neededInBuffSize + neededOutBuffSize
    DEBUGLOG(4, "inBuff  : from %u to %u", zds.inBuffSize, neededInBuffSize)
    DEBUGLOG(4, "outBuff : from %u to %u", zds.outBuffSize, neededOutBuffSize)
    if zds.staticSize:
        { /* static DCtx */
    DEBUGLOG(4, "staticSize : %u", zds.staticSize)
    assert(zds.staticSize >= len(ZSTD_DCtx)); /* controlled at init */
    RETURN_ERROR_IF( bufferSize > zds.staticSize - len(ZSTD_DCtx), memory_allocation, "")
else:
    ZSTD_customFree(zds.inBuff, zds.customMem)
    zds.inBuffSize = 0
    zds.outBuffSize = 0
    zds.inBuff = ZSTD_customMalloc(bufferSize, zds.customMem)
    RETURN_ERROR_IF(zds.inBuff == None, memory_allocation, "")
zds.inBuffSize = neededInBuffSize
zds.outBuff = zds.inBuff + zds.inBuffSize
zds.outBuffSize = neededOutBuffSize
zds.streamStage = zdss_read
ZSTD_FALLTHROUGH

case zdss_read:
    def DEBUGLOG(zdss_read): ...
{ size_t const neededInSize = ZSTD_nextSrcSizeToDecompressWithInputSize(zds, (iend - ip))
def DEBUGLOG(neededInSize=%u", neededInSize): ...
if neededInSize==0:
    { /* end of frame */
zds.streamStage = zdss_init
someMoreWork = 0
break
if (iend-ip) >= neededInSize:
    { /* decode directly from src */
def FORWARD_IF_ERROR(neededInSize): ...
assert(ip != None)
ip += neededInSize
# Function modifies the stage so we must break
break
if ip==iend:
    someMoreWork = 0
    break
zds.streamStage = zdss_load
ZSTD_FALLTHROUGH

case zdss_load:
    { size_t const neededInSize = ZSTD_nextSrcSizeToDecompress(zds)
size_t const toLoad = neededInSize - zds.inPos
int const isSkipFrame = ZSTD_isSkipFrame(zds)
loadedSize: "size_t" = None
# At this point we shouldn't be decompressing a block that we can stream.
assert(neededInSize == ZSTD_nextSrcSizeToDecompressWithInputSize(zds, (iend - ip)))
if isSkipFrame:
    loadedSize = MIN(toLoad, (iend-ip))
else:
    RETURN_ERROR_IF(toLoad > zds.inBuffSize - zds.inPos, corruption_detected, "should never happen")
    loadedSize = ZSTD_limitCopy(zds.inBuff + zds.inPos, toLoad, ip, (iend-ip))
if loadedSize != 0:
    # ip may be NULL
    ip += loadedSize
    zds.inPos += loadedSize
if loadedSize < toLoad:
    someMoreWork = 0
    break

# decode loaded input
zds.inPos = 0
/* input is consumed */
def FORWARD_IF_ERROR(inBuff, neededInSize): ...
# Function modifies the stage so we must break
break
case zdss_flush:
    size_t const toFlushSize = zds.outEnd - zds.outStart
    size_t const flushedSize = ZSTD_limitCopy(op, (oend-op), zds.outBuff + zds.outStart, toFlushSize)

    op = op ? op + flushedSize : op

    zds.outStart += flushedSize
    if flushedSize == toFlushSize:
        { /* flush completed */
    zds.streamStage = zdss_read
    if (zds.outBuffSize < zds.fParams.frameContentSize) and (zds.outStart + zds.fParams.blockSizeMax > zds.outBuffSize):
        DEBUGLOG(5, "restart filling outBuff from beginning (left:%i, needed:%u)", (zds.outBuffSize - zds.outStart), zds.fParams.blockSizeMax)
        zds.outStart = zds.outEnd = 0
    break
# cannot complete flush
someMoreWork = 0
break

case _:
    assert(0); /* impossible */
RETURN_ERROR(GENERIC, "impossible to reach"); /* some compilers require default to do something */

# result
input.pos = (ip - (input.src))
output.pos = (op - (output.dst))

# Update the expected output buffer for ZSTD_obm_stable.
zds.expectedOutBuffer = *output

if (ip==istart) and (op==ostart):
    { /* no forward progress */
zds.noForwardProgress += 1
if zds.noForwardProgress >= ZSTD_NO_FORWARD_PROGRESS_MAX:
    RETURN_ERROR_IF(op==oend, noForwardProgress_destFull, "")
    RETURN_ERROR_IF(ip==iend, noForwardProgress_inputEmpty, "")
    assert(0)
else:
    zds.noForwardProgress = 0
{ size_t nextSrcSizeHint = ZSTD_nextSrcSizeToDecompress(zds)
if not nextSrcSizeHint:
    { /* frame fully decoded */
if zds.outEnd == zds.outStart:
    { /* output fully flushed */
if zds.hostageByte:
    if input.pos >= input.size:
        # can't release hostage (not present)
        zds.streamStage = zdss_read
        return 1
    input.pos += 1
    /* release hostage */
/* zds.hostageByte */
return 0
/* zds.outEnd == zds.outStart */
if not zds.hostageByte:
    { /* output not fully flushed
    keep last byte as hostage
    will be released when all output is flushed */
input.pos -= 1
/* note : pos > 0, otherwise, impossible to finish reading last block */
zds.hostageByte=1
return 1
/* nextSrcSizeHint==0 */
nextSrcSizeHint += ZSTD_blockHeaderSize * (ZSTD_nextInputType(zds) == ZSTDnit_block); /* preload header of next block */
assert(zds.inPos <= nextSrcSizeHint)
nextSrcSizeHint -= zds.inPos
/* part already loaded*/
return nextSrcSizeHint

def ZSTD_decompressStream_simpleArgs(dctx, dst, dstCapacity, dstPos, src, srcSize, srcPos) -> "size_t":
    output: "ZSTD_outBuffer" = None
    input: "ZSTD_inBuffer" = None
    output.dst = dst
    output.size = dstCapacity
    output.pos = *dstPos
    input.src = src
    input.size = srcSize
    input.pos = *srcPos
    { size_t const cErr = ZSTD_decompressStream(dctx, output, input)
    *dstPos = output.pos
    *srcPos = input.pos
    return cErr
