# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/p2heap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/p2heap.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# p2heap.h

# #ifndef P2HEAP_H  (preprocessor? i barely know her)
P2HEAP_H = True

DISABLERWHEAPx = True
HEAPCHECKSx = True
LOGGINGx = True

# RWPUBLIC

# #if (defined(RWDEBUG) && (defined(RWMEMDEBUG)))

# #if (!defined(DISABLERWHEAP))
DISABLERWHEAP = True
# #endif /* (!defined(DISABLERWHEAP)) */

# #endif /* (defined(RWDEBUG) && (defined(RWMEMDEBUG))) */

rxHeapFreeBlock = struct rxHeapFreeBlock
rxHeapSuperBlockDescriptor = struct rxHeapSuperBlockDescriptor
RxHeap = struct RxHeap
rxHeapBlockHeader = struct rxHeapBlockHeader

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rxHeapFreeBlock:
    self.size: "RwUInt32" = None
    self.ptr: "rxHeapBlockHeader" = None

@dataclass  # was a struct
class rxHeapSuperBlockDescriptor:
    self.start: "void" = None
    self.size: "RwUInt32" = None
    self.next: "rxHeapSuperBlockDescriptor" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwcoregeneric
# \struct RxHeap
# structure describing a pipeline execution heap
@dataclass  # was a struct
class RxHeap:
    self.superBlockSize: "RwUInt32" = None
    /**< Granularity of heap growth */
    self.head: "rxHeapSuperBlockDescriptor" = None
    /**< Internally used superblock pointer */
    # RWPUBLICEND
    # headBlock is used mainly for debugging.
    # RWPUBLIC
    self.headBlock: "rxHeapBlockHeader" = None
    /**< Internally used block pointer */
    self.freeBlocks: "rxHeapFreeBlock" = None
    /**< Internally used free blocks pointer */
    self.entriesAlloced: "RwUInt32" = None
    /**< Number of entries allocated */
    self.entriesUsed: "RwUInt32" = None
    /**< Number of entries used */
    self.dirty: "RwBool" = None
    /**< Internally used boolean, flags whether
    * the heap needs resetting or not. */

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rxHeapBlockHeader:
    # present in all blocks (used & unused)
    rxHeapBlockHeader *prev, *next
    self.size: "RwUInt32" = None
    rxHeapFreeBlock *freeEntry; /* (or null) */
    self.pad = [None] * 4  # was RwUInt32[4]
    /* alignment padding to 32 bytes */
# #endif /* (!defined(DOXYGEN)) */

# This wrapper cheaply early-outs when a heap doesn't *need* resetting
RxHeapReset = lambda heap: None
((False == (heap).dirty) ? (True) : (_rxHeapReset(heap)))

# #ifdef __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    extern RxHeap *RxHeapCreate(RwUInt32 size)
    extern void RxHeapDestroy(RxHeap * heap)
    extern RwBool _rxHeapReset(RxHeap * heap)
    extern void *RxHeapAlloc(RxHeap * heap, RwUInt32 size)
    extern void RxHeapFree(RxHeap * heap, void *block)
    extern void *RxHeapRealloc(RxHeap * heap, void *block, RwUInt32 newSize, RwBool allowCopy)

    # #ifdef __cplusplus
# #endif                          /* __cplusplus */

# #if (defined(DISABLERWHEAP))

rxHeapMallocTrace = struct rxHeapMallocTrace
@dataclass  # was a struct
class rxHeapMallocTrace:
    self.next: "rxHeapMallocTrace" = None
    self.block: "rxHeapBlockHeader" = None

# #endif                          /* (defined(DISABLERWHEAP)) */

# RWPUBLICEND

# #endif                          /* P2HEAP_H */
