# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/bamemory.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/plcore/bamemory.c` (1451 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Memory handling
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# \ingroup rwfreelist
# \page rwfreelistoverview RwFreeList Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection freelistoverview Overview
#
# This object provides a platform-neutral memory allocation API.
#
# A free list can be used to allocate memory for
# lists of identical data types.
# As the list is filled, the free list mechanism can be set to automatically
# allocate more memory in developer-defined chunks.
# Getting the most out of this system can require some fine-tuning work,
# but the result should be an optimal trade-off between
# the amount of memory used and speed.
#
# RenderWare's internal freelists can be configured as appropriate for your
# application's usage.
# \see RwCameraSetFreeListCreateParams
# \see RwFrameSetFreeListCreateParams
# \see RwImageSetFreeListCreateParams
# \see RwImageFormatSetFreeListCreateParams
# \see RwRasterSetFreeListCreateParams
# \see RwTextureSetFreeListCreateParams
# \see RwTexDictionarySetFreeListCreateParams
# \see RwMatrixSetFreeListCreateParams
# \see RwStreamSetFreeListCreateParams
# \see RwPluginRegistrySetFreeListCreateParams
# \see RxPipelineSetFreeListCreateParams
# \see RpAtomicSetFreeListCreateParams
# \see RpClumpSetFreeListCreateParams
# \see RpLightSetFreeListCreateParams
# \see RpLightTieSetFreeListCreateParams
# \see RpMaterialSetFreeListCreateParams
# \see RpTieSetFreeListCreateParams
# \see RpHAnimHierarchySetFreeListCreateParams
# \see RpLODAtomicCacheSetFreeListCreateParams
# \see RpMatFXMaterialDataSetFreeListCreateParams
# \see RpPatchAtomicSetFreeListCreateParams
# \see RpPatchGeometrySetFreeListCreateParams
# \see RpSkinSetFreeListCreateParams
# \see Rt2dBrushSetFreeListCreateParams
# \see Rt2dFontSetFreeListCreateParams
# \see Rt2dFontDictNodeSetFreeListCreateParams
# \see Rt2dObjectSetFreeListCreateParams
# \see Rt2dPathSetFreeListCreateParams
# \see RtAnimAnimationFreeListCreateParams
#
# Freelists -- from Page 131
# Advanced Animation and Rendering Techniques
# Alan Watt and Mark Watt
# Addison-Wesley 1993,
# ISBN 0-201-54412-1:
#
# "Lastly, on a more general note concerning speedups for renderers, the
# implementor should be aware that a lot of suggestions for improving
# efficiency fall into the category of ingenious, but complex,
# algorithms for very specific contexts that may save a few microseconds
# but which make your code unreadable.  A more general computer science
# perspective that takes a `global view' of the renderer can be more
# fruitful.  For example, the renderer devotes a lot of time to
# allocating and deallocating chunks of memory for storing data. A lot
# of these chunks are always the same size - such as those that are
# continually required to store the data structure for fragment lists.
# Using memory management techniques that recognize this fact can yield
# considerable dividends.  One such scheme would be to hold a series of
# empty lists in memory for all the commonly used data structures.  An
# empty list for fragments, say, would contain a list of previously
# allocated, but no longer needed, fragment structures.  When the
# renderer needs memory for a new fragment, it looks first at this empty
# list.  If there is nothing there it allocates space directly,
# otherwise it takes a fragments off the end of the list and uses that.
# Conversely, when the renderer no longer needs a fragment, instead of
# freeing it, it goes onto the end of the empty list.  In the authors'
# experience, replacing the naive allocate/deallocate scheme with this
# way of managing memory can result in 100% speedup. "

#
# \ingroup rwmem
# \page rwmemoverview RwMem Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection memoverview Overview
#
# A set of utility functions intended to ease cross-platform compatibility of
# RenderWare data structures.
#
# These functions include conversions from RenderWare's intrinsic
# types - \ref RwInt32, \ref RwInt16, \ref RwReal, etc. - into platform-neutral forms.
#

# #if (!defined(RWKEEPFREELISTS))  (preprocessor? i barely know her)
RWKEEPFREELISTS = True
# #endif /* (!defined(RWKEEPFREELISTS)) */

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from rwstring.h_.__for_unicode_support__. import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines
FreeListsEnabled = True

# retrieving recorded __FILE__ and __LINE__ for all allocations
# #if defined(RWDEBUG)
_rwMemoryLastAllocFile = None
_rwMemoryLastAllocLine = 0
# #endif /* defined(RWDEBUG) */

#
# \ingroup memoryfileinterface
# \ref RwMemoryGetLastAllocFile is a function available only in an \c RWDEBUG SDK, that
# retrieves the value of the C preprocessor symbol \c __FILE__ for the most recent call to
# the default \ref RwMalloc, \ref RwCalloc or \ref RwRealloc.
#
# This function does not exist in non-\c RWDEBUG SDK, so preprocessor predication should be
# used in an application to avoid compilation errors.
#
# \return Pointer to \ref RwChar containing the last recorded \c __FILE__ from an
# \ref RwMalloc, \ref RwCalloc or \ref RwRealloc.
# #if defined(RWDEBUG)
const RwChar *
def RwMemoryGetLastAllocFile():
    RWAPIFUNCTION( RWSTRING( "RwMemoryGetLastAllocFile" ) )

    RWRETURN( _rwMemoryLastAllocFile )
