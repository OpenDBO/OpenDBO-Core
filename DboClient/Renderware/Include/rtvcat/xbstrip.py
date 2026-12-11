# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtvcat/xbstrip.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtvcat/xbstrip.cpp` (1507 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# File: XBStrip.cpp
#
# Desc: Tristrip routines (which convert a mesh into a list of optimized
#       triangle strips).
#
# Hist: 02.01.01 - New for March XDK release
#       06.10.01 - Revised algorithm for better cache performance
#       02.14.01 - Fixed some memory leaks
#
# Copyright (c) Microsoft Corporation. All rights reserved.
#-----------------------------------------------------------------------------

import stdio  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import algorithm_.._this_is_the_stl_header_for_the_sort_template  # surely this is on PyPI
import assert  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from xbstrip import *  # noqa: F403 (it is fine)




# Cache size to optimize for.  The actual cache size is 24, but it is in
# general not good to use the oldest 6 entries.
CACHE_SIZE = 18


# Estimated length of the vertex shader to use when comparing the cost of
# different stripifications.
SHADER_CYCLES = 20




#-----------------------------------------------------------------------------
# structs
#-----------------------------------------------------------------------------
# typedef RwUInt16 (*TRIANGLELIST)[3]


@dataclass  # was a struct
class TRIANGLEINFO:
    self.neighbortri = [None] * 3  # was int[3]  # Triangle sharing edge (i,i+1), or -1
    self.neighboredge = [None] * 3  # was int[3]  # Edge (j,j+1) of neighboring triangle.




#-----------------------------------------------------------------------------
# Name: struct CStrip
# Desc: A single triangle strip. After a mesh is stripified, it typically is
#       composed of several of these.
#-----------------------------------------------------------------------------
@dataclass  # was a struct
class CStrip:
    self.m_bIsStripCW: "RwBool" = None

    self.m_dwNumTriangles: "RwUInt32" = None
    self.m_pTriangles: "int" = None

    self.m_dwNumIndices: "RwUInt32" = None
    self.m_pIndices: "RwUInt16" = None

    self.m_dwNumNeighbors: "RwUInt32" = None

    def __init__(self, num_tris, num_indices):
        m_dwNumTriangles = num_tris
        m_pTriangles = int[ num_tris ]

        m_dwNumIndices = num_indices
        m_pIndices = RwUInt16[ num_indices ]

    def __del__(self):
        del m_pTriangles
        del m_pIndices




#-----------------------------------------------------------------------------
# Name: struct CSubStrip
# Desc: A structure that specifies part of a strip in a striplist.
#-----------------------------------------------------------------------------
@dataclass  # was a struct
class CSubStrip:
    self.m_iStrip: "int" = None  # Index into striplist.
    self.m_iStart: "int" = None  # Starting triangle index
    self.m_iEnd: "int" = None  # Ending triangle index.




#-----------------------------------------------------------------------------
# Name: struct CStripList
# Desc: A list of triangle strips.
#-----------------------------------------------------------------------------
@dataclass  # was a struct
class CStripList:
    self.m_pStrips: "CStrip" = None
    self.m_dwNumStrips: "RwUInt32" = None

    def begin(self) -> "CStrip":
        return (m_dwNumStrips) ? m_pStrips[0] : None

    def RemoveStripFromList(self, pStrip) -> None:
        for i in range(0, m_dwNumStrips):
            if m_pStrips[i] == pStrip:
                del m_pStrips[i]
                m_dwNumStrips -= 1

                while i < m_dwNumStrips:
                    m_pStrips[i] = m_pStrips[i+1]
                    i += 1
                break

    def RemoveFirst(self) -> None:
        RemoveStripFromList( m_pStrips[0] )

    def AddStripToList(self, pStrip) -> None:
        m_pStrips[m_dwNumStrips += 1] = pStrip

    def __init__(self, dwMaxSize):
        m_pStrips = CStrip*[dwMaxSize]
        m_dwNumStrips = 0

    def __del__(self):
        for i in range(0, m_dwNumStrips):
            del m_pStrips[i]

        del m_pStrips




#-----------------------------------------------------------------------------
# Class used to vertices for locality of access.
#-----------------------------------------------------------------------------
@dataclass  # was a struct
class SortEntry:
    self.iFirstUsed: "int" = None
    self.iOrigIndex: "int" = None

    # Define the < operator, which is needed for the STL sort() routine.
    def __operator__3c__(self, rhs) -> "RwBool":
        return iFirstUsed < rhs.iFirstUsed




#-----------------------------------------------------------------------------
# Name:
# Desc: vertex cache class
#-----------------------------------------------------------------------------
class CVertCache:
    # public:  (we are all consenting adults here)
    def __init__(self):
        Reset()
    def __del__(self):
        pass

    # Reset cache
    def Reset(self) -> None:
        m_iCachePtr = 0
        m_cachehits = 0
        memset( m_rgCache, 0xff, len(m_rgCache) )

    # Add vertindex to cache
    def Add(self, strip, vertindex) -> "int": ...

    # Check if a vert is in the cache.
    def IsCached(self, vertindex) -> "RwBool":
        for iCache in range(0, CACHE_SIZE):
            if vertindex == m_rgCache[iCache]:
                # Item is in the cache
                return True

        return False

    # Check if a vert uses one of the last two cached verts.
    def IsOld(self, vertindex) -> "RwBool":
        if vertindex == m_rgCache[m_iCachePtr]:
            # Item is in the cache
            return True

        return False

    def NumCacheHits(self) -> "int":
        return m_cachehits

    # private:  (we are all consenting adults here)
    self.m_cachehits: "int" = None  # current # of cache hits
    self.m_rgCache = [None] * CACHE_SIZE  # was RwUInt16[CACHE_SIZE]  # vertex cache
    self.m_rgCacheStrip = [None] * CACHE_SIZE  # was int[CACHE_SIZE]  # strip # which added or re-used vert
    self.m_iCachePtr: "int" = None  # fifo ptr
    self.m_bReUsed = [None] * CACHE_SIZE  # was bool[CACHE_SIZE]  # true if vert was re-used.




