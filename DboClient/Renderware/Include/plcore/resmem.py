# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/resmem.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/plcore/resmem.c` (941 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : resmem.c                                                   *
# *
# Purpose : Resource memory heap allocator.                            *
# *
# Originally from Kamui2 driver.                             *
# *
# This is allocating on 32 byte boundaries. We should        *
# probably make this definable so that we can alloc on cache *
# boundaries.                                                *
# *

MEMORYLOGx = True
EXTRADEBUGx = True

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)

from resmem import *  # noqa: F403 (it is fine)

#
# Global prototypes

#
# Local Types

# Block flags
class rwResHeapBlockFlags(IntEnum):
    rwRESHEAP_BLOCKUSED = 1
    /* Block is in use */ = auto()

    rwRESHEAPFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
rwResHeapBlockFlags = enum rwResHeapBlockFlags

rwResHeapBlockHeader = struct rwResHeapBlockHeader
rwResHeapHeader = struct rwResHeapHeader

# Heap header
@dataclass  # was a struct
class rwResHeapHeader:
    self.firstBlock: "rwResHeapBlockHeader" = None
    /* First block in heap list */
    self.firstFreeBlock: "rwResHeapBlockHeader" = None
    /* First free block */

# 2005.3.29 gemani		�޸� block�� �� á�� ��� �޸� ���� �Ҵ� �÷��� �߰� & ó�� �ڵ� ����

# Block header
@dataclass  # was a struct
class rwResHeapBlockHeader:
    self.heap: "rwResHeapHeader" = None
    /* Pointer to heap header */
    self.next: "rwResHeapBlockHeader" = None
    /* Pointer to next block in heap list */
    self.prev: "rwResHeapBlockHeader" = None
    /* Pointer to prev block in heap list */
    self.size: "RwUInt32" = None
    /* Size of self heap block */
    self.flags: "rwResHeapBlockFlags" = None
    /* Heap block flags */
    self.isdynamicalloc: "RwBool" = None  # ���� �Ҵ� �Ͽ�����.. 2005.3.29 gemani
    self.pad = [None] * 2  # was RwUInt32[2]
    /* Align self structure to 32 bytes */

#
# Local (Static) Prototypes

#
# Local Defines

#
# Globals (across program)

#
# Local (static) Globals

#
# Functions

# #ifdef MEMORYLOG  (preprocessor? i barely know her)
#
#
# This is currently only compatible with a single heap.

MEMLOGBUFFERSIZE = 128
MEMLOGTEXTENTRYSIZEMAX = 30

nAccessCount = 0
nGLogFileID = None
nGAddressBuffer = [None] * MEMLOGBUFFERSIZE  # was RwUInt32[MEMLOGBUFFERSIZE]
nGAccessBuffer = [None] * MEMLOGBUFFERSIZE  # was RwUInt8[MEMLOGBUFFERSIZE]
nGCountBuffer = [None] * MEMLOGBUFFERSIZE  # was RwUInt32[MEMLOGBUFFERSIZE]
nGSizeBuffer = [None] * MEMLOGBUFFERSIZE  # was RwUInt32[MEMLOGBUFFERSIZE]
nGBufferIndex = 0
static char sGOutputString[MEMLOGBUFFERSIZE *
MEMLOGTEXTENTRYSIZEMAX]

void: "static" = None
def MemoryLogWrite():
    nIndex: "RwInt32" = None

    RWFUNCTION(RWSTRING("MemoryLogWrite"))
    # Build up the output string
    sGOutputString[0] = '\0'
    for nIndex in range(0, nGBufferIndex):
        sTextBuffer = [None] * MEMLOGTEXTENTRYSIZEMAX  # was char[MEMLOGTEXTENTRYSIZEMAX]

        sprintf(sTextBuffer, "%x %c %d %d\n", nGAddressBuffer[nIndex], nGAccessBuffer[nIndex], nGCountBuffer[nIndex], nGSizeBuffer[nIndex])
        strncat(sGOutputString, sTextBuffer, len(sGOutputString))
    RwFwrite(sGOutputString, strlen(sGOutputString), 1, nGLogFileID)
    nGBufferIndex = 0

    RWRETURNVOID()

