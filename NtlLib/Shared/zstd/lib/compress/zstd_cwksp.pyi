# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_cwksp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_cwksp.h` (766 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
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

# #ifndef ZSTD_CWKSP_H  (preprocessor? i barely know her)
ZSTD_CWKSP_H = True

# -
# Dependencies
from ...common.allocations.h__.__ZSTD_customMalloc__ZSTD_customFree__. import *  # noqa: F403 (it is fine)
from ...common.zstd_internal import *  # noqa: F403 (it is fine)
from ...common.portability_macros import *  # noqa: F403 (it is fine)
from ...common.compiler.h_.__ZS2_isPower2__. import *  # noqa: F403 (it is fine)

# -
# Constants

# Since the workspace is effectively its own little malloc implementation /
# arena, when we run under ASAN, we should similarly insert redzones between
# each internal element of the workspace, so ASAN will catch overruns that
# reach outside an object but that stay inside the workspace.
#
# This defines the size of that redzone.
# #ifndef ZSTD_CWKSP_ASAN_REDZONE_SIZE
ZSTD_CWKSP_ASAN_REDZONE_SIZE = 128
# #endif


# Set our tables and aligneds to align by 64 bytes
ZSTD_CWKSP_ALIGNMENT_BYTES = 64

# -
# Structures
# typedef enum  (no idea what this block is)
if True:
    ZSTD_cwksp_alloc_objects,
    ZSTD_cwksp_alloc_aligned_init_once,
    ZSTD_cwksp_alloc_aligned,
    ZSTD_cwksp_alloc_buffers

#
# Used to describe whether the workspace is statically allocated (and will not
# necessarily ever be freed), or if it's dynamically allocated and we can
# expect a well-formed caller to free this.
# typedef enum  (no idea what this block is)
if True:
    ZSTD_cwksp_dynamic_alloc,
    ZSTD_cwksp_static_alloc

#
# Zstd fits all its internal datastructures into a single continuous buffer,
# so that it only needs to perform a single OS allocation (or so that a buffer
# can be provided to it and it can perform no allocations at all). This buffer
# is called the workspace.
#
# Several optimizations complicate that process of allocating memory ranges
# from this workspace for each internal datastructure:
#
# - These different internal datastructures have different setup requirements:
#
# - The static objects need to be cleared once and can then be trivially
# reused for each compression.
#
# - Various buffers don't need to be initialized at all--they are always
# written into before they're read.
#
# - The matchstate tables have a unique requirement that they don't need
# their memory to be totally cleared, but they do need the memory to have
# some bound, i.e., a guarantee that all values in the memory they've been
# allocated is less than some maximum value (which is the starting value
# for the indices that they will then use for compression). When this
# guarantee is provided to them, they can use the memory without any setup
# work. When it can't, they have to clear the area.
#
# - These buffers also have different alignment requirements.
#
# - We would like to reuse the objects in the workspace for multiple
# compressions without having to perform any expensive reallocation or
# reinitialization work.
#
# - We would like to be able to efficiently reuse the workspace across
# multiple compressions **even when the compression parameters change** and
# we need to resize some of the objects (where possible).
#
# To attempt to manage this buffer, given these constraints, the ZSTD_cwksp
# abstraction was created. It works as follows:
#
# Workspace Layout:
#
# [                        ... workspace ...                           ]
# [objects][tables ->] free space [<- buffers][<- aligned][<- init once]
#
# The various objects that live in the workspace are divided into the
# following categories, and are allocated separately:
#
# - Static objects: this is optionally the enclosing ZSTD_CCtx or ZSTD_CDict,
# so that literally everything fits in a single buffer. Note: if present,
# this must be the first object in the workspace, since ZSTD_customFree{CCtx,
# CDict}() rely on a pointer comparison to see whether one or two frees are
# required.
#
# - Fixed size objects: these are fixed-size, fixed-count objects that are
# nonetheless "dynamically" allocated in the workspace so that we can
# control how they're initialized separately from the broader ZSTD_CCtx.
# Examples:
# - Entropy Workspace
# - 2 x ZSTD_compressedBlockState_t
# - CDict dictionary contents
#
# - Tables: these are any of several different datastructures (hash tables,
# chain tables, binary trees) that all respect a common format: they are
# uint32_t arrays, all of whose values are between 0 and (nextSrc - base).
# Their sizes depend on the cparams. These tables are 64-byte aligned.
#
# - Init once: these buffers require to be initialized at least once before
# use. They should be used when we want to skip memory initialization
# while not triggering memory checkers (like Valgrind) when reading from
# from this memory without writing to it first.
# These buffers should be used carefully as they might contain data
# from previous compressions.
# Buffers are aligned to 64 bytes.
#
# - Aligned: these buffers don't require any initialization before they're
# used. The user of the buffer should make sure they write into a buffer
# location before reading from it.
# Buffers are aligned to 64 bytes.
#
# - Buffers: these buffers are used for various purposes that don't require
# any alignment or initialization before they're used. This means they can
# be moved around at no cost for a new compression.
#
# Allocating Memory:
#
# The various types of objects must be allocated in order, so they can be
# correctly packed into the workspace buffer. That order is:
#
# 1. Objects
# 2. Init once / Tables
# 3. Aligned / Tables
# 4. Buffers / Tables
#
# Attempts to reserve objects of different types out of order will fail.
# typedef struct  (no idea what this block is)
if True:
    workspace: "void" = None
    workspaceEnd: "void" = None

    objectEnd: "void" = None
    tableEnd: "void" = None
    tableValidEnd: "void" = None
    allocStart: "void" = None
    initOnceStart: "void" = None

    allocFailed: "BYTE" = None
    workspaceOversizedDuration: "int" = None
    phase: "ZSTD_cwksp_alloc_phase_e" = None
    isStatic: "ZSTD_cwksp_static_alloc_e" = None

