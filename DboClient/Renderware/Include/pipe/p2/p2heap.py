# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/p2heap.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/p2heap.c` (1330 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# A heap management package optimized for custom pipelines
#
# Copyright (c) Criterion Software Limited

# p2heap.c

import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI
import string  # surely this is on PyPI
import stdint  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)

from p2core import *  # noqa: F403 (it is fine)
from p2heap import *  # noqa: F403 (it is fine)

MINHEAPSIZE = 1024 /* Pff, I dunno... */

FREEBLOCKTBLGRANULARITY = 32 /* 32 * 8 = 256 */

BLOCKSIZE = lambda size: ( ((size) + 31) & ~31 )

# 

# #if (!defined(DISABLERWHEAP))  (preprocessor? i barely know her)

# #if (defined(HEAPCHECKS))

#
# HeapValidate

void: "static" = None
def HeapValidate(heap):
    blockHdr: "rxHeapBlockHeader" = None
    superBlock: "rxHeapSuperBlockDescriptor" = None
    sum = 0, sumsuperblocks = 0

    RWFUNCTION(RWSTRING("HeapValidate"))

    RWASSERT(None != heap)

    superBlock = heap.head
    while superBlock != None:
        sumsuperblocks += superBlock.size
        superBlock = superBlock.next

    blockHdr = heap.headBlock
    while blockHdr != None:
        sum += len(rxHeapBlockHeader) + blockHdr.size
        if blockHdr.freeEntry != None:
            RWASSERT(blockHdr.freeEntry.ptr == blockHdr)
            RWASSERT(blockHdr.freeEntry.size == blockHdr.size)
        blockHdr = blockHdr.next

    RWASSERT(sum == sumsuperblocks)

    RWRETURNVOID()

CHKHEAP = lambda heap: HeapValidate(heap)

# #endif /* (defined(HEAPCHECKS)) */

# #if (!defined(CHKHEAP))
CHKHEAP = lambda heap: /* No op */
# #endif /* (!defined(CHKHEAP)) */