void: "static" = None
def MemoryLogInit():
    RWFUNCTION(RWSTRING("MemoryLogInit"))

    # Open the file that we will be writing mem thingy's too
    nGLogFileID = RwFopen("memlog.txt", "w")

    if nGLogFileID != None:
        RWMESSAGE((RWSTRING("rwResHeap:MemoryLogInit:" "Starting to Log Mem accesses to memlog.txt")))

    RWRETURNVOID()

void: "static" = None
def MemoryLogFree(memory):
    RWFUNCTION(RWSTRING("MemoryLogFree"))

    nAccessCount += 1

    if nGLogFileID != None:
        # Buffer up the stats since debug_write is Sloooooooooooowwwwwwwwww
        nGAddressBuffer[nGBufferIndex] = (memory)
        nGAccessBuffer[nGBufferIndex] = 'F'
        nGCountBuffer[nGBufferIndex] = nAccessCount
        nGSizeBuffer[nGBufferIndex] = 0
        nGBufferIndex += 1

        if nGBufferIndex == MEMLOGBUFFERSIZE:
            MemoryLogWrite()

    RWRETURNVOID()

void: "static" = None
def MemoryLogAlloc(targetBlock, size):
    RWFUNCTION(RWSTRING("MemoryLogAlloc"))

    nAccessCount += 1

    if nGLogFileID != None:
        # Buffer up the stats since debug_write is Sloooooooooooowwwwwwwwww
        nGAddressBuffer[nGBufferIndex] = (targetBlock + 1)
        nGAccessBuffer[nGBufferIndex] = 'A'
        nGCountBuffer[nGBufferIndex] = nAccessCount
        nGSizeBuffer[nGBufferIndex] = size
        nGBufferIndex += 1

        if nGBufferIndex == MEMLOGBUFFERSIZE:
            MemoryLogWrite()

        # Write zero to the first byte of the new memory so that we can catch
        # this with a memory watch
        *((targetBlock + 1)) = 0

    RWRETURNVOID()

void: "static" = None
def MemoryLogClose():
    RWFUNCTION(RWSTRING("MemoryLogClose"))

    # Empty our log and close up
    if nGLogFileID != None:
        MemoryLogWrite()
        RWMESSAGE(("MemoryLogClose: Completed Mem Log to memlog.txt"))
        RwFclose(nGLogFileID)

    RWRETURNVOID()

# 
# #endif /* MEMORYLOG */

# #ifdef EXTRADEBUG
#

heapEnd = None

void: "static" = None
def DebugHeapCheck():
    curBlock: "rwResHeapBlockHeader" = None

    RWFUNCTION(RWSTRING("DebugHeapCheck"))

    # Check to see that we don't have any major memory losses in our heap
    curBlock = firstBlock
    while curBlock:
        if curBlock.next:
            if (curBlock + curBlock.size + len(rwResHeapBlockHeader)) != curBlock.next:
                # Oooops, memory loss here
                while 1:
                    pass  # TODO(snake): port the rest of this
            else:
                if (curBlock + curBlock.size + len(rwResHeapBlockHeader)) != heapEnd:
                    # Oooops, memory loss here
                    while 1:
                        pass  # TODO(snake): port the rest of this

            curBlock = curBlock.next

    RWRETURNVOID()

void: "static" = None
def DebugAllocFailure(heapInfo):
    RwUInt32 totalFree, totalAllocated, numBlocksAllocated
    RwUInt32 largestFree, smallestFree, numBlocksFree

    RWFUNCTION(RWSTRING("DebugAllocFailure"))

    curBlock = heapInfo.firstBlock
    totalFree = 0
    totalAllocated = 0
    largestFree = 0
    smallestFree = 1024000
    numBlocksAllocated = 0
    numBlocksFree = 0
    while curBlock:
        if curBlock.flags & rwRESHEAP_BLOCKUSED:
            totalAllocated += curBlock.size
            numBlocksAllocated += 1
        else:
            totalFree += curBlock.size
            numBlocksFree += 1
            if curBlock.size > largestFree:
                largestFree = curBlock.size
            if curBlock.size < smallestFree:
                smallestFree = curBlock.size
        curBlock = curBlock.next

    while 1:

        RWRETURNVOID()