#-----------------------------------------------------------------------------
# Name:
# Desc: main stripper class
#-----------------------------------------------------------------------------
class CStripper:
    # public:  (we are all consenting adults here)
    self.m_dwNumTris: "int" = None  # # tris
    self.m_pTriangles: "TRIANGLELIST" = None  # trilist

    self.m_pTriInfo: "TRIANGLEINFO" = None  # tri edge, neighbor info
    self.m_pUsed: "int" = None  # tri used flag

    # ctors/dtors
    def __init__(self, dwNumtris, pTriangles): ...
    def __del__(self): ...

    # initialize tri info
    def InitTriangleInfo(self, tri, vert) -> None: ...

    # get maximum length strip from tri/vert
    def CreateStrip(self, tri, vert, maxlen, pswaps, bLookAhead, bNonSequential, bStartCW, pTris) -> "int": ...

    # Turn a list of triangles into indices.
    def CreateIndices(self, bStartCW, iNumTriangles, pTriangles, pStripVerts) -> "int": ...

    # stripify entire mesh
    def BuildStrips(self, pStripList, maxlen, bLookAhead, bNonSequential, bSwapOrientation) -> None: ...

    # blast strip indices to ppstripindices
    def CreateManyStrips(self, pstriplist, ppstripindices) -> "int": ...
    def CreateLongStrip(self, pstriplist, ppstripindices) -> "int": ...
    def CreateCachedStrip(self, pstriplist, ppstripindices) -> "int": ...

    # find the best cached strip.
    def FindBestCachedStrip(self, pStripList, VertexCache) -> "CStrip": ...

    def GetNeighborCount(self, tri) -> "int":
        count = 0
        for vert in range(0, 3):
            neighbortri = m_pTriInfo[tri].neighbortri[vert]
            count += (neighbortri != -1) and not m_pUsed[neighbortri]
        return count




#-----------------------------------------------------------------------------
# Name: CreateStrip()
# Desc: Get maximum length of strip starting at tri/vert
#-----------------------------------------------------------------------------
def CreateStrip(self, tri, vert, maxlen, pswaps, bLookAhead, bNonSequential, bStartCW, pTris) -> "int":
    *pswaps = 0

    # this guy has already been used?
    if m_pUsed[tri]:
        return 0

    # mark tri as used
    m_pUsed[tri] = 1

    swaps = 0

    # add first tri
    iNumTris = 0
    pTris[iNumTris += 1] = tri

    bStartCW = not bStartCW

    # get next tri information
    edge = (bStartCW ? vert + 2 : vert + 1) % 3
    nexttri = m_pTriInfo[tri].neighbortri[edge]
    nextvert = m_pTriInfo[tri].neighboredge[edge]

    # start building the strip until we run out of room or indices
    for stripcount in range(3, maxlen):
        # dead end?
        if nexttri == -1 or m_pUsed[nexttri]:
            break

        # move to next tri
        tri = nexttri
        vert = nextvert

        # toggle orientation
        bStartCW = not bStartCW

        # find the next natural edge
        edge = (bStartCW ? vert + 2 : vert + 1) % 3
        nexttri = m_pTriInfo[tri].neighbortri[edge]
        nextvert = m_pTriInfo[tri].neighboredge[edge]

        bSwap = False
        if nexttri == -1 or m_pUsed[nexttri]:
            # if the next tri is a dead end - try swapping orientation
            bSwap = True
        elif bLookAhead:
            # try a swap and see who our new neighbor would be
            edgeswap = (bStartCW ? vert + 1 : vert + 2) % 3
            nexttriswap = m_pTriInfo[tri].neighbortri[edgeswap]
            nextvertswap = m_pTriInfo[tri].neighboredge[edgeswap]

            if nexttriswap != -1 and not m_pUsed[nexttriswap]:
                # if the swap neighbor has a lower count, change directions
                if GetNeighborCount(nexttriswap) < GetNeighborCount(nexttri):
                    bSwap = True
                elif GetNeighborCount(nexttriswap) == GetNeighborCount(nexttri):
                    # if they have the same number of neighbors - check their neighbors
                    edgeswap = (bStartCW ? nextvertswap + 2 : nextvertswap + 1) % 3
                    nexttriswap = m_pTriInfo[nexttriswap].neighbortri[edgeswap]

                    edge1 = (bStartCW ? nextvert + 1 : nextvert + 2) % 3
                    nexttri1 = m_pTriInfo[nexttri].neighbortri[edge1]

                    if nexttri1 == -1 or m_pUsed[nexttri1]:
                        # natural winding order leads us to a dead end so turn
                        bSwap = True
                    elif nexttriswap != -1 and not m_pUsed[nexttriswap]:
                        # check neighbor counts on both directions and swap if it's better
                        if GetNeighborCount(nexttriswap) < GetNeighborCount(nexttri1):
                            bSwap = True

        if bSwap and bNonSequential:
            # we've been told to change directions so make sure we actually can
            # and then add the swap vertex
            edgeswap = (bStartCW ? vert + 1 : vert + 2) % 3
            nexttri = m_pTriInfo[tri].neighbortri[edgeswap]
            nextvert = m_pTriInfo[tri].neighboredge[edgeswap]

            if nexttri != -1 and not m_pUsed[nexttri]:
                stripcount += 1
                swaps += 1
                bStartCW = not bStartCW

        pTris[iNumTris += 1] = tri

        # mark triangle as used
        m_pUsed[tri] = 1

    # clear the used flags
    for j in range(0, iNumTris):
        m_pUsed[pTris[j]] = 0

    # return swap count and striplen
    *pswaps = swaps

    return iNumTris




