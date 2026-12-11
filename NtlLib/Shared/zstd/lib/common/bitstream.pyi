# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/bitstream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/bitstream.h` (455 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# bitstream
# Part of FSE library
# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# You can contact the author at :
# - Source repository : https://github.com/Cyan4973/FiniteStateEntropy
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.
# #ifndef BITSTREAM_H_MODULE  (preprocessor? i barely know her)
BITSTREAM_H_MODULE = True

#
# This API consists of small unitary functions, which must be inlined for best performance.
# Since link-time-optimization is not available for all compilers,
# these functions are defined into a .h to be included.

# -
# Dependencies
from mem.h____________.__unaligned_access_routines__. import *  # noqa: F403 (it is fine)
from compiler.h_______.__UNLIKELY____. import *  # noqa: F403 (it is fine)
from debug.h__________.__assert____DEBUGLOG____RAWLOG____. import *  # noqa: F403 (it is fine)
from error_private.h__.__error_codes_and_messages__. import *  # noqa: F403 (it is fine)
from bits.h___________.__ZSTD_highbit32__. import *  # noqa: F403 (it is fine)

# =========================================
# Target specific
# =========================================
# #ifndef ZSTD_NO_INTRINSICS
# #if (defined(__BMI__) || defined(__BMI2__)) && defined(__GNUC__)
import immintrin.h___.__support_for_bextr__experimental_.bzhi__.  # surely this is on PyPI
# #elif defined(__ICCARM__)
import intrinsics  # surely this is on PyPI
# #endif
# #endif

STREAM_ACCUMULATOR_MIN_32 = 25
STREAM_ACCUMULATOR_MIN_64 = 57
STREAM_ACCUMULATOR_MIN = ((MEM_32bits() ? STREAM_ACCUMULATOR_MIN_32 : STREAM_ACCUMULATOR_MIN_64))


# -
# bitStream encoding API (write forward)
BitContainerType = size_t
# bitStream can mix input from multiple sources.
# A critical property of these streams is that they encode and decode in **reverse** direction.
# So the first bit sequence you add will be the last to be read, like a LIFO stack.
# typedef struct  (no idea what this block is)
if True:
    bitContainer: "BitContainerType" = None
    bitPos: "unsigned" = None
    startPtr: "char" = None
    ptr: "char" = None
    endPtr: "char" = None

def BIT_initCStream(bitC, dstBuffer, dstCapacity) -> "MEM_STATIC size_t": ...
def BIT_addBits(bitC, value, nbBits) -> "MEM_STATIC void": ...
def BIT_flushBits(bitC) -> "MEM_STATIC void": ...
def BIT_closeCStream(bitC) -> "MEM_STATIC size_t": ...

# Start with initCStream, providing the size of buffer to write into.
# bitStream will never write outside of this buffer.
# `dstCapacity` must be >= sizeof(bitD->bitContainer), otherwise @return will be an error code.
#
# bits are first added to a local register.
# Local register is BitContainerType, 64-bits on 64-bits systems, or 32-bits on 32-bits systems.
# Writing data into memory is an explicit operation, performed by the flushBits function.
# Hence keep track how many bits are potentially stored into local register to avoid register overflow.
# After a flushBits, a maximum of 7 bits might still be stored into local register.
#
# Avoid storing elements of more than 24 bits if you want compatibility with 32-bits bitstream readers.
#
# Last operation is to close the bitStream.
# The function returns the final size of CStream in bytes.
# If data couldn't fit into `dstBuffer`, it will return a 0 ( == not storable)


# -
# bitStream decoding API (read backward)
# typedef struct  (no idea what this block is)
if True:
    bitContainer: "BitContainerType" = None
    bitsConsumed: "unsigned" = None
    ptr: "char" = None
    start: "char" = None
    limitPtr: "char" = None

# typedef enum { BIT_DStream_unfinished = 0,  /* fully refilled */
BIT_DStream_endOfBuffer = 1, /* still some bits left in bitstream */
BIT_DStream_completed = 2, /* bitstream entirely consumed, bit-exact */
BIT_DStream_overflow = 3 /* user requested more bits than present in bitstream */
/* result of BIT_reloadDStream() */