# #endif /* defined(RWDEBUG) */

#
# \ingroup memoryfileinterface
# \ref RwMemoryGetLastAllocLine is a function available only in an \c RWDEBUG SDK, that
# retrieves the value of the C preprocessor symbol \c __LINE__ for the most recent call to
# the default \ref RwMalloc, \ref RwCalloc or \ref RwRealloc.
#
# This function does not exist in non-\c RWDEBUG SDK, so preprocessor predication should be
# used in an application to avoid compilation errors.
#
# \return \ref RwUInt32 containing the last recorded \c __LINE__ from an \ref RwMalloc,
# \ref RwCalloc or \ref RwRealloc.
# #if defined(RWDEBUG)
RwUInt32
def RwMemoryGetLastAllocLine():
    RWAPIFUNCTION( RWSTRING( "RwMemoryGetLastAllocLine" ) )

    RWRETURN( _rwMemoryLastAllocLine )
# #endif /* defined(RWDEBUG) */


void
_rwFreeListEnable(RwBool enabled)
    # #if 0
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    RWFUNCTION(RWSTRING("_rwFreeListEnable"))
    # #endif
    FreeListsEnabled = enabled
    # #if 0
    RWRETURNVOID()
    # #endif

# #if (!defined(rwMALLOCALIGNMENT))
rwMALLOCALIGNMENT = 16
# #endif /* (!defined(rwMALLOCALIGNMENT) */

rwAlign = lambda _addr, _alignment: None
(( (_addr) + ((_alignment) - 1) ) & ~((_alignment) - 1))

_freeListList: "RwLinkList" = None
_freeListModuleOpen = False
_masterFreeList: "RwFreeList" = None
/* free list for the free lists */
_masterFreeListPtr = None

#@{ 20050513 DDonSS : Threadsafe
# #if defined USE_THREADSAFE_FREELIST
# #if defined WIN32
# Critical Section for _freeListList, _masterFreeList
_csFreeList: "CRITICAL_SECTION" = None
# #else // defined WIN32
_csFreeList: "void" = None
# #endif // defined WIN32
# #endif // defined USE_THREADSAFE_FREELIST
#@} DDonSS

# in debug builds (when RWDEBUG is defined) alloction and free cause the
# functions to stomp memory with the following bit patterns
ALLOCMASK = 0xDD
FREEMASK = 0xEE

# free the free list
def _RwFreeListFree(freeList) -> None: ...

static RwFreeList *
def FreeListCreate(entrySize, entriesPerBlock, alignment, blocks, freeList, hint): ...



RwBool: "static" = None
_rwFreeListModuleOpen( void )
    RWFUNCTION(RWSTRING("_rwFreeListModuleOpen"))
    RWASSERT(False == _freeListModuleOpen)

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Initialize Lock
    CS_MASTERFREELIST_INITLOCK()
    #@} DDonSS

    rwLinkListInitialize(_freeListList)
    _freeListModuleOpen = True

    # #ifdef RWKEEPFREELISTS
    _masterFreeListPtr = FreeListCreate(len(RwFreeList), 16, rwMALLOCALIGNMENT, 0, _masterFreeList, rwMEMHINTDUR_GLOBAL)
    if None == _masterFreeListPtr:
        _freeListModuleOpen = False
        RWRETURN(False)
    # remove master free list from list of free lists so it isn't destroyed
    # automatically
    rwLinkListRemoveLLLink(_masterFreeListPtr.link)
    # #endif /* RWKEEPFREELISTS */

    RWRETURN(True)


void: "static" = None
_rwFreeListModuleClose ( void )
    # #ifdef RWKEEPFREELISTS
    freeList: "RwFreeList" = None
    RwLLLink *link, *lastLink
    # #endif /* RWKEEPFREELISTS */
    RWFUNCTION(RWSTRING("_rwFreeListModuleClose"))
    RWASSERT(_freeListModuleOpen)

    # #ifdef RWKEEPFREELISTS
    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Lock
    CS_MASTERFREELIST_LOCK()
    #@} DDonSS

    # clear up all free lists
    link = rwLinkListGetFirstLLLink(_freeListList)
    lastLink = rwLinkListGetTerminator(_freeListList)
    while link != lastLink:
        freeList = rwLLLinkGetData(link, RwFreeList, link)
        RwFreeListDestroy(freeList)
        link = rwLinkListGetFirstLLLink(_freeListList)
        lastLink = rwLinkListGetTerminator(_freeListList)

    # destroy master free list
    RwFreeListDestroy(_masterFreeListPtr)
    _masterFreeListPtr = None

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Unlock
    CS_MASTERFREELIST_UNLOCK()
    #@} DDonSS

    # #endif /* RWKEEPFREELISTS */

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Delete Lock
    CS_MASTERFREELIST_DELLOCK()
    #@} DDonSS

    _freeListModuleOpen = False
    RWRETURNVOID()