#-----------------------------------------------------------------------------
# Name: CStripper::CreateIndices()
# Desc: Make strip indices from triangle list.
#-----------------------------------------------------------------------------
def CreateIndices(self, bStartCW, iNumTriangles, pTriangles, pStripVerts) -> "int":
    stripcount = 0
    bCW = bStartCW
    in_edge = -1

    for i in range(0, iNumTriangles):
        out_edge: "int" = None

        tri = pTriangles[i]

        # get next tri information
        if i < iNumTriangles-1:
            nexttri = pTriangles[i+1]

            for out_edge in range(0, 3):
                if m_pTriInfo[tri].neighbortri[out_edge] == nexttri:
                    break
        else:
            out_edge = (bCW ? (in_edge + 1) : (in_edge + 2)) % 3

        if i == 0:
            if bCW:
                pStripVerts[0] = m_pTriangles[tri][(out_edge + 2) % 3]
                pStripVerts[1] = m_pTriangles[tri][(out_edge + 0) % 3]
                pStripVerts[2] = m_pTriangles[tri][(out_edge + 1) % 3]
            else:
                pStripVerts[0] = m_pTriangles[tri][(out_edge + 2) % 3]
                pStripVerts[1] = m_pTriangles[tri][(out_edge + 1) % 3]
                pStripVerts[2] = m_pTriangles[tri][(out_edge + 0) % 3]

            stripcount = 3
        else:
            if out_edge == (bCW ? (in_edge + 1) : (in_edge + 2)) % 3:
                # In order.
                pStripVerts[stripcount += 1] = m_pTriangles[tri][(in_edge + 2) % 3]
            else:
                # Swap.
                if bCW:
                    pStripVerts[stripcount += 1] = m_pTriangles[tri][(in_edge + 0) % 3]
                    pStripVerts[stripcount += 1] = m_pTriangles[tri][(in_edge + 2) % 3]
                else:
                    pStripVerts[stripcount += 1] = m_pTriangles[tri][(in_edge + 1) % 3]
                    pStripVerts[stripcount += 1] = m_pTriangles[tri][(in_edge + 2) % 3]

                bCW = not bCW

        in_edge = m_pTriInfo[tri].neighboredge[out_edge]
        bCW = not bCW

    return stripcount




#-----------------------------------------------------------------------------
# Name: FindBestStrip()
# Desc: Given a striplist and current cache state, pick the best next strip
#-----------------------------------------------------------------------------
def FindBestStrip(pStripList, VertexCache) -> "CStrip":
    if 0 == pStripList.m_dwNumStrips:
        return None

    ppBestStrip = pStripList.begin()
    dwBestStripLen = (*ppBestStrip).m_dwNumIndices
    bStartCW = (*ppBestStrip).m_bIsStripCW
    bBestStripFlipped = False
    MaxCacheHits = -1

    # Go through all the other strips looking for the best caching
    for i in range(0, pStripList.m_dwNumStrips):
        pStrip = pStripList.m_pStrips[i]
        dwStripLen = pStrip.m_dwNumIndices
        bStripFlipped = False

        # Check cache if this strip is the same type as us (ie: cw/odd)
        if ( pStrip.m_bIsStripCW == bStartCW) and ( (dwBestStripLen & 0x1) == (dwStripLen & 0x1) ):
            # Copy current state of cache
            NewVertexCache = VertexCache

            # Figure out what this guy would do to our cache
            for ivert in range(0, dwStripLen):
                NewVertexCache.Add( 2, pStrip.m_pIndices[ivert] )

            # For even length strips - see if we can get better cache hits
            # if we reverse the vertex cache contents
            if not (dwStripLen & 0x1):
                # Create a copy of the vertex cache, with all vertices flipped
                FlippedVertexCache = VertexCache
                while True:  # was: for(int ivert = pStrip->m_dwNumIndices-1; ivert >= 0; ivert--)  TODO(snake): figure out what this loop does
                    FlippedVertexCache.Add( 2, pStrip.m_pIndices[ivert] )

                # Accept the flipped cache if it gives us more cahce hits
                if FlippedVertexCache.NumCacheHits() > NewVertexCache.NumCacheHits():
                    NewVertexCache = FlippedVertexCache
                    bStripFlipped = True

            # Record the best number of cache hits to date
            NumCacheHits = NewVertexCache.NumCacheHits() - VertexCache.NumCacheHits()

            if NumCacheHits > MaxCacheHits:
                MaxCacheHits = NumCacheHits
                ppBestStrip = pStripList.m_pStrips[i]
                dwBestStripLen = dwStripLen  #? added by mikey
                bBestStripFlipped = bStripFlipped

    if bBestStripFlipped:
        pStrip = *ppBestStrip
        first = 0
        last = pStrip.m_dwNumIndices - 1

        while first < last:
            # Swap vertex indices
            temp = pStrip.m_pIndices[first]
            pStrip.m_pIndices[first] = pStrip.m_pIndices[last]
            pStrip.m_pIndices[last] = temp
            first += 1
            last -= 1

    # Make sure we keep the list in order and always pull off
    # the first dude.
    if ppBestStrip != pStripList.begin():
        # Swap strips
        temp = (*ppBestStrip)
        (*ppBestStrip) = (*pStripList.begin())
        (*pStripList.begin()) = temp

    return pStripList.begin()