def BIT_initDStream(bitD, srcBuffer, srcSize) -> "MEM_STATIC size_t": ...
def BIT_readBits(bitD, nbBits) -> "FORCE_INLINE_TEMPLATE BitContainerType": ...
def BIT_reloadDStream(bitD) -> "FORCE_INLINE_TEMPLATE BIT_DStream_status": ...
def BIT_endOfDStream(bitD) -> "MEM_STATIC unsigned": ...


# Start by invoking BIT_initDStream().
# A chunk of the bitStream is then stored into a local register.
# Local register size is 64-bits on 64-bits systems, 32-bits on 32-bits systems (BitContainerType).
# You can then retrieve bitFields stored into the local register, **in reverse order**.
# Local register is explicitly reloaded from memory by the BIT_reloadDStream() method.
# A reload guarantee a minimum of ((8*sizeof(bitD->bitContainer))-7) bits when its result is BIT_DStream_unfinished.
# Otherwise, it can be less than that, so proceed accordingly.
# Checking if DStream has reached its end can be performed with BIT_endOfDStream().


# -
# unsafe API
def BIT_addBitsFast(bitC, value, nbBits) -> "MEM_STATIC void": ...
# faster, but works only if value is "clean", meaning all high bits above nbBits are 0

def BIT_flushBitsFast(bitC) -> "MEM_STATIC void": ...
# unsafe version; does not check buffer overflow

def BIT_readBitsFast(bitD, nbBits) -> "MEM_STATIC size_t": ...
# faster, but works only if nbBits >= 1