RwFreeList *
def FreeListCreate(entrySize, entriesPerBlock, alignment, blocks, freeList, hint):
    alignedBlockSize: "RwUInt32" = None
    heapSize: "RwUInt32" = None
    RWFUNCTION(RWSTRING("FreeListCreate"))
    RWASSERT(_freeListModuleOpen)
    RWASSERT(entrySize)
    RWASSERT(entriesPerBlock)

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Lock
    CS_MASTERFREELIST_LOCK()
    #@} DDonSS

    # Don't allocate space if freelists disabled
    if not FreeListsEnabled:
        blocks = 0

    # check alignment
    if alignment == 0:
        RWMESSAGE(("unspecified alignment, defaulting to %d, might be wasting space", rwMALLOCALIGNMENT))
        alignment = rwMALLOCALIGNMENT

    # determine whether a free list structure was passed in
    if None == freeList:
        # allocate memory for the free list structure
        # see if a master free list exists
        if None != _masterFreeListPtr:
            freeList = RwFreeListAlloc(_masterFreeListPtr, RwMemoryHintGetDuration(hint))
        else:
            # allocate using a standard malloc
            freeList = RwMalloc(len(RwFreeList), RwMemoryHintGetDuration(hint))
        if None == freeList:
            #@{ 20050513 DDonSS : Threadsafe
            # _freeListList, _masterFreeList Unlock
            CS_MASTERFREELIST_UNLOCK()
            #@} DDonSS

            RWRETURN(None)
        freeList.flags = rwFREELISTFLAG_FREEBLOCKS
    else:
        freeList.flags = rwFREELISTFLAG_STATIC |
        rwFREELISTFLAG_FREEBLOCKS

    # calculate the size of an aligned block
    alignedBlockSize = rwAlign(entrySize, alignment)

    # calculate the size of the heap
    heapSize = rwAlign(entriesPerBlock, 0x8)
    heapSize >>= 3

    # setup free list
    # #ifdef RWDEBUG
    freeList.nonAlignedEntrySize = entrySize
    # #endif /* RWDEBUG */
    freeList.entrySize = alignedBlockSize
    freeList.entriesPerBlock = entriesPerBlock
    freeList.alignment = alignment
    freeList.heapSize = heapSize

    # initialize the block list
    rwLinkListInitialize(freeList.blockList)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Lock Initialize
    CS_FREELIST_INITLOCK( freeList )
    #@} DDonSS

    while blocks > 0:
        block: "void" = None

        # allocate memory for data block and portion of heap
        block = RwMalloc(len(RwLLLink) + heapSize + (entriesPerBlock * alignedBlockSize) + alignment - 1, hint)
        if None == block:
            _RwFreeListFree(freeList)

            #@{ 20050513 DDonSS : Threadsafe
            # _freeListList, _masterFreeList Unlock;
            CS_MASTERFREELIST_UNLOCK()
            #@} DDonSS

            RWRETURN(None)

        # add block to block list
        if True:  # scoped block (python does not have those, so here is an if)
            link: "RwLLLink" = None

            link = block
            # add block to block list
            rwLLLinkInitialize(link)
            rwLinkListAddLLLink(freeList.blockList, link)

        # setup heap
        memset(block + len(RwLLLink), 0, heapSize)
        blocks -= 1

    # add to the list of free lists
    rwLinkListAddLLLink(_freeListList, freeList.link)

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Unlock
    CS_MASTERFREELIST_UNLOCK()
    #@} DDonSS

    RWRETURN(freeList)

# #if (defined(RWDEBUG) && !defined(DOXYGEN))

RwFreeList *
_rwFreeListCreate(RwInt32 entrySize, RwInt32 entriesPerBlock, RwInt32 alignment, RwUInt32 hint, const RwChar * fileCreate, RwUInt32 lineCreate)
    freelist: "RwFreeList" = None

    RWFUNCTION(RWSTRING("_rwFreeListCreate"))
    RWASSERT(entrySize)
    RWASSERT(entriesPerBlock)
    RWASSERT(not (alignment & (alignment - 1))); /* Assert power of 2 */

    freelist = FreeListCreate(entrySize, entriesPerBlock, alignment, 1, None, hint)

    # If successful, record creation point for posterity/debugging
    if freelist:
        freelist.fileCreate = fileCreate
        freelist.lineCreate = lineCreate
    RWRETURN(freelist)

