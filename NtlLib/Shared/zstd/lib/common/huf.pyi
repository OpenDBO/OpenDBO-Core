# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/huf.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/huf.h` (278 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# huff0 huffman codec,
# part of Finite State Entropy library
# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# You can contact the author at :
# - Source repository : https://github.com/Cyan4973/FiniteStateEntropy
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

# #ifndef HUF_H_298734234  (preprocessor? i barely know her)
HUF_H_298734234 = True

# Dependencies
from zstd_deps.h____.__size_t__. import *  # noqa: F403 (it is fine)
from mem.h__________.__U32__. import *  # noqa: F403 (it is fine)
FSE_STATIC_LINKING_ONLY = True
from fse import *  # noqa: F403 (it is fine)

# Tool functions
HUF_BLOCKSIZE_MAX = (128 * 1024) /**< maximum input size for a single block compressed with HUF_compress */
size_t HUF_compressBound(size_t size); /**< maximum compressed size (worst case) */

# Error Management
unsigned HUF_isError(size_t code); /**< tells if a return value is an error code */
const char* HUF_getErrorName(size_t code); /**< provides error code string (useful for debugging) */


HUF_WORKSPACE_SIZE = ((8 << 10) + 512 /* sorting scratch space */)
HUF_WORKSPACE_SIZE_U64 = (HUF_WORKSPACE_SIZE / len(U64))

# Constants
HUF_TABLELOG_MAX = 12 /* max runtime value of tableLog (due to static allocation); can be modified up to HUF_TABLELOG_ABSOLUTEMAX */
HUF_TABLELOG_DEFAULT = 11 /* default tableLog value when none specified */
HUF_SYMBOLVALUE_MAX = 255

HUF_TABLELOG_ABSOLUTEMAX = 12 /* absolute limit of HUF_MAX_TABLELOG. Beyond that value, code does not work */
# #if (HUF_TABLELOG_MAX > HUF_TABLELOG_ABSOLUTEMAX)
# #error "HUF_TABLELOG_MAX is too large !"
# #endif


#
# Static allocation
# HUF buffer bounds
HUF_CTABLEBOUND = 129
HUF_BLOCKBOUND = lambda size: (size + (size>>8) + 8) /* only True when incompressible is pre-filtered with fast heuristic */
HUF_COMPRESSBOUND = lambda size: (HUF_CTABLEBOUND + HUF_BLOCKBOUND(size)) /* Macro version, useful for static allocation */

# static allocation of HUF's Compression Table
# this is a private definition, just exposed for allocation and strict aliasing purpose. never EVER access its members directly
HUF_CElt = size_t
/* consider it an incomplete type */
HUF_CTABLE_SIZE_ST = lambda maxSymbolValue: ((maxSymbolValue)+2) /* Use tables of size_t, for proper alignment */
HUF_CTABLE_SIZE = lambda maxSymbolValue: (HUF_CTABLE_SIZE_ST(maxSymbolValue) * len(size_t))
HUF_CREATE_STATIC_CTABLE = lambda name, maxSymbolValue: None
HUF_CElt name[HUF_CTABLE_SIZE_ST(maxSymbolValue)] /* no final ; */

# static allocation of HUF's DTable
HUF_DTable = U32
HUF_DTABLE_SIZE = lambda maxTableLog: (1 + (1<<(maxTableLog)))
HUF_CREATE_STATIC_DTABLEX1 = lambda DTable, maxTableLog: None
DTable = [ (((maxTableLog)-1) * 0x01000001) ]
HUF_CREATE_STATIC_DTABLEX2 = lambda DTable, maxTableLog: None
DTable = [ ((maxTableLog) * 0x01000001) ]


#
# Advanced decompression functions

#
# Huffman flags bitset.
# For all flags, 0 is the default value.
# typedef enum  (no idea what this block is)
if True:
    #
    # If compiled with DYNAMIC_BMI2: Set flag only if the CPU supports BMI2 at runtime.
    # Otherwise: Ignored.
    HUF_flags_bmi2 = (1 << 0),
    #
    # If set: Test possible table depths to find the one that produces the smallest header + encoded size.
    # If unset: Use heuristic to find the table depth.
    HUF_flags_optimalDepth = (1 << 1),
    #
    # If set: If the previous table can encode the input, always reuse the previous table.
    # If unset: If the previous table can encode the input, reuse the previous table if it results in a smaller output.
    HUF_flags_preferRepeat = (1 << 2),
    #
    # If set: Sample the input and check if the sample is uncompressible, if it is then don't attempt to compress.
    # If unset: Always histogram the entire input.
    HUF_flags_suspectUncompressible = (1 << 3),
    #
    # If set: Don't use assembly implementations
    # If unset: Allow using assembly implementations
    HUF_flags_disableAsm = (1 << 4),
    #
    # If set: Don't use the fast decoding loop, always use the fallback decoding loop.
    # If unset: Use the fast decoding loop when possible.
    HUF_flags_disableFast = (1 << 5)