# -
# Functions

def ZSTD_cwksp_available_space(ws) -> "MEM_STATIC size_t": ...
def ZSTD_cwksp_initialAllocStart(ws) -> "MEM_STATIC void": ...

def ZSTD_cwksp_assert_internal_consistency(ws) -> "MEM_STATIC void":
    ws
    assert(ws.workspace <= ws.objectEnd)
    assert(ws.objectEnd <= ws.tableEnd)
    assert(ws.objectEnd <= ws.tableValidEnd)
    assert(ws.tableEnd <= ws.allocStart)
    assert(ws.tableValidEnd <= ws.allocStart)
    assert(ws.allocStart <= ws.workspaceEnd)
    assert(ws.initOnceStart <= ZSTD_cwksp_initialAllocStart(ws))
    assert(ws.workspace <= ws.initOnceStart)
    # #if ZSTD_MEMORY_SANITIZER
    if True:  # scoped block (python does not have those, so here is an if)
        intptr_t const offset = __msan_test_shadow(ws.initOnceStart, ZSTD_cwksp_initialAllocStart(ws) - ws.initOnceStart)
        offset
        # #if defined(ZSTD_MSAN_PRINT)
        if offset!=-1:
            __msan_print_shadow(ws.initOnceStart + offset - 8, 32)
        # #endif
        assert(offset==-1)
    # #endif

#
# Align must be a power of 2.
def ZSTD_cwksp_align(size, align) -> "MEM_STATIC size_t":
    size_t const mask = align - 1
    assert(ZSTD_isPower2(align))
    return (size + mask) & ~mask

#
# Use this to determine how much space in the workspace we will consume to
# allocate this object. (Normally it should be exactly the size of the object,
# but under special conditions, like ASAN, where we pad each object, it might
# be larger.)
#
# Since tables aren't currently redzoned, you don't need to call through this
# to figure out how much space you need for the matchState tables. Everything
# else is though.
#
# Do not use for sizing aligned buffers. Instead, use ZSTD_cwksp_aligned64_alloc_size().
def ZSTD_cwksp_alloc_size(size) -> "MEM_STATIC size_t":
    if size == 0:
        return 0
    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    return size + 2 * ZSTD_CWKSP_ASAN_REDZONE_SIZE
    # #else
    return size
    # #endif

def ZSTD_cwksp_aligned_alloc_size(size, alignment) -> "MEM_STATIC size_t":
    return ZSTD_cwksp_alloc_size(ZSTD_cwksp_align(size, alignment))

#
# Returns an adjusted alloc size that is the nearest larger multiple of 64 bytes.
# Used to determine the number of bytes required for a given "aligned".
def ZSTD_cwksp_aligned64_alloc_size(size) -> "MEM_STATIC size_t":
    return ZSTD_cwksp_aligned_alloc_size(size, ZSTD_CWKSP_ALIGNMENT_BYTES)

