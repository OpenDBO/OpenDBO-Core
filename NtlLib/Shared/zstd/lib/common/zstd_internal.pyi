# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/zstd_internal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/zstd_internal.h` (327 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef ZSTD_CCOMMON_H_MODULE  (preprocessor? i barely know her)
ZSTD_CCOMMON_H_MODULE = True

# this module contains definitions which must be identical
# across compression, decompression and dictBuilder.
# It also contains a few functions useful to at least 2 of them
# and which benefit from being inlined

# -
# Dependencies
from compiler import *  # noqa: F403 (it is fine)
from cpu import *  # noqa: F403 (it is fine)
from mem import *  # noqa: F403 (it is fine)
from debug.h_________________.__assert__DEBUGLOG__RAWLOG__g_debuglevel__. import *  # noqa: F403 (it is fine)
from error_private import *  # noqa: F403 (it is fine)
ZSTD_STATIC_LINKING_ONLY = True
from ...zstd import *  # noqa: F403 (it is fine)
FSE_STATIC_LINKING_ONLY = True
from fse import *  # noqa: F403 (it is fine)
from huf import *  # noqa: F403 (it is fine)
# #ifndef XXH_STATIC_LINKING_ONLY
XXH_STATIC_LINKING_ONLY = /* XXH64_state_t */
# #endif
from xxhash.h________________.__XXH_reset__update__digest__. import *  # noqa: F403 (it is fine)
# #ifndef ZSTD_NO_TRACE
from zstd_trace import *  # noqa: F403 (it is fine)
# #else
ZSTD_TRACE = 0
# #endif

# ---- static assert (debug) ---
ZSTD_STATIC_ASSERT = lambda c: DEBUG_STATIC_ASSERT(c)
ZSTD_isError = ERR_isError /* for inlining */
FSE_isError = ERR_isError
HUF_isError = ERR_isError


# -
# shared macros
# #undef MIN
# #undef MAX
MIN = lambda a,b: ((a)<(b) ? (a) : (b))
MAX = lambda a,b: ((a)>(b) ? (a) : (b))
BOUNDED = lambda min,val,max: (MAX(min,MIN(val,max)))


# -
# Common constants
ZSTD_OPT_NUM = (1<<12)

ZSTD_REP_NUM = 3 /* number of repcodes */
static UNUSED_ATTR const U32 repStartValue[ZSTD_REP_NUM] = [ 1, 4, 8 ]

KB = *(1 <<10)
MB = *(1 <<20)
GB = *(1<<30)

BIT7 = 128
BIT6 = 64
BIT5 = 32
BIT4 = 16
BIT1 = 2
BIT0 = 1

ZSTD_WINDOWLOG_ABSOLUTEMIN = 10
static UNUSED_ATTR const size_t ZSTD_fcs_fieldSize[4] = [ 0, 2, 4, 8 ]
static UNUSED_ATTR const size_t ZSTD_did_fieldSize[4] = [ 0, 1, 2, 4 ]

ZSTD_FRAMEIDSIZE = 4 /* magic number size */

ZSTD_BLOCKHEADERSIZE = 3 /* C standard doesn't allow `static const` variable to be init using another `static const` variable */
static UNUSED_ATTR const size_t ZSTD_blockHeaderSize = ZSTD_BLOCKHEADERSIZE
# typedef enum

ZSTD_FRAMECHECKSUMSIZE = 4

MIN_SEQUENCES_SIZE = 1 /* nbSeq==0 */
MIN_CBLOCK_SIZE = (1 /*litCSize*/ + 1 /* RLE or RAW */) /* for a non-null block */
MIN_LITERALS_FOR_4_STREAMS = 6

# typedef enum

LONGNBSEQ = 0x7F00

MINMATCH = 3

Litbits = 8
LitHufLog = 11
MaxLit = ((1<<Litbits) - 1)
MaxML = 52
MaxLL = 35
DefaultMaxOff = 28
MaxOff = 31
MaxSeq = MAX(MaxLL, MaxML) /* Assumption : MaxOff < MaxLL,MaxML */
MLFSELog = 9
LLFSELog = 9
OffFSELog = 8
MaxFSELog = MAX(MAX(MLFSELog, LLFSELog), OffFSELog)
MaxMLBits = 16
MaxLLBits = 16