# 
# #endif /* EXTRADEBUG */

#
#
# splitBlock()
#
# Split a resHeap block, with the first block taking size bytes. The
# second part is marked as unused and is merged with any following
# unused block.
void: "static" = None
splitBlock(rwResHeapBlockHeader * block, RwUInt32 size)
    newBlock: "rwResHeapBlockHeader" = None

    RWFUNCTION(RWSTRING("splitBlock"))
    RWASSERT(block)
    RWASSERT(size)
    RWASSERT((size + len(rwResHeapBlockHeader)) < block.size)

    newBlock = (rwResHeapBlockHeader *)
    ((block) + size + len(rwResHeapBlockHeader))

    # Is next block free?
    if block.next and (~block.next.flags & rwRESHEAP_BLOCKUSED):
        # Make the rest part of the next block
        newBlock.next = block.next.next
        newBlock.size = (block.size - size) + block.next.size
    else:
        # Create new block
        newBlock.next = block.next
        newBlock.size =
        block.size - size - len(rwResHeapBlockHeader)

    # Miscellaneous stuff
    block.next = newBlock
    newBlock.flags = (rwResHeapBlockFlags) 0

    # Link in previous and next of new block
    newBlock.prev = block
    if newBlock.next:
        newBlock.next.prev = newBlock

    # Adjust sizes
    block.size = size

    # Copy link to the heap header
    newBlock.heap = block.heap

    RWRETURNVOID()

#
#
# _rwResHeapInit()
#
# Initialise the block of memory at resHeap, of the given size, for heap
# management. Returns NULL if size is not sufficient.
RwBool
_rwResHeapInit(void *resHeap, RwUInt32 size)
    heapInfo = resHeap
    firstBlock: "rwResHeapBlockHeader" = None
    RwUInt32 start, end
    blockSize: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwResHeapInit"))
    RWASSERT(resHeap)
    RWASSERT(size)

    # #ifdef MEMORYLOG
    MemoryLogInit()
    # #endif /* MEMORYLOG */

    # Get 32 byte aligned start and end of the heap block
    start =
    (resHeap + len(rwResHeapHeader) + 31) & (uintptr_t)~31
    end = (resHeap + size) & (uintptr_t)~31

    # Get size of available storage
    blockSize = end - start - len(rwResHeapBlockHeader)
    if blockSize < 32:
        RWRETURN(False)

    # Initialize the first block header
    firstBlock = start
    firstBlock.heap = heapInfo
    /* Link back to heap header */
    firstBlock.next = None
    firstBlock.prev = None
    firstBlock.flags = (rwResHeapBlockFlags) 0
    firstBlock.size = blockSize

    # 2005.3.29 gemani
    firstBlock.isdynamicalloc = False

    # Initialize heap info
    heapInfo.firstBlock = firstBlock
    heapInfo.firstFreeBlock = firstBlock

    # #ifdef EXTRADEBUG
    heapEnd = end
    DebugHeapCheck()
    # #endif /* EXTRADEBUG */

    RWRETURN(True)