# #else /* (defined(RWDEBUG) && !defined(DOXYGEN)) */
#
# \ingroup rwfreelist
# \ref RwFreeListCreate is deprecated. \ref RwFreeListCreateAndPreallocateSpace
# should be used instead to give better control over freelist allocations.
#
# \param entrySize  An \ref RwInt32 value equal to
# the size of each entry (in bytes)
# \param entriesPerBlock  An \ref RwInt32 value equal to
# the number of entries per block
# \param alignment  An \ref RwInt32 value equal to
# the desired byte alignment of entries.
# The alignment must be a power of two.
# Zero indicates don't care.
# \param hint       An \ref RwInt32 hint value. Refer to
# \ref RwMemoryFunctions for more details about
# the hints.
#
# \return Returns a pointer to the new free list if successful
# or NULL if there is an error.
#
# \see RwFreeListAlloc
# \see RwFreeListFree
# \see RwFreeListPurge
# \see RwFreeListForAllUsed
# \see RwFreeListDestroy
# \see RwFreeListPurgeAllFreeLists
RwFreeList *
def RwFreeListCreate(entrySize, entriesPerBlock, alignment, hint):
    RWAPIFUNCTION(RWSTRING("RwFreeListCreate"))
    RWASSERT(entrySize)
    RWASSERT(entriesPerBlock)
    RWASSERT(not (alignment & (alignment - 1))); /* Assert power of 2 */
    RWRETURN(FreeListCreate(entrySize, entriesPerBlock, alignment, 1, None, hint))
# #endif /* (defined(RWDEBUG) && !defined(DOXYGEN)) */




#
# \ingroup rwfreelist
# \ref RwFreeListCreateAndPreallocateSpace is used to create a new free list that will
# contain the specified number of entries, each of the specified size (in
# bytes), in a single block of memory.  More blocks can be be allocated or freed as
# necessary in response to \ref RwFreeListAlloc or \ref RwFreeListFree.
#
# \param entrySize  An \ref RwInt32 value equal to
# the size of each entry (in bytes)
# \param entriesPerBlock  An \ref RwInt32 value equal to
# the number of entries per block
# \param alignment  An \ref RwInt32 value equal to
# the desired byte alignment of entries.
# The alignment must be a power of two.
# \param numBlocksToPreallocate  An \ref RwInt32 value
# specifying how many blocks to allocate now.
# 0 will wait until the first \ref RwFreeListAlloc called
# on this list.  Note that this isn't always a
# good policy and can cause fragmentation - allocating
# at least one block is often better.
# \param inPlaceSpaceForFreeListStruct A pointer to enough memory
# to store an RwFreeList structure.  If NULL is passed
# memory will instead be allocated for the structure with RwMalloc.
# \param hint       An \ref RwInt32 hint value. Refer to \ref RwMemoryFunctions
# for more details about the hints.
#
# \return Returns a pointer to the new free list if successful
# or NULL if there is an error.
#
# \see RwFreeListAlloc
# \see RwFreeListFree
# \see RwFreeListPurge
# \see RwFreeListForAllUsed
# \see RwFreeListDestroy
# \see RwFreeListPurgeAllFreeLists
RwFreeList*
def RwFreeListCreateAndPreallocateSpace(entrySize, entriesPerBlock, alignment, numBlocksToPreallocate, inPlaceSpaceForFreeListStruct, hint):
    RWAPIFUNCTION(RWSTRING("RwFreeListCreateAndPreallocateSpace"))
    RWASSERT(entrySize)
    RWASSERT(entriesPerBlock)
    RWASSERT(not (alignment & (alignment - 1))); /* Assert power of 2 */
    RWRETURN(FreeListCreate(entrySize, entriesPerBlock, alignment, numBlocksToPreallocate, inPlaceSpaceForFreeListStruct, hint))





void
_RwFreeListFree(RwFreeList *freeList)
    RwLLLink *link, *lastLink
    RWFUNCTION(RWSTRING("_RwFreeListFree"))
    RWASSERT(freeList)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Lock
    CS_FREELIST_LOCK( freeList )
    #@} DDonSS

    # free blocks
    link = rwLinkListGetFirstLLLink(freeList.blockList)
    lastLink = rwLinkListGetTerminator(freeList.blockList)
    while link != lastLink:
        rwLinkListRemoveLLLink(link)
        RwFree(link)
        link = rwLinkListGetFirstLLLink(freeList.blockList)
        lastLink = rwLinkListGetTerminator(freeList.blockList)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Unlock
    CS_FREELIST_UNLOCK( freeList )

    # FreeList Delete Lock
    CS_FREELIST_DELLOCK( freeList )
    #@} DDonSS

    # free the freelist
    if not (freeList.flags & rwFREELISTFLAG_STATIC):
        if _masterFreeListPtr == freeList or _masterFreeListPtr == None:
            RwFree(freeList)
        else:
            RwFreeListFree(_masterFreeListPtr, freeList)
    RWRETURNVOID()


#
# \ingroup rwfreelist
# \ref RwFreeListDestroy is used to release the block (or blocks) of
# memory used by the specified free list.
#
# \param freeList  A pointer to the free list
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwFreeListAlloc
# \see RwFreeListCreate
# \see RwFreeListFree
# \see RwFreeListPurge
# \see RwFreeListForAllUsed
# \see RwFreeListPurgeAllFreeLists
#
RwBool
def RwFreeListDestroy(freeList):
    RWAPIFUNCTION(RWSTRING("RwFreeListDestroy"))
    RWASSERT(_freeListModuleOpen)

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Lock
    CS_MASTERFREELIST_LOCK()
    #@} DDonSS

    # remove from list of freelists
    rwLinkListRemoveLLLink(freeList.link)

    # free it
    _RwFreeListFree(freeList)

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Unlock
    CS_MASTERFREELIST_UNLOCK()
    #@} DDonSS

    RWRETURN(True)