#-----------------------------------------------------------------------------
# Name: CStripper::FindBestCachedStrip()
# Desc: Given a striplist and current cache state, pick the best next strip
#-----------------------------------------------------------------------------
def FindBestCachedStrip(self, pStripList, VertexCache) -> "CStrip":
    if 0 == pStripList.m_dwNumStrips:
        return None

    ppBestStrip = pStripList.begin()

    bBestStripFlipped = False

    MaxCacheHits = -1

    dwBestNeighborCount = (*ppBestStrip).m_dwNumNeighbors

    # Go through all the other strips looking for the best caching
    for i in range(0, pStripList.m_dwNumStrips):
        pStrip = pStripList.m_pStrips[i]
        dwStripLen = pStrip.m_dwNumIndices
        bStripFlipped = False

        # Copy current state of cache
        NewVertexCache = VertexCache

        # Figure out what this guy would do to our cache
        for ivert in range(0, dwStripLen):
            NewVertexCache.Add( 2, pStrip.m_pIndices[ivert] )

        # See if we can get better cache hits if we reverse the order we draw
        # the strip in.
        if True:  # scoped block (python does not have those, so here is an if)
            # Create a copy of the vertex cache, with all vertices flipped
            FlippedVertexCache = VertexCache
            while True:  # was: for(int ivert = pStrip->m_dwNumIndices-1; ivert >= 0; ivert--)  TODO(snake): figure out what this loop does
                FlippedVertexCache.Add( 2, pStrip.m_pIndices[ivert] )

            # Accept the flipped cache if it gives us more cahce hits
            if FlippedVertexCache.NumCacheHits() > NewVertexCache.NumCacheHits():
                NewVertexCache = FlippedVertexCache
                bStripFlipped = True

        # Record the best number of cache hits to date
        NumCacheHits = NewVertexCache.NumCacheHits() - VertexCache.NumCacheHits()

        if NumCacheHits > MaxCacheHits:
            MaxCacheHits = NumCacheHits
            ppBestStrip = pStripList.m_pStrips[i]
            bBestStripFlipped = bStripFlipped
            dwBestNeighborCount = pStripList.m_pStrips[i].m_dwNumNeighbors
        elif NumCacheHits == MaxCacheHits and pStripList.m_pStrips[i].m_dwNumNeighbors < dwBestNeighborCount:
            ppBestStrip = pStripList.m_pStrips[i]
            bBestStripFlipped = bStripFlipped
            dwBestNeighborCount = pStripList.m_pStrips[i].m_dwNumNeighbors

    if bBestStripFlipped:
        pStrip = *ppBestStrip
        first = 0
        last = pStrip.m_dwNumIndices - 1

        while first < last:
            # Swap vertex indices
            temp = pStrip.m_pIndices[first]
            pStrip.m_pIndices[first] = pStrip.m_pIndices[last]
            pStrip.m_pIndices[last] = temp
            first += 1
            last -= 1

        # We must also reverse the starting winding for odd length strips.
        if (pStrip.m_dwNumIndices & 0x1):
            pStrip.m_bIsStripCW = not pStrip.m_bIsStripCW

    # Make sure we keep the list in order and always pull off
    # the first dude.
    if ppBestStrip != pStripList.begin():
        # Swap strips
        temp = (*ppBestStrip)
        (*ppBestStrip) = (*pStripList.begin())
        (*pStripList.begin()) = temp

    return pStripList.begin()




#-----------------------------------------------------------------------------
# Name: CStripper::CreateManyStrips()
# Desc: Don't merge the strips - just blast em into the stripbuffer one by one
#       (useful for debugging)
#-----------------------------------------------------------------------------
def CreateManyStrips(self, pStripList, ppStripIndices) -> "int":
    # Count the number of indices. Allow room for each of the strips size
    # plus the final 0
    dwIndexCount = pStripList.m_dwNumStrips + 1

    # We're storing the strips in [size1 i1 i2 i3][size2 i4 i5 i6][0] format
    for i in range(0, pStripList.m_dwNumStrips):
        # Add striplength plus potential degenerate to swap ccw --> cw
        dwIndexCount += pStripList.m_pStrips[i].m_dwNumIndices + 1

    # Alloc the space for all this stuff
    pStripIndices = RwUInt16[dwIndexCount]
    dwNumStripIndices = 0
    VertexCache: "CVertCache" = None

    # Loop through all strips
    ppStrip = pStripList.begin()

    while pStripList.m_dwNumStrips > 0:
        pStrip = *ppStrip

        if not pStrip.m_bIsStripCW:
            # add an extra index if it's ccw
            pStripIndices[dwNumStripIndices += 1] = pStrip.m_dwNumIndices + 1
            pStripIndices[dwNumStripIndices += 1] = pStrip.m_pIndices[0]
        else:
            # add the strip length
            pStripIndices[dwNumStripIndices += 1] = pStrip.m_dwNumIndices

        # add all the strip indices
        for i in range(0, pStrip.m_dwNumIndices):
            pStripIndices[dwNumStripIndices += 1] = pStrip.m_pIndices[i]
            VertexCache.Add( 1, pStrip.m_pIndices[i] )

        # free this guy and pop him off the list
        pStripList.RemoveFirst()

        # Get the next best strip
        ppStrip = FindBestStrip( pStripList, VertexCache )

    # add terminating zero
    pStripIndices[dwNumStripIndices += 1] = 0
    (*ppStripIndices) = pStripIndices

    return dwNumStripIndices