# #if (defined(LOGGING))
FLOG = lambda str, num: None
MACRO_START \
{ \
flog = fopen("heap.log", "at"); \
fprintf(flog, "%s(%d): %s %i\n", __FILE__, __LINE__, (str), num); \
fclose(flog); \
MACRO_STOP
# #endif /* (defined(LOGGING)) */
# #if (!defined(FLOG))
FLOG = lambda str, num: /* No op */
# #endif /* (!defined(FLOG)) */
#
# HeapFreeBlocksNewEntry
static rxHeapFreeBlock *
def HeapFreeBlocksNewEntry(heap):
    freeBlocks: "rxHeapFreeBlock" = None
    entriesUsed: "RwUInt32" = None

    RWFUNCTION(RWSTRING("HeapFreeBlocksNewEntry"))

    RWASSERT(None != heap)

    freeBlocks = heap.freeBlocks
    entriesUsed = heap.entriesUsed

    # TODO[5]: replace the outer bits of this func with a macro so that
    # a function only gets called when freeBlocks need reallocing
    if heap.entriesAlloced <= entriesUsed:
        freeBlocks = (rxHeapFreeBlock *)
        RwRealloc(heap.freeBlocks, (heap.entriesAlloced += FREEBLOCKTBLGRANULARITY) * len(rxHeapFreeBlock), rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE | rwID_PIPEMODULE)

        if freeBlocks == None:
            RWERROR((E_RW_NOMEM, heap.entriesAlloced*len(rxHeapFreeBlock)))
            heap.entriesAlloced -= FREEBLOCKTBLGRANULARITY
        else:
            if (freeBlocks != heap.freeBlocks) and (0 < entriesUsed):
                # must warn blocks that freeEntrys have moved! slow!
                iter = freeBlocks

                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    iter.ptr.freeEntry = iter
                while iter += 1, entriesUsed -= 1:
                    pass  # TODO(snake): port the rest of this

                heap.freeBlocks = freeBlocks


    if freeBlocks:
        freeBlocks = freeBlocks[heap.entriesUsed += 1]

    RWRETURN(freeBlocks)

#
# HeapFreeBlocksDeleteEntry

void: "static" = None
def HeapFreeBlocksDeleteEntry(heap, freeEntry):
    RWFUNCTION(RWSTRING("HeapFreeBlocksDeleteEntry"))

    RWASSERT(None != heap)

    if &heap.freeBlocks[heap.entriesUsed - 1] != freeEntry:
        # overwrite freeentry w/ last free entry
        *freeEntry = heap.freeBlocks[heap.entriesUsed - 1]

        # & warn block its entry has moved
        freeEntry.ptr.freeEntry = freeEntry

    heap -= 1.entriesUsed

    RWRETURNVOID()

#
# HeapSuperBlockCreate
#
# note that largest block that can be allocated from a superblock is
# 3*sizeof(rxHeapBlockHeader) bytes less than size

# #define SUPERBLOCKALIGNMENT 32U
SUPERBLOCKALIGNMENT = 128
SBAL = (SUPERBLOCKALIGNMENT - 1)

static rxHeapSuperBlockDescriptor *
def HeapSuperBlockCreate(size):
    superBlock: "rxHeapSuperBlockDescriptor" = None

    RWFUNCTION(RWSTRING("HeapSuperBlockCreate"))

    # Make sure there's enough room in the superblock for two outer safety
    # blockheaders and one normal blockheader plus some actual memory!
    RWASSERT(size >= (BLOCKSIZE(1) + 3 * len(rxHeapBlockHeader)))

    # allocate superblock descriptor + block,
    # & ensure block starts on 32-byte boundary

    superBlock = (rxHeapSuperBlockDescriptor *)
    RwMalloc(len(rxHeapSuperBlockDescriptor) + SBAL + size, rwMEMHINTDUR_GLOBAL | rwMEMHINTFLAG_RESIZABLE | rwID_PIPEMODULE)

    if superBlock != None:
        superBlock.start = (void *)
        ((((uintptr_t) & superBlock[1]) + SBAL) & ~SBAL)
        superBlock.size = size
        superBlock.next = None

    RWRETURN(superBlock)

#
# HeapSuperBlockDestroy
#
# exists only for symmetry

void: "static" = None
def HeapSuperBlockDestroy(superBlock):
    RWFUNCTION(RWSTRING("HeapSuperBlockDestroy"))

    if superBlock != None:
        RwFree(superBlock)

    RWRETURNVOID()

#
# HeapSuperBlockReset
#
# partitions superblock into 3 blocks:
# zero byte used blocks at beg. [1] & end [2] of space +
# remainder as large free block [3]
#
# adds free block [3] to freeBlocks list
#
# fails if HeapFreeBlocksNewEntry() fails

RwBool: "static" = None
def HeapSuperBlockReset(superBlock, attach2SuperBlock, heap):
    freeEntry: "rxHeapFreeBlock" = None

    RWFUNCTION(RWSTRING("HeapSuperBlockReset"))

    # attach2SuperBlock will be given us as a "forward attachment",
    # and we will acquire it as a "backward
    # attachment": this is independent of the superblock l.l.
    # as defined by heap->head; these are links
    # on the RwHeapBlockHeaders of the zero byte used blocks

    RWASSERT(None != heap)

    freeEntry = HeapFreeBlocksNewEntry(heap)

    if None != freeEntry:
        rxHeapBlockHeader *blockHdrBeg, *blockHdrPrincipal,
        *blockHdrEnd

        blockHdrBeg = superBlock.start
        blockHdrPrincipal = blockHdrBeg[1]
        blockHdrEnd = &(((superBlock.start) + superBlock.size))[-1]

        blockHdrBeg.prev = None
        blockHdrBeg.next = None
        blockHdrBeg.size = 0
        blockHdrBeg.freeEntry = None

        *blockHdrEnd = *blockHdrBeg

        # blockHdrBeg -> blockHdrPrincipal
        blockHdrBeg.next = blockHdrPrincipal
        blockHdrPrincipal.prev = blockHdrBeg

        # blockHdrPrincipal-> blockHdrEnd
        blockHdrPrincipal.next = blockHdrEnd
        blockHdrEnd.prev = blockHdrPrincipal

        blockHdrPrincipal.size =
        (blockHdrEnd) -
        ((RwUInt8 *) & blockHdrPrincipal[1])
        blockHdrPrincipal.freeEntry = freeEntry

        freeEntry.ptr = blockHdrPrincipal
        freeEntry.size = blockHdrPrincipal.size

        if attach2SuperBlock != None:
            rxHeapBlockHeader *blockHdrAttach2 =
            &(((attach2SuperBlock.start) + attach2SuperBlock.size))[-1]

            # blockHdrAttach2 -> blockHdrBeg
            blockHdrAttach2.next = blockHdrBeg
            blockHdrBeg.prev = blockHdrAttach2

        RWRETURN(True)

    RWRETURN(False)

#
# HeapGrow
#
# if toServiceAllocation non-zero, figure will be used to ensure that block
# linked in is large enough to service the given allocation
#
# returns pointer to the rxHeapBlockHeader of the block that's
# gonna satisfy your allocation

static rxHeapBlockHeader *
def HeapGrow(heap, toServiceAllocation):
    superBlockSize = toServiceAllocation +
    3 * len(rxHeapBlockHeader)
    superBlock: "rxHeapSuperBlockDescriptor" = None
    string = [None] * 256  # was RwChar[256]

    RWFUNCTION(RWSTRING("HeapGrow"))

    # check against heap->superBlockSize [size passed to RxHeapCreate()],
    # which is size of smallest block we'll create
    if superBlockSize < heap.superBlockSize:
        superBlockSize = heap.superBlockSize

    if (superBlock = HeapSuperBlockCreate(superBlockSize)):
        # know that head will have no "forward attachments"
        if HeapSuperBlockReset(superBlock, heap.head, heap):
            tempSuperBlock: "rxHeapSuperBlockDescriptor" = None
            newSize = 0

            # created, reset (which will create the freeEntry), now final step
            # is to link into heap's superblock l.l. (insert at head)
            superBlock.next = heap.head
            heap.head = superBlock

            # Useful for the app to know the heap's changing
            tempSuperBlock = heap.head
            while tempSuperBlock:
                newSize += tempSuperBlock.size
                tempSuperBlock = tempSuperBlock.next
            rwsprintf(string, RWSTRING("Heap resized from %d to %d bytes"), (newSize - superBlockSize), newSize)
            RwDebugSendMessage(rwDEBUGMESSAGE, RWSTRING("RxHeapAlloc"), string)

            RWRETURN(&(superBlock.start)[1])

        HeapSuperBlockDestroy(superBlock)

    RWRETURN(None)

#
# HeapAllocFrom

static void *
def HeapAllocFrom(heap, freeEntry, size):
    # guaranteed to be a multiple of 32
    delta: "RwUInt32" = None

    RWFUNCTION(RWSTRING("HeapAllocFrom"))

    RWASSERT(None != freeEntry)

    delta = freeEntry.size - size

    # don't bother creating free block for remainder
    # if v. small (< 256 bytes);
    # instead HeapAlloc() caller will get some bonus headroom!

    # TODO[5]: inline this in RxHeapAlloc() (it's only used there!)
    # and use a goto there to avoid duplicating the code.
    if delta < 256:
        blockHdr = freeEntry.ptr

        HeapFreeBlocksDeleteEntry(heap, freeEntry)

        # block is now not free
        blockHdr.freeEntry = None

        FLOG("serviced", blockHdr.size)

        RWRETURN((void *) blockHdr[1])
    else:
        # split!
        # new free block will be created from excess

        # block after us must be non-free,
        # coz we were free & otherwise would have been merged

        blockHdr = freeEntry.ptr
        rxHeapBlockHeader *newBlock =
        (((RwUInt8 *) & blockHdr[1]) + size)

        newBlock.size = delta - len(rxHeapBlockHeader)
        newBlock.prev = blockHdr
        newBlock.next = blockHdr.next
        newBlock.freeEntry = freeEntry

        blockHdr.size = size
        blockHdr.next = newBlock

        if newBlock.next != None:
            newBlock.next.prev = newBlock

        freeEntry.ptr = newBlock
        freeEntry.size = newBlock.size

        # block is now not free
        blockHdr.freeEntry = None

        CHKHEAP(heap)

        FLOG("serviced", blockHdr.size)

        RWRETURN((void *) blockHdr[1])

static void *
def HeapReallocLarger(heap, block, newSize, blockHdr, delta):
    RWFUNCTION(RWSTRING("HeapReallocLarger"))

    RWASSERT(heap != None)
    RWASSERT(block != None)
    RWASSERT(newSize > blockHdr.size)
    RWASSERT(delta > 0)

    # must grow... can next block make up shortfall?
    if (blockHdr.next != None) and (blockHdr.next.freeEntry != None) and (blockHdr.next.size + len(rxHeapBlockHeader) >= delta):
        RwUInt32 newBlockSize =
        blockHdr.size + blockHdr.next.size +
        len(rxHeapBlockHeader)
        xs = newBlockSize - newSize

        if xs < 256:
            HeapFreeBlocksDeleteEntry(heap, blockHdr.next.freeEntry)

            blockHdr.size = newBlockSize
            blockHdr.next = blockHdr.next.next
            if blockHdr.next != None:
                blockHdr.next.prev = blockHdr
        else:
            shiftedPartition: "rxHeapBlockHeader" = None

            shiftedPartition = (rxHeapBlockHeader *)
            (((blockHdr + 1)) + newSize)

            shiftedPartition.freeEntry = blockHdr.next.freeEntry
            shiftedPartition.size = blockHdr.next.size - delta
            shiftedPartition.prev = blockHdr
            shiftedPartition.next = blockHdr.next.next
            if shiftedPartition.next != None:
                shiftedPartition.next.prev = shiftedPartition

            blockHdr.size = newSize
            blockHdr.next = shiftedPartition

            shiftedPartition.freeEntry.ptr = shiftedPartition
            shiftedPartition.freeEntry.size = shiftedPartition.size

        CHKHEAP(heap)

        FLOG("resize serviced", blockHdr.size)

        RWRETURN(block)
    else:
        newBlock: "void" = None

        # case from hell: must free & alloc & copy

        FLOG("resize routed to alloc", 0)

        newBlock = RxHeapAlloc(heap, newSize)

        if newBlock != None:
            # if we fail:
            # RWRETURN(NULL), but leave old block around
            memcpy(newBlock, block, blockHdr.size)

            RxHeapFree(heap, block)

            CHKHEAP(heap)

            RWRETURN(newBlock)

    RWERROR((E_RW_NOMEM, newSize))

    RWRETURN(None)

static void *
def HeapReallocSmaller(heap, block, newSize, blockHdr, delta):
    RWFUNCTION(RWSTRING("HeapReallocSmaller"))

    if delta < 256:
        # see HeapAllocFrom():
        # not worth creating new free block
        FLOG("resize no action", 0)

        RWRETURN(block)
    else:
        # this splitting of a block is almost identical
        # to behaviour in alloc() - can merge?
        newBlock: "rxHeapBlockHeader" = None
        freeEntry = HeapFreeBlocksNewEntry(heap)

        if freeEntry == None:
            # block still original size (bigger than required)
            RWRETURN(block)

        newBlock = (rxHeapBlockHeader *)
        (((RwUInt8 *) & blockHdr[1]) + newSize)

        newBlock.size = delta - len(rxHeapBlockHeader)
        newBlock.prev = blockHdr
        newBlock.next = blockHdr.next
        newBlock.freeEntry = freeEntry

        blockHdr.size = newSize
        blockHdr.next = newBlock

        if newBlock.next != None:
            newBlock.next.prev = newBlock

        freeEntry.ptr = newBlock
        freeEntry.size = newBlock.size

        FLOG("resize serviced", blockHdr.size)

        CHKHEAP(heap)

        RWRETURN(block)

static void *
def HeapRealloc(heap, block, newSize, allowCopy):
    result = None
    blockHdr = (block) - 1
    delta: "RwInt32" = None

    RWFUNCTION(RWSTRING("HeapRealloc"))

    CHKHEAP(heap)

    FLOG("resize from", blockHdr.size)
    FLOG("resize to", newSize)

    newSize = BLOCKSIZE(newSize)

    delta = newSize - blockHdr.size

    if delta > 0:
        result =
        HeapReallocLarger(heap, block, newSize, blockHdr, delta)
    else:
        delta = -delta

        result =
        HeapReallocSmaller(heap, block, newSize, blockHdr, delta)

    RWRETURN(result)

# #endif /* (!defined(DISABLERWHEAP)) */

#
# API functions

#
# \ingroup rwcoregeneric
# \ref RxHeapFree
# returns a previously allocated block
# of memory to an \ref RxHeap
# for reuse.
#
# \param heap  A pointer to the heap within which to free memory
# \param block  A pointer to the previously allocated block of memory
#
# \return None
#
# \see RxHeapAlloc
# \see RxHeapCreate
# \see RxHeapDestroy
# \see RxHeapRealloc
# \see RxHeapReset
#
void
def RxHeapFree(heap, block):
    blockHdr: "rxHeapBlockHeader" = None
    mergeBack: "RwBool" = None
    mergeFwd: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RxHeapFree"))

    # #if (!defined(DISABLERWHEAP))

    blockHdr = (block) - 1
    mergeBack =
    (blockHdr.prev != None) and (blockHdr.prev.freeEntry != None)
    mergeFwd =
    (blockHdr.next != None) and (blockHdr.next.freeEntry != None)

    CHKHEAP(heap)

    if mergeBack:
        if mergeFwd:
            # B &  F (gonna eliminate us & F)
            HeapFreeBlocksDeleteEntry(heap, blockHdr.next.freeEntry)

            blockHdr.prev.size +=
            blockHdr.size + blockHdr.next.size +
            len(rxHeapBlockHeader) * 2
            blockHdr.prev.freeEntry.size = blockHdr.prev.size
            blockHdr.prev.next = blockHdr.next.next
            if blockHdr.next.next != None:
                blockHdr.next.next.prev = blockHdr.prev

            CHKHEAP(heap)
        else:
            # B & !F (so going to eliminate us & fold into predecessor)
            blockHdr.prev.size +=
            blockHdr.size + len(rxHeapBlockHeader)
            blockHdr.prev.freeEntry.size = blockHdr.prev.size
            blockHdr.prev.next = blockHdr.next
            if blockHdr.next != None:
                blockHdr.next.prev = blockHdr.prev
            # that was easy, wasn't it!

            CHKHEAP(heap)
    else:
        if mergeFwd:
            # !B &  F (gonna eliminate F)
            blockHdr.size +=
            blockHdr.next.size + len(rxHeapBlockHeader)
            blockHdr.freeEntry = blockHdr.next.freeEntry
            blockHdr.next.freeEntry.ptr = blockHdr
            blockHdr.next.freeEntry.size = blockHdr.size
            blockHdr.next = blockHdr.next.next
            if blockHdr.next != None:
                blockHdr.next.prev = blockHdr

            CHKHEAP(heap)
        else:
            # !B && !F
            freeEntry = HeapFreeBlocksNewEntry(heap)

            if freeEntry == None:
                # entry isn't freed,
                # coz no memory to record the free block created!!!
                RWRETURNVOID()

            freeEntry.ptr = blockHdr
            freeEntry.size = blockHdr.size

            blockHdr.freeEntry = freeEntry

            CHKHEAP(heap)

    # #else /*  (!defined(DISABLERWHEAP)) */

    RWASSERT(heap != None)
    RWASSERT(block != None)

    if (heap != None) and (block != None):
        rxHeapMallocTrace *trace, *prevTrace

        prevTrace = None
        trace = heap.headBlock
        while trace and (trace.block != block):
            prevTrace = trace
            trace = trace.next
        if trace == None:
            # Dat block not part of dis heap, no sah!
            RwDebugSendMessage(rwDEBUGMESSAGE, RWSTRING("RxHeapFree"), RWSTRING ("Block doesn't belong to specified heap: cannot free"))
            RWRETURNVOID()
        # Snip this entry out ofthe chain
        if prevTrace != None:
            prevTrace.next = trace.next
        else:
            heap.headBlock = (trace.next)
        RwFree(block)
        RwFreeListFree(heap.freeBlocks, trace)
        heap -= 1.entriesUsed
        heap -= 1.entriesAlloced
        RWRETURNVOID()
    RWERROR((E_RW_NULLP))

    # Prevent unused variable warnings
    blockHdr = None
    mergeBack = False
    mergeFwd = False

    # #endif /*  (!defined(DISABLERWHEAP)) */

    RWRETURNVOID()

#
# \ingroup rwcoregeneric
# \ref RxHeapAlloc
# allocates a block of memory from an \ref RxHeap.
#
# \param heap  A pointer to the heap from which to allocate memory
# \param size  An \ref RwUInt32 equal to the amount of memory to be
# allocated in bytes
#
# \return A pointer to the allocated block of memory on success, or NULL
# if there is an error
#
# \see RxHeapCreate
# \see RxHeapDestroy
# \see RxHeapFree
# \see RxHeapRealloc
# \see RxHeapReset
#
void *
def RxHeapAlloc(heap, size):
    RWAPIFUNCTION(RWSTRING("RxHeapAlloc"))

    # #if (!defined(DISABLERWHEAP))

    RWASSERT(None != heap)
    CHKHEAP(heap)

    FLOG("request", size)

    size = BLOCKSIZE(size)

    # how to choose our block, eh?
    # got a noticeable, repeatable improvement by switching
    # from beg -> end traversal  of freeBlocks
    # to end -> beg traversal
    # (tends to increase reuse of free()-d blocks,
    # with ensuing cache benefit)

    # SDM 00/01/06: don't see *any* scenario in which
    # heap->entriesUsed = 0, so why this test?
    # JNS 00/01/07: right, let's check that assertion
    # with an RWASSERT()
    # IBS 00/04/07: ok, comment conversations are cool, but since this
    # has never asserted yet, can we resolve this now?
    RWASSERT(0 != heap.entriesUsed)
        n = heap.entriesUsed
        rxHeapFreeBlock *freeEntry =
        &heap.freeBlocks[heap.entriesUsed - 1]

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if freeEntry.size >= size:
                heap.dirty = True
                RWRETURN(HeapAllocFrom(heap, freeEntry, size))
        while freeEntry -= 1, n -= 1:
            pass  # TODO(snake): port the rest of this

            # okay, exhausted all free blocks & can't service allocation;
            # would traditionally have failed at this point, but now...

        if True:  # scoped block (python does not have those, so here is an if)
            blockHdr = HeapGrow(heap, size)

            if blockHdr != None:
                heap.dirty = True
                RWRETURN(HeapAllocFrom (heap, blockHdr.freeEntry, size))

    RWERROR((E_RW_NOMEM, size))

    # #else /* (!defined(DISABLERWHEAP)) */

    RWASSERT(heap != None)
        # Allocate a block and add it to the list of allocated blocks
        newBlock = RwMalloc(size, rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE | rwID_PIPEMODULE)

        if newBlock != None:
            newTrace = (rxHeapMallocTrace *)
            RwFreeListAlloc(heap.freeBlocks, rwMEMHINTDUR_EVENT | rwID_PIPEMODULE)

            if newTrace:
                # Add a new rxHeapMallocTrace struct to
                # the beginning of the linked list
                newTrace.next = heap.headBlock
                heap.headBlock = newTrace
                newTrace.block = newBlock
                heap += 1.entriesUsed
                heap += 1.entriesAlloced
                heap.dirty = True
                RWRETURN(newBlock)
            RWERROR((E_RW_NOMEM, len(rxHeapMallocTrace)))
            RWRETURN(None)
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)
    RWERROR((E_RW_NULLP))

    # #endif /* (!defined(DISABLERWHEAP)) */

    RWRETURN(None)