#
# \ingroup rwfreelist
# \ref RwFreeListSetFlags Set the allocation mode of a freelist.
# Currently the only flag available is \ref rwFREELISTFLAG_FREEBLOCKS. This
# flag is set by default and causes free blocks to be deallocated from the
# heap as soon as a freelist entry is freed.  If this flag is cleared all
# free freelist blocks will remain.
#
# \param *freeList Pointer to the free list to change the flags on.
# \param flags The new flags for the free list.
#
# \return Nothing
#
# \see RwFreeListGetFlags
# \see RwFreeListAlloc
# \see RwFreeListFree
void
def RwFreeListSetFlags(freeList, flags):
    RWAPIFUNCTION(RWSTRING("RwFreeListSetFlags"))
    RWASSERT(_freeListModuleOpen)
    RWASSERT(freeList)
    # save allocation bit if set
    freeList.flags |= flags & ~rwFREELISTFLAG_STATIC
    RWRETURNVOID()


#
# \ingroup rwfreelist
# \ref RwFreeListGetFlags Get the allocation mode of a freelist. For more
# information see \ref RwFreeListSetFlags
#
# \param *freeList Pointer to the free list to retrieve flags from.
#
# \return Currently set flags for the specified freelist
#
# \see RwFreeListSetFlags
RwUInt32
def RwFreeListGetFlags(freeList):
    RWAPIFUNCTION(RWSTRING("RwFreeListGetFlags"))
    RWASSERT(_freeListModuleOpen)
    RWASSERT(freeList)
    RWRETURN(freeList.flags)


# #if (defined(DOXYGEN))
#
# \ingroup rwfreelist
# \ref RwFreeListAlloc is used to retrieve an unused entry from the
# specified free list. If, prior to this function call, the free list is
# empty, the whole free list block is allocated memory. If there are no
# more unused entries left, new entries are retrieved from another
# allocated block.
# Note that this function can be coerced to call \ref RwMalloc through the
# second argument to \ref RwEngineInit.
# This is actually implemented
# as a macro that expands to either _rwFreeListAllocReal or \ref RwMalloc.
#
# \param freelist  Pointer to the free list.
# \param hint      An \ref RwInt32 hint value Refer to \ref RwMemoryFunctions
# for more details about the hints.
#
# \return Returns pointer to an unused entry if successful or NULL
# is there is an error.
#
# \see RwFreeListCreate
# \see RwFreeListFree
# \see RwFreeListPurge
# \see RwFreeListForAllUsed
# \see RwFreeListDestroy
# \see RwFreeListPurgeAllFreeLists
#
void *
def RwFreeListAlloc(freelist, hint):
    RWAPIFUNCTION(RWSTRING("RwFreeListAlloc"))

    RWRETURN(None)
# #endif

void *
_rwFreeListAllocReal(RwFreeList * freeList, RwUInt32 hint)
    RwUInt8 heapElement, mask
    /* current heap element and a mask to
    find free element */
    freeEntry = None
    /* set to a free heap entry if found */
    RwUInt32 i, j
    /* loop variables */
    heapEntries: "RwUInt32" = None
    /* number of entries in a heap */
    heap: "RwUInt8" = None
    /* pointer to the current heap */
    RwLLLink *link, *lastLink
    /* used to traverse the block list */
    checkEntries: "RwUInt32" = None
    /* number of entries not checked */
    RWFUNCTION(RWSTRING("_rwFreeListAllocReal"))
    RWASSERT(_freeListModuleOpen)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Lock
    CS_FREELIST_LOCK( freeList )
    #@} DDonSS

    # determine the total number of heap entries in the free list
    heapEntries = freeList.heapSize

    # find a free entry on heap
    link = rwLinkListGetFirstLLLink(freeList.blockList)
    lastLink = rwLinkListGetTerminator (freeList.blockList)

    while link != lastLink and None == freeEntry:
        heap = link + len(RwLLLink)

        # check the number of entries per block
        checkEntries = freeList.entriesPerBlock

        for i in range(0, heapEntries):
            heapElement = heap[i]

            # check for a free entry
            if heapElement != 0xFF:
                j = 0
                while j < 8 and checkEntries > 0:
                    mask = (0x80 >> j)
                    if (heapElement & mask) == 0:
                        aligned: "RwUInt8" = None

                        heap[i] = (heap[i] | mask)

                        # align data block
                        aligned = link + len(RwLLLink) +
                        heapEntries + freeList.alignment - 1
                        aligned = (aligned & (uintptr_t)~(freeList.alignment - 1))

                        # get the entry
                        freeEntry = aligned +
                        (((i << 3) + j) * freeList.entrySize)

                        break
                    j += 1
                    checkEntries -= 1
            else:
                checkEntries -= 8
            if None != freeEntry:
                break
        # move onto the next block
        link = rwLLLinkGetNext(link)

    # make sure an entry was found
    if None == freeEntry:
        # add new the data block
        dataBlock: "void" = None
        link: "RwLLLink" = None

        dataBlock = RwMalloc(len(RwLLLink) + heapEntries + (freeList.entriesPerBlock * freeList.entrySize) + freeList.alignment - 1, hint)
        if None == dataBlock:
            #@{ 20050513 DDonSS : Threadsafe
            # FreeList Unlock
            CS_FREELIST_UNLOCK( freeList )
            #@} DDonSS

            RWRETURN(None)

        # prepare new heap
        memset(dataBlock + len(RwLLLink), 0, heapEntries)

        # add block to block list
        link = dataBlock
        rwLinkListAddLLLink(freeList.blockList, link)

        # allocate entry
        *(dataBlock + len(RwLLLink)) = 0x80

            aligned: "RwUInt8" = None

            # align data block
            aligned = dataBlock + len(RwLLLink) +
            heapEntries + freeList.alignment - 1
            aligned = (aligned & (uintptr_t)~(freeList.alignment - 1))

            freeEntry = aligned

    # #ifdef RWDEBUG
    if freeEntry:
        memset(freeEntry, ALLOCMASK, freeList.entrySize)
    # #endif /* RWDEBUG */

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Unlock
    CS_FREELIST_UNLOCK( freeList )
    #@} DDonSS

    RWRETURN(freeEntry)











