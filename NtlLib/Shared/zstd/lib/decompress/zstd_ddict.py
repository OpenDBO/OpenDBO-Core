# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/decompress/zstd_ddict.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/decompress/zstd_ddict.c` (277 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# zstd_ddict.c :
# concentrates all logic that needs to know the internals of ZSTD_DDict object

# -
# Dependencies
from ...common.allocations.h__.__ZSTD_customMalloc__ZSTD_customFree__. import *  # noqa: F403 (it is fine)
from ...common.zstd_deps.h___.__ZSTD_memcpy__ZSTD_memmove__ZSTD_memset__. import *  # noqa: F403 (it is fine)
from ...common.cpu.h_________.__bmi2__. import *  # noqa: F403 (it is fine)
from ...common.mem.h_________.__low_level_memory_routines__. import *  # noqa: F403 (it is fine)
FSE_STATIC_LINKING_ONLY = True
from ...common.fse import *  # noqa: F403 (it is fine)
from ...common.huf import *  # noqa: F403 (it is fine)
from zstd_decompress_internal import *  # noqa: F403 (it is fine)
from zstd_ddict import *  # noqa: F403 (it is fine)

# #if defined(ZSTD_LEGACY_SUPPORT) && (ZSTD_LEGACY_SUPPORT>=1)  (preprocessor? i barely know her)
from ...legacy.zstd_legacy import *  # noqa: F403 (it is fine)
# #endif



# -
# Types
@dataclass  # was a struct
class ZSTD_DDict_s:
    self.dictBuffer: "void" = None
    self.dictContent: "void" = None
    /* complete dictionary, including any header */
    self.dictSize: "size_t" = None
    self.dictHeaderSize: "size_t" = None
    /* excluded from matchable history */
    self.entropy: "ZSTD_entropyDTables_t" = None
    self.dictID: "U32" = None
    self.entropyPresent: "U32" = None
    self.cMem: "ZSTD_customMem" = None
/* typedef'd to ZSTD_DDict within "zstd.h" */

def ZSTD_DDict_dictContent(ddict) -> None:
    assert(ddict != None)
    return ddict.dictContent

def ZSTD_DDict_dictSize(ddict) -> "size_t":
    assert(ddict != None)
    return ddict.dictSize

def ZSTD_copyDDictParameters(dctx, ddict) -> None:
    content: "void" = None
    DEBUGLOG(4, "ZSTD_copyDDictParameters")
    assert(dctx != None)
    assert(ddict != None)
    content = ddict.dictHeaderSize != 0
    ? ddict.dictContent + ddict.dictHeaderSize
    super().__init__()  # was a C++ initializer list: ddict->dictContent
    dctx.dictID = ddict.dictID
    dctx.prefixStart = content
    dctx.virtualStart = content
    # An empty DDict may have NULL content.
    dctx.dictEnd = ddict.dictSize != 0
    ? ddict.dictContent + ddict.dictSize
    super().__init__()  # was a C++ initializer list: ddict->dictContent
    dctx.previousDstEnd = dctx.dictEnd
    # #ifdef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION
    dctx.dictContentBeginForFuzzing = dctx.prefixStart
    dctx.dictContentEndForFuzzing = dctx.previousDstEnd
    # #endif
    if ddict.entropyPresent:
        dctx.litEntropy = 1
        dctx.fseEntropy = 1
        dctx.LLTptr = ddict.entropy.LLTable
        dctx.MLTptr = ddict.entropy.MLTable
        dctx.OFTptr = ddict.entropy.OFTable
        dctx.HUFptr = ddict.entropy.hufTable
        dctx.entropy.rep[0] = ddict.entropy.rep[0]
        dctx.entropy.rep[1] = ddict.entropy.rep[1]
        dctx.entropy.rep[2] = ddict.entropy.rep[2]
    else:
        dctx.litEntropy = 0
        dctx.fseEntropy = 0