#
#
# _rwResHeapClose()
#
# Terminate management of the heap at resHeap.
RwBool
_rwResHeapClose(void *resHeap __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rwResHeapClose"))

    # #ifdef MEMORYLOG
    MemoryLogClose()
    # #endif /* MEMORYLOG */

    RWRETURN(True)

#
#
# _rwResHeapFree()
#
# Free block at <memory>. This will merge the free block with its neighbours
# if they are unused.
void
_rwResHeapFree(void *memory)
    rwResHeapBlockHeader *block =
    ((memory) - 1)
    prevBlock: "rwResHeapBlockHeader" = None
    nextBlock: "rwResHeapBlockHeader" = None

    RWFUNCTION(RWSTRING("_rwResHeapFree"))
    RWASSERT(memory)
    RWASSERT(block.flags & rwRESHEAP_BLOCKUSED)
    RWASSERT(block.heap)
    RWASSERT((block == block.heap.firstBlock) or (block == block.prev.next))

    # #ifdef EXTRADEBUG
    DebugHeapCheck()
    # #endif /* EXTRADEBUG */

    # #ifdef MEMORYLOG
    MemoryLogFree(memory)
    # #endif /* MEMORYLOG */

    # 2005.3.29 gemani
    if block.isdynamicalloc:
        RwFree(memory)
        RWRETURNVOID()

    # This block has been freed
    block.flags = (rwResHeapBlockFlags) 0

    # Find previous and next (for merging blocks)
    prevBlock = block.prev
    nextBlock = block.next

    # Check if this is now the first free block
    if not block.heap.firstFreeBlock or (block < block.heap.firstFreeBlock):
        block.heap.firstFreeBlock = block

    # Try and merge with previous block (if there is one)
    if prevBlock and (~prevBlock.flags & rwRESHEAP_BLOCKUSED):
        # Merge it
        prevBlock.next = nextBlock
        if nextBlock:
            nextBlock.prev = prevBlock

        # Adjust the size
        prevBlock.size += (block.size + len(rwResHeapBlockHeader))

        # The current block now becomes the previous block
        block = prevBlock

    # #ifdef EXTRADEBUG
    DebugHeapCheck()
    # #endif /* EXTRADEBUG */

    # try and merge with next block (if there is one)
    if nextBlock and (~nextBlock.flags & rwRESHEAP_BLOCKUSED):
        # Merge it
        block.next = nextBlock.next
        if nextBlock.next:
            nextBlock.next.prev = block

        # Adjust the size
        block.size += (nextBlock.size + len(rwResHeapBlockHeader))

    # #ifdef EXTRADEBUG
    DebugHeapCheck()
    # #endif /* EXTRADEBUG */

    RWRETURNVOID()

#
#
# _rwResHeapAlloc()
#
# Allocate size bytes from resHeap, and return pointer or NULL on failure.
# Points to 32 byte aligned memory.
#
# resHeap must have been initialized with _rwResHeapInit
#
# #if 0
# Finds the smallest compatible block (rather than the first compatible block
# which would be faster but less memory efficient).
# #endif
void *
_rwResHeapAlloc(void *resHeap, RwUInt32 size)
    heapInfo = resHeap
    rwResHeapBlockHeader *targetBlock, *curBlock

    RWFUNCTION(RWSTRING("_rwResHeapAlloc"))
    RWASSERT(resHeap)
    RWASSERT(size)
    RWASSERT(heapInfo.firstBlock)
    RWASSERT(heapInfo.firstBlock.heap == heapInfo)

    # #ifdef EXTRADEBUG
    DebugHeapCheck()
    # #endif /* EXTRADEBUG */

    # Round allocation size up to next 32 byte multiple
    size += 31
    size &= 0xFFFFFFE0

    # Walk the heap...
    # Find the first block that satisfies our needs and
    # return that (splitting off excess if necessary)
    targetBlock = None
    curBlock = heapInfo.firstFreeBlock
    while curBlock and not targetBlock:
        # If it's big enough and is not used, use it
        if (~curBlock.flags & rwRESHEAP_BLOCKUSED) and curBlock.size >= size:
            # This might do
            # #if 0
            if not targetBlock or curBlock.size < targetBlock.size:
                pass  # TODO(snake): port the rest of this
                # #endif /* 0 */
            if True:  # scoped block (python does not have those, so here is an if)
                # This is better than where we are now
                targetBlock = curBlock

        curBlock = curBlock.next

    # Did memory allocation fail?
    if not targetBlock:
        # #ifdef EXTRADEBUG
        DebugAllocFailure()
        # #endif /* EXTRADEBUG */

        targetBlock = RwMalloc( size + 32, rwMEMHINTDUR_EVENT | rwID_RESOURCESMODULE)

        targetBlock.isdynamicalloc = True

        RWRETURN((targetBlock + 1))

        #RWRETURN(NULL);

    # Split off excess into new block (if it's worth it)
    if targetBlock.size > (size + 64):
        splitBlock(targetBlock, size)

    # May need to find the new first free block
    if targetBlock == heapInfo.firstFreeBlock:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            heapInfo.firstFreeBlock = heapInfo.firstFreeBlock.next
        while heapInfo.firstFreeBlock and (heapInfo.firstFreeBlock.flags & rwRESHEAP_BLOCKUSED):
            pass  # TODO(snake): port the rest of this

        # Mark the block as allocated and return it
        targetBlock.flags = rwRESHEAP_BLOCKUSED

    # 2005.3.29 gemani
    targetBlock.isdynamicalloc = False

    # #ifdef EXTRADEBUG
    DebugHeapCheck()
    # #endif /* EXTRADEBUG */

    # #ifdef MEMORYLOG
    MemoryLogAlloc(targetBlock, size)
    # #endif /* MEMORYLOG */

    RWRETURN((targetBlock + 1))

#
#
# _rwResHeapCalloc()
#
# Allocates num*size bytes from resHeap on 32 byte boundary, and fill
# memory with zeros. Return pointer to the block or NULL on failure.
#
# resHeap must have been initialized with _rwResHeapInit
#
# Finds the smallest compatible block (rather than the first compatible block
# which would be faster but less memory efficient).
void *
_rwResHeapCalloc(void *resHeap, RwUInt32 num, RwUInt32 size)
    mem: "void" = None

    RWFUNCTION(RWSTRING("_rwResHeapCalloc"))
    RWASSERT(resHeap)
    RWASSERT(num)
    RWASSERT(size)

    # Pass to alloc
    mem = _rwResHeapAlloc(resHeap, num * size)

    # Zero memory
    if mem:
        memset(mem, 0, num * size)

    RWRETURN(mem)

#
#
# _rwResHeapRealloc()
#
# Reallocates the block at <memory>.
#
# If size is smaller, then frees the tail, merging if possible.
# If size is greater, then expands into next block if free, otherwise
# allocates a new block and copies.
void *
_rwResHeapRealloc(void *memory, RwUInt32 size)
    rwResHeapBlockHeader *block =
    ((memory) - 1)

    RWFUNCTION(RWSTRING("_rwResHeapRealloc"))
    RWASSERT(memory)
    RWASSERT(size)
    RWASSERT(block.heap)
    RWASSERT((block == block.heap.firstBlock) or (block == block.prev.next))

    # #ifdef EXTRADEBUG
    DebugHeapCheck()
    # #endif /* EXTRADEBUG */

    # Round allocation size up to next 32 byte multiple
    size += 31
    size &= 0xFFFFFFE0

    # Ideally, we'd have enough space to just use this block
    if size <= block.size:
        # We're shrinking it, so chop off the end of the block to create
        # another - if it's worth it.
        if block.size > (size + 64):
            heap = block.heap

            splitBlock(block, size)

            # New block may have become the first free one
            if not heap.firstFreeBlock or (block.next < heap.firstFreeBlock):
                heap.firstFreeBlock = block.next

        # 2005.3.29 gemani
        block.isdynamicalloc = False

        # #ifdef EXTRADEBUG
        DebugHeapCheck()
        # #endif /* EXTRADEBUG */

        RWRETURN(memory)
    else:
        sizeAfter: "RwUInt32" = None
        sizeNeeded: "RwUInt32" = None

        # We're growing the block. Is the next block unused and
        # does it have enough space? We should, at most, only have
        # one free block next.
        sizeNeeded = size - block.size
        sizeAfter = 0
        if block.next and (~block.next.flags & rwRESHEAP_BLOCKUSED):
            # We have a block we can grow into
            sizeAfter =
            block.next.size + len(rwResHeapBlockHeader)

        if sizeAfter >= sizeNeeded:
            heap = block.heap

            # We can extend the block in situ
            if sizeNeeded + 64 >= sizeAfter:
                # Don't bother with the wast - just merge the blocks

                # May need to find the new first free block
                if block.next == heap.firstFreeBlock:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        heap.firstFreeBlock =
                        heap.firstFreeBlock.next
                    while heap.firstFreeBlock and (heap.firstFreeBlock. flags & rwRESHEAP_BLOCKUSED):
                        pass  # TODO(snake): port the rest of this

                    # Merge the blocks
                    block.next = block.next.next
                if block.next:
                    block.next.prev = block
                block.size += sizeAfter
            else:
                # Chop off the waste as a separate block
                rwResHeapBlockHeader *newBlock =
                ((memory) + size)

                newBlock.next = block.next.next
                newBlock.prev = block
                newBlock.size = sizeAfter - sizeNeeded
                - len(rwResHeapBlockHeader)
                newBlock.heap = block.heap
                newBlock.flags = (rwResHeapBlockFlags) 0

                # Has new block become the first free block?
                if block.next == heap.firstFreeBlock:
                    heap.firstFreeBlock = newBlock

                # Links to new block
                block.next = newBlock
                if newBlock.next:
                    newBlock.next.prev = newBlock

                block.size = size

            # #ifdef EXTRADEBUG
            DebugHeapCheck()
            # #endif /* EXTRADEBUG */

            # 2005.3.29 gemani
            block.isdynamicalloc = False

            # All sorted now
            RWRETURN(memory)
        else:
            newMem: "void" = None

            # We must allocate a new block and copy it
            newMem = _rwResHeapAlloc(block.heap, size)

            if newMem:
                # We are growing the block, so copy all the old size
                numWords = block.size >> 2
                src = memory
                dst = newMem

                while numWords -= 1:
                    *dst += 1 = *src += 1

                _rwResHeapFree(memory)

            # #ifdef EXTRADEBUG
            DebugHeapCheck()
            # #endif /* EXTRADEBUG */

            RWRETURN(newMem)

#
#
# _rwResHeapGetStats()
#
# Heap usage statistics.
RwBool
_rwResHeapGetStats(void *resHeap, /* Pointer to base of heap */ RwUInt32 * totalAllocated, /* OUT: Total memory allocated */ RwUInt32 * totalFree, /* OUT: Total memory free */ RwUInt32 * largestAllocated, /* OUT: Size of largest allocated block */ RwUInt32 * largestFree, /* OUT: Size of largest free block */ RwUInt32 * smallestAllocated, /* OUT: Size of smallest allocated block */ RwUInt32 * smallestFree) /* OUT: Size of smallest free block */
    heapInfo = resHeap
    curBlock: "rwResHeapBlockHeader" = None

    RWFUNCTION(RWSTRING("_rwResHeapGetStats"))
    RWASSERT(resHeap)
    RWASSERT(totalAllocated)
    RWASSERT(totalFree)
    RWASSERT(largestAllocated)
    RWASSERT(largestFree)
    RWASSERT(smallestAllocated)
    RWASSERT(smallestFree)

    # Initialise with some defaults
    *totalAllocated = 0
    *totalFree = 0
    *largestAllocated = 0
    *largestFree = 0
    *smallestAllocated = 0xFFFFFFFF
    *smallestFree = 0xFFFFFFFF

    # Walk the heap, and gather stats
    curBlock = heapInfo.firstBlock
    while curBlock:
        if curBlock.flags & rwRESHEAP_BLOCKUSED:
            # This one is used
            *totalAllocated += curBlock.size

            # Update smallest
            if curBlock.size < *smallestAllocated:
                *smallestAllocated = curBlock.size

            # Update largest
            if curBlock.size > *largestAllocated:
                *largestAllocated = curBlock.size
        else:
            # This one is free
            *totalFree += curBlock.size

            # Update smallest
            if curBlock.size < *smallestFree:
                *smallestFree = curBlock.size

            # Update largest
            if curBlock.size > *largestFree:
                *largestFree = curBlock.size

        curBlock = curBlock.next

    RWRETURN(True)