# #if (defined(DOXYGEN))
#
# \ingroup rwfreelist
# \ref RwFreeListFree is used to mark the specified entry contained
# in the given free list as unused.
# Note that this function can be coerced to call RwFree through the
# second argument to \ref RwEngineInit.
# This function is actually implemented
# as a macro that expands to either _rwFreeListFreeReal or RwFree.
#
# \param freelist  A pointer a to freelist
# \param pBlock  A pointer to a used entry.
#
# \return Returns a pointer to the free list if successful or NULL
# if there is an error.
#
# \see RwFreeListAlloc
# \see RwFreeListCreate
# \see RwFreeListPurge
# \see RwFreeListForAllUsed
# \see RwFreeListDestroy
# \see RwFreeListPurgeAllFreeLists
#
RwFreeList *
def RwFreeListFree(freelist, pBlock):
    RWAPIFUNCTION(RWSTRING("RwFreeListFree"))

    RWRETURN(None)
# #endif

RwBool: "static" = None
def FreeListBlockIsEmpty(heap, heapEntries):
    i: "RwUInt32" = None
    sum = 0

    RWFUNCTION(RWSTRING("FreeListBlockIsEmpty"))

    for i in range(0, heapEntries):
        sum += heap[i]

    RWRETURN( sum == 0 )

RwFreeList *
_rwFreeListFreeReal(RwFreeList * freeList, void *entry)
    heapEntries: "RwUInt32" = None
    dataBlock: "void" = None
    RwLLLink *link, *lastLink
    RWFUNCTION(RWSTRING("_rwFreeListFreeReal"))
    RWASSERT(_freeListModuleOpen)
    RWASSERT(freeList)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Lock
    CS_FREELIST_LOCK( freeList )
    #@} DDonSS

    heapEntries = freeList.heapSize

    # find the block
    link = rwLinkListGetFirstLLLink(freeList.blockList)
    lastLink = rwLinkListGetTerminator(freeList.blockList)

    while link != lastLink:
        dataBlock = (link + len(RwLLLink) + heapEntries)

        if entry >= dataBlock and entry <= (dataBlock + (freeList.entriesPerBlock * freeList.entrySize)):
            heap: "RwUInt8" = None
            entryIndex: "RwUInt32" = None
            heapElement: "RwUInt32" = None
            mask: "RwUInt8" = None

            # found the block now determine the entry index
            entryIndex = (entry - dataBlock) /
            freeList.entrySize

            # get the heap element and the bit mask
            heapElement = entryIndex >> 3
            mask = (0x80 >> (entryIndex - (heapElement << 3)))

            # get a pointer to the heap
            heap = link + len(RwLLLink)

            # #ifdef RWDEBUG
            if (heap[heapElement] & mask) == 0:
                RWMESSAGE((RWSTRING("entry 0x%X was not previously allocated"), entry))
            RWASSERT(heap[heapElement] & mask)
            # #endif /* RWDEBUG */

            # set the heap element as freed
            heap[heapElement] &= (~mask)

            # #ifdef RWDEBUG
            # stamp some entry for debug
            memset(entry, FREEMASK, freeList.nonAlignedEntrySize)
            # #endif /* RWDEBUG */


            # if we're allowed to free empty blocks
            if freeList.flags & rwFREELISTFLAG_FREEBLOCKS:
                # if this block is now empty
                if FreeListBlockIsEmpty(heap,heapEntries):
                    rwLinkListRemoveLLLink(link)
                    RwFree(link)

            #@{ 20050513 DDonSS : Threadsafe
            # FreeList Unlock
            CS_FREELIST_UNLOCK( freeList )
            #@} DDonSS

            RWRETURN(freeList)
        link = rwLLLinkGetNext(link)

    # the entry wasn't found
    RWMESSAGE((RWSTRING("Entry 0x%08X was not allocated from this FreeList"), entry))
    RWASSERT(False)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Unlock
    CS_FREELIST_UNLOCK( freeList )
    #@} DDonSS

    RWRETURN(None)