#-----------------------------------------------------------------------------
# Name: CStripper::CreateLongStrip()
# Desc: Merge striplist into one big uberlist with (hopefully) optimal caching
#-----------------------------------------------------------------------------
def CreateLongStrip(self, pStripList, ppwStripIndices) -> "int":
    # Allow room for one strip length plus a possible 3 extra indices per
    # concatenated strip list plus the final 0
    dwIndexCount = (pStripList.m_dwNumStrips * 3) + 2

    # We're storing the strips in [size1 i1 i2 i3][size2 i4 i5 i6][0] format
    for i in range(0, pStripList.m_dwNumStrips):
        dwIndexCount += pStripList.m_pStrips[i].m_dwNumIndices

    # Alloc the space for all this stuff
    pStripIndices = RwUInt16[dwIndexCount]
    dwNumStripIndices = 0
    VertexCache: "CVertCache" = None

    # Add first strip
    ppStrip = pStripList.begin()
    pStrip = *ppStrip

    # Note: first strip should be cw

    for ivert in range(0, pStrip.m_dwNumIndices):
        pStripIndices[dwNumStripIndices += 1] = pStrip.m_pIndices[ivert]
        VertexCache.Add( 1, pStrip.m_pIndices[ivert] )

    # Kill first dude
    pStripList.RemoveStripFromList( ppStrip )

    # Add all the others
    while pStripList.m_dwNumStrips:
        ppStrip = FindBestStrip( pStripList, VertexCache )
        pStrip = *ppStrip
        wLastVertex = pStripIndices[dwNumStripIndices - 1]
        wFirstVertex = pStrip.m_pIndices[0]

        if wFirstVertex != wLastVertex:
            # Add degenerate from last strip
            pStripIndices[dwNumStripIndices += 1] = wLastVertex

            # Add degenerate from our strip
            pStripIndices[dwNumStripIndices += 1] = wFirstVertex

        # If we're not orientated correctly, we need to add a degenerate
        if pStrip.m_bIsStripCW != not (dwNumStripIndices & 0x1):
            # This shouldn't happen - we're currently trying very hard
            # to keep everything oriented correctly.
            pStripIndices[dwNumStripIndices += 1] = wFirstVertex

        # Add these verts
        for ivert in range(0, pStrip.m_dwNumIndices):
            pStripIndices[dwNumStripIndices += 1] = pStrip.m_pIndices[ivert]
            VertexCache.Add( 1, pStrip.m_pIndices[ivert] )

        # Free these guys
        pStripList.RemoveStripFromList( ppStrip )

    (*ppwStripIndices) = pStripIndices
    return dwNumStripIndices