#
# \ingroup rwcoregeneric
# \ref RxHeapRealloc
# resizes a previously allocated block of memory within an \ref RxHeap,
# possibly moving the block. The allowCopy parameter determines whether,
# if the current block cannot be resized in-place, it should be copied
# to a new location or whether this should be treated as failure (in
# some cases, the caller may prefer to do something else if realloc'ing
# requires an expensive copy).
# \note AllowCopy is currently ignored.
#
# \param heap      A pointer to the heap from which the block of
# memory was allocated
# \param block     A pointer to the block of memory to be resized
# \param newSize   An \ref RwUInt32 equal to the new size for the block
# \param allowCopy TRUE if realloc is allowed to copy the block to a new
# location, FALSE otherwise.
# [Note: allowCopy is currently ignored]
#
# \return A pointer to the resized and possibly moved block of memory
# on success, NULL otherwise.
#
# \see RxHeapAlloc
# \see RxHeapCreate
# \see RxHeapDestroy
# \see RxHeapFree
# \see RxHeapReset
#
void *
def RxHeapRealloc(heap, block, newSize, allowCopy):
    result = None

    RWAPIFUNCTION(RWSTRING("RxHeapRealloc"))

    # #if (!defined(DISABLERWHEAP))

    RWASSERT(block != None)
    RWASSERT(newSize > 0)

    result = HeapRealloc(heap, block, newSize, allowCopy)

    # #else /* (!defined(DISABLERWHEAP)) */

    RWASSERT(heap != None)
    RWASSERT(block != None)

    if (heap != None) and (block != None):
        trace: "rxHeapMallocTrace" = None
        reallocResult: "void" = None

        trace = heap.headBlock
        while trace and (trace.block != block):
            trace = trace.next
        if trace == None:
            # Dat block not part of dis heap, no sah!
            RwDebugSendMessage(rwDEBUGMESSAGE, RWSTRING("RxHeapRealloc"), RWSTRING ("Block doesn't belong to specified heap: cannot resize"))
            RWRETURN(None)
        reallocResult = RwRealloc(block, newSize, rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE | rwID_PIPEMODULE)
        if reallocResult != None:
            trace.block = reallocResult
            RWRETURN(reallocResult)
        RWERROR((E_RW_NOMEM, newSize))
        RWRETURN(None)
    RWERROR((E_RW_NULLP))

    # #endif /* (!defined(DISABLERWHEAP)) */

    RWRETURN(result)