#
# \ingroup rwfreelist
# \ref RwFreeListPurge is used to the release the memory for any blocks
# in the specified free list that wholly contain unused entries.  It returns
# the amount of memory (in bytes) recovered.
#
# \param freeList  A pointer to free list.
#
# \return Returns the amount of memory freed, or -1 if there is an error.
#
# \see RwFreeListAlloc
# \see RwFreeListCreate
# \see RwFreeListFree
# \see RwFreeListForAllUsed
# \see RwFreeListDestroy
# \see RwFreeListPurgeAllFreeLists
#
RwInt32
def RwFreeListPurge(freeList):
    heapEntries: "RwUInt32" = None
    RwLLLink *link, *nextLink, *lastLink
    blocksFreed = 0
    RWAPIFUNCTION(RWSTRING("RwFreeListPurge"))
    RWASSERT(_freeListModuleOpen)
    RWASSERT(freeList)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Lock
    CS_FREELIST_LOCK( freeList )
    #@} DDonSS

    heapEntries = freeList.heapSize

    # find the block
    link = rwLinkListGetFirstLLLink(freeList.blockList)
    lastLink = rwLinkListGetTerminator(freeList.blockList)

    while link != lastLink:
        heap: "RwUInt8" = None

        # get a pointer to the heap
        heap = link + len(RwLLLink)

        # if this is the last block or the don't free flag is set then
        # don't free it
        rwLinkListRemoveLLLink(link)

        nextLink = rwLLLinkGetNext(link)

        if FreeListBlockIsEmpty(heap, heapEntries):
            # if this heap is totally empty then free the block
            RwFree(link)
            blocksFreed += 1
        else:
            rwLinkListAddLLLink(freeList.blockList, link)

        link = nextLink

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Unlock
    CS_FREELIST_UNLOCK( freeList )
    #@} DDonSS

    RWRETURN(blocksFreed * freeList.entrySize)











#
# \ingroup rwfreelist
# \ref RwFreeListForAllUsed is used to apply the given callback
# function to all used entries in the specified free list. The format of
# the callback function is:
# \verbatim
# void (*RwFreeListCallBack)(void *mem, void *data);
# \endverbatim
# where "data" is a pointer to user-defined data pointer to pass to the
# callback function.
#
# \param freeList  A pointer to the free list
# \param fpCallBack  A pointer to the callback to apply to call with each used block
# \param pData  A pointer to user-supplied data to pass to callback function.
#
# \return Returns pointer to the free list if successful or NULL
# if there is an error.
#
# \see RwFreeListAlloc
# \see RwFreeListCreate
# \see RwFreeListFree
# \see RwFreeListPurge
# \see RwFreeListDestroy
# \see RwFreeListPurgeAllFreeLists
#
RwFreeList *
def RwFreeListForAllUsed(freeList, fpCallBack, pData):
    heapEntries: "RwUInt32" = None
    RwLLLink *link, *lastLink, *nextLink
    RWAPIFUNCTION(RWSTRING("RwFreeListForAllUsed"))
    RWASSERT(_freeListModuleOpen)
    RWASSERT(freeList)
    RWASSERT(fpCallBack)

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Lock
    CS_FREELIST_LOCK( freeList )
    #@} DDonSS

    heapEntries = freeList.heapSize

    # for each block
    link = rwLinkListGetFirstLLLink(freeList.blockList)
    lastLink = rwLinkListGetTerminator(freeList.blockList)

    while link != lastLink:
        RwUInt8 *heap, *heapCopy
        heapElement: "RwUInt32" = None
        mask: "RwUInt8" = None
        i: "RwUInt32" = None

        # get a pointer to the heap
        heap = link + len(RwLLLink)

        #
        # Copy heap elements used flags as an RwFreeListFree
        # in the callback can mash them if it (rightly) frees the whole block,
        # yet we may go on looping over them when they're dead.
        # (I really don't like the idea of the callback calling RwFreeListFree, but the old implementation used to support it.)
        heapCopy = RwMalloc(heapEntries, rwMEMHINTDUR_FUNCTION)
        if not heapCopy:
            #@{ 20050513 DDonSS : Threadsafe
            # FreeList Unlock
            CS_FREELIST_UNLOCK( freeList )
            #@} DDonSS

            RWRETURN(None)
        memcpy(heapCopy, heap, heapEntries)

        #
        # Store pointer to next link now, as some rw code
        # apparently expects to be able to remove links from the list
        # in the callback function via RwFreeListFree (!)
        nextLink = rwLLLinkGetNext(link)

        # check each heap element for used entries
        for i in range(0, heapEntries):
            heapElement = heapCopy[i]
            if heapElement != 0:
                # there's a used entry in here somewhere
                j: "RwUInt32" = None
                for j in range(0, 8):
                    mask = (0x80 >> j)
                    if (heapElement & mask) != 0:
                        # this one's used, what's the address of the element?
                        RwUInt8 *aligned, *entry

                        # align data block
                        aligned = link + len(RwLLLink) +
                        heapEntries + freeList.alignment - 1
                        aligned = (aligned & (uintptr_t)~(freeList.alignment - 1))

                        # get the entry
                        entry = aligned +
                        (((i << 3) + j) * freeList.entrySize)

                        # varsagod
                        fpCallBack(entry, pData)

        RwFree(heapCopy)

        link = nextLink

    #@{ 20050513 DDonSS : Threadsafe
    # FreeList Unlock
    CS_FREELIST_UNLOCK( freeList )
    #@} DDonSS

    RWRETURN(freeList)