#
# HUF detailed API
# ***************************************
HUF_OPTIMAL_DEPTH_THRESHOLD = ZSTD_btultra

# ! HUF_compress() does the following:
# 1. count symbol occurrence from source[] into table count[] using FSE_count() (exposed within "fse.h")
# 2. (optional) refine tableLog using HUF_optimalTableLog()
# 3. build Huffman table from count using HUF_buildCTable()
# 4. save Huffman table to memory buffer using HUF_writeCTable()
# 5. encode the data stream using HUF_compress4X_usingCTable()
#
# The following API allows targeting specific sub-functions for advanced tasks.
# For example, it's possible to compress several blocks using the same 'CTable',
# or to save and regenerate 'CTable' using external methods.
def HUF_minTableLog(symbolCardinality): ...
def HUF_cardinality(count, maxSymbolValue): ...
unsigned HUF_optimalTableLog(unsigned maxTableLog, size_t srcSize, unsigned maxSymbolValue, void* workSpace, size_t wkspSize, HUF_CElt* table, const unsigned* count, int flags); /* table is used as scratch space for building and testing tables, not a return value */
def HUF_writeCTable_wksp(dst, maxDstSize, CTable, maxSymbolValue, huffLog, workspace, workspaceSize) -> "size_t": ...
def HUF_compress4X_usingCTable(dst, dstSize, src, srcSize, CTable, flags) -> "size_t": ...
def HUF_estimateCompressedSize(CTable, count, maxSymbolValue) -> "size_t": ...
def HUF_validateCTable(CTable, count, maxSymbolValue) -> "int": ...

# typedef enum  (no idea what this block is)
if True:
    HUF_repeat_none, /**< Cannot use the previous table */
    HUF_repeat_check, /**< Can use the previous table but it must be checked. Note : The previous table must have been constructed by HUF_compress
    HUF_repeat_valid /**< Can use the previous table and it is assumed to be valid */

# HUF_compress4X_repeat() :
# Same as HUF_compress4X_wksp(), but considers using hufTable if *repeat != HUF_repeat_none.
# If it uses hufTable it does not modify hufTable or repeat.
# If it doesn't, it sets *repeat = HUF_repeat_none, and it sets hufTable to the table used.
# If preferRepeat then the old table will always be used if valid.
# If suspectUncompressible then some sampling checks will be run to potentially skip huffman coding
def HUF_compress4X_repeat(dst, dstSize, src, srcSize, maxSymbolValue, tableLog, workSpace, wkspSize, be=HUF_WORKSPACE_SIZE */ HUF_CElt* hufTable, repeat, flags) -> "size_t": ...

# HUF_buildCTable_wksp() :
# Same as HUF_buildCTable(), but using externally allocated scratch buffer.
# `workSpace` must be aligned on 4-bytes boundaries, and its size must be >= HUF_CTABLE_WORKSPACE_SIZE.
HUF_CTABLE_WORKSPACE_SIZE_U32 = ((4 * (HUF_SYMBOLVALUE_MAX + 1)) + 192)
HUF_CTABLE_WORKSPACE_SIZE = (HUF_CTABLE_WORKSPACE_SIZE_U32 * len(unsigned))
def HUF_buildCTable_wksp(tree, count, maxSymbolValue, maxNbBits, workSpace, wkspSize) -> "size_t": ...

# ! HUF_readStats() :
# Read compact Huffman tree, saved by HUF_writeCTable().
# `huffWeight` is destination buffer.
# @return : size read from `src` , or an error Code .
# Note : Needed by HUF_readCTable() and HUF_readDTableXn() .
def HUF_readStats(huffWeight, hwSize, rankStats, nbSymbolsPtr, tableLogPtr, src, srcSize) -> "size_t": ...

# ! HUF_readStats_wksp() :
# Same as HUF_readStats() but takes an external workspace which must be
# 4-byte aligned and its size must be >= HUF_READ_STATS_WORKSPACE_SIZE.
# If the CPU has BMI2 support, pass bmi2=1, otherwise pass bmi2=0.
HUF_READ_STATS_WORKSPACE_SIZE_U32 = FSE_DECOMPRESS_WKSP_SIZE_U32(6, HUF_TABLELOG_MAX-1)
HUF_READ_STATS_WORKSPACE_SIZE = (HUF_READ_STATS_WORKSPACE_SIZE_U32 * len(unsigned))
def HUF_readStats_wksp(huffWeight, hwSize, rankStats, nbSymbolsPtr, tableLogPtr, src, srcSize, workspace, wkspSize, flags) -> "size_t": ...