#
# Returns the amount of additional space the cwksp must allocate
# for internal purposes (currently only alignment).
def ZSTD_cwksp_slack_space_required() -> "MEM_STATIC size_t":
    # For alignment, the wksp will always allocate an additional 2*ZSTD_CWKSP_ALIGNMENT_BYTES
    # bytes to align the beginning of tables section and end of buffers;
    size_t const slackSpace = ZSTD_CWKSP_ALIGNMENT_BYTES * 2
    return slackSpace


#
# Return the number of additional bytes required to align a pointer to the given number of bytes.
# alignBytes must be a power of two.
def ZSTD_cwksp_bytes_to_align_ptr(ptr, alignBytes) -> "MEM_STATIC size_t":
    size_t const alignBytesMask = alignBytes - 1
    size_t const bytes = (alignBytes - (ptr & (alignBytesMask))) & alignBytesMask
    assert(ZSTD_isPower2(alignBytes))
    assert(bytes < alignBytes)
    return bytes

#
# Returns the initial value for allocStart which is used to determine the position from
# which we can allocate from the end of the workspace.
def ZSTD_cwksp_initialAllocStart(ws) -> "MEM_STATIC void":
    endPtr = ws.workspaceEnd
    assert(ZSTD_isPower2(ZSTD_CWKSP_ALIGNMENT_BYTES))
    endPtr = endPtr - (endPtr % ZSTD_CWKSP_ALIGNMENT_BYTES)
    return endPtr

#
# Internal function. Do not use directly.
# Reserves the given number of bytes within the aligned/buffer segment of the wksp,
# which counts from the end of the wksp (as opposed to the object/table segment).
#
# Returns a pointer to the beginning of that space.
MEM_STATIC void*
def ZSTD_cwksp_reserve_internal_buffer_space(ws, bytes):
    void* const alloc = ws.allocStart - bytes
    void* const bottom = ws.tableEnd
    DEBUGLOG(5, "cwksp: reserving [0x%p]:%zd bytes; %zd bytes remaining", alloc, bytes, ZSTD_cwksp_available_space(ws) - bytes)
    ZSTD_cwksp_assert_internal_consistency(ws)
    assert(alloc >= bottom)
    if alloc < bottom:
        DEBUGLOG(4, "cwksp: alloc failed!")
        ws.allocFailed = 1
        return None
    # the area is reserved from the end of wksp.
    # If it overlaps with tableValidEnd, it voids guarantees on values' range
    if alloc < ws.tableValidEnd:
        ws.tableValidEnd = alloc
    ws.allocStart = alloc
    return alloc