#-----------------------------------------------------------------------------
# Name: CStripper::CreateCachedStrip()
# Desc: Merge striplist into one big uberlist with (hopefully) optimal caching
#-----------------------------------------------------------------------------
def CreateCachedStrip(self, pStripList, ppwStripIndices) -> "int":
    i: "RwUInt32" = None
    pTempVerts = [None] * CACHE_SIZE*4  # was RwUInt16[CACHE_SIZE*4]

    # Split up the strips into cache friendly pieces.
    pNewList = CStripList(m_dwNumTris)

    while pStripList.m_dwNumStrips:
        ppStrip = pStripList.begin()
        pStrip = *ppStrip

        start = 0
        ssize = pStrip.m_dwNumTriangles

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            dsize = ssize

            if dsize > CACHE_SIZE:
                dsize = CACHE_SIZE

            j = pNewList.m_dwNumStrips += 1

            # Create temp triaingle list/index list.
            num_indices = CreateIndices( pStrip.m_bIsStripCW, dsize, pStrip.m_pTriangles + start, pTempVerts )

            # Make new strip.
            pNewList.m_pStrips[j] = CStrip( dsize, num_indices )

            pNewList.m_pStrips[j].m_bIsStripCW = pStrip.m_bIsStripCW

            # Copy triangles.
            memcpy( pNewList.m_pStrips[j].m_pTriangles, pStrip.m_pTriangles + start, dsize * len(int) )

            # Copy indices.
            memcpy( pNewList.m_pStrips[j].m_pIndices, pTempVerts, num_indices * len(RwUInt16) )

            start += dsize
            ssize -= dsize
        while ssize > 0:

            pStripList.RemoveStripFromList( ppStrip )

    # Count the number of adjacent triangles to each strip.
    # an edge of the mesh.
    for i in range(0, pNewList.m_dwNumStrips):
        pStrip = pNewList.m_pStrips[i]

        count = 0

        for j in range(0, pStrip.m_dwNumTriangles):
            # Count the number of neighbors.
            for vert in range(0, 3):
                if m_pTriInfo[pStrip.m_pTriangles[j]].neighbortri[vert] != -1:
                    count += 1

        pStrip.m_dwNumNeighbors = count

    # Should we remove/ignore very small strips?

    # Allow room for one strip length plus a possible 3 extra indices per
    # concatenated strip list plus the final 0
    dwIndexCount = (pNewList.m_dwNumStrips * 3) + 2

    # We're storing the strips in [size1 i1 i2 i3][size2 i4 i5 i6][0] format
    for i in range(0, pNewList.m_dwNumStrips):
        dwIndexCount += pNewList.m_pStrips[i].m_dwNumIndices

    # Alloc the space for all this stuff
    pStripIndices = RwUInt16[dwIndexCount]
    dwNumStripIndices = 0
    VertexCache: "CVertCache" = None

    # Add the strips.
    while pNewList.m_dwNumStrips:
        ppStrip = FindBestCachedStrip( pNewList, VertexCache )
        pStrip = *ppStrip

        wFirstVertex = pStrip.m_pIndices[0]

        ivert = 0

        if dwNumStripIndices > 0:
            wLastVertex = pStripIndices[dwNumStripIndices - 1]

            assert( dwNumStripIndices > 2 )

            if wLastVertex == pStrip.m_pIndices[1] and pStripIndices[dwNumStripIndices - 2] == wFirstVertex and pStrip.m_bIsStripCW == not (dwNumStripIndices & 0x1):
                # We are re-stitching strips together, so skip the first two
                # verts of this strip.
                ivert = 2
            elif wFirstVertex != wLastVertex:
                # Add degenerate from last strip
                pStripIndices[dwNumStripIndices += 1] = wLastVertex

                # Add degenerate from our strip
                pStripIndices[dwNumStripIndices += 1] = wFirstVertex

        # If we're not orientated correctly, we need to add a degenerate
        if pStrip.m_bIsStripCW != not (dwNumStripIndices & 0x1):
            pStripIndices[dwNumStripIndices += 1] = wFirstVertex

        # Add these verts and update cache.
        while ivert < pStrip.m_dwNumIndices:
            pStripIndices[dwNumStripIndices] = pStrip.m_pIndices[ivert]
            VertexCache.Add( 1, pStrip.m_pIndices[ivert] )
            dwNumStripIndices += 1
            ivert += 1

        # Free these guys
        pNewList.RemoveStripFromList( ppStrip )

    del pNewList

    (*ppwStripIndices) = pStripIndices
    return dwNumStripIndices




#-----------------------------------------------------------------------------
# Name: CStripper::BuildStrips()
# Desc: Build a (hopefully) optimal set of strips from a trilist
#-----------------------------------------------------------------------------
def BuildStrips(self, pStripList, maxlen, bLookAhead, bNonSequential, bSwapOrientation) -> None:
    # temp indices storage
    cNumTmpVerts = 1024
    pStripVerts = [None] * cNumTmpVerts + 1  # was RwUInt16[cNumTmpVerts + 1]
    pStripTris = [None] * cNumTmpVerts + 1  # was int[cNumTmpVerts + 1]

    # clear all the used flags for the tris
    memset( m_pUsed, 0, m_dwNumTris * len(m_pUsed[0]) )

    bStartCW = True

    while True:
        besttri: "int" = None
        bestvert: "int" = None
        bestratio = 2.0
        bestneighborcount = RwInt32MAXVAL
        tri: "int" = None  #. vs2005 error fix. by nonstopdj.

        for tri in range(0, m_dwNumTris):
            # if used the continue
            if m_pUsed[tri]:
                continue

            # get the neighbor count
            curneighborcount = GetNeighborCount(tri)

            # push all the singletons to the very end
            if not curneighborcount:
                curneighborcount = 4

            # if this guy has more neighbors than the current best - bail
            if curneighborcount > bestneighborcount:
                continue

            # try starting the strip with each of this tris verts
            for vert in range(0, 3):
                swaps: "int" = None
                num_tris = CreateStrip( tri, vert, maxlen, swaps, bLookAhead, bNonSequential, bStartCW, pStripTris )

                len = 2 + num_tris + swaps
                ratio = (len == 3) ? 1.0 : swaps / len

                # check if this ratio is better than what we've already got for
                # this neighborcount
                if (curneighborcount < bestneighborcount) or (curneighborcount == bestneighborcount and ratio < bestratio):
                    bestneighborcount = curneighborcount
                    besttri = tri
                    bestvert = vert
                    bestratio = ratio


        # no strips found?
        if bestneighborcount == RwInt32MAXVAL:
            break

        # recreate this strip
        swaps: "int" = None
        num_tris = CreateStrip( besttri, bestvert, maxlen, swaps, bLookAhead, bNonSequential, bStartCW, pStripTris )

        # Mark the tris on the best strip as used
        for tri in range(0, num_tris):
            m_pUsed[pStripTris[tri]] = 1

        # Make the indices from the triangle verts.
        num_indices = CreateIndices( bStartCW, num_tris, pStripTris, pStripVerts )

        # Create a new CStrip and stuff in the list.
        pStrip = CStrip( num_tris, num_indices )

        pStrip.m_bIsStripCW = bStartCW

        for j in range(0, num_tris):
            pStrip.m_pTriangles[j] = pStripTris[j]

        for k in range(0, num_indices):
            pStrip.m_pIndices[k] = pStripVerts[k]

        # Store the CStrip
        pStripList.AddStripToList( pStrip )

        if bSwapOrientation:
            # if strip was odd - swap orientation
            if (num_indices & 0x1):
                bStartCW = not bStartCW