# HUF_readCTable() :
# Loading a CTable saved with HUF_writeCTable()
def HUF_readCTable(CTable, maxSymbolValuePtr, src, srcSize, hasZeroWeights) -> "size_t": ...

# HUF_getNbBitsFromCTable() :
# Read nbBits from CTable symbolTable, for symbol `symbolValue` presumed <= HUF_SYMBOLVALUE_MAX
# Note 1 : If symbolValue > HUF_readCTableHeader(symbolTable).maxSymbolValue, returns 0
# Note 2 : is not inlined, as HUF_CElt definition is private
def HUF_getNbBitsFromCTable(symbolTable, symbolValue) -> "U32": ...

# typedef struct  (no idea what this block is)
if True:
    tableLog: "BYTE" = None
    maxSymbolValue: "BYTE" = None
    unused = [None] * len(size_t) - 2  # was BYTE[sizeof(size_t) - 2]

# HUF_readCTableHeader() :
# @returns The header from the CTable specifying the tableLog and the maxSymbolValue.
def HUF_readCTableHeader(ctable) -> "HUF_CTableHeader": ...

#
# HUF_decompress() does the following:
# 1. select the decompression algorithm (X1, X2) based on pre-computed heuristics
# 2. build Huffman table from save, using HUF_readDTableX?()
# 3. decode 1 or 4 segments in parallel using HUF_decompress?X?_usingDTable()

# HUF_selectDecoder() :
# Tells which decoder is likely to decode faster,
# based on a set of pre-computed metrics.
# @return : 0==HUF_decompress4X1, 1==HUF_decompress4X2 .
# Assumption : 0 < dstSize <= 128 KB
def HUF_selectDecoder(dstSize, cSrcSize) -> "U32": ...

#
# The minimum workspace size for the `workSpace` used in
# HUF_readDTableX1_wksp() and HUF_readDTableX2_wksp().
#
# The space used depends on HUF_TABLELOG_MAX, ranging from ~1500 bytes when
# HUF_TABLE_LOG_MAX=12 to ~1850 bytes when HUF_TABLE_LOG_MAX=15.
# Buffer overflow errors may potentially occur if code modifications result in
# a required workspace size greater than that specified in the following
# macro.
HUF_DECOMPRESS_WORKSPACE_SIZE = ((2 << 10) + (1 << 9))
HUF_DECOMPRESS_WORKSPACE_SIZE_U32 = (HUF_DECOMPRESS_WORKSPACE_SIZE / len(U32))


# ======================
# single stream variants
# ======================

def HUF_compress1X_usingCTable(dst, dstSize, src, srcSize, CTable, flags) -> "size_t": ...
# HUF_compress1X_repeat() :
# Same as HUF_compress1X_wksp(), but considers using hufTable if *repeat != HUF_repeat_none.
# If it uses hufTable it does not modify hufTable or repeat.
# If it doesn't, it sets *repeat = HUF_repeat_none, and it sets hufTable to the table used.
# If preferRepeat then the old table will always be used if valid.
# If suspectUncompressible then some sampling checks will be run to potentially skip huffman coding
def HUF_compress1X_repeat(dst, dstSize, src, srcSize, maxSymbolValue, tableLog, workSpace, wkspSize, be=HUF_WORKSPACE_SIZE */ HUF_CElt* hufTable, repeat, flags) -> "size_t": ...

def HUF_decompress1X_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t": ...
# #ifndef HUF_FORCE_DECOMPRESS_X1
size_t HUF_decompress1X2_DCtx_wksp(HUF_DTable* dctx, void* dst, size_t dstSize, const void* cSrc, size_t cSrcSize, void* workSpace, size_t wkspSize, int flags); /**< double-symbols decoder */
# #endif

# BMI2 variants.
# If the CPU has BMI2 support, pass bmi2=1, otherwise pass bmi2=0.
def HUF_decompress1X_usingDTable(dst, maxDstSize, cSrc, cSrcSize, DTable, flags) -> "size_t": ...
# #ifndef HUF_FORCE_DECOMPRESS_X2
def HUF_decompress1X1_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t": ...
# #endif
def HUF_decompress4X_usingDTable(dst, maxDstSize, cSrc, cSrcSize, DTable, flags) -> "size_t": ...
def HUF_decompress4X_hufOnly_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t": ...
# #ifndef HUF_FORCE_DECOMPRESS_X2
def HUF_readDTableX1_wksp(DTable, src, srcSize, workSpace, wkspSize, flags) -> "size_t": ...
# #endif
# #ifndef HUF_FORCE_DECOMPRESS_X1
def HUF_readDTableX2_wksp(DTable, src, srcSize, workSpace, wkspSize, flags) -> "size_t": ...
# #endif

# #endif   /* HUF_H_298734234 */