# =====    Local Constants   =====
BIT_mask = [  # initializer list, now a list
    0, 1, 3, 7, 0xF, 0x1F,
    0x3F, 0x7F, 0xFF, 0x1FF, 0x3FF, 0x7FF,
    0xFFF, 0x1FFF, 0x3FFF, 0x7FFF, 0xFFFF, 0x1FFFF,
    0x3FFFF, 0x7FFFF, 0xFFFFF, 0x1FFFFF, 0x3FFFFF, 0x7FFFFF,
    0xFFFFFF, 0x1FFFFFF, 0x3FFFFFF, 0x7FFFFFF, 0xFFFFFFF, 0x1FFFFFFF,
    0x3FFFFFFF, 0x7FFFFFFF]; /* up to 31 bits */,
    BIT_MASK_SIZE = (len(BIT_mask) / len(BIT_mask[0]))

    # -
    # bitStream encoding
    # ! BIT_initCStream() :
    # `dstCapacity` must be > sizeof(size_t)
    # @return : 0 if success,
    # otherwise an error code (can be tested using ERR_isError())
    def BIT_initCStream(bitC, startPtr, dstCapacity) -> "MEM_STATIC size_t":
        bitC.bitContainer = 0
        bitC.bitPos = 0
        bitC.startPtr = startPtr
        bitC.ptr = bitC.startPtr
        bitC.endPtr = bitC.startPtr + dstCapacity - len(bitC.bitContainer)
        if dstCapacity <= len(bitC.bitContainer):
            return ERROR(dstSize_tooSmall)
        return 0

    def BIT_getLowerBits(bitContainer, nbBits) -> "FORCE_INLINE_TEMPLATE BitContainerType":
        # #if STATIC_BMI2 && !defined(ZSTD_NO_INTRINSICS)
        # #if (defined(__x86_64__) || defined(_M_X64)) && !defined(__ILP32__)
        return _bzhi_u64(bitContainer, nbBits)
        # #else
        DEBUG_STATIC_ASSERT(len(bitContainer) == len(U32))
        return _bzhi_u32(bitContainer, nbBits)
        # #endif
        # #else
        assert(nbBits < BIT_MASK_SIZE)
        return bitContainer & BIT_mask[nbBits]
        # #endif

    # ! BIT_addBits() :
    # can add up to 31 bits into `bitC`.
    # Note : does not check for register overflow !
    def BIT_addBits(bitC, value, nbBits) -> "MEM_STATIC void":
        DEBUG_STATIC_ASSERT(BIT_MASK_SIZE == 32)
        assert(nbBits < BIT_MASK_SIZE)
        assert(nbBits + bitC.bitPos < len(bitC.bitContainer) * 8)
        bitC.bitContainer |= BIT_getLowerBits(value, nbBits) << bitC.bitPos
        bitC.bitPos += nbBits

    # ! BIT_addBitsFast() :
    # works only if `value` is _clean_,
    # meaning all high bits above nbBits are 0
    def BIT_addBitsFast(bitC, value, nbBits) -> "MEM_STATIC void":
        assert((value>>nbBits) == 0)
        assert(nbBits + bitC.bitPos < len(bitC.bitContainer) * 8)
        bitC.bitContainer |= value << bitC.bitPos
        bitC.bitPos += nbBits

    # ! BIT_flushBitsFast() :
    # assumption : bitContainer has not overflowed
    # unsafe version; does not check buffer overflow
    def BIT_flushBitsFast(bitC) -> "MEM_STATIC void":
        size_t const nbBytes = bitC.bitPos >> 3
        assert(bitC.bitPos < len(bitC.bitContainer) * 8)
        assert(bitC.ptr <= bitC.endPtr)
        MEM_writeLEST(bitC.ptr, bitC.bitContainer)
        bitC.ptr += nbBytes
        bitC.bitPos &= 7
        bitC.bitContainer >>= nbBytes*8

    # ! BIT_flushBits() :
    # assumption : bitContainer has not overflowed
    # safe version; check for buffer overflow, and prevents it.
    # note : does not signal buffer overflow.
    # overflow will be revealed later on using BIT_closeCStream()
    def BIT_flushBits(bitC) -> "MEM_STATIC void":
        size_t const nbBytes = bitC.bitPos >> 3
        assert(bitC.bitPos < len(bitC.bitContainer) * 8)
        assert(bitC.ptr <= bitC.endPtr)
        MEM_writeLEST(bitC.ptr, bitC.bitContainer)
        bitC.ptr += nbBytes
        if bitC.ptr > bitC.endPtr:
            bitC.ptr = bitC.endPtr
        bitC.bitPos &= 7
        bitC.bitContainer >>= nbBytes*8

    # ! BIT_closeCStream() :
    # @return : size of CStream, in bytes,
    # or 0 if it could not fit into dstBuffer
    def BIT_closeCStream(bitC) -> "MEM_STATIC size_t":
        BIT_addBitsFast(bitC, 1, 1); /* endMark */
        BIT_flushBits(bitC)
        if bitC.ptr >= bitC.endPtr:
            return 0
            /* overflow detected */
        return (bitC.ptr - bitC.startPtr) + (bitC.bitPos > 0)


    # -
    # bitStream decoding
    # ! BIT_initDStream() :
    # Initialize a BIT_DStream_t.
    # `bitD` : a pointer to an already allocated BIT_DStream_t structure.
    # `srcSize` must be the *exact* size of the bitStream, in bytes.
    # @return : size of stream (== srcSize), or an errorCode if a problem is detected
    def BIT_initDStream(bitD, srcBuffer, srcSize) -> "MEM_STATIC size_t":
        if srcSize < 1:
            ZSTD_memset(bitD, 0, len(*bitD))
            return ERROR(srcSize_wrong)

        bitD.start = srcBuffer
        bitD.limitPtr = bitD.start + len(bitD.bitContainer)

        if srcSize >= len(bitD.bitContainer):
            { /* normal case */
        bitD.ptr = srcBuffer + srcSize - len(bitD.bitContainer)
        bitD.bitContainer = MEM_readLEST(bitD.ptr)
        { BYTE const lastByte = (srcBuffer)[srcSize-1]
        bitD.bitsConsumed = lastByte ? 8 - ZSTD_highbit32(lastByte) : 0; /* ensures bitsConsumed is always set */
        if lastByte == 0:
            return ERROR(GENERIC)
            /* endMark not present */ }
    else:
        bitD.ptr = bitD.start
        bitD.bitContainer = *(bitD.start)
        match srcSize:
            case 7:
                bitD.bitContainer += (((srcBuffer))[6]) << (len(bitD.bitContainer)*8 - 16)
            ZSTD_FALLTHROUGH

            case 6:
                bitD.bitContainer += (((srcBuffer))[5]) << (len(bitD.bitContainer)*8 - 24)
            ZSTD_FALLTHROUGH

            case 5:
                bitD.bitContainer += (((srcBuffer))[4]) << (len(bitD.bitContainer)*8 - 32)
            ZSTD_FALLTHROUGH

            case 4:
                bitD.bitContainer += (((srcBuffer))[3]) << 24
            ZSTD_FALLTHROUGH

            case 3:
                bitD.bitContainer += (((srcBuffer))[2]) << 16
            ZSTD_FALLTHROUGH

            case 2:
                bitD.bitContainer += (((srcBuffer))[1]) << 8
            ZSTD_FALLTHROUGH

            case _:
                break
        { BYTE const lastByte = (srcBuffer)[srcSize-1]
        bitD.bitsConsumed = lastByte ? 8 - ZSTD_highbit32(lastByte) : 0
        if lastByte == 0:
            return ERROR(corruption_detected)
            /* endMark not present */
    bitD.bitsConsumed += (len(bitD.bitContainer) - srcSize)*8,
    ]

return srcSize

def BIT_getUpperBits(bitContainer, start) -> "FORCE_INLINE_TEMPLATE BitContainerType":
    return bitContainer >> start

def BIT_getMiddleBits(bitContainer, start, nbBits) -> "FORCE_INLINE_TEMPLATE BitContainerType":
    U32 const regMask = len(bitContainer)*8 - 1
    # if start > regMask, bitstream is corrupted, and result is undefined
    assert(nbBits < BIT_MASK_SIZE)
    # x86 transform & ((1 << nbBits) - 1) to bzhi instruction, it is better
    # than accessing memory. When bmi2 instruction is not present, we consider
    # such cpus old (pre-Haswell, 2013) and their performance is not of that
    # importance.
    # #if defined(__x86_64__) || defined(_M_X64)
    return (bitContainer >> (start & regMask)) & ((((U64)1) << nbBits) - 1)
    # #else
    return (bitContainer >> (start & regMask)) & BIT_mask[nbBits]
    # #endif

# ! BIT_lookBits() :
# Provides next n bits from local register.
# local register is not modified.
# On 32-bits, maxNbBits==24.
# On 64-bits, maxNbBits==56.
# @return : value extracted
def BIT_lookBits(bitD, nbBits) -> "FORCE_INLINE_TEMPLATE BitContainerType":
    # arbitrate between double-shift and shift+mask
    # #if 1
    # if bitD->bitsConsumed + nbBits > sizeof(bitD->bitContainer)*8,
    # bitstream is likely corrupted, and result is undefined
    return BIT_getMiddleBits(bitD.bitContainer, (len(bitD.bitContainer)*8) - bitD.bitsConsumed - nbBits, nbBits)
    # #else
    # this code path is slower on my os-x laptop
    U32 const regMask = len(bitD.bitContainer)*8 - 1
    return ((bitD.bitContainer << (bitD.bitsConsumed & regMask)) >> 1) >> ((regMask-nbBits) & regMask)
    # #endif

# ! BIT_lookBitsFast() :
# unsafe version; only works if nbBits >= 1
def BIT_lookBitsFast(bitD, nbBits) -> "MEM_STATIC BitContainerType":
    U32 const regMask = len(bitD.bitContainer)*8 - 1
    assert(nbBits >= 1)
    return (bitD.bitContainer << (bitD.bitsConsumed & regMask)) >> (((regMask+1)-nbBits) & regMask)

def BIT_skipBits(bitD, nbBits) -> "FORCE_INLINE_TEMPLATE void":
    bitD.bitsConsumed += nbBits

# ! BIT_readBits() :
# Read (consume) next n bits from local register and update.
# Pay attention to not read more than nbBits contained into local register.
# @return : extracted value.
def BIT_readBits(bitD, nbBits) -> "FORCE_INLINE_TEMPLATE BitContainerType":
    BitContainerType const value = BIT_lookBits(bitD, nbBits)
    BIT_skipBits(bitD, nbBits)
    return value

# ! BIT_readBitsFast() :
# unsafe version; only works if nbBits >= 1
def BIT_readBitsFast(bitD, nbBits) -> "MEM_STATIC BitContainerType":
    BitContainerType const value = BIT_lookBitsFast(bitD, nbBits)
    assert(nbBits >= 1)
    BIT_skipBits(bitD, nbBits)
    return value

# ! BIT_reloadDStream_internal() :
# Simple variant of BIT_reloadDStream(), with two conditions:
# 1. bitstream is valid : bitsConsumed <= sizeof(bitD->bitContainer)*8
# 2. look window is valid after shifted down : bitD->ptr >= bitD->start
def BIT_reloadDStream_internal(bitD) -> "MEM_STATIC BIT_DStream_status":
    assert(bitD.bitsConsumed <= len(bitD.bitContainer)*8)
    bitD.ptr -= bitD.bitsConsumed >> 3
    assert(bitD.ptr >= bitD.start)
    bitD.bitsConsumed &= 7
    bitD.bitContainer = MEM_readLEST(bitD.ptr)
    return BIT_DStream_unfinished

# ! BIT_reloadDStreamFast() :
# Similar to BIT_reloadDStream(), but with two differences:
# 1. bitsConsumed <= sizeof(bitD->bitContainer)*8 must hold!
# 2. Returns BIT_DStream_overflow when bitD->ptr < bitD->limitPtr, at this
# point you must use BIT_reloadDStream() to reload.
def BIT_reloadDStreamFast(bitD) -> "MEM_STATIC BIT_DStream_status":
    if UNLIKELY(bitD.ptr < bitD.limitPtr):
        return BIT_DStream_overflow
    return BIT_reloadDStream_internal(bitD)

# ! BIT_reloadDStream() :
# Refill `bitD` from buffer previously set in BIT_initDStream() .
# This function is safe, it guarantees it will not never beyond src buffer.
# @return : status of `BIT_DStream_t` internal register.
# when status == BIT_DStream_unfinished, internal register is filled with at least 25 or 57 bits
def BIT_reloadDStream(bitD) -> "FORCE_INLINE_TEMPLATE BIT_DStream_status":
    # note : once in overflow mode, a bitstream remains in this mode until it's reset
    if UNLIKELY(bitD.bitsConsumed > (len(bitD.bitContainer)*8)):
        zeroFilled = 0
        bitD.ptr = (const char*)&zeroFilled; /* aliasing is allowed for char */
        # overflow detected, erroneous scenario or end of stream: no update
        return BIT_DStream_overflow

    assert(bitD.ptr >= bitD.start)

    if bitD.ptr >= bitD.limitPtr:
        return BIT_reloadDStream_internal(bitD)
    if bitD.ptr == bitD.start:
        # reached end of bitStream => no update
        if bitD.bitsConsumed < len(bitD.bitContainer)*8:
            return BIT_DStream_endOfBuffer
        return BIT_DStream_completed
    # start < ptr < limitPtr => cautious update
    { U32 nbBytes = bitD.bitsConsumed >> 3
    result = BIT_DStream_unfinished
    if nbBytes > (bitD.ptr - bitD.start):
        nbBytes = (bitD.ptr - bitD.start); /* ptr > start */
        result = BIT_DStream_endOfBuffer
    bitD.ptr -= nbBytes
    bitD.bitsConsumed -= nbBytes*8
    bitD.bitContainer = MEM_readLEST(bitD.ptr); /* reminder : srcSize > len(bitD.bitContainer), otherwise bitD.ptr == bitD.start */
    return result

# ! BIT_endOfDStream() :
# @return : 1 if DStream has _exactly_ reached its end (all bits consumed).
def BIT_endOfDStream(DStream) -> "MEM_STATIC unsigned":
    return ((DStream.ptr == DStream.start) and (DStream.bitsConsumed == len(DStream.bitContainer)*8))

# #endif /* BITSTREAM_H_MODULE */