ZSTD_MAX_HUF_HEADER_SIZE = 128 /* header + <= 127 byte tree description */
# Each table cannot take more than #symbols * FSELog bits
ZSTD_MAX_FSE_HEADERS_SIZE = (((MaxML + 1) * MLFSELog + (MaxLL + 1) * LLFSELog + (MaxOff + 1) * OffFSELog + 7) / 8)

static UNUSED_ATTR const U8 LL_bits[MaxLL+1] = [  # initializer list, now a list
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 2, 2, 3, 3,
    4, 6, 7, 8, 9,10,11,12,
    13,14,15,16,
    ]
static UNUSED_ATTR const S16 LL_defaultNorm[MaxLL+1] = [  # initializer list, now a list
    4, 3, 2, 2, 2, 2, 2, 2,
    2, 2, 2, 2, 2, 1, 1, 1,
    2, 2, 2, 2, 2, 2, 2, 2,
    2, 3, 2, 1, 1, 1, 1, 1,
    -1,-1,-1,-1,
    ]
LL_DEFAULTNORMLOG = 6 /* for static allocation */
static UNUSED_ATTR const U32 LL_defaultNormLog = LL_DEFAULTNORMLOG

static UNUSED_ATTR const U8 ML_bits[MaxML+1] = [  # initializer list, now a list
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 2, 2, 3, 3,
    4, 4, 5, 7, 8, 9,10,11,
    12,13,14,15,16,
    ]
static UNUSED_ATTR const S16 ML_defaultNorm[MaxML+1] = [  # initializer list, now a list
    1, 4, 3, 2, 2, 2, 2, 2,
    2, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1,-1,-1,
    -1,-1,-1,-1,-1,
    ]
ML_DEFAULTNORMLOG = 6 /* for static allocation */
static UNUSED_ATTR const U32 ML_defaultNormLog = ML_DEFAULTNORMLOG

static UNUSED_ATTR const S16 OF_defaultNorm[DefaultMaxOff+1] = [  # initializer list, now a list
    1, 1, 1, 1, 1, 1, 2, 2,
    2, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    -1,-1,-1,-1,-1,
    ]
OF_DEFAULTNORMLOG = 5 /* for static allocation */
static UNUSED_ATTR const U32 OF_defaultNormLog = OF_DEFAULTNORMLOG


# -
# Shared functions to include for inlining
def ZSTD_copy8(dst, src) -> None:
    # #if defined(ZSTD_ARCH_ARM_NEON) && !defined(__aarch64__)
    vst1_u8(dst, vld1_u8(src))
    # #else
    ZSTD_memcpy(dst, src, 8)
    # #endif
COPY8 = lambda d,s: do { ZSTD_copy8(d,s); d+=8; s+=8; } while (0)

# Need to use memmove here since the literal buffer can now be located within
# the dst buffer. In circumstances where the op "catches up" to where the
# literal buffer is, there can be partial overlaps in this call on the final
# copy if the literal is being shifted by less than 16 bytes.
def ZSTD_copy16(dst, src) -> None:
    # #if defined(ZSTD_ARCH_ARM_NEON)
    vst1q_u8(dst, vld1q_u8(src))
    # #elif defined(ZSTD_ARCH_X86_SSE2)
    _mm_storeu_si128(dst, _mm_loadu_si128(src))
    # #elif defined(ZSTD_ARCH_RISCV_RVV)
    __riscv_vse8_v_u8m1(dst, __riscv_vle8_v_u8m1(src, 16), 16)
    # #elif defined(__clang__)
    ZSTD_memmove(dst, src, 16)
    # #else
    # ZSTD_memmove is not inlined properly by gcc
    copy16_buf = [None] * 16  # was BYTE[16]
    ZSTD_memcpy(copy16_buf, src, 16)
    ZSTD_memcpy(dst, copy16_buf, 16)
    # #endif
COPY16 = lambda d,s: do { ZSTD_copy16(d,s); d+=16; s+=16; } while (0)

WILDCOPY_OVERLENGTH = 32
WILDCOPY_VECLEN = 16

# typedef enum  (no idea what this block is)
if True:
    ZSTD_no_overlap,
    ZSTD_overlap_src_before_dst
    # ZSTD_overlap_dst_before_src,