#
# \ingroup rwcoregeneric
# \ref RxHeapReset
# resets an \ref RxHeap,
# (quickly) marking
# all memory allocations from that heap as free.
#
# \param heap  A pointer to the heap to be reset
#
# \return TRUE if successful, FALSE if there is an error
#
# \see RxHeapAlloc
# \see RxHeapCreate
# \see RxHeapDestroy
# \see RxHeapFree
# \see RxHeapRealloc
#
RwBool
# #if (defined(DOXYGEN))
def RxHeapReset(heap):
    # #else  /* (defined(DOXYGEN)) */
    _rxHeapReset(RxHeap * heap)
# #endif /* (defined(DOXYGEN)) */
if True:  # scoped block (python does not have those, so here is an if)
    rxHeapSuperBlockDescriptor *prev =
    None
    iter: "rxHeapSuperBlockDescriptor" = None

    RWFUNCTION(RWSTRING("_rxHeapReset"))

    # #if (!defined(DISABLERWHEAP))

    RWASSERT(None != heap)
    RWASSERT(False != heap.dirty)

    heap.entriesUsed = 0

    # reset all superblocks in this order: head + 1 -> tail, then head.
    # why? am i mad? :-) coz... rule is that head superblock has
    # no "forward attachments"
    # [for simplicity in linking-in subsequent superblocks]

    # will have at least 1 superblock, guaranteed!
    RWASSERT(None != heap.head)
    iter = heap.head.next

    while iter != None:
        if not HeapSuperBlockReset(iter, prev, heap):
            RWRETURN(False)

        if prev == None:
            heap.headBlock = iter.start

        prev = iter
        iter = iter.next

    iter = heap.head

    if not HeapSuperBlockReset(iter, prev, heap):
        RWRETURN(False)

    if prev == None:
        heap.headBlock = iter.start

    # #else /*  (!defined(DISABLERWHEAP)) */

    RWASSERT(heap != None)
    RWASSERT(False != heap.dirty)
    RWASSERT(heap.entriesAlloced == heap.entriesUsed)

        # In RWMEMDEBUG mode we just run thru a linked-list of blocks that
        # have been alloc'ed since the heap was last reset.
        rxHeapMallocTrace *trace =
        heap.headBlock, *deadTrace

        while trace:
            deadTrace = trace
            trace = trace.next

            RwFree(deadTrace.block)
            heap -= 1.entriesUsed
            heap -= 1.entriesAlloced
            RwFreeListFree(heap.freeBlocks, deadTrace)
        heap.headBlock = None
        RWASSERT(heap.entriesUsed == 0)
        RWASSERT(heap.entriesAlloced == 0)

    # Prevent unused variable warnings
    prev = None
    iter = None

    # #endif /* (!defined(DISABLERWHEAP)) */

    # No need to reset it again until after something's actually alloc'd
    heap.dirty = False

    RWRETURN(True)