#
# \ingroup rwfreelist
# \ref RwFreeListPurgeAllFreeLists is used to purge all free lists in
# the system.  It returns the amount of memory freed as a result.
#
# \return Returns the amount of memory freed if successful, or -1 if there is an
# error.
#
# \see RwFreeListAlloc
# \see RwFreeListCreate
# \see RwFreeListFree
# \see RwFreeListPurge
# \see RwFreeListDestroy
# \see RwFreeListForAllUsed
#
RwInt32
def RwFreeListPurgeAllFreeLists():
    memoryFreed = 0
    RwLLLink *cur, *end
    RWAPIFUNCTION(RWSTRING("RwFreeListPurgeAllFreeLists"))

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Lock
    CS_MASTERFREELIST_LOCK()
    #@} DDonSS

    cur = rwLinkListGetFirstLLLink(_freeListList)
    end = rwLinkListGetTerminator(_freeListList)
    while cur != end:
        # Purge this list
        RwFreeList * const freeList = ( rwLLLinkGetData(cur, RwFreeList, link) )

        thisMemoryFreed = RwFreeListPurge(freeList)

        if 0 < thisMemoryFreed:
            memoryFreed += thisMemoryFreed

        # Get next
        cur = rwLLLinkGetNext(cur)

    #@{ 20050513 DDonSS : Threadsafe
    # _freeListList, _masterFreeList Unlock
    CS_MASTERFREELIST_UNLOCK()
    #@} DDonSS

    RWRETURN(memoryFreed)

# This is just a call to malloc which accepts memory hint too
static void *
def HMalloc(size, __RWUNUSED__):
    RWFUNCTION(RWSTRING("HMalloc"))
    RWRETURN(malloc(size))

# This is just a call to realloc which accepts memory hint too
static void *
def HRealloc(mem, newSize, __RWUNUSED__):
    RWFUNCTION(RWSTRING("HRealloc"))
    RWRETURN(realloc(mem, newSize))

# This is just a call to calloc which accepts memory hint too
static void *
def HCalloc(numObj, sizeObj, __RWUNUSED__):
    RWFUNCTION(RWSTRING("HCalloc"))
    RWRETURN(calloc(numObj, sizeObj))

RwBool
_rwMemoryOpen(const RwMemoryFunctions * memFuncs)
    RWFUNCTION(RWSTRING("_rwMemoryOpen"))

    if not _rwFreeListModuleOpen():
        RWRETURN(False)

    # #if (defined(RWDEBUG))
    RWSRCGLOBAL(freeListExtraDebug) = False
    # #endif /* defined(RWDEBUG) */

    if memFuncs:
        # Install user specified memory system
        RWSRCGLOBAL(memoryFuncs) = *memFuncs
    else:
        # Install an ANSI memory system
        RWSRCGLOBAL(memoryFuncs).rwmalloc = HMalloc
        RWSRCGLOBAL(memoryFuncs).rwfree = free
        RWSRCGLOBAL(memoryFuncs).rwrealloc = HRealloc
        RWSRCGLOBAL(memoryFuncs).rwcalloc = HCalloc

    RWRETURN(True)





void
_rwMemoryClose(void)
    RWFUNCTION(RWSTRING("_rwMemoryClose"))

    _rwFreeListModuleClose()

    RWRETURNVOID()



#
# \ingroup memoryfileinterface
# \ref RwOsGetMemoryInterface is used to retrieve the memory functions
# used by RenderWare. The application can install any alternative interface
# that is compliant with RenderWare functions.
#
# If an application wishes to completely overload the memory interface then
# this can be achieved via the \ref RwEngineInit API function which guarantees
# that the overload takes place before any memory allocation. The memory
# function pointers should not be manipulated directly.
#
# Note that since RenderWare allocates and frees memory in an asynchronous
# fashion it is not possible to install a completely different memory handler
# once the library has been initialized. It is, however, possible to install
# a daisy chained handler that gathers statistics before calling the default.
#
# \return Returns pointer to a \ref RwMemoryFunctions value containing pointers
# to memory access functions. The elements of this structure may be modified
# directly to install an alternative memory interface.
#
# \see RwEngineInit, RwMemoryFunctions.
RwMemoryFunctions *
def RwOsGetMemoryInterface():
    RWAPIFUNCTION(RWSTRING("RwOsGetMemoryInterface"))

    RWRETURN(RWSRCGLOBAL(memoryFuncs))