# ! ZSTD_wildcopy() :
# Custom version of ZSTD_memcpy(), can over read/write up to WILDCOPY_OVERLENGTH bytes (if length==0)
# @param ovtype controls the overlap detection
# - ZSTD_no_overlap: The source and destination are guaranteed to be at least WILDCOPY_VECLEN bytes apart.
# - ZSTD_overlap_src_before_dst: The src and dst may overlap, but they MUST be at least 8 bytes apart.
# The src buffer must be before the dst buffer.
FORCE_INLINE_ATTR: "MEM_STATIC" = None
def ZSTD_wildcopy(dst, src, length, ovtype) -> None:
    diff = dst - src
    ip = src
    op = dst
    BYTE* const oend = op + length

    if ovtype == ZSTD_overlap_src_before_dst and diff < WILDCOPY_VECLEN:
        # Handle short offset copies.
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            COPY8(op, ip)
        if not (op < oend): break  # end of do-while
    else:
        assert(diff >= WILDCOPY_VECLEN or diff <= -WILDCOPY_VECLEN)
        # Separate out the first COPY16() call because the copy length is
        # almost certain to be short, so the branches have different
        # probabilities. Since it is almost certain to be short, only do
        # one COPY16() in the first call. Then, do two calls per loop since
        # at that point it is more likely to have a high trip count.
        ZSTD_copy16(op, ip)
        if 16 >= length:
            return
        op += 16
        ip += 16
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            COPY16(op, ip)
            COPY16(op, ip)
        while op < oend:
            pass  # TODO(snake): port the rest of this

    def ZSTD_limitCopy(dst, dstCapacity, src, srcSize) -> "MEM_STATIC size_t":
        size_t const length = MIN(dstCapacity, srcSize)
        if length > 0:
            ZSTD_memcpy(dst, src, length)
        return length

# define "workspace is too large" as this number of times larger than needed
ZSTD_WORKSPACETOOLARGE_FACTOR = 3

# when workspace is continuously too large
# during at least this number of times,
# context's memory usage is considered wasteful,
# because it's sized to handle a worst case scenario which rarely happens.
# In which case, resize it down to free some memory
ZSTD_WORKSPACETOOLARGE_MAXDURATION = 128

# Controls whether the input/output buffer is buffered or stable.
# typedef enum  (no idea what this block is)
if True:
    ZSTD_bm_buffered = 0, /* Buffer the input/output */
    ZSTD_bm_stable = 1 /* ZSTD_inBuffer/ZSTD_outBuffer is stable */


# -
# Private declarations

#
# Contains the compressed frame size and an upper-bound for the decompressed frame size.
# Note: before using `compressedSize`, check for errors using ZSTD_isError().
# similarly, before using `decompressedBound`, check for errors using:
# `decompressedBound != ZSTD_CONTENTSIZE_ERROR`
# typedef struct  (no idea what this block is)
if True:
    nbBlocks: "size_t" = None
    compressedSize: "size_t" = None
    unsigned long long decompressedBound
/* decompress & legacy */

# ZSTD_invalidateRepCodes() :
# ensures next compression will not use repcodes from previous block.
# Note : only works with regular variant;
# do not use with extDict variant !
void ZSTD_invalidateRepCodes(ZSTD_CCtx* cctx); /* zstdmt, adaptive_compression (shouldn't get self definition from here) */


# typedef struct  (no idea what this block is)
if True:
    blockType: "blockType_e" = None
    lastBlock: "U32" = None
    origSize: "U32" = None
/* declared here for decompress and fullbench */

# ! ZSTD_getcBlockSize() :
# Provides the size of compressed block from block header `src`
# Used by: decompress, fullbench
def ZSTD_getcBlockSize(src, srcSize, bpPtr) -> "size_t": ...

# ! ZSTD_decodeSeqHeaders() :
# decode sequence header from src
# Used by: zstd_decompress_block, fullbench
def ZSTD_decodeSeqHeaders(dctx, nbSeqPtr, src, srcSize) -> "size_t": ...

#
# @returns true iff the CPU supports dynamic BMI2 dispatch.
def ZSTD_cpuSupportsBmi2() -> "MEM_STATIC int":
    cpuid = ZSTD_cpuid()
    return ZSTD_cpuid_bmi1(cpuid) and ZSTD_cpuid_bmi2(cpuid)

# #endif   /* ZSTD_CCOMMON_H_MODULE */