#-----------------------------------------------------------------------------
# Name: CStripper::InitTriangleInfo()
# Desc: Initialize triangle information (edges, #neighbors, etc.)
#-----------------------------------------------------------------------------
def InitTriangleInfo(self, tri, vert) -> None:
    ptriverts = &m_pTriangles[tri + 1][0]
    vert1 = m_pTriangles[tri][(vert + 1) % 3]
    vert2 = m_pTriangles[tri][vert]

    while True:  # was: for(int itri = tri + 1; itri < m_dwNumTris; itri++, ptriverts += 3)  TODO(snake): figure out what this loop does
        if m_pUsed[itri] != 0x7:
            for ivert in range(0, 3):
                if ( ptriverts[ivert] == vert1) and ( ptriverts[(ivert + 1) % 3] == vert2 ):
                    # add the triangle info
                    m_pTriInfo[tri].neighbortri[vert] = itri
                    m_pTriInfo[tri].neighboredge[vert] = ivert
                    m_pUsed[tri] |= (1 << vert)

                    m_pTriInfo[itri].neighbortri[ivert] = tri
                    m_pTriInfo[itri].neighboredge[ivert] = vert
                    m_pUsed[itri] |= (1 << ivert)
                    return




#-----------------------------------------------------------------------------
# Name: CStripper()
# Desc: CStripper ctor
#-----------------------------------------------------------------------------
def __init__(self, dwNumTris, pTriangles):
    # store trilist info
    m_dwNumTris = dwNumTris
    m_pTriangles = pTriangles
    m_pUsed = int[dwNumTris]
    m_pTriInfo = TRIANGLEINFO[dwNumTris]
    itri: "int" = None  #. vs2005 error fix by nonstopdj.

    # init triinfo
    for itri in range(0, dwNumTris):
        m_pTriInfo[itri].neighbortri[0] = -1
        m_pTriInfo[itri].neighbortri[1] = -1
        m_pTriInfo[itri].neighbortri[2] = -1

    # Clear the used flag
    memset( m_pUsed, 0, m_dwNumTris * len(m_pUsed[0]) )

    # Go through all the triangles and find edges, neighbor counts
    for itri in range(0, dwNumTris):
        for ivert in range(0, 3):
            if not (m_pUsed[itri] & (1 << ivert)):
                InitTriangleInfo( itri, ivert )

    # Clear the used flags from InitTriangleInfo
    memset( m_pUsed, 0, m_dwNumTris * len(m_pUsed[0]) )




#-----------------------------------------------------------------------------
# Name: ~CStripper
# Desc: CStripper dtor
#-----------------------------------------------------------------------------
def __del__(self):
    # free stuff
    del m_pUsed
    m_pUsed = None

    del m_pTriInfo
    m_pTriInfo = None




#-----------------------------------------------------------------------------
# Name: CVertCache::Add()
# Desc: Add an index to the cache - returns true if it was added, false otherwise
#-----------------------------------------------------------------------------
def Add(self, strip, vertindex) -> "int":
    # Find index in cache
    for iCache in range(0, CACHE_SIZE):
        if vertindex == m_rgCache[iCache]:
            # If it's in the cache and it's from a different strip
            # change the strip to the new one and count the cache hit
            if strip != m_rgCacheStrip[iCache]:
                m_cachehits += 1
                m_rgCacheStrip[iCache] = strip
                m_bReUsed[iCache] = True

            # Item is already in the cache, so no need to add it
            return 0

    retval = 1

    # If we are push one of the verts add by our strip out of the cache, return two.
    if m_rgCache[m_iCachePtr] != -1 and m_rgCacheStrip[m_iCachePtr] == strip and not m_bReUsed[m_iCachePtr]:
        retval = 2

    # Not in cache, add vert and strip
    m_rgCache[m_iCachePtr] = vertindex
    m_rgCacheStrip[m_iCachePtr] = strip
    m_bReUsed[m_iCachePtr] = False
    m_iCachePtr = (m_iCachePtr + 1) % CACHE_SIZE

    return retval




#-----------------------------------------------------------------------------
# Name: CountCacheMisses()
# Desc: Count the number of cache misses for a given strip.
#-----------------------------------------------------------------------------
def CountCacheMisses(dwIndexCount, pStripIndices) -> "RwUInt32":
    VertexCache: "CVertCache" = None

    dwMisses = 0

    for i in range(0, dwIndexCount):
        dwMisses += (VertexCache.Add( 1, pStripIndices[i] ) != 0)

    return dwMisses




#-----------------------------------------------------------------------------
# Name: TriStripToTriList()
# Desc: Convert a tri-strip to a tri-list.
#-----------------------------------------------------------------------------
def TriStripToTriList(dwNumStripIndices, pStripIndices, pTriangleIndices) -> "RwUInt32":
    dwNumTriangleIndices = 0

    # Unstrip the indices.
    ind0 = 0
    ind1 = pStripIndices[0]
    ind2 = pStripIndices[1]

    for src in range(2, dwNumStripIndices):
        ind0 = ind1
        ind1 = ind2
        ind2 = pStripIndices[src]

        # Check for null-triangles.
        if ind0 != ind1 and ind1 != ind2 and ind2 != ind0:
            if src & 1:
                pTriangleIndices[dwNumTriangleIndices] = ind1
                dwNumTriangleIndices += 1

                pTriangleIndices[dwNumTriangleIndices] = ind0
                dwNumTriangleIndices += 1

                # always put the new index last
                pTriangleIndices[dwNumTriangleIndices] = ind2
                dwNumTriangleIndices += 1
            else:
                pTriangleIndices[dwNumTriangleIndices] = ind0
                dwNumTriangleIndices += 1

                pTriangleIndices[dwNumTriangleIndices] = ind1
                dwNumTriangleIndices += 1

                # always put the new index last
                pTriangleIndices[dwNumTriangleIndices] = ind2
                dwNumTriangleIndices += 1

    return dwNumTriangleIndices