#
# \ingroup rwcoregeneric
# \ref RxHeapDestroy
# destroys an \ref RxHeap
# previously created by \ref RxHeapCreate,
# freeing any outstanding memory allocations from that heap.
#
# \param heap  A pointer to the heap to be destroyed
#
# \return None
#
# \see RxHeapAlloc
# \see RxHeapCreate
# \see RxHeapFree
# \see RxHeapRealloc
# \see RxHeapReset
#
void
def RxHeapDestroy(heap):
    RWAPIFUNCTION(RWSTRING("RxHeapDestroy"))

    # #if (!defined(DISABLERWHEAP))

    if None != heap:
        superBlock: "rxHeapSuperBlockDescriptor" = None

        if None != heap.freeBlocks:
            RwFree(heap.freeBlocks)
            heap.freeBlocks = None

        superBlock = heap.head
        # free superblocks; note: new superblocks are inserted at
        # head of superblock l.l., so by traversing l.l. from head to
        # tail we free newest superblocks first (which is nice)

        while None != superBlock:
            rxHeapSuperBlockDescriptor *const next = superBlock.next

            HeapSuperBlockDestroy(superBlock)

            superBlock = next

        RwFree(heap)
        heap = None

    # #else /* (!defined(DISABLERWHEAP)) */

    RWASSERT(heap != None)

    if heap != None:
        RxHeapReset(heap)
        RwFreeListDestroy(heap.freeBlocks)
        RwFree(heap)
        RWRETURNVOID()

    RWERROR((E_RW_NULLP))

    # #endif /* (!defined(DISABLERWHEAP)) */

    RWRETURNVOID()