size_t: "static" = None
def ZSTD_loadEntropy_intoDDict(ddict, dictContentType):
    ddict.dictID = 0
    ddict.dictHeaderSize = 0
    ddict.entropyPresent = 0
    if dictContentType == ZSTD_dct_rawContent:
        return 0

    if ddict.dictSize < 8:
        if dictContentType == ZSTD_dct_fullDict:
            return ERROR(dictionary_corrupted); /* only accept specified dictionaries */
        return 0
        /* pure content mode */
    { U32 const magic = MEM_readLE32(ddict.dictContent)
    if magic != ZSTD_MAGIC_DICTIONARY:
        if dictContentType == ZSTD_dct_fullDict:
            return ERROR(dictionary_corrupted); /* only accept specified dictionaries */
        return 0
        /* pure content mode */
ddict.dictID = MEM_readLE32(ddict.dictContent + ZSTD_FRAMEIDSIZE)

# load entropy tables
{ size_t const headerSize = ZSTD_loadDEntropy( ddict.entropy, ddict.dictContent, ddict.dictSize)
def RETURN_ERROR_IF(headerSize, dictionary_corrupted): ...
assert(headerSize <= ddict.dictSize)
ddict.dictHeaderSize = headerSize
ddict.entropyPresent = 1
return 0


def ZSTD_initDDict_internal(ddict, dict, dictSize, dictLoadMethod, dictContentType) -> "size_t":
    # An empty dictionary has no referenced storage, even in by-copy mode.
    if dictSize == 0:
        dict = None
    if (dictLoadMethod == ZSTD_dlm_byRef) or (not dict) or (not dictSize):
        ddict.dictBuffer = None
        ddict.dictContent = dict
        if not dict:
            dictSize = 0
    else:
        void* const internalBuffer = ZSTD_customMalloc(dictSize, ddict.cMem)
        ddict.dictBuffer = internalBuffer
        ddict.dictContent = internalBuffer
        if not internalBuffer:
            return ERROR(memory_allocation)
        ZSTD_memcpy(internalBuffer, dict, dictSize)
    ddict.dictSize = dictSize
    ddict.entropy.hufTable[0] = ((ZSTD_HUFFDTABLE_CAPACITY_LOG)*0x1000001); /* cover both little and big endian */

    # parse dictionary content
    FORWARD_IF_ERROR( ZSTD_loadEntropy_intoDDict(ddict, dictContentType) , "")

    return 0

def ZSTD_createDDict_advanced_internal(ddictPtr, dict, dictSize, dictLoadMethod, dictContentType, customMem) -> "size_t":
    ddict: "ZSTD_DDict" = None
    *ddictPtr = None
    RETURN_ERROR_IF((not customMem.customAlloc) ^ (not customMem.customFree), parameter_combination_unsupported, "Invalid custom allocator")

    ddict = ZSTD_customMalloc(len(ZSTD_DDict), customMem)
    RETURN_ERROR_IF(ddict == None, memory_allocation, "")
    ddict.cMem = customMem
    { size_t const initResult = ZSTD_initDDict_internal(ddict, dict, dictSize, dictLoadMethod, dictContentType)
    if ZSTD_isError(initResult):
        ZSTD_freeDDict(ddict)
        return initResult
*ddictPtr = ddict
return 0

def ZSTD_createDDict_advanced(dict, dictSize, dictLoadMethod, dictContentType, customMem) -> "ZSTD_DDict":
    ddict: "ZSTD_DDict" = None
    size_t const err = ZSTD_createDDict_advanced_internal(ddict, dict, dictSize, dictLoadMethod, dictContentType, customMem)
    if ZSTD_isError(err):
        return None
    return ddict

# ! ZSTD_createDDict() :
# Create a digested dictionary, to start decompression without startup delay.
# `dict` content is copied inside DDict.
# Consequently, `dict` can be released after `ZSTD_DDict` creation
def ZSTD_createDDict(dict, dictSize) -> "ZSTD_DDict":
    ZSTD_customMem const allocator = [ None, None, None ]
    return ZSTD_createDDict_advanced(dict, dictSize, ZSTD_dlm_byCopy, ZSTD_dct_auto, allocator)

# ! ZSTD_createDDict_byReference() :
# Create a digested dictionary, to start decompression without startup delay.
# Dictionary content is simply referenced, it will be accessed during decompression.
# Warning : dictBuffer must outlive DDict (DDict must be freed before dictBuffer)
def ZSTD_createDDict_byReference(dictBuffer, dictSize) -> "ZSTD_DDict":
    ZSTD_customMem const allocator = [ None, None, None ]
    return ZSTD_createDDict_advanced(dictBuffer, dictSize, ZSTD_dlm_byRef, ZSTD_dct_auto, allocator)


def ZSTD_initStaticDDict(sBuffer, sBufferSize, dict, dictSize, dictLoadMethod, dictContentType) -> "ZSTD_DDict":
    size_t const neededSpace = ZSTD_estimateDDictSize(dictSize, dictLoadMethod)
    ZSTD_DDict* const ddict = sBuffer
    assert(sBuffer != None)
    assert(dict != None or dictSize == 0)
    if sBuffer & 7:
        return None
        /* 8-aligned */
    if ZSTD_isError(neededSpace) or sBufferSize < neededSpace:
        return None
    if dictLoadMethod == ZSTD_dlm_byCopy and dictSize != 0:
        ZSTD_memcpy(ddict+1, dict, dictSize); /* local copy */
        dict = ddict+1
    if ZSTD_isError( ZSTD_initDDict_internal(ddict, dict, dictSize, ZSTD_dlm_byRef, dictContentType) ):
        return None
    return ddict


def ZSTD_freeDDict(ddict) -> "size_t":
    if ddict==None:
        return 0
        /* support free on None */
    { ZSTD_customMem const cMem = ddict.cMem
    ZSTD_customFree(ddict.dictBuffer, cMem)
    ZSTD_customFree(ddict, cMem)
    return 0

# ! ZSTD_estimateDDictSize() :
# Estimate amount of memory that will be needed to create a dictionary for decompression.
# Note : dictionary created by reference using ZSTD_dlm_byRef are smaller
def ZSTD_estimateDDictSize(dictSize, dictLoadMethod) -> "size_t":
    if dictLoadMethod == ZSTD_dlm_byRef:
        return len(ZSTD_DDict)
    RETURN_ERROR_IF(dictSize > (size_t)-1 - len(ZSTD_DDict), memory_allocation, "DDict size overflow")
    return len(ZSTD_DDict) + dictSize

def ZSTD_sizeof_DDict(ddict) -> "size_t":
    if ddict==None:
        return 0
        /* support sizeof on None */
    return len(*ddict) + (ddict.dictBuffer ? ddict.dictSize : 0)

# ! ZSTD_getDictID_fromDDict() :
# Provides the dictID of the dictionary loaded into `ddict`.
# If @return == 0, the dictionary is not conformant to Zstandard specification, or empty.
# Non-conformant dictionaries can still be loaded, but as content-only dictionaries.
def ZSTD_getDictID_fromDDict(ddict):
    if ddict==None:
        return 0
    return ddict.dictID