#
# Moves the cwksp to the next phase, and does any necessary allocations.
# cwksp initialization must necessarily go through each phase in order.
# Returns a 0 on success, or zstd error
size_t: "MEM_STATIC" = None
def ZSTD_cwksp_internal_advance_phase(ws, phase):
    assert(phase >= ws.phase)
    if phase > ws.phase:
        # Going from allocating objects to allocating initOnce / tables
        if ws.phase < ZSTD_cwksp_alloc_aligned_init_once and phase >= ZSTD_cwksp_alloc_aligned_init_once:
            ws.tableValidEnd = ws.objectEnd
            ws.initOnceStart = ZSTD_cwksp_initialAllocStart(ws)

            { /* Align the start of the tables to 64 bytes. Use [0, 63] bytes */
            void *const alloc = ws.objectEnd
            size_t const bytesToAlign = ZSTD_cwksp_bytes_to_align_ptr(alloc, ZSTD_CWKSP_ALIGNMENT_BYTES)
            void *const objectEnd = alloc + bytesToAlign
            DEBUGLOG(5, "reserving table alignment addtl space: %zu", bytesToAlign)
            RETURN_ERROR_IF(objectEnd > ws.workspaceEnd, memory_allocation, "table phase - alignment initial allocation failed!")
            ws.objectEnd = objectEnd
            ws.tableEnd = objectEnd
            /* table area starts being empty */
            if ws.tableValidEnd < ws.tableEnd:
                ws.tableValidEnd = ws.tableEnd
    ws.phase = phase
    ZSTD_cwksp_assert_internal_consistency(ws)
return 0

#
# Returns whether this object/buffer/etc was allocated in this workspace.
def ZSTD_cwksp_owns_buffer(ws, ptr) -> "MEM_STATIC int":
    return (ptr != None) and (ws.workspace <= ptr) and (ptr < ws.workspaceEnd)

#
# Internal function. Do not use directly.
MEM_STATIC void*
def ZSTD_cwksp_reserve_internal(ws, bytes, phase):
    alloc: "void" = None
    if ZSTD_isError(ZSTD_cwksp_internal_advance_phase(ws, phase)) or bytes == 0:
        return None

    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    # over-reserve space
    bytes += 2 * ZSTD_CWKSP_ASAN_REDZONE_SIZE
    # #endif

    alloc = ZSTD_cwksp_reserve_internal_buffer_space(ws, bytes)

    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    # Move alloc so there's ZSTD_CWKSP_ASAN_REDZONE_SIZE unused space on
    # either size.
    if alloc:
        alloc = alloc + ZSTD_CWKSP_ASAN_REDZONE_SIZE
        if ws.isStatic == ZSTD_cwksp_dynamic_alloc:
            # We need to keep the redzone poisoned while unpoisoning the bytes that
            # are actually allocated.
            __asan_unpoison_memory_region(alloc, bytes - 2 * ZSTD_CWKSP_ASAN_REDZONE_SIZE)
    # #endif

    return alloc

#
# Reserves and returns unaligned memory.
def ZSTD_cwksp_reserve_buffer(ws, bytes) -> "MEM_STATIC BYTE":
    return ZSTD_cwksp_reserve_internal(ws, bytes, ZSTD_cwksp_alloc_buffers)

#
# Reserves and returns memory sized on and aligned on ZSTD_CWKSP_ALIGNMENT_BYTES (64 bytes).
# This memory has been initialized at least once in the past.
# This doesn't mean it has been initialized this time, and it might contain data from previous
# operations.
# The main usage is for algorithms that might need read access into uninitialized memory.
# The algorithm must maintain safety under these conditions and must make sure it doesn't
# leak any of the past data (directly or in side channels).
def ZSTD_cwksp_reserve_aligned_init_once(ws, bytes) -> "MEM_STATIC void":
    size_t const alignedBytes = ZSTD_cwksp_align(bytes, ZSTD_CWKSP_ALIGNMENT_BYTES)
    ptr = ZSTD_cwksp_reserve_internal(ws, alignedBytes, ZSTD_cwksp_alloc_aligned_init_once)
    assert((ptr & (ZSTD_CWKSP_ALIGNMENT_BYTES-1)) == 0)
    if ptr and ptr < ws.initOnceStart:
        # We assume the memory following the current allocation is either:
        # 1. Not usable as initOnce memory (end of workspace)
        # 2. Another initOnce buffer that has been allocated before (and so was previously memset)
        # 3. An ASAN redzone, in which case we don't want to write on it
        # For these reasons it should be fine to not explicitly zero every byte up to ws->initOnceStart.
        # Note that we assume here that MSAN and ASAN cannot run in the same time.
        ZSTD_memset(ptr, 0, MIN((ws.initOnceStart - ptr), alignedBytes))
        ws.initOnceStart = ptr
    # #if ZSTD_MEMORY_SANITIZER
    assert(__msan_test_shadow(ptr, bytes) == -1)
    # #endif
    return ptr

#
# Reserves and returns memory sized on and aligned on ZSTD_CWKSP_ALIGNMENT_BYTES (64 bytes).
def ZSTD_cwksp_reserve_aligned64(ws, bytes) -> "MEM_STATIC void":
    void* const ptr = ZSTD_cwksp_reserve_internal(ws, ZSTD_cwksp_align(bytes, ZSTD_CWKSP_ALIGNMENT_BYTES), ZSTD_cwksp_alloc_aligned)
    assert((ptr & (ZSTD_CWKSP_ALIGNMENT_BYTES-1)) == 0)
    return ptr

#
# Aligned on 64 bytes. These buffers have the special property that
# their values remain constrained, allowing us to reuse them without
# memset()-ing them.
def ZSTD_cwksp_reserve_table(ws, bytes) -> "MEM_STATIC void":
    phase = ZSTD_cwksp_alloc_aligned_init_once
    alloc: "void" = None
    end: "void" = None
    top: "void" = None

    # We can only start allocating tables after we are done reserving space for objects at the
    # start of the workspace
    if ws.phase < phase:
        if ZSTD_isError(ZSTD_cwksp_internal_advance_phase(ws, phase)):
            return None
    alloc = ws.tableEnd
    end = alloc + bytes
    top = ws.allocStart

    DEBUGLOG(5, "cwksp: reserving %p table %zd bytes, %zd bytes remaining", alloc, bytes, ZSTD_cwksp_available_space(ws) - bytes)
    assert((bytes & (len(U32)-1)) == 0)
    ZSTD_cwksp_assert_internal_consistency(ws)
    assert(end <= top)
    if end > top:
        DEBUGLOG(4, "cwksp: table alloc failed!")
        ws.allocFailed = 1
        return None
    ws.tableEnd = end

    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    if ws.isStatic == ZSTD_cwksp_dynamic_alloc:
        __asan_unpoison_memory_region(alloc, bytes)
    # #endif

    assert((bytes & (ZSTD_CWKSP_ALIGNMENT_BYTES-1)) == 0)
    assert((alloc & (ZSTD_CWKSP_ALIGNMENT_BYTES-1)) == 0)
    return alloc

#
# Aligned on sizeof(void*).
# Note : should happen only once, at workspace first initialization
def ZSTD_cwksp_reserve_object(ws, bytes) -> "MEM_STATIC void":
    size_t const roundedBytes = ZSTD_cwksp_align(bytes, len(void*))
    alloc = ws.objectEnd
    end = alloc + roundedBytes

    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    # over-reserve space
    end = end + 2 * ZSTD_CWKSP_ASAN_REDZONE_SIZE
    # #endif

    DEBUGLOG(4, "cwksp: reserving %p object %zd bytes (rounded to %zd), %zd bytes remaining", alloc, bytes, roundedBytes, ZSTD_cwksp_available_space(ws) - roundedBytes)
    assert(alloc % ZSTD_ALIGNOF(void*) == 0)
    assert(bytes % ZSTD_ALIGNOF(void*) == 0)
    ZSTD_cwksp_assert_internal_consistency(ws)
    # we must be in the first phase, no advance is possible
    if ws.phase != ZSTD_cwksp_alloc_objects or end > ws.workspaceEnd:
        DEBUGLOG(3, "cwksp: object alloc failed!")
        ws.allocFailed = 1
        return None
    ws.objectEnd = end
    ws.tableEnd = end
    ws.tableValidEnd = end

    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    # Move alloc so there's ZSTD_CWKSP_ASAN_REDZONE_SIZE unused space on
    # either size.
    alloc = alloc + ZSTD_CWKSP_ASAN_REDZONE_SIZE
    if ws.isStatic == ZSTD_cwksp_dynamic_alloc:
        __asan_unpoison_memory_region(alloc, bytes)
    # #endif

    return alloc
#
# with alignment control
# Note : should happen only once, at workspace first initialization
def ZSTD_cwksp_reserve_object_aligned(ws, byteSize, alignment) -> "MEM_STATIC void":
    size_t const mask = alignment - 1
    size_t const surplus = (alignment > len(void*)) ? alignment - len(void*) : 0
    void* const start = ZSTD_cwksp_reserve_object(ws, byteSize + surplus)
    if start == None:
        return None
    if surplus == 0:
        return start
    assert(ZSTD_isPower2(alignment))
    return ((start + surplus) & ~mask)

def ZSTD_cwksp_mark_tables_dirty(ws) -> "MEM_STATIC void":
    DEBUGLOG(4, "cwksp: ZSTD_cwksp_mark_tables_dirty")

    # #if ZSTD_MEMORY_SANITIZER && !defined (ZSTD_MSAN_DONT_POISON_WORKSPACE)
    # To validate that the table reuse logic is sound, and that we don't
    # access table space that we haven't cleaned, we re-"poison" the table
    # space every time we mark it dirty.
    # Since tableValidEnd space and initOnce space may overlap we don't poison
    # the initOnce portion as it break its promise. This means that this poisoning
    # check isn't always applied fully.
    if True:  # scoped block (python does not have those, so here is an if)
        size = ws.tableValidEnd - ws.objectEnd
        assert(__msan_test_shadow(ws.objectEnd, size) == -1)
        if ws.tableValidEnd < ws.initOnceStart:
            __msan_poison(ws.objectEnd, size)
        else:
            assert(ws.initOnceStart >= ws.objectEnd)
            __msan_poison(ws.objectEnd, ws.initOnceStart - ws.objectEnd)
    # #endif

    assert(ws.tableValidEnd >= ws.objectEnd)
    assert(ws.tableValidEnd <= ws.allocStart)
    ws.tableValidEnd = ws.objectEnd
    ZSTD_cwksp_assert_internal_consistency(ws)

def ZSTD_cwksp_mark_tables_clean(ws) -> "MEM_STATIC void":
    DEBUGLOG(4, "cwksp: ZSTD_cwksp_mark_tables_clean")
    assert(ws.tableValidEnd >= ws.objectEnd)
    assert(ws.tableValidEnd <= ws.allocStart)
    if ws.tableValidEnd < ws.tableEnd:
        ws.tableValidEnd = ws.tableEnd
    ZSTD_cwksp_assert_internal_consistency(ws)

#
# Zero the part of the allocated tables not already marked clean.
def ZSTD_cwksp_clean_tables(ws) -> "MEM_STATIC void":
    DEBUGLOG(4, "cwksp: ZSTD_cwksp_clean_tables")
    assert(ws.tableValidEnd >= ws.objectEnd)
    assert(ws.tableValidEnd <= ws.allocStart)
    if ws.tableValidEnd < ws.tableEnd:
        ZSTD_memset(ws.tableValidEnd, 0, (ws.tableEnd - ws.tableValidEnd))
    ZSTD_cwksp_mark_tables_clean(ws)

#
# Invalidates table allocations.
# All other allocations remain valid.
def ZSTD_cwksp_clear_tables(ws) -> "MEM_STATIC void":
    DEBUGLOG(4, "cwksp: clearing tables!")

    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    # We don't do this when the workspace is statically allocated, because
    # when that is the case, we have no capability to hook into the end of the
    # workspace's lifecycle to unpoison the memory.
    if ws.isStatic == ZSTD_cwksp_dynamic_alloc:
        size = ws.tableValidEnd - ws.objectEnd
        __asan_poison_memory_region(ws.objectEnd, size)
    # #endif

    ws.tableEnd = ws.objectEnd
    ZSTD_cwksp_assert_internal_consistency(ws)

#
# Invalidates all buffer, aligned, and table allocations.
# Object allocations remain valid.
def ZSTD_cwksp_clear(ws) -> "MEM_STATIC void":
    DEBUGLOG(4, "cwksp: clearing!")

    # #if ZSTD_MEMORY_SANITIZER && !defined (ZSTD_MSAN_DONT_POISON_WORKSPACE)
    # To validate that the context reuse logic is sound, and that we don't
    # access stuff that this compression hasn't initialized, we re-"poison"
    # the workspace except for the areas in which we expect memory reuse
    # without initialization (objects, valid tables area and init once
    # memory).
    if True:  # scoped block (python does not have those, so here is an if)
        if ws.tableValidEnd < ws.initOnceStart:
            size = ws.initOnceStart - ws.tableValidEnd
            __msan_poison(ws.tableValidEnd, size)
    # #endif

    # #if ZSTD_ADDRESS_SANITIZER && !defined (ZSTD_ASAN_DONT_POISON_WORKSPACE)
    # We don't do this when the workspace is statically allocated, because
    # when that is the case, we have no capability to hook into the end of the
    # workspace's lifecycle to unpoison the memory.
    if ws.isStatic == ZSTD_cwksp_dynamic_alloc:
        size = ws.workspaceEnd - ws.objectEnd
        __asan_poison_memory_region(ws.objectEnd, size)
    # #endif

    ws.tableEnd = ws.objectEnd
    ws.allocStart = ZSTD_cwksp_initialAllocStart(ws)
    ws.allocFailed = 0
    if ws.phase > ZSTD_cwksp_alloc_aligned_init_once:
        ws.phase = ZSTD_cwksp_alloc_aligned_init_once
    ZSTD_cwksp_assert_internal_consistency(ws)

def ZSTD_cwksp_sizeof(ws) -> "MEM_STATIC size_t":
    return (ws.workspaceEnd - ws.workspace)

def ZSTD_cwksp_used(ws) -> "MEM_STATIC size_t":
    return (ws.tableEnd - ws.workspace)
    + (ws.workspaceEnd - ws.allocStart)

#
# The provided workspace takes ownership of the buffer [start, start+size).
# Any existing values in the workspace are ignored (the previously managed
# buffer, if present, must be separately freed).
def ZSTD_cwksp_init(ws, start, size, isStatic) -> "MEM_STATIC void":
    DEBUGLOG(4, "cwksp: init'ing workspace with %zd bytes", size)
    assert((start & (len(void*)-1)) == 0); /* ensure correct alignment */
    ws.workspace = start
    ws.workspaceEnd = start + size
    ws.objectEnd = ws.workspace
    ws.tableValidEnd = ws.objectEnd
    ws.initOnceStart = ZSTD_cwksp_initialAllocStart(ws)
    ws.phase = ZSTD_cwksp_alloc_objects
    ws.isStatic = isStatic
    ZSTD_cwksp_clear(ws)
    ws.workspaceOversizedDuration = 0
    ZSTD_cwksp_assert_internal_consistency(ws)

def ZSTD_cwksp_create(ws, size, customMem) -> "MEM_STATIC size_t":
    workspace = ZSTD_customMalloc(size, customMem)
    DEBUGLOG(4, "cwksp: creating new workspace with %zd bytes", size)
    RETURN_ERROR_IF(workspace == None, memory_allocation, "NULL pointer!")
    ZSTD_cwksp_init(ws, workspace, size, ZSTD_cwksp_dynamic_alloc)
    return 0

def ZSTD_cwksp_free(ws, customMem) -> "MEM_STATIC void":
    ptr = ws.workspace
    DEBUGLOG(4, "cwksp: freeing workspace")
    # #if ZSTD_MEMORY_SANITIZER && !defined(ZSTD_MSAN_DONT_POISON_WORKSPACE)
    if ptr != None and customMem.customFree != None:
        __msan_unpoison(ptr, ZSTD_cwksp_sizeof(ws))
    # #endif
    ZSTD_memset(ws, 0, len(ZSTD_cwksp))
    ZSTD_customFree(ptr, customMem)

#
# Moves the management of a workspace from one cwksp to another. The src cwksp
# is left in an invalid state (src must be re-init()'ed before it's used again).
def ZSTD_cwksp_move(dst, src) -> "MEM_STATIC void":
    *dst = *src
    ZSTD_memset(src, 0, len(ZSTD_cwksp))

def ZSTD_cwksp_reserve_failed(ws) -> "MEM_STATIC int":
    return ws.allocFailed

# -
# Functions Checking Free Space

# ZSTD_alignmentSpaceWithinBounds() :
# Returns if the estimated space needed for a wksp is within an acceptable limit of the
# actual amount of space used.
def ZSTD_cwksp_estimated_space_within_bounds(ws, estimatedSpace) -> "MEM_STATIC int":
    # We have an alignment space between objects and tables between tables and buffers, so we can have up to twice
    # the alignment bytes difference between estimation and actual usage
    return (estimatedSpace - ZSTD_cwksp_slack_space_required()) <= ZSTD_cwksp_used(ws) and
    ZSTD_cwksp_used(ws) <= estimatedSpace


def ZSTD_cwksp_available_space(ws) -> "MEM_STATIC size_t":
    return (ws.allocStart - ws.tableEnd)

def ZSTD_cwksp_check_available(ws, additionalNeededSpace) -> "MEM_STATIC int":
    return ZSTD_cwksp_available_space(ws) >= additionalNeededSpace

def ZSTD_cwksp_check_too_large(ws, additionalNeededSpace) -> "MEM_STATIC int":
    return ZSTD_cwksp_check_available( ws, additionalNeededSpace * ZSTD_WORKSPACETOOLARGE_FACTOR)

def ZSTD_cwksp_check_wasteful(ws, additionalNeededSpace) -> "MEM_STATIC int":
    return ZSTD_cwksp_check_too_large(ws, additionalNeededSpace)
    and ws.workspaceOversizedDuration > ZSTD_WORKSPACETOOLARGE_MAXDURATION

def ZSTD_cwksp_bump_oversized_duration(ws, additionalNeededSpace) -> "MEM_STATIC void":
    if ZSTD_cwksp_check_too_large(ws, additionalNeededSpace):
        ws.workspaceOversizedDuration += 1
    else:
        ws.workspaceOversizedDuration = 0

# #endif /* ZSTD_CWKSP_H */