#-----------------------------------------------------------------------------
# Name: Stripify()
# Desc: Stripify routine
#-----------------------------------------------------------------------------
def Stripify(dwNumTriangles, pTriangles, pdwNumIndices, ppStripIndices, dwFlags) -> "RwUInt32":
    if 0 == dwNumTriangles or None == pTriangles:
        return 0

    *ppStripIndices = 0

    # The stipper, and storage for it's best results
    CStripper stripper( dwNumTriangles, pTriangles )

    dwBestCost = 0xffffffff
    dwBestIndexCount: "RwUInt32" = None
    pTempStripIndices: "RwUInt16" = None

    # Map of various args to try stripifying mesh with
    @dataclass  # was a struct
    class ARGMAP:
        self.dwMaxLength: "RwUInt32" = None  # Maximum length of strips
        self.bLookAhead: "RwBool" = None  # Whether to use sgi greedy lookahead
        self.bNonSequential: "RwBool" = None  # Take non-sequential exits to lengthen strips.

    ARGMAP argmap[] =
    dwNumArgMaps = len(argmap)/len(ARGMAP)

    # Build strips with the various maxlength and lookahead arguments, and
    # pick the one with the least result index count.
    for map in range(0, dwNumArgMaps):
        # Build the strip with the various maxlength and lookahead arguments
        pStripList = CStripList(dwNumTriangles)

        stripper.BuildStrips( pStripList, argmap[map].dwMaxLength, argmap[map].bLookAhead, argmap[map].bNonSequential, (dwFlags & OPTIMIZE_FOR_INDICES) != 0 )

        dwIndexCount: "RwUInt32" = None
        dwCost: "RwUInt32" = None

        # Build strip (freeing the strip list).
        if dwFlags & OPTIMIZE_FOR_INDICES:
            dwIndexCount = stripper.CreateLongStrip( pStripList, pTempStripIndices )

            # Cost is just the number of indices.
            dwCost = dwIndexCount
        else:
            dwIndexCount = stripper.CreateCachedStrip( pStripList, pTempStripIndices )

            # Count number of cache misses.
            dwMisses = CountCacheMisses( dwIndexCount, pTempStripIndices )

            if dwFlags & OUTPUT_TRILIST:
                # Nulls don't matter for tri-lists.
                dwCost = dwMisses
            else:
                # Cost is the (shader length) / 2 + (# null tris) * 2
                dwCost = dwMisses * (SHADER_CYCLES/2) +
                (dwIndexCount - (dwNumTriangles + 2)) * 2

        if dwCost < dwBestCost:
            # Free the old best list
            if *ppStripIndices:
                del *ppStripIndices

            # store the new best list
            *ppStripIndices = pTempStripIndices
            dwBestCost = dwCost
            dwBestIndexCount = dwIndexCount
        else:
            del pTempStripIndices

        del pStripList

    if dwFlags & OUTPUT_TRILIST:
        # Convert to triangle list.
        pTempIndices = RwUInt16[dwNumTriangles*3]

        dwBestIndexCount = TriStripToTriList( dwBestIndexCount, *ppStripIndices, pTempIndices )

        assert( dwBestIndexCount <= dwNumTriangles*3 )

        del *ppStripIndices
        *ppStripIndices = pTempIndices

    if pdwNumIndices:
        (*pdwNumIndices) = dwBestIndexCount

    return dwBestIndexCount




#-----------------------------------------------------------------------------
# Name: ComputeVertexPermutation()
# Desc: Reorder the vertices
#-----------------------------------------------------------------------------
def ComputeVertexPermutation(dwNumStripIndices, pStripIndices, dwNumVertices, ppVertexPermutation) -> None:
    # Sort verts to maximize locality.
    pSortTable = SortEntry[dwNumVertices]

    i: "RwUInt32" = None

    # Fill in original index.
    for i in range(0, dwNumVertices):
        pSortTable[i].iOrigIndex = i
        pSortTable[i].iFirstUsed = -1

    # Fill in first used flag.
    for i in range(0, dwNumStripIndices):
        index = pStripIndices[i]

        if pSortTable[index].iFirstUsed == -1:
            pSortTable[index].iFirstUsed = i

    # Sort the table, using the STL sort() routine.
    std.sort( pSortTable, pSortTable + dwNumVertices )

    # Copy re-mapped to orignal vertex permutaion into output array.
    (*ppVertexPermutation) = RwUInt16[dwNumVertices]

    for i in range(0, dwNumVertices):
        (*ppVertexPermutation)[i] = (pSortTable[i].iOrigIndex)

    # Build original to re-mapped permutation.
    pInversePermutation = RwUInt16[dwNumVertices]

    for i in range(0, dwNumVertices):
        pInversePermutation[pSortTable[i].iOrigIndex] = i

    # We need to remap indices as well.
    for i in range(0, dwNumStripIndices):
        pStripIndices[i] = pInversePermutation[ pStripIndices[i] ]

    del pSortTable
    del pInversePermutation