#
# \ingroup rwcoregeneric
# \ref RxHeapCreate
# creates an \ref RxHeap
# for dynamic memory management optimized for use during the execution of PowerPipe
# pipelines. See \ref RxHeapGetGlobalHeap and \ref RxPipelineExecute
# for details of current usage within PowerPipe.
#
# This heap structure is optimized for the following kind of process:
# blocks of memory are allocated, a minority of these blocks are
# freed or resized and at the end of the process, the entire set of
# remaining allocations can be freed with one call (to \ref RxHeapReset).
#
# The \ref RxHeap provides very quick allocations but does not do
# anything clever to deal with fragmentation within the heap. It
# operates as its fastest if it does not have to resort to reusing
# freed memory (i.e. if you can allocate all your blocks without
# filling the heap, then do so without freeing any blocks and
# merely call \ref RxHeapReset at the end of the process).
#
# If the heap is filled and cannot service an allocation, it will
# automatically grow by the size passed to \ref RxHeapCreate or the
# size of the allocation (whichever is the larger).
#
# \param size  An \ref RwUInt32 equal to the initial heap size in bytes
#
# \return A pointer to the created heap on success or NULL if there is
# an error
#
# \see RxHeapGetGlobalHeap
# \see RxPipelineExecute
# \see RxHeapAlloc
# \see RxHeapDestroy
# \see RxHeapFree
# \see RxHeapRealloc
# \see RxHeapReset
#
RxHeap *
def RxHeapCreate(size):
    # TODO: Allow specification of size and superBlockSize separately
    heap: "RxHeap" = None

    RWAPIFUNCTION(RWSTRING("RxHeapCreate"))

    if size < MINHEAPSIZE:
        size = MINHEAPSIZE

    # #if (!defined(DISABLERWHEAP))

    heap = RwMalloc(len(RxHeap), rwMEMHINTDUR_GLOBAL | rwID_PIPEMODULE)

    if heap != None:
        superBlock: "rxHeapSuperBlockDescriptor" = None

        # round size up to allocation granularity (= 32 bytes)
        size = BLOCKSIZE(size)
        # Make sure there's enough room in the superblock
        # for two outer safety blockheaders
        # and one normal blockheader plus some actual memory!
        if size < (BLOCKSIZE(1) + 3 * len(rxHeapBlockHeader)):
            size = BLOCKSIZE(1) + 3 * len(rxHeapBlockHeader)

        if (superBlock = HeapSuperBlockCreate(size)) != None:
            heap.superBlockSize = size
            heap.head = superBlock
            heap.freeBlocks = None
            heap.entriesAlloced = 0
            heap.entriesUsed = 0
            # Getting it reset will intialise it
            heap.dirty = True

            if RxHeapReset(heap):
                RWRETURN(heap); /* SUCCESS */

            HeapSuperBlockDestroy(superBlock)

        RwFree(heap)

    # #else /* (!defined(DISABLERWHEAP)) */

    heap = RwMalloc(len(RxHeap), rwMEMHINTDUR_EVENT | rwID_PIPEMODULE)

    if heap != None:
        # Just use the freeBlocks header as a pointer to a freelist and the
        # headBlock pointer as a pointer to a linked-list allocated therefrom.
        # In DISABLERWHEAP(/RWMEMDEBUG) mode we just want to keep a list of
        # all alloced blocks so we can reset the heap and avoid seeing
        # leaks
        heap.superBlockSize = 0
        heap.head = None
        heap.freeBlocks =
        (rxHeapFreeBlock *)
        RwFreeListCreate(len(rxHeapMallocTrace), 100, len(RwUInt32), rwMEMHINTDUR_EVENT | rwID_PIPEMODULE)
        if heap.freeBlocks == None:
            RwFree(heap)
            RWRETURN(None)
        heap.headBlock = None; /* The chain of mallocTrace starts here */
        heap.entriesAlloced = 0
        heap.entriesUsed = 0

        RWRETURN(heap); /* SUCCESS */

    RWERROR((E_RW_NOMEM, len(RxHeap)))

    # Prevent unused argument warnings
    size = 0

    # #endif /* (!defined(DISABLERWHEAP)) */

    RWRETURN(None)
