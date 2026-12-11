# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/bameshop.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/bameshop.c` (4939 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Purpose: Provide construction and enumeration facilities for meshes.
#
# For more on triangle strip-ification algorithms, see
# o Stripe
# http://www.cs.sunysb.edu/~stripe/
# o Fast and Effective Stripification of Polygonal Surface Models
# http://www.cosy.sbg.ac.at/~held/projects/strips/strips.html
# http://www.gvu.gatech.edu/gvu/i3dg/papers.html
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import stdio  # surely this is on PyPI

import rwcore  # surely this is on PyPI

from bamesh import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)
from bameshop import *  # noqa: F403 (it is fine)



#
# Local Types

TriStripListEntry = struct TriStripListEntry
@dataclass  # was a struct
class TriStripListEntry:
    self.strip: "RwUInt16" = None
    self.stripLen: "RwUInt32" = None
    self.stripSize: "RwUInt32" = None
    self.next: "TriStripListEntry" = None

TriStripList = struct TriStripList
@dataclass  # was a struct
class TriStripList:
    self.head: "TriStripListEntry" = None

TriBinEntry = struct TriBinEntry

Edge = struct Edge
@dataclass  # was a struct
class Edge:
    RwUInt16 v1, v2
    /* Two vertices involved in self edge */
    self.tri1: "TriBinEntry" = None
    /* Triangles sharing self edge */
    self.tri2: "TriBinEntry" = None
    self.next: "Edge" = None
    /* Next edge */

@dataclass  # was a struct
class TriBinEntry:
    self.tri: "RwUInt32" = None
    self.edge = [None] * 3  # was Edge[3]
    self.next: "TriBinEntry" = None
    self.prev: "TriBinEntry" = None

    self.used: "RwBool" = None
    self.used2: "RwBool" = None

    self.adjCount: "RwUInt8" = None

TriBinList = struct TriBinList
@dataclass  # was a struct
class TriBinList:
    self.head: "TriBinEntry" = None

MeshOpFreeLists = struct MeshOpFreeLists
@dataclass  # was a struct
class MeshOpFreeLists:
    self.binEntryFreeList: "RwFreeList" = None
    self.edgeFreeList: "RwFreeList" = None

RpMeshopStatic = struct RpMeshopStatic
@dataclass  # was a struct
class RpMeshopStatic:
    self.nullMeshHeader: "RpMeshHeader" = None
    self.meshTristripMethod: "RpTriStripMeshCallBack" = None
    self.data: "void" = None

_rpTriStripTunnelStack = struct _rpTriStripTunnelStack
@dataclass  # was a struct
class _rpTriStripTunnelStack:
    self.edge: "RpTriStripEdge" = None
    self.polygon: "RpTriStripPolygon" = None
    self.length: "RwUInt32" = None

_rpTriStripVertex = struct _rpTriStripVertex
@dataclass  # was a struct
class _rpTriStripVertex:
    self.numEdges: "RwUInt32" = None
    self.triangleList: "RwLinkList" = None

_rpTriStripEdge = struct _rpTriStripEdge
@dataclass  # was a struct
class _rpTriStripEdge:
    self.edge: "RpTriStripEdge" = None
    self.inVertexLink: "RwLLLink" = None


#
# Local (Static) Prototypes

# #if (defined(_WINDOWS))  (preprocessor? i barely know her)
__RWCDECL = __cdecl
# #endif /* (defined(_WINDOWS)) */

# #if (!defined(__RWCDECL))
__RWCDECL = /* No op */
# #endif /* (!defined(__RWCDECL)) */

#
# Local Defines

RPMESHGLOBAL = lambda var: None
(RWPLUGINOFFSET(rpMeshGlobals, \ RwEngineInstance, \ meshModule.globalsOffset).var)

RasterHasAlpha = lambda _type: None
( ((_type) == rwRASTERFORMAT1555) or \ ((_type) == rwRASTERFORMAT4444) or \ ((_type) == rwRASTERFORMAT8888) )

JOINSTRIPS = True
TURNCORNERS = True
ODDTURNSx = True
TRISTRIPLOOKAHEADx = True

# 

TESTVERTEXBIT = lambda vertexIndex: None
(vertexTagBuffer[(vertexIndex) >> 5] & (1 << ((vertexIndex) & 31)))

SETVERTEXBIT = lambda vertexIndex: None
vertexTagBuffer[(vertexIndex) >> 5] |= (1 << ((vertexIndex) & 31))

private_memset = lambda _s, _c, _n: None
MACRO_START \
{ \
cs = (_s); \
c = (_c); \
count = _n
\
\
while count -= 1:
    \
{ \
*cs += 1 = c
\
\
\
MACRO_STOP

EdgeAdjCount = lambda edge: (((edge).tri1 and not ((edge).tri1.used)) +
((edge).tri2 and not ((edge).tri2.used)))

EdgeAdjCount2 = lambda edge: (((edge).tri1 and not ((edge).tri1.used2)) +
((edge).tri2 and not ((edge).tri2.used2)))

#
# Globals (across program)


#
# Local (static) Globals

static RpMeshopStatic MeshopStatic =
    RpBuildMeshGenerateDefaultTriStrip,
    False

#
# Local (static) Functions


#
# SortPolygons
#
# On entry   :
# On exit    :
__RWCDECL: "int" = None
def SortPolygons(pA, pB):
    transBIT = 16
    rastBIT = 8
    pipeBIT = 4
    texBIT = 2
    matBIT = 1

    const RpBuildMeshTriangle * const * mtpA =
    (const RpBuildMeshTriangle * const *) pA
    const RpBuildMeshTriangle * const * mtpB =
    (const RpBuildMeshTriangle * const *) pB

    materialA = (*mtpA).material
    materialB = (*mtpB).material

    rasterA = None
    rasterB = None
    textureA = None
    textureB = None

    # IMO use UInts for bitfields! Sign bits are nothing but trouble...
    orderA = 0
    orderB = 0

    RWFUNCTION(RWSTRING("SortPolygons"))

    # Easy case first
    if materialA == materialB:
        RWRETURN(0)

    # We sort on:
    # transparency > raster > pipeline > texture > material
    #
    # Transparency is required for correct alpha render ordering.
    # Raster upload is the greatest cost.
    # Pipeline swap might be a significant cost - vector code upload, CPU-side code cache miss.
    # Texture state changes might also hurt even with the same raster. (?)
    # Sorting things in memory order (i.e on RpMaterial pointer) is probably generally a good thing, pff...

    if materialA:
        # Place transparent materials after non transparent ones
        if materialA.texture:
            textureA = materialA.texture
            rasterA = RwTextureGetRaster(textureA)

            if RasterHasAlpha (RwRasterGetFormat(rasterA) & rwRASTERFORMATPIXELFORMATMASK):
                orderA |= transBIT

        if materialA.color.alpha != 0xff:
            orderA |= transBIT

    if materialB:
        # Place transparent materials after non transparent ones
        if materialB.texture:
            textureB = materialB.texture
            rasterB = RwTextureGetRaster(textureB)

            if RasterHasAlpha (RwRasterGetFormat(rasterB) & rwRASTERFORMATPIXELFORMATMASK):
                orderB |= transBIT

        if materialB.color.alpha != 0xff:
            orderB |= transBIT

    orderA |= ((*mtpA).rasterIndex > (*mtpB).rasterIndex) ? rastBIT : 0
    orderB |= ((*mtpA).rasterIndex < (*mtpB).rasterIndex) ? rastBIT : 0

    orderA |= ((*mtpA).pipelineIndex > (*mtpB).pipelineIndex) ? pipeBIT : 0
    orderB |= ((*mtpA).pipelineIndex < (*mtpB).pipelineIndex) ? pipeBIT : 0

    orderA |= ((*mtpA).textureIndex > (*mtpB).textureIndex) ? texBIT : 0
    orderB |= ((*mtpA).textureIndex < (*mtpB).textureIndex) ? texBIT : 0

    orderA |= ((*mtpA).matIndex > (*mtpB).matIndex) ? matBIT : 0
    orderB |= ((*mtpA).matIndex < (*mtpB).matIndex) ? matBIT : 0

    RWRETURN(orderA - orderB)


#
# SortPolygonsInTriListMesh
#
# On entry   :
# On exit    :
static RpMesh *
def SortPolygonsInTriListMesh(mesh, __RWUNUSED__, __RWUNUSED__):
    vertexTagBuffer: "RwUInt32" = None
    RwUInt32 maxVertex, i, numTriangles
    indices: "RxVertexIndex" = None

    RWFUNCTION(RWSTRING("SortPolygonsInTriListMesh"))
    RWASSERT(mesh)

    indices = mesh.indices
    numTriangles = mesh.numIndices / 3

    # Find the maximum vertex in a fairly rough and ready way
    maxVertex = 0
    for i in range(0, mesh.numIndices):
        maxVertex |= indices[i]

    # Allocate a vertex tag table (8 vertices per byte) round to next long
    vertexTagBuffer = RwMalloc((maxVertex + 31) >> 3, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    if vertexTagBuffer:
        # Cool, now we can generate a new array of triangles,
        # copy the old ones to work from
        oldIndices: "RxVertexIndex" = None
        RwUInt32 arraySize =

        len(RxVertexIndex) * mesh.numIndices

        oldIndices = RwMalloc(arraySize, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
        if oldIndices:
            outIndex: "RwUInt32" = None

            memcpy(oldIndices, indices, arraySize)

            # Copy runs of indices from the 'oldIndices' buffer back into
            # the 'indices' buffer, marking oldIndices as used by setting
            # all three vertex indices to 65535.

            # While we haven't copied all the triangles
            outIndex = 0
            while outIndex < numTriangles:
                inIndex: "RwUInt32" = None

                # Reset the vertex tag buffer, round to next long
                private_memset(vertexTagBuffer, 0, ((maxVertex + 31) >> 3))

                inIndex = 0
                while inIndex < numTriangles:
                    RxVertexIndex *testInds =

                    &oldIndices[inIndex * 3]

                    if (testInds[0] & testInds[1] & testInds[2]) != 65535:
                        # This triangle hasn't been grabbed yet
                        # If none of the vertices are used,
                        # copy the triangles
                        if (not TESTVERTEXBIT(testInds[0])) and (not TESTVERTEXBIT(testInds[1])) and (not TESTVERTEXBIT(testInds[2])):
                            # Setbits
                            SETVERTEXBIT(testInds[0])
                            SETVERTEXBIT(testInds[1])
                            SETVERTEXBIT(testInds[2])

                            # Grabbit and markit
                            *indices += 1 = testInds[0]
                            *indices += 1 = testInds[1]
                            *indices += 1 = testInds[2]
                            testInds[0] = testInds[1] = testInds[2] =
                            65535

                            outIndex += 1
                    inIndex += 1

                # We've reached the end of the line, time to start a new scan
                # if we don't have all the polys yet

            # Right, all done
            RwFree(oldIndices)

        # Failed to allocate a triangle buffer
        # - not much we can do with this mesh
        RwFree(vertexTagBuffer)

        RWRETURN(mesh)

    # Failed to allocate a vertex tag table
    RWRETURN(mesh)


#
# TriStripAddEdge
#
# On entry:
# On exit:
static Edge *
def TriStripAddEdge(edgeFreeList, edgelist, v1, v2, tri, binEntryArray):
    temp = *edgelist
    newEdge: "Edge" = None

    RWFUNCTION(RWSTRING("TriStripAddEdge"))

    while temp:
        if v1 == temp.v2 and v2 == temp.v1:
            # Can't have edge adjacency more than 2
            if not temp.tri2:
                # Then adjcount must be equal to 1
                # Up the adjacency on existing triangle on this edge
                temp.tri1.adjCount += 1

                # Adjacency of triangle we are adding edge from goes up too
                binEntryArray[tri].adjCount += 1
                temp.tri2 = binEntryArray[tri]
                RWRETURN(temp)
        temp = temp.next

    # not in list so malloc a new edge
    newEdge = RwFreeListAlloc(edgeFreeList, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
    newEdge.v1 = v1
    newEdge.v2 = v2
    newEdge.tri1 = binEntryArray[tri]
    newEdge.tri2 = None
    newEdge.next = *edgelist

    *edgelist = newEdge

    RWRETURN(newEdge)

static TriBinEntry **
def TriStripBinEntryArrayDestroy(numTris, meshOpFreeLists, edge, binEntryArray):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TriStripBinEntryArrayDestroy"))

    #
    # Release meshOpFreeLists->edgeFreeList
    while edge:
        next = edge.next

        RwFreeListFree(meshOpFreeLists.edgeFreeList, edge)
        edge = None

        edge = next
    RwFreeListDestroy(meshOpFreeLists.edgeFreeList)
    meshOpFreeLists.edgeFreeList = None

    #
    # Release meshOpFreeLists->binEntryFreeList
    for i in range(0, numTris):
        # free memory from meshOpFreeLists->binEntryFreeList
        RwFreeListFree(meshOpFreeLists.binEntryFreeList, binEntryArray[i])
        binEntryArray[i] = None
    RwFreeListDestroy(meshOpFreeLists.binEntryFreeList)
    meshOpFreeLists.binEntryFreeList = None

    #
    # Release binEntryArray
    RwFree(binEntryArray)
    binEntryArray = None

    RWRETURN(binEntryArray)


#
# TriStripBinEntryArrayCreate
#
# On entry:
# On exit:
static TriBinEntry **
def TriStripBinEntryArrayCreate(numTris, meshOpFreeLists, edgelist, triList):
    binEntryArray = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TriStripBinEntryArrayCreate"))

    binEntryArray = (TriBinEntry **)
    RwMalloc(len(TriBinEntry *) * numTris, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
    meshOpFreeLists.binEntryFreeList =
    RwFreeListCreate(len(TriBinEntry), numTris, len(RwUInt32), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
    meshOpFreeLists.edgeFreeList =
    RwFreeListCreate(len(Edge), (numTris / 2) + 1, len(RwUInt32), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)

    for i in range(0, numTris):
        binEntryArray[i] = (TriBinEntry *)
        RwFreeListAlloc(meshOpFreeLists.binEntryFreeList, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
        binEntryArray[i].adjCount = 0
        binEntryArray[i].tri = i
        binEntryArray[i].prev = None
        binEntryArray[i].next = None
        binEntryArray[i].used = False
        binEntryArray[i].edge[0] =
        TriStripAddEdge(meshOpFreeLists.edgeFreeList, edgelist, triList[i].vertIndex[0], triList[i].vertIndex[1], i, binEntryArray)
        binEntryArray[i].edge[1] =
        TriStripAddEdge(meshOpFreeLists.edgeFreeList, edgelist, triList[i].vertIndex[1], triList[i].vertIndex[2], i, binEntryArray)
        binEntryArray[i].edge[2] =
        TriStripAddEdge(meshOpFreeLists.edgeFreeList, edgelist, triList[i].vertIndex[2], triList[i].vertIndex[0], i, binEntryArray)

    RWRETURN(binEntryArray)


#
# TriStripGetTriEdge
#
# On entry:
# On exit:
static Edge *
def TriStripGetTriEdge(binEntry, v1, v2, currentAttempt):
    RWFUNCTION(RWSTRING("TriStripGetTriEdge"))
    RWASSERT(binEntry)


    if (binEntry.edge[0].v1 == v1 and binEntry.edge[0].v2 == v2) or (binEntry.edge[0].v1 == v2 and binEntry.edge[0].v2 == v1):
        RWRETURN(binEntry.edge[0])
    if (binEntry.edge[1].v1 == v1 and binEntry.edge[1].v2 == v2) or (binEntry.edge[1].v1 == v2 and binEntry.edge[1].v2 == v1):
        RWRETURN(binEntry.edge[1])
    if (binEntry.edge[2].v1 == v1 and binEntry.edge[2].v2 == v2) or (binEntry.edge[2].v1 == v2 and binEntry.edge[2].v2 == v1):
        RWRETURN(binEntry.edge[2])

    RWRETURN(None)


#
# TriStripMarkTriUsed
#
# On entry:
# On exit:
void: "static" = None
def TriStripMarkTriUsed(tri, binListArray, binEntryArray, currentAttempt):
    i: "RwUInt8" = None
    newTri: "TriBinEntry" = None

    RWFUNCTION(RWSTRING("TriStripMarkTriUsed"))
    RWASSERT(tri)

    if currentAttempt < 4:
        # mark used
        tri.used2 = True

        # no need to touch the bin lists or triangle adjacency counts
        # in the temporary stripping tests
    else:
        # mark used
        tri.used = True

        # so remove it from the bin lists
        if binListArray[tri.adjCount].head == tri:
            # remove from head of a list
            binListArray[tri.adjCount].head =
            binListArray[tri.adjCount].head.next
            if binListArray[tri.adjCount].head:
                binListArray[tri.adjCount].head.prev = None
        else:
            # remove it from the list
            if tri.next:
                tri.next.prev = tri.prev
            if tri.prev:
                tri.prev.next = tri.next

        for i in range(0, 3):
            newTri = False
            # for each of the three edges find the other adjacent
            # triangle if present and update it's adjacency counts
            # and binList membership
            if tri.edge[i].tri1 and tri.edge[i].tri1 != tri and tri.edge[i].tri1.used == False:
                newTri = tri.edge[i].tri1
            elif tri.edge[i].tri2 and tri.edge[i].tri2.used == False:
                newTri = tri.edge[i].tri2

            if newTri:
                if binListArray[newTri.adjCount].head == newTri:
                    # remove from head of a list
                    binListArray[newTri.adjCount].head =
                    binListArray[newTri.adjCount].head.next
                    if binListArray[newTri.adjCount].head:
                        binListArray[newTri.adjCount].head.prev =
                        None
                else:
                    # remove it from the list
                    if newTri.next:
                        newTri.next.prev = newTri.prev
                    if newTri.prev:
                        newTri.prev.next = newTri.next

                newTri -= 1.adjCount

                # reinsert into the list
                newTri.next = binListArray[newTri.adjCount].head
                if newTri.next:
                    newTri.next.prev = newTri
                binListArray[newTri.adjCount].head = newTri
                newTri.prev = None

    RWRETURNVOID()


# #ifdef TRISTRIPLOOKAHEAD
#
# TriStripIsLastTriInStrip
#
# On entry:
# On exit:
RwBool: "static" = None
def TriStripIsLastTriInStrip(outgoingEdge, currentTri, binEntryArray, currentAttempt):
    i: "RwInt32" = None
    nextTri = None

    RWFUNCTION(RWSTRING("TriStripIsLastTriInStrip"))

    if currentAttempt < 4:
        if outgoingEdge.tri1 and outgoingEdge.tri1 != currentTri and not outgoingEdge.tri1.used2:
            nextTri = outgoingEdge.tri1
        elif outgoingEdge.tri2 and outgoingEdge.tri2 != currentTri and not outgoingEdge.tri2.used2:
            nextTri = outgoingEdge.tri2

        if not nextTri:
            RWRETURN(True)

        for i in range(0, 3):
            if nextTri.edge[i] != outgoingEdge and nextTri.edge[i] and EdgeAdjCount2(nextTri.edge[i]) > 1:
                RWRETURN(False)
    else:
        if outgoingEdge.tri1 and outgoingEdge.tri1 != currentTri and not outgoingEdge.tri1.used:
            nextTri = outgoingEdge.tri1
        elif outgoingEdge.tri2 and outgoingEdge.tri2 != currentTri and not outgoingEdge.tri2.used:
            nextTri = outgoingEdge.tri2

        if not nextTri:
            RWRETURN(True)

        for i in range(0, 3):
            if nextTri.edge[i] != outgoingEdge and nextTri.edge[i] and EdgeAdjCount(nextTri.edge[i]) > 1:
                RWRETURN(False)

    RWRETURN(True)
# #endif /* TRISTRIPLOOKAHEAD */


#
# TriStripFollow
#
# On entry:
# On exit:
RwUInt32: "static" = None
def TriStripFollow(strip, nextEdge, binListArray, __RWUNUSED__, binEntryArray, edgelist, currentAttempt):
    addedTris = 0
    prevEdge = None
    otherEdge = None
    nextIsLast = False
    otherIsLast = False
    turnResult: "RwBool" = None

    RWFUNCTION(RWSTRING("TriStripFollow"))

    while nextEdge:
        bestTri = None
        v1: "RwUInt16" = None
        v2: "RwUInt16" = None
        v3 = 0
        nextEdgeIndex = -1
        /* index of nextEdge in bestTri */

        # Order the vertices to get winding order right
        if strip.stripLen % 2:
            v1 = strip.strip[strip.stripLen - 1]
            v2 = strip.strip[strip.stripLen - 2]
        else:
            v1 = strip.strip[strip.stripLen - 2]
            v2 = strip.strip[strip.stripLen - 1]

        # Find next triangle from edge (go for high adjacency)
        if currentAttempt < 4:
            if nextEdge.tri1 and nextEdge.tri1.used2 == False:
                bestTri = nextEdge.tri1
            elif nextEdge.tri2 and nextEdge.tri2.used2 == False:
                bestTri = nextEdge.tri2
        else:
            if nextEdge.tri1 and nextEdge.tri1.used == False:
                bestTri = nextEdge.tri1
            elif nextEdge.tri2 and nextEdge.tri2.used == False:
                bestTri = nextEdge.tri2

        if not bestTri:
            RWRETURN(addedTris)

        addedTris += 1

        # sort out the adjacency counts
        TriStripMarkTriUsed(bestTri, binListArray, /* binEntryArray, */currentAttempt)

        # work out the 3rd vertex
        if nextEdge == bestTri.edge[0]:
            nextEdgeIndex = 0
        elif nextEdge == bestTri.edge[1]:
            nextEdgeIndex = 1
        elif nextEdge == bestTri.edge[2]:
            nextEdgeIndex = 2

        RWASSERT(nextEdgeIndex != -1)

        # now find the 3rd vertex from the next edge around the triangle
        if bestTri.edge[(nextEdgeIndex+1)%3].tri1 == bestTri:
            /* edge direction */
            v3 = bestTri.edge[(nextEdgeIndex+1)%3].v2
        else:
            v3 = bestTri.edge[(nextEdgeIndex+1)%3].v1

        prevEdge = nextEdge
        nextEdge = TriStripGetTriEdge(bestTri, strip.strip[strip.stripLen -1], v3 /* , currentAttempt */ )
        # #ifdef TRISTRIPLOOKAHEAD
        nextIsLast =
        TriStripIsLastTriInStrip(nextEdge, bestTri, binEntryArray, currentAttempt)
        # #endif /* TRISTRIPLOOKAHEAD */

        # #ifdef TURNCORNERS
        if currentAttempt < 4:
            turnResult = not nextEdge or (EdgeAdjCount2(nextEdge) == 0)
            or nextIsLast
        else:
            turnResult = not nextEdge or (EdgeAdjCount(nextEdge) == 0)
            or nextIsLast
        # #else /* TURNCORNERS */
        turnResult = False
        # #endif /* TURNCORNERS */
        if turnResult:
            # find the 3rd edge
            if bestTri.edge[0] != prevEdge and bestTri.edge[0] != nextEdge:
                otherEdge = bestTri.edge[0]
            elif bestTri.edge[1] != prevEdge and bestTri.edge[1] != nextEdge:
                otherEdge = bestTri.edge[1]
            elif bestTri.edge[2] != prevEdge and bestTri.edge[2] != nextEdge:
                otherEdge = bestTri.edge[2]


            # #ifdef TRISTRIPLOOKAHEAD
            otherIsLast =
            TriStripIsLastTriInStrip(otherEdge, bestTri, binEntryArray, currentAttempt)
            # #endif /* TRISTRIPLOOKAHEAD */

            if currentAttempt < 4:
                turnResult = (otherEdge and EdgeAdjCount2(otherEdge) and not (otherIsLast and nextIsLast))
            else:
                turnResult = (otherEdge and EdgeAdjCount(otherEdge) and not (otherIsLast and nextIsLast))
            if turnResult:
                # other edge has adjacencies
                if strip.stripLen % 2:
                    # normal vert
                    strip.strip[strip.stripLen] = v3
                    strip += 1.stripLen
                    # swapper
                    # #ifdef ODDTURNS                /* odd turns */
                    strip.strip[strip.stripLen] = v3
                    strip += 1.stripLen

                    # swapper
                    strip.strip[strip.stripLen] =
                    strip.strip[strip.stripLen - 4]
                    strip += 1.stripLen
                    nextEdge = otherEdge
                    # #else /* ODDTURNS */
                    nextEdge = None
                    # #endif /* ODDTURNS */
                else:
                    # swapper
                    strip.strip[strip.stripLen] =
                    strip.strip[strip.stripLen - 2]
                    strip += 1.stripLen
                    # now output the appropriate vertex
                    strip.strip[strip.stripLen] = v3
                    strip += 1.stripLen
                    nextEdge = otherEdge
            else:
                # just output the appropriate vertex
                strip.strip[strip.stripLen] = v3
                strip += 1.stripLen
                nextEdge = None
        else:
            # just output the appropriate vertex
            strip.strip[strip.stripLen] = v3
            strip += 1.stripLen

    RWRETURN(addedTris)


#
# TriStripStripTris
#
# On entry:
# On exit:
RwBool: "static" = None
def TriStripStripTris(triList, numTris, stripList, preprocess):
    # build a face and edge list
    edgelist = None
    TriStripListEntry *newStrip, *buildStrip, *revBuildStrip
    RwUInt32 i, j
    trisUsed = 0
    trisUsedTemp = 0
    binListArray = [None] * 4  # was TriBinList[4]
    binEntryArray = None
    nextEdge = None
    firstEdge = None
    RwUInt32 offset, cacheOffset
    meshOpFreeLists: "MeshOpFreeLists" = None
    RwInt32 bestOffset, currentAttempt
    bestSize = 0
    testResult: "RwBool" = None

    RWFUNCTION(RWSTRING("TriStripStripTris"))

    # We build several lists based on triangle adjacency
    binListArray[0].head = None
    binListArray[1].head = None
    binListArray[2].head = None
    binListArray[3].head = None

    meshOpFreeLists.binEntryFreeList = None
    meshOpFreeLists.edgeFreeList = None

    binEntryArray =
    TriStripBinEntryArrayCreate(numTris, meshOpFreeLists, edgelist, triList)

    # Build the lists of similarly adjacent triangles
    for i in range(0, numTris):
        binEntryArray[i].next =
        binListArray[binEntryArray[i].adjCount].head

        if binEntryArray[i].next:
            binEntryArray[i].next.prev = binEntryArray[i]
        binListArray[binEntryArray[i].adjCount].head =
        binEntryArray[i]
        binEntryArray[i].prev = None

    # Allocate a buildstrip to avoid reallocs
    buildStrip = (TriStripListEntry *)
    RwFreeListAlloc(RPMESHGLOBAL(triStripListEntryFreeList), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    buildStrip.stripSize = (numTris * 2) + 2
    buildStrip.stripLen = 0
    buildStrip.strip = (RwUInt16 *)
    RwMalloc(len(RwUInt32) * buildStrip.stripSize, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    # And another for backwards stripping
    revBuildStrip = (TriStripListEntry *)
    RwFreeListAlloc(RPMESHGLOBAL(triStripListEntryFreeList), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    revBuildStrip.stripSize = (numTris * 2) + 2
    revBuildStrip.stripLen = 0
    revBuildStrip.strip = (RwUInt16 *)
    RwMalloc(len(RwUInt32) * revBuildStrip.stripSize, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    while trisUsed < numTris:
        bestOffset = 0
        bestSize = 0

        # Do we preview the strips? If we do then we try more times than normal
        if preprocess:
            # Try each edge (0,1 and 2)
            currentAttempt = 0
        else:
            # Just go ahead and generate the strips first time
            currentAttempt = 3

        # Find a starter
        if binListArray[0].head:
            # Pull the first triangle off the list
            tri = binListArray[0].head.tri

            # If we have any separated tri's make into a strip
            newStrip = (TriStripListEntry *)
            RwFreeListAlloc(RPMESHGLOBAL (triStripListEntryFreeList), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
            newStrip.next = stripList.head
            stripList.head = newStrip

            newStrip.stripSize = 3
            newStrip.stripLen = 3
            newStrip.strip = RwMalloc(len(RwUInt32) * 3, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
            newStrip.strip[0] = triList[tri].vertIndex[0]
            newStrip.strip[1] = triList[tri].vertIndex[1]
            newStrip.strip[2] = triList[tri].vertIndex[2]
            binListArray[0].head.used = True
            binListArray[0].head.used2 = True
            binListArray[0].head = binListArray[0].head.next
            if binListArray[0].head:
                binListArray[0].head.prev = None
            trisUsed += 1
        else:
            source: "RpBuildMeshTriangle" = None

            # Pick start triangle from lowest adjacency list
            i = 1
            while not binListArray[i].head:
                i += 1

            # Then trace an edge
            if EdgeAdjCount(binListArray[i].head.edge[2]) >= 2 and EdgeAdjCount(binListArray[i].head.edge[1]) >= 2:
                offset = 1
            elif EdgeAdjCount(binListArray[i].head.edge[0]) >= 2 and EdgeAdjCount(binListArray[i].head.edge[2]) >= 2:
                offset = 2
            elif EdgeAdjCount(binListArray[i].head.edge[1]) >= 2 and EdgeAdjCount(binListArray[i].head.edge[0]) >= 2:
                offset = 0
            else:
                if EdgeAdjCount(binListArray[i].head.edge[0]) > EdgeAdjCount(binListArray[i].head.edge[1]):
                    if EdgeAdjCount(binListArray[i].head.edge[0]) > EdgeAdjCount(binListArray[i].head.edge[2]):
                        offset = 2
                    else:
                        offset = 1
                else:
                    if EdgeAdjCount(binListArray[i].head.edge[1]) > EdgeAdjCount(binListArray[i].head.edge[2]):
                        offset = 0
                    else:
                        offset = 1

            # Cache the tris used
            trisUsedTemp = trisUsed
            cacheOffset = offset
            bestOffset = offset

            # Jump back to here to restart the strip length attempt
            labelRestart:
                pass  # TODO(snake): port the rest of this

            # restore the number of triangles currently used
            trisUsed = trisUsedTemp

            # reset all adjCount2 vars to be the same as adjCount vars. The adjCount2 vars
            # are temporary - we use them to test the stripping from each edge
            for j in range(0, numTris):
                binEntryArray[j].used2 = binEntryArray[j].used

            # This is going to be attempted 3 times and we're going to pick the best attempt
            match currentAttempt += 1:
                case 0:
                    # Edge order remains the same
                    offset = (cacheOffset + 0) % 3
                break
                case 1:
                    # Try a different edge order
                    offset = (cacheOffset + 1) % 3
                break
                case 2:
                    # Try the final edge order
                    offset = (cacheOffset + 2) % 3
                break
                case _:
                    # This is the final (and catch-all) case that we use
                    offset = bestOffset
                break

            # Now do it
            match offset:
                case 0:
                    nextEdge = binListArray[i].head.edge[1]
                    /* 1.2 */
                firstEdge = binListArray[i].head.edge[0]
                /* 0.1 */
                break
                case 1:
                    nextEdge = binListArray[i].head.edge[2]
                    /* 2.0 */
                firstEdge = binListArray[i].head.edge[1]
                /* 1.2 */
                break
                case 2:
                    nextEdge = binListArray[i].head.edge[0]
                    /* 0.1 */
                firstEdge = binListArray[i].head.edge[2]
                /* 2.0 */
                break

            source = triList[binListArray[i].head.tri]

            buildStrip.strip[0] = source.vertIndex[(0 + offset) % 3]
            buildStrip.strip[1] = source.vertIndex[(1 + offset) % 3]
            buildStrip.strip[2] = source.vertIndex[(2 + offset) % 3]
            buildStrip.stripLen = 3

            TriStripMarkTriUsed(binListArray[i].head, binListArray, /* binEntryArray, */ currentAttempt)
            trisUsed += 1

            # Follow along a strip from it
            trisUsed += TriStripFollow(buildStrip, nextEdge, binListArray, triList, /* binEntryArray, edgelist, */ currentAttempt)

            # If we're trying to build the best strip then use the "temp" vars
            if currentAttempt < 4:
                testResult = (EdgeAdjCount2(firstEdge) > 0)
            else:
                testResult = (EdgeAdjCount(firstEdge) > 0)
            if testResult:
                # Now work back from the start
                revBuildStrip.strip[0] = buildStrip.strip[1]
                revBuildStrip.strip[1] = buildStrip.strip[0]
                revBuildStrip.stripLen = 2
                trisUsed += TriStripFollow(revBuildStrip, firstEdge, binListArray, triList, /* binEntryArray, edgelist, */ currentAttempt)

                if revBuildStrip.stripLen % 2:
                    revBuildStrip.strip[revBuildStrip.stripLen] =
                    revBuildStrip.strip[revBuildStrip.stripLen -
                    2]
                    revBuildStrip += 1.stripLen

                # Check the length, record if necessary,
                # reset trisUsed and jump back
                if trisUsed > bestSize:
                    bestSize = trisUsed
                    bestOffset = offset
                if currentAttempt < 4:
                    # we're still trying to get the best strip length,
                    # so jump back
                    raise GotoError('labelRestart')  # python does not do goto. we are sorry.

                # Finally copy it and add to the list
                newStrip = (TriStripListEntry *)
                RwFreeListAlloc(RPMESHGLOBAL (triStripListEntryFreeList), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                newStrip.next = stripList.head
                stripList.head = newStrip

                newStrip.stripSize =
                buildStrip.stripLen + revBuildStrip.stripLen - 2
                newStrip.stripLen = 0
                newStrip.strip = (RwUInt16 *)
                RwMalloc(len(RwUInt32) * newStrip.stripSize, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                while revBuildStrip.stripLen > 2:
                    newStrip.strip[newStrip.stripLen] =
                    revBuildStrip.strip[revBuildStrip.stripLen -
                    1]
                    newStrip.stripLen += 1
                    revBuildStrip -= 1.stripLen
                memcpy(newStrip.strip[newStrip.stripLen], buildStrip.strip, len(RwUInt32) * buildStrip.stripLen)
                newStrip.stripLen = newStrip.stripSize
            else:
                # Check the length, record if necessary, reset trisUsed and jump back
                if trisUsed > bestSize:
                    bestSize = trisUsed
                    bestOffset = offset
                if currentAttempt < 4:
                    # we're still trying to get the best strip length,
                    # so jump back
                    raise GotoError('labelRestart')  # python does not do goto. we are sorry.

                # Finally copy it and add to the list
                newStrip = (TriStripListEntry *)
                RwFreeListAlloc(RPMESHGLOBAL (triStripListEntryFreeList), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                newStrip.next = stripList.head
                stripList.head = newStrip

                newStrip.stripSize = buildStrip.stripLen
                newStrip.stripLen = buildStrip.stripLen
                newStrip.strip = (RwUInt16 *)
                RwMalloc(len(RwUInt32) * buildStrip.stripLen, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                memcpy(newStrip.strip, buildStrip.strip, len(RwUInt32) * buildStrip.stripLen)

    RwFree(revBuildStrip.strip)
    revBuildStrip.strip = None
    RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), revBuildStrip)
    revBuildStrip = None

    RwFree(buildStrip.strip)
    buildStrip.strip = None
    RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), buildStrip)
    buildStrip = None

    binEntryArray =
    TriStripBinEntryArrayDestroy(numTris, meshOpFreeLists, edgelist, binEntryArray)

    RWRETURN(True)


#
# TriStripStripTrisExhaustive
#
# On entry:
# On exit:
RwBool: "static" = None
def TriStripStripTrisExhaustive(triList, numTris, stripList):
    # build a face and edge list
    edgelist = None
    TriStripListEntry *newStrip, *buildStrip, *revBuildStrip
    i: "RwUInt32" = None
    trisUsed = 0
    binListArray = [None] * 4  # was TriBinList[4]
    binEntryArray = None
    nextEdge = None
    firstEdge = None
    offset = 0
    meshOpFreeLists: "MeshOpFreeLists" = None
    bestTri = None
    bestLength = 0

    RWFUNCTION(RWSTRING("TriStripStripTrisExhaustive"))

    # We build several lists based on triangle adjacency
    binListArray[0].head = None
    binListArray[1].head = None
    binListArray[2].head = None
    binListArray[3].head = None

    meshOpFreeLists.binEntryFreeList = None
    meshOpFreeLists.edgeFreeList = None

    binEntryArray =
    TriStripBinEntryArrayCreate(numTris, meshOpFreeLists, edgelist, triList)

    # Build the lists of similarly adjacent triangles
    for i in range(0, numTris):
        binEntryArray[i].next =
        binListArray[binEntryArray[i].adjCount].head

        if binEntryArray[i].next:
            binEntryArray[i].next.prev = binEntryArray[i]
        binListArray[binEntryArray[i].adjCount].head =
        binEntryArray[i]
        binEntryArray[i].prev = None

    # Allocate a buildstrip to avoid reallocs
    buildStrip = (TriStripListEntry *)
    RwFreeListAlloc(RPMESHGLOBAL(triStripListEntryFreeList), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    buildStrip.stripSize = (numTris * 2) + 2
    buildStrip.stripLen = 0
    buildStrip.strip = (RwUInt16 *)
    RwMalloc(len(RwUInt32) * buildStrip.stripSize, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    # And another for backwards stripping
    revBuildStrip = (TriStripListEntry *)
    RwFreeListAlloc(RPMESHGLOBAL(triStripListEntryFreeList), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    revBuildStrip.stripSize = (numTris * 2) + 2
    revBuildStrip.stripLen = 0
    revBuildStrip.strip = (RwUInt16 *)
    RwMalloc(len(RwUInt32) * revBuildStrip.stripSize, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    while trisUsed < numTris:
        # If there are any 0 adjacency tris simply add them
        if binListArray[0].head:
            # Pull the first triangle off the list
            tri = binListArray[0].head.tri

            # If we have any separated tri's make into a strip
            newStrip = (TriStripListEntry *)
            RwFreeListAlloc(RPMESHGLOBAL (triStripListEntryFreeList), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
            newStrip.next = stripList.head
            stripList.head = newStrip

            newStrip.stripSize = 3
            newStrip.stripLen = 3
            newStrip.strip = RwMalloc(len(RwUInt32) * 3, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
            newStrip.strip[0] = triList[tri].vertIndex[0]
            newStrip.strip[1] = triList[tri].vertIndex[1]
            newStrip.strip[2] = triList[tri].vertIndex[2]
            binListArray[0].head.used = True
            binListArray[0].head = binListArray[0].head.next
            if binListArray[0].head:
                binListArray[0].head.prev = None
            trisUsed += 1
        else:
            source: "RpBuildMeshTriangle" = None
            startTrisUsed: "RwInt32" = None

            # Test all possible start triangles and edges
            startTrisUsed = trisUsed
            bestTri = None
            # the lengths can actually come out with negative scores for poor
            # strips, hence to make sure we find one valid strip initialize
            # bestLength to RwInt32MINVAL
            bestLength = RwInt32MINVAL
            for i in range(1, 4):
                entry = binListArray[i].head

                while entry:
                    j: "RwUInt32" = None
                    length: "RwInt32" = None

                    for j in range(0, 3):
                        if EdgeAdjCount(entry.edge[(j + 1) % 3]):
                            k: "RwUInt32" = None

                            # restore the number of triangles
                            # currently used
                            trisUsed = startTrisUsed

                            # reset all adjCount2 vars to be the same as
                            # adjCount vars.
                            # The adjCount2 vars are temporary -
                            # we use them to test the stripping
                            # from each edge
                            for k in range(0, numTris):
                                binEntryArray[k].used2 =
                                binEntryArray[k].used

                            match j:
                                case 0:
                                    nextEdge = entry.edge[1]
                                    /* 1.2 */
                                firstEdge = entry.edge[0]
                                /* 0.1 */
                                break
                                case 1:
                                    nextEdge = entry.edge[2]
                                    /* 2.0 */
                                firstEdge = entry.edge[1]
                                /* 1.2 */
                                break
                                case 2:
                                    nextEdge = entry.edge[0]
                                    /* 0.1 */
                                firstEdge = entry.edge[2]
                                /* 2.0 */
                                break

                            source = triList[entry.tri]

                            buildStrip.strip[0] =
                            source.vertIndex[(0 + j) % 3]
                            buildStrip.strip[1] =
                            source.vertIndex[(1 + j) % 3]
                            buildStrip.strip[2] =
                            source.vertIndex[(2 + j) % 3]
                            buildStrip.stripLen = 3
                            TriStripMarkTriUsed(entry, binListArray, /* binEntryArray, */ 1)
                            trisUsed += 1
                            # Follow along a strip from it
                            trisUsed +=
                            TriStripFollow(buildStrip, nextEdge, binListArray, triList, /* binEntryArray, edgelist, */ 1)
                            # we don't do any back stripping since by testing
                            # all starts we'll hit the start of each possible
                            # strip

                            length =
                            (trisUsed - startTrisUsed) -
                            (buildStrip.stripLen - (trisUsed - startTrisUsed))
                            # (length = (trisUsed - startTrisUsed);

                            if length > bestLength:
                                bestLength = length
                                bestTri = entry
                                offset = j

                    entry = entry.next
            trisUsed = startTrisUsed
            # #if 0
            RWMESSAGE(("%d", bestLength))
            # #endif

            # Now we know the best tri and offset, so add that strip
            match offset:
                case 0:
                    nextEdge = bestTri.edge[1]
                    /* 1.2 */
                firstEdge = bestTri.edge[0]
                /* 0.1 */
                break
                case 1:
                    nextEdge = bestTri.edge[2]
                    /* 2.0 */
                firstEdge = bestTri.edge[1]
                /* 1.2 */
                break
                case 2:
                    nextEdge = bestTri.edge[0]
                    /* 0.1 */
                firstEdge = bestTri.edge[2]
                /* 2.0 */
                break

            source = triList[bestTri.tri]

            buildStrip.strip[0] = source.vertIndex[(0 + offset) % 3]
            buildStrip.strip[1] = source.vertIndex[(1 + offset) % 3]
            buildStrip.strip[2] = source.vertIndex[(2 + offset) % 3]
            buildStrip.stripLen = 3
            TriStripMarkTriUsed(bestTri, binListArray, /* binEntryArray, */ 4)
            trisUsed += 1
            # Follow along a strip from it
            trisUsed += TriStripFollow(buildStrip, nextEdge, binListArray, triList, /* binEntryArray, edgelist, */ 4)
            if EdgeAdjCount(firstEdge):
                # Now work back from the start
                revBuildStrip.strip[0] = buildStrip.strip[1]
                revBuildStrip.strip[1] = buildStrip.strip[0]
                revBuildStrip.stripLen = 2
                trisUsed += TriStripFollow(revBuildStrip, firstEdge, binListArray, triList, /* binEntryArray, edgelist, */ 4)

                if revBuildStrip.stripLen % 2:
                    revBuildStrip.strip[revBuildStrip.stripLen] =
                    revBuildStrip.strip[revBuildStrip.stripLen -
                    2]
                    revBuildStrip.stripLen += 1
                # Finally copy it and add to the list
                newStrip = (TriStripListEntry *)
                RwFreeListAlloc(RPMESHGLOBAL (triStripListEntryFreeList), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                newStrip.next = stripList.head
                stripList.head = newStrip

                newStrip.stripSize = buildStrip.stripLen +
                revBuildStrip.stripLen - 2
                newStrip.stripLen = 0
                newStrip.strip = (RwUInt16 *)
                RwMalloc(len(RwUInt32) * newStrip.stripSize, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                while revBuildStrip.stripLen > 2:
                    newStrip.strip[newStrip.stripLen] =
                    revBuildStrip.strip[revBuildStrip.stripLen -
                    1]
                    newStrip.stripLen += 1
                    revBuildStrip.stripLen -= 1
                memcpy(newStrip.strip[newStrip.stripLen], buildStrip.strip, len(RwUInt32) * buildStrip.stripLen)
                newStrip.stripLen = newStrip.stripSize
            else:
                # Finally copy it and add to the list
                newStrip = (TriStripListEntry *)
                RwFreeListAlloc(RPMESHGLOBAL (triStripListEntryFreeList), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                newStrip.next = stripList.head
                stripList.head = newStrip

                newStrip.stripSize = buildStrip.stripLen
                newStrip.stripLen = buildStrip.stripLen
                newStrip.strip = (RwUInt16 *)
                RwMalloc(len(RwUInt32) * buildStrip.stripLen, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
                memcpy(newStrip.strip, buildStrip.strip, len(RwUInt32) * buildStrip.stripLen)

    RwFree(revBuildStrip.strip)
    revBuildStrip.strip = None
    RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), revBuildStrip)
    revBuildStrip = None

    RwFree(buildStrip.strip)
    buildStrip.strip = None
    RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), buildStrip)
    buildStrip = None

    binEntryArray =
    TriStripBinEntryArrayDestroy(numTris, meshOpFreeLists, edgelist, binEntryArray)

    RWRETURN(True)


# #ifdef JOINSTRIPS
#
# TriStripJoin
#
# On entry:
# On exit:
RwBool: "static" = None
def TriStripJoin(stripList, maintainWinding):
    RwUInt32 i, j
    newStrip = None
    stripPtr: "TriStripListEntry" = None
    next: "TriStripListEntry" = None

    RWFUNCTION(RWSTRING("TriStripJoin"))
    RWASSERT(stripList)

    if not stripList.head:
        RWRETURN(False)

    newStrip = (TriStripListEntry *)
    RwFreeListAlloc(RPMESHGLOBAL(triStripListEntryFreeList), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
    newStrip.stripLen = 0
    newStrip.stripSize = 0

    # calc a max new strip length
    stripPtr = stripList.head
    while stripPtr:
        # sum the strips + max 6 joining indices
        newStrip.stripSize += stripPtr.stripLen + 6
        stripPtr = stripPtr.next
    newStrip.strip = RwMalloc(len(RwUInt32) * newStrip.stripSize, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)

    stripPtr = stripList.head
    for i in range(0, stripPtr.stripLen):
        newStrip.strip[newStrip.stripLen] = stripPtr.strip[i]
        newStrip.stripLen += 1

    RwFree(stripPtr.strip)
    stripPtr.strip = None

    next = stripPtr.next
    RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), stripPtr)
    stripPtr = None
    stripPtr = next


    # this algorithm allows us to ignore the winding order
    # of triangles in tristrips resulting in less degenerate
    # triangles when joining strips. Winding can only be ignored where
    # backface culling is disabled. The algorithm also searches for and
    # joins strips which start with vertices used at the end of
    # the previous strip.
    while stripPtr:
        tempStrip = stripPtr

        # can we find a strip starting with the vertex the last one
        # ended with ?
        while tempStrip:
            if newStrip.strip[newStrip.stripLen-1] == tempStrip.strip[0]:
                if (not (newStrip.stripLen % 2)) or (not maintainWinding):
                    # no extra verts in this case
                    newStrip.stripLen += 0
                else:
                    newStrip.strip[newStrip.stripLen] =
                    tempStrip.strip[0]
                    newStrip.stripLen += 1
                break
            tempStrip = tempStrip.next

        if not tempStrip:
            # if we didn't find a strip can we find a strip starting with
            # the last but one vertex the last strip ended with ?
            tempStrip = stripPtr

            while tempStrip:
                if newStrip.strip[newStrip.stripLen-2] == tempStrip.strip[0]:
                    if (not (newStrip.stripLen % 2)) and maintainWinding:
                        newStrip.strip[newStrip.stripLen] =
                        tempStrip.strip[0]
                        newStrip.strip[newStrip.stripLen + 1] =
                        tempStrip.strip[0]
                        newStrip.stripLen += 2
                    else:
                        newStrip.strip[newStrip.stripLen] =
                        tempStrip.strip[0]
                        newStrip.stripLen += 1
                    break
                tempStrip = tempStrip.next

        if not tempStrip:
            # if we haven't found a strip yet use the next one in the
            # list
            tempStrip = stripPtr

            if (not (newStrip.stripLen % 2)) or (not maintainWinding):
                newStrip.strip[newStrip.stripLen] =
                newStrip.strip[newStrip.stripLen - 1]
                newStrip.strip[newStrip.stripLen + 1] =
                tempStrip.strip[0]
                newStrip.stripLen += 2
            else:
                newStrip.strip[newStrip.stripLen] =
                newStrip.strip[newStrip.stripLen - 1]
                newStrip.strip[newStrip.stripLen + 1] =
                tempStrip.strip[0]
                newStrip.strip[newStrip.stripLen + 2] =
                tempStrip.strip[0]
                newStrip.stripLen += 3

        # copy over the verts in the strip
        for j in range(0, tempStrip.stripLen):
            newStrip.strip[newStrip.stripLen] = tempStrip.strip[j]
            newStrip += 1.stripLen
        RwFree(tempStrip.strip)
        tempStrip.strip = None

        if stripPtr == tempStrip:
            stripPtr = stripPtr.next
            RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), tempStrip)
        else:
            tempStrip2 = stripPtr

            while tempStrip2.next != tempStrip:
                tempStrip2 = tempStrip2.next
            tempStrip2.next = tempStrip.next
            RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), tempStrip)


    stripList.head = newStrip
    newStrip.next = None

    RWRETURN(True)
# #endif /* JOINSTRIPS */


#
# TriStripMeshGenerate
#
# On entry:
# On exit:
static RpMeshHeader *
def TriStripMeshGenerate(mesh, preprocess, maintainWinding):
    result: "RpMeshHeader" = None
    triPointers: "RpBuildMeshTriangle" = None
    meshEl: "RpMesh" = None
    i: "RwUInt32" = None
    j: "RwUInt32" = None
    numMats: "RwUInt32" = None
    meshSize: "RwUInt32" = None
    triPointerIndex: "RwUInt32" = None
    tempTriPtr: "RpBuildMeshTriangle" = None
    triList: "RpBuildMeshTriangle" = None
    stripList: "TriStripList" = None
    stripPtr: "TriStripListEntry" = None
    numOutMeshes = 0
    numAllocatedOutMeshes = 0
    stripMeshInds: "RxVertexIndex" = None
    outMeshes = None
    outMeshInfo = None
    totalIndices: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TriStripMeshGenerate"))
    RWASSERT(mesh)

    triPointers = (RpBuildMeshTriangle **)
    RwMalloc(mesh.numTriangles * len(RpBuildMeshTriangle *), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    if not triPointers:
        RWRETURN(None)

    # Fill in pointers so that we can sort
    for i in range(0, mesh.numTriangles):
        triPointers[i] = &(mesh.meshTriangles[i])

    # Now sort 'em
    qsort(triPointers, mesh.numTriangles, len(RpBuildMeshTriangle *), SortPolygons)

    # Figure out how many materials there are
    numMats = 1
    if mesh.numTriangles >= 2:
        lastMat = triPointers[0].material

        for i in range(1, mesh.numTriangles):
            if triPointers[i].material != lastMat:
                # We found another material
                lastMat = triPointers[i].material
                numMats += 1

    # Allocate an outMeshes array
    outMeshes = (RpMesh **)
    RwMalloc(len(RpMesh *) * numMats, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE | rwMEMHINTFLAG_RESIZABLE)
    outMeshInfo = (RpMesh *)
    RwMalloc(len(RpMesh) * numMats, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    numAllocatedOutMeshes = numMats

    # Fill in the materials and use numIndices
    # to indicate triangle run length
    numMats = 1
    outMeshInfo[0].material = triPointers[0].material
    outMeshInfo[0].numIndices = 0
    outMeshInfo[0].indices = None
    if mesh.numTriangles >= 2:
        for i in range(0, mesh.numTriangles - 1):
            if triPointers[i].material != triPointers[i + 1].material:
                outMeshInfo[numMats].material =
                triPointers[i + 1].material
                outMeshInfo[numMats].numIndices = (i + 1)
                outMeshInfo[numMats].indices = None
                outMeshInfo[numMats - 1].numIndices = (i + 1) -
                outMeshInfo[numMats - 1].numIndices
                numMats += 1
    outMeshInfo[numMats - 1].numIndices = mesh.numTriangles -
    outMeshInfo[numMats - 1].numIndices

    # Now lets strip them
    RPMESHGLOBAL(triStripListEntryFreeList) =
    RwFreeListCreate(len(TriStripListEntry), (mesh.numTriangles / 10) + 5, len(RwUInt32), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    triPointerIndex = 0
    tempTriPtr = triPointers
    stripList.head = None

    for i in range(0, numMats):
        # build a tri list for this mesh
        triList = (RpBuildMeshTriangle *)
        RwMalloc(len(RpBuildMeshTriangle) * outMeshInfo[i].numIndices, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
        for j in range(0, outMeshInfo[i].numIndices):
            triList[j] = *tempTriPtr[0]
            tempTriPtr += 1

        # Build a set of strips
        TriStripStripTris(triList, outMeshInfo[i].numIndices, stripList, preprocess)

        # #ifdef JOINSTRIPS
        # Join the strips with degenerate triangles
        TriStripJoin(stripList, maintainWinding)
        # #endif

        stripPtr = stripList.head
        while stripPtr:
            RwUInt32 bytes =
            len(RpMesh) +

            (len(RxVertexIndex) * stripPtr.stripLen)

            # build this into a mesh (this allocated structure is aligned)
            meshEl = RwMalloc(bytes, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
            meshEl.material = outMeshInfo[i].material
            meshEl.numIndices = stripPtr.stripLen
            meshEl.indices = (meshEl + 1)

            for j in range(0, meshEl.numIndices):
                meshEl.indices[j] =
                stripPtr.strip[j]
            # #ifndef JOINSTRIPS
            if numOutMeshes == numAllocatedOutMeshes:
                outMeshes = RwRealloc(outMeshes, len(RpMesh *) * (numOutMeshes * 2), rwMEMHINTDUR_EVENT | rwID_MESHMODULE | rwMEMHINTFLAG_RESIZABLE)
                numAllocatedOutMeshes = numOutMeshes * 2
            # #endif /* JOINSTRIPS */
            outMeshes[numOutMeshes] = meshEl
            numOutMeshes += 1

            stripPtr = stripPtr.next

        while None != stripList.head:
            stripPtr = stripList.head
            stripList.head = stripPtr.next

            RwFree(stripPtr.strip)
            stripPtr.strip = None

            RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), stripPtr)
            stripPtr = None

        RwFree(triList)
        triList = None

    RwFreeListDestroy(RPMESHGLOBAL(triStripListEntryFreeList))
    RPMESHGLOBAL(triStripListEntryFreeList) = None

    # now build the whole mesh
    meshSize = len(RpMeshHeader)
    totalIndices = 0
    for i in range(0, numOutMeshes):
        indexSize: "RwUInt32" = None

        indexSize =
        (len(RxVertexIndex) * outMeshes[i].numIndices)
        meshSize += len(RpMesh) + indexSize

        totalIndices += outMeshes[i].numIndices

    result = _rpMeshHeaderCreate(meshSize)
    result.flags = rpMESHHEADERTRISTRIP
    result.numMeshes = numOutMeshes
    result.serialNum = RPMESHGLOBAL(nextSerialNum)
    result.firstMeshOffset = 0
    result.totalIndicesInMesh = totalIndices
    RPMESHGLOBAL(nextSerialNum)++

    meshEl = (result + 1)
    stripMeshInds = (meshEl + numOutMeshes)
    for i in range(0, numOutMeshes):
        # Add in the next mesh
        meshEl.indices = stripMeshInds
        meshEl.numIndices = outMeshes[i].numIndices
        meshEl.material = outMeshes[i].material

        # And the indices
        meshSize = (len(RxVertexIndex) * outMeshes[i].numIndices)
        memcpy(stripMeshInds, outMeshes[i].indices, meshSize)

        # Skip to next
        stripMeshInds += meshEl.numIndices
        meshEl += 1

        # Don't need this any more
        RwFree(outMeshes[i])
        outMeshes[i] = None

    # #if 0
    RWMESSAGE(("%d meshes, %d indices", numOutMeshes, totalIndices))
    # #endif

    RwFree(triPointers)
    triPointers = None

    RwFree(outMeshes)
    outMeshes = None

    RwFree(outMeshInfo)
    outMeshInfo = None

    RWRETURN(result)


#
# _rpTriStripPolygonSharedVertex4
#
# On entry:
# On exit:   TRUE if a vertex is ahared by all four polygons
RwBool: "static" = None
_rpTriStripPolygonSharedVertex4(RpTriStripPolygon *poly1, RpTriStripPolygon *poly2, RpTriStripPolygon *poly3, RpTriStripPolygon *poly4)
    RwUInt32 i, j, k, l

    RWFUNCTION( RWSTRING( "_rpTriStripPolygonSharedVertex4" ) )

    for i in range(0, poly1.numEdges):
        for j in range(0, poly2.numEdges):
            if poly1.vertIndex[i] == poly2.vertIndex[j]:
                break

        if j < poly2.numEdges:
            for k in range(0, poly3.numEdges):
                if poly1.vertIndex[i] == poly3.vertIndex[k]:
                    break

            if k < poly3.numEdges:
                for l in range(0, poly4.numEdges):
                    if poly1.vertIndex[i] == poly4.vertIndex[l]:
                        break

                if l < poly3.numEdges:
                    RWRETURN( True )

    RWRETURN( False )


#
# _rpTriStripPolygonSharedVertex3
#
# On entry:
# On exit:  The index of a vertex shared by all three polygons
RxVertexIndex: "static" = None
_rpTriStripPolygonSharedVertex3(RpTriStripPolygon *polygon1, RpTriStripPolygon *polygon2, RpTriStripPolygon *polygon3)
    RwUInt32 i, j, k

    RWFUNCTION(RWSTRING("_rpTriStripPolygonSharedVertex3"))
    RWASSERT(polygon1 and polygon2 and polygon3)

    for i in range(0, polygon1.numEdges):
        for j in range(0, polygon2.numEdges):
            if polygon1.vertIndex[i] == polygon2.vertIndex[j]:
                for k in range(0, polygon3.numEdges):
                    if polygon1.vertIndex[i] == polygon3.vertIndex[k]:
                        raise GotoError('found')  # python does not do goto. we are sorry.

    found:
        pass  # TODO(snake): port the rest of this
    RWASSERT(i < polygon1.numEdges)
    RWRETURN(polygon1.vertIndex[i])


#
# _rpTriStripPolygonSharedVertex2
#
# On entry:
# On exit:  The index of a vertex shared by both polygons
RxVertexIndex: "static" = None
_rpTriStripPolygonSharedVertex2(RpTriStripPolygon *polygon1, RpTriStripPolygon *polygon2)
    RwUInt32 i, j

    RWFUNCTION(RWSTRING("_rpTriStripPolygonSharedVertex2"))
    RWASSERT(polygon1 and polygon2)

    for i in range(0, polygon1.numEdges):
        for j in range(0, polygon2.numEdges):
            if polygon1.vertIndex[i] == polygon2.vertIndex[j]:
                raise GotoError('found')  # python does not do goto. we are sorry.

    found:
        pass  # TODO(snake): port the rest of this
    RWASSERT(i < polygon1.numEdges)
    RWRETURN(polygon1.vertIndex[i])


#
# _rpTriStripPolygonOtherSharedVertex2
#
# On entry:
# On exit:  The index of another vertex shared by both polygons
RxVertexIndex: "static" = None
_rpTriStripPolygonOtherSharedVertex2(RpTriStripPolygon *polygon1, RpTriStripPolygon *polygon2, RxVertexIndex index)
    RwUInt32 i, j

    RWFUNCTION(RWSTRING("_rpTriStripPolygonOtherSharedVertex2"))
    RWASSERT(polygon1 and polygon2)

    for i in range(0, polygon1.numEdges):
        if index != polygon1.vertIndex[i]:
            for j in range(0, polygon2.numEdges):
                if polygon1.vertIndex[i] == polygon2.vertIndex[j]:
                    raise GotoError('found')  # python does not do goto. we are sorry.

    found:
        pass  # TODO(snake): port the rest of this
    RWASSERT(i < polygon1.numEdges)
    RWRETURN(polygon1.vertIndex[i])


#
# _rpTriStripPolygonOtherVertex
#
# On entry:
# On exit:  The index of another vertex of the polygon
RxVertexIndex: "static" = None
_rpTriStripPolygonOtherVertex(RpTriStripPolygon *polygon, RxVertexIndex index1, RxVertexIndex index2)
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripPolygonOtherVertex"))
    RWASSERT(polygon)

    for i in range(0, polygon.numEdges):
        if index1 != polygon.vertIndex[i] and index2 != polygon.vertIndex[i]:
            break

    RWASSERT(i < polygon.numEdges)
    RWRETURN(polygon.vertIndex[i])


#
# _rpTriStripTunnelEdges
#
# On entry:
# On exit:  The edges of the tunnel are complemented.
void: "static" = None
_rpTriStripTunnelEdges(RpTriStripTunnel *tunnel)
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripTunnelEdges"))

    if tunnel.length == 6:
        i = 0

    for i in range(0, tunnel.length):
        tunnel.edges[i].strip = not tunnel.edges[i].strip

    RWRETURNVOID()


#
# _rpTriStripPolygonNumStripEdges
#
# On entry:
# On exit:  The number of strip edges the polygon has.
RwUInt32: "static" = None
_rpTriStripPolygonNumStripEdges(RpTriStripPolygon *polygon)
    numStripEdges: "RwUInt32" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripPolygonNumStripEdges"))

    numStripEdges = 0
    for i in range(0, polygon.numEdges):
        if polygon.edges[i].strip:
            numStripEdges += 1

    RWASSERT(numStripEdges < 3)
    RWRETURN(numStripEdges)


#
# _rpTriStripMeshComplementTunnel
#
# On entry:
# On exit:  The edges of the tunnel are complemented and the strip end polygon
# list is updated.
void: "static" = None
_rpTriStripMeshComplementTunnel(RpTriStripMesh *mesh, RpTriStripTunnel *tunnel)
    polygon: "RpTriStripPolygon" = None
    numStripEdges: "RwUInt32" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripMeshComplementTunnel"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    _rpTriStripTunnelEdges(tunnel)

    for i in range(0, tunnel.length + 1):
        polygon = tunnel.polygons[i]
        numStripEdges = _rpTriStripPolygonNumStripEdges(polygon)

        if rwLLLinkAttached(polygon.inEndLink):
            if numStripEdges > 1:
                rwLinkListRemoveLLLink(polygon.inEndLink)
                rwLLLinkInitialize(polygon.inEndLink)
                RWASSERT(rwLinkListGetTerminator(mesh.polygonEndList) != rwLinkListGetFirstLLLink(mesh.polygonEndList))
        else:
            if numStripEdges < 2:
                rwLinkListAddLLLink(mesh.polygonEndList, polygon.inEndLink)

    RWRETURNVOID()


#
# _rpTriStripTunnelCheckStrips
#
# On entry:
# On exit:  TRUE if the tunnel edges can be complemented without generating
# any loops.
RwBool: "static" = None
_rpTriStripTunnelCheckStrips(RpTriStripTunnel *tunnel)
    RpTriStripPolygon *polygon, *curr, *next, *temp
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripTunnelCheckStrips"))

    # check for loops
    while True:  # was: for(i = 0; i < tunnel->length; i += 2)  TODO(snake): figure out what this loop does
        polygon = tunnel.polygons[i]
        curr = tunnel.polygons[i+1]
        next = RpTriStripPolygonFollowStrip(curr, polygon)

        while None != next and polygon != next:
            temp = RpTriStripPolygonFollowStrip(next, curr)
            curr = next
            next = temp

        if None != next:
            RWRETURN(False)

    RWRETURN(True)


#
# _rpTriStripTunnelCost
#
# On entry:
# On exit:  The cost of all the tristrips the tunnel affects.
RwUInt32: "static" = None
_rpTriStripTunnelCost(RpTriStripTunnel *tunnel, RpTriStripTunnelData *tunnelData)
    i: "RwUInt32" = None
    cost: "RwUInt32" = None
    RpTriStripPolygon *polygon, *next, *next2
    testFrame = 1

    RWFUNCTION(RWSTRING("_rpTriStripTunnelCost"))

    cost = 0
    for i in range(0, tunnel.length + 1):
        # find start of strip
        polygon = tunnel.polygons[i]

        if testFrame != polygon.testFrame:
            next = RpTriStripPolygonFollowStrip(polygon, None)
            while None != next:
                next2 = RpTriStripPolygonFollowStrip(next, polygon)
                polygon = next
                next = next2
            cost += tunnelData.costCB(polygon, testFrame, tunnelData.data)
    testFrame += 1

    RWRETURN(cost)


#
# _rpTriStripTunnelValid
#
# On entry:
# On exit:  TRUE if the tunnel is valid and improves the stripification of the
# mesh.
RwBool: "static" = None
_rpTriStripTunnelValid(RpTriStripTunnel *tunnel, RpTriStripTunnelData *tunnelData)
    result: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpTriStripTunnelValid"))
    RWASSERT(tunnel)
    RWASSERT(tunnelData)

    if tunnel.length & 1 and not rwLLLinkAttached(tunnel.polygons[tunnel.length].inEndLink):
        RWRETURN(False)

    _rpTriStripTunnelEdges(tunnel)
    result = _rpTriStripTunnelCheckStrips(tunnel)

    if not result or tunnel.length < 2:
        _rpTriStripTunnelEdges(tunnel)
    else:
        RwUInt32 oldCost, newCost

        newCost = _rpTriStripTunnelCost(tunnel, tunnelData)
        _rpTriStripTunnelEdges(tunnel)
        oldCost = _rpTriStripTunnelCost(tunnel, tunnelData)

        result = oldCost > newCost

    RWRETURN(result)


#
# _rpTriStripTunnelFind
#
# On entry:
# On exit:  Finds the shortest valid tunnel of length less than
# tunnel->maxLength
RwBool: "static" = None
_rpTriStripTunnelFind(RpTriStripTunnel *tunnel, RpTriStripTunnelData *tunnelData, _rpTriStripTunnelStack *stack)
    top: "_rpTriStripTunnelStack" = None
    polygon: "RpTriStripPolygon" = None
    edge: "RpTriStripEdge" = None
    strip: "RwBool" = None
    RwUInt32 i, j

    RWFUNCTION(RWSTRING("_rpTriStripTunnelFind"))
    RWASSERT(tunnel)
    RWASSERT(tunnelData)
    RWASSERT(stack)

    # put initial edges on stack
    top = stack
    for i in range(0, tunnel.polygons[0].numEdges):
        edge = tunnel.polygons[0].edges[i]

        if not edge.strip:
            polygon = tunnel.polygons[0] == edge.poly1
            ? edge.poly2 : edge.poly1

            if None != polygon:
                top.edge = edge
                top.polygon = polygon
                top.length = 1
                top += 1

    while stack < top:
        # get next edge to test from stack
        top -= 1
        RWASSERT(top.polygon)
        RWASSERT(top.edge)
        tunnel.length = top.length
        tunnel.edges[tunnel.length - 1] = top.edge
        tunnel.polygons[tunnel.length] = top.polygon
        strip = tunnel.length & 1

        # test for complete valid tunnel
        if _rpTriStripTunnelValid(tunnel, tunnelData):
            RWRETURN(True)

        # add possible continuations to stack
        if tunnel.length < tunnel.maxLength:
            polygon = tunnel.polygons[tunnel.length]

            for i in range(0, polygon.numEdges):
                edge = polygon.edges[i]

                if strip == edge.strip and edge != tunnel.edges[tunnel.length - 1]:
                    top.polygon = polygon == edge.poly1
                    ? edge.poly2 : edge.poly1
                    if None != top.polygon:

                        for j in range(0, tunnel.length + 1):
                            if top.polygon == tunnel.polygons[j]:
                                break

                        if j > tunnel.length:
                            top.length = tunnel.length + 1
                            top.edge = edge
                            top += 1

    RWRETURN(False)


#
# _rpTriStripPolygonWindingCorrect
#
# On entry:
# On exit:
RwBool: "static" = None
_rpTriStripPolygonWindingCorrect(RpTriStripPolygon *polygon, RxVertexIndex index1, RxVertexIndex index2, RwUInt32 winding)
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripPolygonWindingCorrect"))
    RWASSERT(polygon)

    for i in range(0, polygon.numEdges):
        if index1 == polygon.vertIndex[i]:
            break
    RWASSERT(i < polygon.numEdges)

    if index2 == polygon.vertIndex[(i + 1) % polygon.numEdges]:
        RWRETURN(1 == winding)
    else:
        RWRETURN(2 == winding)


#
# _rpTriStripPolygonStripIndex
#
# On entry:
# On exit:  TRUE if the polygon uses index2 (i.e. the tristrip can be continued without fan vertices). index points to the next vertex index.
RwBool: "static" = None
_rpTriStripPolygonStripIndex(RpTriStripPolygon *polygon, RxVertexIndex index1, RxVertexIndex index2, RxVertexIndex index3, RxVertexIndex *index)
    i: "RwUInt32" = None
    tristrip = False

    RWFUNCTION(RWSTRING("_rpTriStripPolygonStripIndex"))
    RWASSERT(polygon)
    RWASSERT(3 == polygon.numEdges)
    RWASSERT(index)
    RWASSERT(index1 != index2 and index2 != index3 and index3 != index1)
    # #ifdef RWDEBUG
    if True:  # scoped block (python does not have those, so here is an if)
        numShared: "RwUInt32" = None

        numShared = 0
        for i in range(0, polygon.numEdges):
            if index1 == polygon.vertIndex[i] or index2 == polygon.vertIndex[i] or index3 == polygon.vertIndex[i]:
                numShared += 1
        RWASSERT(2 <= numShared)
    # #endif

    *index = index1
    for i in range(0, polygon.numEdges):
        if index1 != polygon.vertIndex[i] and index2 != polygon.vertIndex[i] and index3 != polygon.vertIndex[i]:
            *index = polygon.vertIndex[i]
        elif index2 == polygon.vertIndex[i]:
            tristrip = True

    RWRETURN(tristrip)


#
# _rpTriStripPolygonSharedVertices
#
# On entry:
# On exit:
RwUInt32: "static" = None
_rpTriStripPolygonSharedVertices(RpTriStripPolygon *polygon1, RpTriStripPolygon *polygon2)
    numShared: "RwUInt32" = None
    RwUInt32 i, j

    RWFUNCTION(RWSTRING("_rpTriStripPolygonSharedVertices"))
    RWASSERT(polygon1)
    RWASSERT(polygon2)

    numShared = 0
    for i in range(0, polygon1.numEdges):
        for j in range(0, polygon2.numEdges):
            if polygon1.vertIndex[i] == polygon2.vertIndex[j]:
                numShared += 1
                break

    RWRETURN(numShared)


#
# _rpTriStripPolygonAdjCount
#
# On entry:
# On exit:
RwUInt32: "static" = None
_rpTriStripPolygonAdjCount(RpTriStripPolygon *polygon)
    RwUInt32 i, adj
    edge: "RpTriStripEdge" = None

    RWFUNCTION(RWSTRING("_rpTriStripPolygonAdjCount"))

    adj = 0
    for i in range(0, polygon.numEdges):
        edge = polygon.edges[i]

        if (None != edge.poly1 and polygon != edge.poly1 and rwLLLinkAttached(edge.poly1.inFreeLink)) or (None != edge.poly2 and polygon != edge.poly2 and rwLLLinkAttached(edge.poly2.inFreeLink)):
            adj += 1

    RWRETURN(adj)


#
# _rpTriStripEdgeFindNext
#
# On entry:
# On exit:
static RpTriStripEdge *
_rpTriStripEdgeFindNext(RpTriStripEdge *edge, RpTriStripPolygon *polygon, RxVertexIndex otherIndex, RwUInt32 testFrame)
    # initialized to prevent incorrect compiler warning
    testEdge = None
    testPolygon: "RpTriStripPolygon" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripEdgeFindNext"))

    RWASSERT(3 == polygon.numEdges)

    for i in range(0, 3):
        testEdge = polygon.edges[i]

        if edge != testEdge and otherIndex != testEdge.vert1 and otherIndex != testEdge.vert2:
            testPolygon = polygon == testEdge.poly1
            ? testEdge.poly2 : testEdge.poly1

            if None != testPolygon and testFrame != testPolygon.testFrame and rwLLLinkAttached(testPolygon.inFreeLink):
                break

    if 3 == i:
        for i in range(0, 3):
            testEdge = polygon.edges[i]

            if edge != testEdge:
                testPolygon = polygon == testEdge.poly1
                ? testEdge.poly2 : testEdge.poly1

                if None != testPolygon and testFrame != testPolygon.testFrame and rwLLLinkAttached(testPolygon.inFreeLink):
                    break

    if 3 == i:
        RWRETURN(None)
    else:
        RWRETURN(testEdge)


#
# _rpTriStripMeshCreate
#
# On entry:
# On exit:
static RpTriStripMesh *
_rpTriStripMeshCreate(RpBuildMeshTriangle **triangles, RwUInt32 numTriangles)
    RwUInt32 i, j
    mesh: "RpTriStripMesh" = None
    RpTriStripEdge *edge, *testEdge = None
    poly: "RpTriStripPolygon" = None
    vertices: "_rpTriStripVertex" = None
    _rpTriStripEdge *edges, *nextEdge
    numVertices: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTriStripMeshCreate"))
    RWASSERT(triangles)
    RWASSERT(numTriangles)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    numVertices = 0
    for i in range(0, numTriangles):
        for j in range(0, 3):
            if triangles[i].vertIndex[j] > numVertices:
                numVertices = triangles[i].vertIndex[j]

    vertices = RwMalloc(numVertices * len(_rpTriStripVertex), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    for i in range(0, numVertices):
        rwLinkListInitialize(vertices[i].triangleList)
    nextEdge = edges = RwMalloc(3 * numTriangles * len(_rpTriStripEdge), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    mesh = RwMalloc(len(RpTriStripMesh) + numTriangles * (len(RpTriStripPolygon) + 3 * len(RpTriStripEdge)), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)

    mesh.numPolygons = numTriangles
    rwLinkListInitialize(mesh.polygonEndList)
    rwLinkListInitialize(mesh.polygonFreeList)
    rwLinkListInitialize(mesh.polygonUsedList)
    rwLinkListInitialize(mesh.edgeFreeList)
    rwLinkListInitialize(mesh.edgeUsedList)

    poly = (mesh + 1)
    edge = (poly + numTriangles)

    for i in range(0, numTriangles):
        # setup polygon
        poly.vertIndex[0] = triangles[i].vertIndex[0]
        poly.vertIndex[1] = triangles[i].vertIndex[1]
        poly.vertIndex[2] = triangles[i].vertIndex[2]

        # triangles should not be degenerate
        RWASSERT(poly.vertIndex[0] != poly.vertIndex[1] and poly.vertIndex[1] != poly.vertIndex[2] and poly.vertIndex[2] != poly.vertIndex[0])

        rwLinkListAddLLLink(mesh.polygonUsedList, poly.inUsedLink)
        rwLinkListAddLLLink(mesh.polygonEndList, poly.inEndLink)
        poly.numEdges = 3
        poly.testFrame = 0

        # find or create edges
        for j in range(0, 3):
            RxVertexIndex index1, index2
            vertex: "_rpTriStripVertex" = None
            RwLLLink *curr, *end

            index1 = poly.vertIndex[j]
            index2 = poly.vertIndex[(j + 1) % 3]
            if index1 > index2:
                temp: "RxVertexIndex" = None

                temp = index1
                index1 = index2
                index2 = temp
            vertex = vertices + index1

            curr = rwLinkListGetFirstLLLink(vertex.triangleList)
            end = rwLinkListGetTerminator(vertex.triangleList)

            while curr != end:
                testEdge = rwLLLinkGetData(curr, _rpTriStripEdge, inVertexLink).edge

                if index2 == testEdge.vert2 and None == testEdge.poly2 and 2 == _rpTriStripPolygonSharedVertices(poly, testEdge.poly1):
                    break

                curr = rwLLLinkGetNext(curr)

            if curr != end:
                poly.edges[j] = testEdge
                testEdge.poly2 = poly
            else:
                rwLinkListAddLLLink(mesh.edgeUsedList, edge.inUsedLink)
                poly.edges[j] = edge
                edge.poly1 = poly
                edge.poly2 = None
                edge.vert1 = index1
                edge.vert2 = index2
                edge.strip = False
                nextEdge.edge = edge
                rwLinkListAddLLLink(vertex.triangleList, nextEdge.inVertexLink)
                nextEdge += 1
                edge += 1


        poly += 1

    RwFree(edges)
    RwFree(vertices)

    RWRETURN(mesh)


#
# _rpTriStripGetStrip
#
# On entry:
# On exit:
void: "static" = None
_rpTriStripGetStrip(RwLLLink *link, RpTriStripPolygon **polygon1, RpTriStripPolygon **polygon2, RpTriStripPolygon **polygon3, RxVertexIndex *index1, RxVertexIndex *index2, RxVertexIndex *index3)
    RWFUNCTION(RWSTRING("_rpTriStripGetStrip"))

    *polygon1 = rwLLLinkGetData(link, RpTriStripPolygon, inEndLink)
    RWASSERT(3 == (*polygon1).numEdges)

    *polygon2 = RpTriStripPolygonFollowStrip(*polygon1, None)
    if None == *polygon2:
        *index1 = (*polygon1).vertIndex[0]
        *index2 = (*polygon1).vertIndex[1]
        *index3 = (*polygon1).vertIndex[2]
        *polygon3 = None
    else:
        RWASSERT(3 == (*polygon2).numEdges)
        *polygon3 = RpTriStripPolygonFollowStrip(*polygon2, *polygon1)
        if None == *polygon3:
            *index3 = _rpTriStripPolygonSharedVertex2(*polygon1, *polygon2)
        else:
            RWASSERT(3 == (*polygon3).numEdges)
            *index3 = _rpTriStripPolygonSharedVertex3(*polygon1, *polygon2,
            *polygon3)
        *index2 = _rpTriStripPolygonOtherSharedVertex2(*polygon1, *polygon2,
        *index3)
        *index1 = _rpTriStripPolygonOtherVertex(*polygon1, *index2, *index3)

    RWRETURNVOID()


#
# _rpTriStripMeshCreateOutput
#
# On entry:
# On exit:
void: "static" = None
_rpTriStripMeshCreateOutput(RpTriStripMesh *inMesh, RpMesh *outMesh, RpTriStripData *data)
    RwLLLink *curr, *end
    polygon1 = None, *polygon2 = None, *polygon3 = None
    winding: "RwUInt32" = None
    /* 0 ignoring, 1 anticlockwise, 2 clockwise */
    indices: "RxVertexIndex" = None
    RxVertexIndex index1, index2, index3
    RxVertexIndex index, testIndex

    RWFUNCTION(RWSTRING("_rpTriStripMeshCreateOutput"))
    RWASSERT(inMesh)
    RWASSERT(outMesh)
    RWASSERT(data)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    winding = data.ignoreWinding ? 0 : 1
    indices = outMesh.indices
    curr = end = rwLinkListGetTerminator(inMesh.polygonEndList)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if curr == end:
            curr = rwLinkListGetFirstLLLink(inMesh.polygonEndList)
            while curr != end:
                _rpTriStripGetStrip(curr, polygon1, polygon2, polygon3, index1, index2, index3)

                if not winding or _rpTriStripPolygonWindingCorrect(polygon1, index1, index2, winding):
                    if winding:
                        winding ^= 3
                    if indices != outMesh.indices:
                        indices[0] = indices[-1]
                        indices[1] = index1
                        indices += 2
                    break

                curr = rwLLLinkGetNext(curr)

        if curr == end:
            curr = rwLinkListGetFirstLLLink(inMesh.polygonEndList)

            if curr == end:
                break

            _rpTriStripGetStrip(curr, polygon1, polygon2, polygon3, index1, index2, index3)

            if indices != outMesh.indices:
                indices[0] = indices[-1]
                indices[1] = index1
                indices += 2
            *indices += 1 = index1

        *indices += 1 = index1
        *indices += 1 = index2
        *indices += 1 = index3
        RWASSERT(indices[-3] != indices[-2] and indices[-2] != indices[-1] and indices[-1] != indices[-3])
        RWASSERT(not winding or _rpTriStripPolygonWindingCorrect( polygon1, indices[-3], indices[-2], winding ^ 3))

        while None != polygon2:
            polygon1 = polygon2
            polygon2 = polygon3
            polygon3 = None != polygon2
            ? RpTriStripPolygonFollowStrip(polygon2, polygon1) : None

            if rwLLLinkAttached(polygon1.inEndLink):
                rwLinkListRemoveLLLink(polygon1.inEndLink)
                rwLLLinkInitialize(polygon1.inEndLink)

            # test whether fanning is required
            if _rpTriStripPolygonStripIndex(polygon1, indices[-3], indices[-2], indices[-1], index):
                if winding:
                    if _rpTriStripPolygonWindingCorrect(polygon1, indices[-2], indices[-1], winding):
                        winding ^= 3
                    else:
                        indices[0] = indices[-2]
                        indices[1] = indices[-2]
                        indices[2] = indices[-1]
                        indices += 3
                *indices += 1 = index
            # look at next index to determine which way to fan
            elif None == polygon2 or _rpTriStripPolygonStripIndex( polygon2, indices[-3], indices[-1], index, testIndex):
                indices[0] = indices[-1]
                indices[-1] = indices[-3]
                indices += 1
                if winding:
                    if not _rpTriStripPolygonWindingCorrect(polygon1, indices[-2], indices[-1], winding ^ 3):
                        indices[1] = indices[-2]
                        indices[2] = indices[-1]
                        indices[0] = indices[-1]
                        indices[-2] = indices[-1]
                        indices += 3
                        winding ^= 3
                *indices += 1 = index
            # look at next index to determine which way to fan
            elif None == polygon3 or _rpTriStripPolygonStripIndex( polygon3, indices[-3], index, testIndex, testIndex):
                index1 = indices[-3]
                indices[0] = indices[-1]
                indices += 1
                if winding:
                    if _rpTriStripPolygonWindingCorrect(polygon1, indices[-1], index1, winding):
                        winding ^= 3
                    else:
                        indices[0] = indices[-1]
                        indices += 1
                *indices += 1 = index1
                *indices += 1 = index
            else:
                index1 = indices[-3]
                indices[0] = indices[-1]
                indices += 1
                if winding:
                    if _rpTriStripPolygonWindingCorrect(polygon1, indices[-1], index, winding):
                        winding ^= 3
                    else:
                        indices[0] = indices[-1]
                        indices += 1
                *indices += 1 = index
                *indices += 1 = index1

            RWASSERT(indices[-3] != indices[-2] and indices[-2] != indices[-1] and indices[-1] != indices[-3])
            RWASSERT(not winding or _rpTriStripPolygonWindingCorrect( polygon1, indices[-3], indices[-2], winding ^ 3))

        rwLinkListRemoveLLLink(curr)
        rwLLLinkInitialize(curr)

        curr = rwLinkListGetFirstLLLink(inMesh.polygonEndList)
        while curr != end:
            _rpTriStripGetStrip(curr, polygon1, polygon2, polygon3, index1, index2, index3)

            if index1 == indices[-1]:
                if not winding or _rpTriStripPolygonWindingCorrect(polygon1, index1, index2, winding):
                    if winding:
                        winding ^= 3
                    break

            curr = rwLLLinkGetNext(curr)

        if winding and curr == end:
            curr = rwLinkListGetFirstLLLink(inMesh.polygonEndList)
            while curr != end:
                _rpTriStripGetStrip(curr, polygon1, polygon2, polygon3, index1, index2, index3)

                if index1 == indices[-1]:
                    *indices += 1 = index1
                    break

                curr = rwLLLinkGetNext(curr)

        if curr == end:
            curr = rwLinkListGetFirstLLLink(inMesh.polygonEndList)
            while curr != end:
                _rpTriStripGetStrip(curr, polygon1, polygon2, polygon3, index1, index2, index3)

                if index1 == indices[-2]:
                    if not winding or _rpTriStripPolygonWindingCorrect(polygon1, index1, index2, winding ^ 3):
                        *indices += 1 = index1
                        break
                if index2 == indices[-1]:
                    if not winding or _rpTriStripPolygonWindingCorrect(polygon1, index1, index2, winding ^ 3):
                        *indices += 1 = index2
                        break

                curr = rwLLLinkGetNext(curr)

        if winding and curr == end:
            curr = rwLinkListGetFirstLLLink(inMesh.polygonEndList)
            while curr != end:
                _rpTriStripGetStrip(curr, polygon1, polygon2, polygon3, index1, index2, index3)

                if index1 == indices[-2]:
                    winding ^= 3
                    *indices += 1 = index1
                    *indices += 1 = index1
                    break

                if index2 == indices[-1]:
                    winding ^= 3
                    *indices += 1 = index2
                    *indices += 1 = index2
                    break

                curr = rwLLLinkGetNext(curr)
    if not (1): break  # end of do-while

    outMesh.numIndices = indices - outMesh.indices
    RWASSERT(outMesh.numIndices)

    RWRETURNVOID()


#
# \ingroup rpmesh
# \ref RpBuildMeshGenerateTrivialTriStrip generates singleton triangle
# strips.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data  pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
# \see RpBuildMeshGenerateTriStrip
#
RpMeshHeader *
def RpBuildMeshGenerateTrivialTriStrip(buildMesh, __RWUNUSED__):
    result = None
    meshTriangles = None
    numIndices: "RwUInt32" = None
    numTriangles: "RwUInt32" = None
    numStrips: "RwInt32" = None
    meshSize: "RwUInt32" = None
    FillStripInds = None
    FillStripEl = None

    RWAPIFUNCTION(RWSTRING("RpBuildMeshGenerateTrivialTriStrip"))
    RWASSERT(buildMesh)

    # Read data
    meshTriangles = buildMesh.meshTriangles
    numTriangles = buildMesh.numTriangles
    numStrips = numTriangles

    # Build the composite mesh
    numIndices = numTriangles * 3

    meshSize = ((len(RpMeshHeader)) + (len(RpMesh) * numStrips) + (len(RxVertexIndex) * numIndices))

    result = _rpMeshHeaderCreate(meshSize)
    memset(result, rwFREELISTCLEANLANDFILL, meshSize)

    result.flags = rpMESHHEADERTRISTRIP
    result.numMeshes = numStrips
    result.serialNum = 0
    result.totalIndicesInMesh = numIndices
    result.firstMeshOffset = 0

    FillStripEl = (RpMesh *) & result[1]
    FillStripInds = (RxVertexIndex *) & FillStripEl[numStrips]

    while numStrips -= 1 >= 0:
        # Fill in the current output mesh ...
        FillStripEl.indices = FillStripInds
        FillStripEl.numIndices = 3
        FillStripEl.material = meshTriangles.material

        # ... and its indices
        *FillStripInds += 1 = (meshTriangles.vertIndex[0])
        *FillStripInds += 1 = (meshTriangles.vertIndex[1])
        *FillStripInds += 1 = (meshTriangles.vertIndex[2])

        # Move to next mesh
        meshTriangles += 1
        FillStripEl += 1

    RWRETURN (result)


#
# \ingroup rpmesh
# \ref RpBuildMeshGenerateDefaultTriStrip generates a triangle strip by
# selecting a starting triangle with the lowest adjacency and builds the
# strip off it. This is repeated until the mesh is stripped.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data  pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
# \see RpBuildMeshGenerateTriStrip
#
RpMeshHeader *
def RpBuildMeshGenerateDefaultTriStrip(buildMesh, __RWUNUSED__):
    RWAPIFUNCTION(RWSTRING("RpBuildMeshGenerateDefaultTriStrip"))
    RWASSERT(buildMesh)

    RWRETURN(TriStripMeshGenerate(buildMesh, False, True))

#
# \ingroup rpmesh
# \ref RpBuildMeshGenerateDefaultIgnoreWindingTriStrip generates a triangle
# strip by selecting a starting triangle with the lowest adjacency and builds
# the strip off it. This is repeated until the mesh is stripped.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data  pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
# \see RpBuildMeshGenerateTriStrip
#
RpMeshHeader *
def RpBuildMeshGenerateDefaultIgnoreWindingTriStrip(buildMesh, __RWUNUSED__):
    RWAPIFUNCTION(RWSTRING("RpBuildMeshGenerateDefaultIgnoreWindingTriStrip"))
    RWASSERT(buildMesh)

    RWRETURN(TriStripMeshGenerate(buildMesh, False, False))

#
# \ingroup rpmesh
# \ref RpBuildMeshGeneratePreprocessTriStrip generates a triangle strip by
# selecting a starting triangle with the lowest adjacency. It then builds a
# strip off each side of triangle and chooses the longest (not counting
# degenerates). This is repeated until the mesh is stripped.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data  pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
# \see RpBuildMeshGenerateTriStrip
#
RpMeshHeader *
def RpBuildMeshGeneratePreprocessTriStrip(buildMesh, __RWUNUSED__):
    RWAPIFUNCTION(RWSTRING("RpBuildMeshGeneratePreprocessTriStrip"))
    RWASSERT(buildMesh)

    RWRETURN(TriStripMeshGenerate(buildMesh, True, True))

#
# \ingroup rpmesh
# \ref RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip generates a triangle
# strip by selecting a starting triangle with the lowest adjacency. It then
# builds a strip off each side of triangle and chooses the longest (not
# counting degenerates). This is repeated until the mesh is stripped.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data  pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
# \see RpBuildMeshGenerateTriStrip
#
RpMeshHeader *
def RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip(buildMesh, __RWUNUSED__):
    RWAPIFUNCTION(RWSTRING("RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip"))
    RWASSERT(buildMesh)

    RWRETURN(TriStripMeshGenerate(buildMesh, True, False))


static RpMeshHeader *
def BuildMeshGenerateExhaustiveTriStrip(buildMesh, __RWUNUSED__, maintainWinding):
    result: "RpMeshHeader" = None
    triPointers: "RpBuildMeshTriangle" = None
    meshEl: "RpMesh" = None
    i: "RwUInt32" = None
    j: "RwUInt32" = None
    numMats: "RwUInt32" = None
    meshSize: "RwUInt32" = None
    triPointerIndex: "RwUInt32" = None
    tempTriPtr: "RpBuildMeshTriangle" = None
    triList: "RpBuildMeshTriangle" = None
    stripList: "TriStripList" = None
    stripPtr: "TriStripListEntry" = None
    numOutMeshes = 0
    numAllocatedOutMeshes = 0
    stripMeshInds: "RxVertexIndex" = None
    outMeshes = None
    outMeshInfo = None
    totalIndices: "RwUInt32" = None

    RWFUNCTION(RWSTRING("BuildMeshGenerateExhaustiveTriStrip"))
    RWASSERT(buildMesh)

    triPointers = (RpBuildMeshTriangle **)
    RwMalloc(buildMesh.numTriangles * len(RpBuildMeshTriangle *), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
    if not triPointers:
        RWRETURN(None)

    # Fill in pointers so that we can sort
    for i in range(0, buildMesh.numTriangles):
        triPointers[i] = &(buildMesh.meshTriangles[i])

    # Now sort 'em
    qsort(triPointers, buildMesh.numTriangles, len(RpBuildMeshTriangle *), SortPolygons)

    # Figure out how many materials there are
    numMats = 1
    if buildMesh.numTriangles >= 2:
        lastMat = triPointers[0].material

        for i in range(1, buildMesh.numTriangles):
            if triPointers[i].material != lastMat:
                # We found another material
                lastMat = triPointers[i].material
                numMats += 1

    # Allocate an outMeshes array
    outMeshes = RwMalloc(len(RpMesh *) * numMats, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE | rwMEMHINTFLAG_RESIZABLE)
    outMeshInfo = RwMalloc(len(RpMesh) * numMats, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    numAllocatedOutMeshes = numMats

    # Fill in the materials and use numIndices
    # to indicate triangle run length
    numMats = 1
    outMeshInfo[0].material = triPointers[0].material
    outMeshInfo[0].numIndices = 0
    outMeshInfo[0].indices = None
    if buildMesh.numTriangles >= 2:
        for i in range(0, buildMesh.numTriangles - 1):
            if triPointers[i].material != triPointers[i + 1].material:
                outMeshInfo[numMats].material =
                triPointers[i + 1].material
                outMeshInfo[numMats].numIndices = (i + 1)
                outMeshInfo[numMats].indices = None
                outMeshInfo[numMats - 1].numIndices = (i + 1) -
                outMeshInfo[numMats - 1].numIndices
                numMats += 1
    outMeshInfo[numMats - 1].numIndices = buildMesh.numTriangles -
    outMeshInfo[numMats - 1].numIndices

    # Now lets strip them
    RPMESHGLOBAL(triStripListEntryFreeList) =
    RwFreeListCreate(len(TriStripListEntry), (buildMesh.numTriangles / 10) + 5, len(RwUInt32), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    triPointerIndex = 0
    tempTriPtr = triPointers
    stripList.head = None

    for i in range(0, numMats):
        # build a tri list for this mesh
        triList = (RpBuildMeshTriangle *)
        RwMalloc(len(RpBuildMeshTriangle) * outMeshInfo[i].numIndices, rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

        for j in range(0, outMeshInfo[i].numIndices):
            triList[j] = *tempTriPtr[0]
            tempTriPtr += 1

        # Build a set of strips
        TriStripStripTrisExhaustive(triList, outMeshInfo[i].numIndices, stripList)

        # #ifdef JOINSTRIPS
        # Join the strips with degenerate triangles
        TriStripJoin(stripList, maintainWinding)
        # #endif

        stripPtr = stripList.head
        while stripPtr:
            RwUInt32 bytes =
            len(RpMesh) +

            (len(RxVertexIndex) * stripPtr.stripLen)

            # build this into a mesh (this allocated structure is aligned)
            meshEl = RwMalloc(bytes, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
            meshEl.material = outMeshInfo[i].material
            meshEl.numIndices = stripPtr.stripLen
            meshEl.indices = (meshEl + 1)

            for j in range(0, meshEl.numIndices):
                meshEl.indices[j] =
                stripPtr.strip[j]
            # #ifndef JOINSTRIPS
            if numOutMeshes == numAllocatedOutMeshes:
                outMeshes = RwRealloc(outMeshes, len(RpMesh *) * (numOutMeshes * 2), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE | rwMEMHINTFLAG_RESIZABLE)
                numAllocatedOutMeshes = numOutMeshes * 2
            # #endif /* JOINSTRIPS */
            outMeshes[numOutMeshes] = meshEl
            numOutMeshes += 1

            stripPtr = stripPtr.next

        while None != stripList.head:
            stripPtr = stripList.head
            stripList.head = stripPtr.next

            RwFree(stripPtr.strip)
            stripPtr.strip = None

            RwFreeListFree(RPMESHGLOBAL(triStripListEntryFreeList), stripPtr)
            stripPtr = None

        RwFree(triList)
        triList = None

    RwFreeListDestroy(RPMESHGLOBAL(triStripListEntryFreeList))
    RPMESHGLOBAL(triStripListEntryFreeList) = None

    # now build the whole mesh
    meshSize = len(RpMeshHeader)
    totalIndices = 0
    for i in range(0, numOutMeshes):
        indexSize: "RwUInt32" = None

        indexSize =
        (len(RxVertexIndex) * outMeshes[i].numIndices)
        meshSize += len(RpMesh) + indexSize

        totalIndices += outMeshes[i].numIndices

    result = _rpMeshHeaderCreate(meshSize)
    result.flags = rpMESHHEADERTRISTRIP
    result.numMeshes = numOutMeshes
    result.serialNum = RPMESHGLOBAL(nextSerialNum)
    result.firstMeshOffset = 0
    result.totalIndicesInMesh = totalIndices
    RPMESHGLOBAL(nextSerialNum)++

    meshEl = (result + 1)
    stripMeshInds = (meshEl + numOutMeshes)
    for i in range(0, numOutMeshes):
        # Add in the next mesh
        meshEl.indices = stripMeshInds
        meshEl.numIndices = outMeshes[i].numIndices
        meshEl.material = outMeshes[i].material

        # And the indices
        meshSize = (len(RxVertexIndex) * outMeshes[i].numIndices)
        memcpy(stripMeshInds, outMeshes[i].indices, meshSize)

        # Skip to next
        stripMeshInds += meshEl.numIndices
        meshEl += 1

        # Don't need this any more
        RwFree(outMeshes[i])
        outMeshes[i] = None

    # #if 0
    RWMESSAGE(("%d meshes, %d indices", numOutMeshes, totalIndices))
    # #endif

    RwFree(triPointers)
    triPointers = None

    RwFree(outMeshes)
    outMeshes = None

    RwFree(outMeshInfo)
    outMeshInfo = None

    RWRETURN(result)


#
# \ingroup rpmesh
# \ref RpBuildMeshGenerateExhaustiveTriStrip generates a triangle strip
# similarly to \ref RpBuildMeshGeneratePreprocessTriStrip but repeats the
# process starting on every triangle and chooses the longest (not counting
# degenerates). It should be noted that presently this algorithm is not fully
# exhaustive.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data  pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
# \see RpBuildMeshGenerateTriStrip
#
RpMeshHeader *
def RpBuildMeshGenerateExhaustiveTriStrip(buildMesh, data):
    result = None

    RWAPIFUNCTION(RWSTRING("RpBuildMeshGenerateExhaustiveTriStrip"))
    RWASSERT(buildMesh)

    result = BuildMeshGenerateExhaustiveTriStrip(buildMesh, data, True)

    RWRETURN(result)

#
# \ingroup rpmesh
# \ref RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip generates a triangle
# strip similarly to \ref RpBuildMeshGeneratePreprocessTriStrip but repeats
# the process starting on every triangle and chooses the longest (not counting
# degenerates). It should be noted that presently this algorithm is not fully
# exhaustive.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data  pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateTriStrip
#
RpMeshHeader *
def RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip(buildMesh, data):
    result = None

    RWAPIFUNCTION(RWSTRING("RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip"))
    RWASSERT(buildMesh)

    result = BuildMeshGenerateExhaustiveTriStrip(buildMesh, data, False)

    RWRETURN(result)


#
# \ingroup rpmesh
# \ref RpTriStripDefaultCost calculates the cost of a tristrip as the number
# of fans contained in the strip.
#
# \param startPolygon pointer to the polygon at the start of the strip.
# \param testFrame Value that is written to the testFrame of all polygons in
# the tri-strip
# \param data pointer to RpTriStripTunnelData supplied as the user data in the
# RpTriStripData structure passed into \ref RpMeshSetTriStripMethod as the
# user supplied data.
#
# \return the cost of the strip (the number of fans it contains).
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateTriStrip
#
RwUInt32
def RpTriStripDefaultCost(startPolygon, testFrame, __RWUNUSED__):
    cost: "RwUInt32" = None
    RpTriStripPolygon *polygon, *next, *next2, *next3
    RwUInt32 beforeFan, afterFan

    RWAPIFUNCTION(RWSTRING("RpTriStripDefaultCost"))

    cost = 40000
    beforeFan = 1
    afterFan = 0
    polygon = startPolygon
    polygon.testFrame = testFrame
    next = RpTriStripPolygonFollowStrip(polygon, None)

    if None != next:
        next.testFrame = testFrame
        next2 = RpTriStripPolygonFollowStrip(next, polygon)

        if None != next2:
            next2.testFrame = testFrame
            next3 = RpTriStripPolygonFollowStrip(next2, next)
        else:
            next3 = None
    else:
        next2 = None
        next3 = None

    while None != next3:
        next3.testFrame = testFrame

        # check for fan
        if _rpTriStripPolygonSharedVertex4(polygon, next, next2, next3):
            afterFan = 1
            cost += 10000
        elif afterFan:
            afterFan += 1
        else:
            beforeFan += 1

        polygon = next
        next = next2
        next2 = next3
        next3 = RpTriStripPolygonFollowStrip(next2, next)

    if afterFan > beforeFan:
        RWRETURN(cost + beforeFan)
    else:
        RWRETURN(cost + afterFan)


#
# \ingroup rpmesh
# \ref RpTriStripMeshTunnel uses a tunneling algorithm to tristrip the
# supplied mesh.
#
# \param mesh pointer to the mesh to tristrip.
# \param data pointer to RpTriStripData structure passed into
# \ref RpMeshSetTriStripMethod as the user supplied data.
#
# \return the mesh.
#
# \see RpTriStripMeshQuick
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateTriStrip
#
RpTriStripMesh *
def RpTriStripMeshTunnel(mesh, data):
    tunnelData = data
    tunnel: "RpTriStripTunnel" = None
    RwLLLink *curr, *end
    stack: "_rpTriStripTunnelStack" = None
    numTunnels: "RwUInt32" = None
    coeff: "RwReal" = None
    minCoeff: "RwReal" = None

    RWAPIFUNCTION(RWSTRING("RpTriStripMeshTunnel"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    if tunnelData.lengthLimit:
        # create tunnel and stack
        tunnel = RwMalloc(len(RpTriStripTunnel) + tunnelData.lengthLimit * len(RpTriStripEdge *) + (1 + tunnelData.lengthLimit) * len(RpTriStripPolygon *), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
        tunnel.edges = (tunnel + 1)
        tunnel.polygons = (RpTriStripPolygon **)
        (tunnel.edges + tunnelData.lengthLimit)
        tunnel.length = 0
        tunnel.maxLength = 1
        stack = RwMalloc(3 * tunnelData.lengthLimit * len(_rpTriStripTunnelStack), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
        numTunnels = 0
        coeff = 0.0
        minCoeff = RwPow(0.001, tunnelData.quality)

        # perform breadth first search for tunnels
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            end = rwLinkListGetTerminator(mesh.polygonEndList)
            curr = rwLinkListGetFirstLLLink(mesh.polygonEndList)
            RWASSERT(curr != end)

            while curr != end:
                tunnel.polygons[0] = rwLLLinkGetData(curr, RpTriStripPolygon, inEndLink)

                if _rpTriStripTunnelFind(tunnel, tunnelData, stack):
                    break

                curr = rwLLLinkGetNext(curr)

            if curr == end:
                coeff = 0.5 * coeff + numTunnels / mesh.numPolygons
                tunnel += 1.maxLength
                numTunnels = 0

                if coeff < minCoeff or tunnel.maxLength >= tunnelData.lengthLimit:
                    break
            else:
                _rpTriStripMeshComplementTunnel(mesh, tunnel)
                tunnel.length = 0
                numTunnels += 1
        if not (1): break  # end of do-while

        # tidy up
        RwFree(stack)
        RwFree(tunnel)

    RWRETURN(mesh)


#
# \ingroup rpmesh
# \ref RpTriStripMeshQuick generates a triangle strip by selecting a starting
# triangle with the lowest adjacency. It then builds a strip off each side of
# triangle and chooses the longest (not counting degenerates). This is
# repeated until the mesh is stripped.
#
# \param mesh pointer to the mesh to tristrip.
# \param data pointer to user supplied data (ignored).
#
# \return the mesh.
#
# \see RpTriStripMeshTunnel
# \see RpBuildMeshGenerateTriStrip
#
RpTriStripMesh *
def RpTriStripMeshQuick(mesh, __RWUNUSED__):
    RwLLLink *curr, *end
    adjList = [None] * 4  # was RwLinkList[4]
    RwUInt32 i, j
    polygon: "RpTriStripPolygon" = None
    RwUInt32 bestLength, bestDir
    testFrame: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpTriStripMeshQuick"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    rwLinkListInitialize(adjList[0])
    rwLinkListInitialize(adjList[1])
    rwLinkListInitialize(adjList[2])
    rwLinkListInitialize(adjList[3])
    curr = rwLinkListGetFirstLLLink(mesh.polygonUsedList)
    end = rwLinkListGetTerminator(mesh.polygonUsedList)
    while curr != end:
        adj: "RwUInt32" = None
        edge: "RpTriStripEdge" = None

        polygon = rwLLLinkGetData(curr, RpTriStripPolygon, inUsedLink)

        adj = 0
        for i in range(0, polygon.numEdges):
            edge = polygon.edges[i]

            if (None != edge.poly1 and polygon != edge.poly1) or (None != edge.poly2 and polygon != edge.poly2):
                adj += 1

        rwLinkListAddLLLink(adjList[adj], polygon.inFreeLink)

        curr = rwLLLinkGetNext(curr)

    testFrame = 0
    i = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        curr = rwLinkListGetFirstLLLink(adjList[i])
        end = rwLinkListGetTerminator(adjList[i])

        if curr != end:
            RpTriStripEdge *edge, *next
            test: "RpTriStripPolygon" = None
            oldIndex: "RxVertexIndex" = None

            bestLength = 0
            bestDir = 0
            polygon = rwLLLinkGetData(curr, RpTriStripPolygon, inFreeLink)

            for j in range(0, 6):
                length: "RwUInt32" = None

                length = 1
                edge = polygon.edges[j % 3]
                test = polygon == edge.poly1 ? edge.poly2 : edge.poly1
                if None != test and rwLLLinkAttached(test.inFreeLink):
                    oldIndex = j < 3 ? edge.vert1 : edge.vert2
                    testFrame += 1
                    if not testFrame:
                        testFrame = 1
                    polygon.testFrame = testFrame

                    while None != test and testFrame != test.testFrame:
                        test.testFrame = testFrame
                        length += 1

                        next = _rpTriStripEdgeFindNext(edge, test, oldIndex, testFrame)

                        if None != next:
                            if edge.vert1 == next.vert1 or edge.vert1 == next.vert2:
                                oldIndex = edge.vert1
                            else:
                                RWASSERT(edge.vert2 == next.vert1 or edge.vert2 == next.vert2)
                                oldIndex = edge.vert2
                            edge = next
                            test = test == edge.poly1 ? edge.poly2 : edge.poly1
                        else:
                            test = None

                if length > bestLength:
                    bestDir = j
                    bestLength = length

            # create strip and remove strip polygons from adjacency lists
            rwLinkListRemoveLLLink(polygon.inFreeLink)
            rwLLLinkInitialize(polygon.inFreeLink)

            edge = polygon.edges[bestDir % 3]
            test = polygon == edge.poly1 ? edge.poly2 : edge.poly1
            if None != test and rwLLLinkAttached(test.inFreeLink):
                oldIndex = bestDir < 3 ? edge.vert1 : edge.vert2

                while None != test and 0 != test.testFrame:
                    RWASSERT(not edge.strip)
                    RWASSERT(2 > _rpTriStripPolygonNumStripEdges(edge.poly1))
                    RWASSERT(2 > _rpTriStripPolygonNumStripEdges(edge.poly2))
                    edge.strip = True
                    test.testFrame = 0

                    rwLinkListRemoveLLLink(test.inFreeLink)
                    rwLLLinkInitialize(test.inFreeLink)

                    next = _rpTriStripEdgeFindNext(edge, test, oldIndex, 0)

                    if None != next:
                        if edge.vert1 == next.vert1 or edge.vert1 == next.vert2:
                            oldIndex = edge.vert1
                        else:
                            RWASSERT(edge.vert2 == next.vert1 or edge.vert2 == next.vert2)
                            oldIndex = edge.vert2
                        edge = next

                        RWASSERT(rwLLLinkAttached(test.inEndLink))
                        rwLinkListRemoveLLLink(test.inEndLink)
                        rwLLLinkInitialize(test.inEndLink)
                        test = test == edge.poly1 ? edge.poly2 : edge.poly1
                    else:
                        test = None

            # update adjacency lists
            if True:  # scoped block (python does not have those, so here is an if)
                RpTriStripPolygon *prev, *curr, *next

                RWASSERT(1 >= _rpTriStripPolygonNumStripEdges(polygon))
                curr = polygon
                prev = None
                next = RpTriStripPolygonFollowStrip(curr, prev)

                while None != next:
                    RWASSERT(2 >= _rpTriStripPolygonNumStripEdges(next))
                    prev = curr
                    curr = next
                    next = RpTriStripPolygonFollowStrip(curr, prev)

                while None != curr:
                    for j in range(0, 3):
                        temp: "RpTriStripPolygon" = None

                        temp = curr == curr.edges[j].poly1 ? curr.edges[j].poly2 : curr.edges[j].poly1

                        if None != temp and rwLLLinkAttached(temp.inFreeLink):
                            rwLinkListRemoveLLLink(temp.inFreeLink)
                            rwLLLinkInitialize(temp.inFreeLink)
                            rwLinkListAddLLLink(adjList[_rpTriStripPolygonAdjCount(temp)], temp.inFreeLink)

                    next = curr
                    curr = prev
                    prev = None != curr ? RpTriStripPolygonFollowStrip(curr, next) : None

            i = 0
        else:
            i += 1
    if not (i < 4): break  # end of do-while

    RWRETURN(mesh)


#
# \ingroup rpmesh
# \ref RpTriStripPolygonFollowStrip returns the next polygon of the tristrip.
#
# \param curr pointer to current polygon of the tristrip.
# \param prev pointer to the previous polygon of the tristrip. If this is NULL
# then any polygon joined to the current polygon by a strip edge will be
# returned.
#
# \return pointer to the next polygon of the tristrip.
#
RpTriStripPolygon *
def RpTriStripPolygonFollowStrip(curr, prev):

    i: "RwUInt32" = None
    next: "RpTriStripPolygon" = None

    RWAPIFUNCTION(RWSTRING("RpTriStripPolygonFollowStrip"))
    RWASSERT(curr)

    next = None
    for i in range(0, curr.numEdges):
        if curr.edges[i].strip and prev != curr.edges[i].poly1 and prev != curr.edges[i].poly2:
            next = curr == curr.edges[i].poly1
            ? curr.edges[i].poly2 : curr.edges[i].poly1
            break

    RWRETURN(next)


#
# \ingroup rpmesh
# \ref RpBuildMeshGenerateTriStrip generates a triangle strip using the
# tristripping callback supplied in the RpTriStripData structure passed into
# \ref RpMeshSetTriStripMethod as user supplied data.
#
# \return a pointer to the constructed mesh header.
#
# \see RpTriStripMeshTunnel
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
#
RpMeshHeader *
def RpBuildMeshGenerateTriStrip(buildMesh, data):
    triangles: "RpBuildMeshTriangle" = None
    triangle: "RpBuildMeshTriangle" = None
    meshes: "RpTriStripMesh" = None
    i: "RwUInt32" = None
    numTriangles: "RwUInt32" = None
    numMaterials: "RwUInt32" = None
    materialNum: "RwUInt32" = None
    materialStart: "RwUInt32" = None
    triStripData = data
    header: "RpMeshHeader" = None
    mesh: "RpMesh" = None
    indices: "RxVertexIndex" = None

    RWAPIFUNCTION(RWSTRING("RpBuildMeshGenerateTriStrip"))
    RWASSERT(buildMesh)
    RWASSERT(triStripData)
    RWASSERT(triStripData.stripCB)

    # sort non degenerate triangles into material order
    numTriangles = 0
    triangles = RwMalloc(buildMesh.numTriangles * len(RpBuildMeshTriangle *), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)
    for i in range(0, buildMesh.numTriangles):
        triangle = buildMesh.meshTriangles[i]
        if triangle.vertIndex[0] != triangle.vertIndex[1] and triangle.vertIndex[1] != triangle.vertIndex[2] and triangle.vertIndex[2] != triangle.vertIndex[0]:
            triangles[numTriangles += 1] = triangle
    RWASSERT(numTriangles > 0)
    qsort(triangles, numTriangles, len(RpBuildMeshTriangle *), SortPolygons)

    # count number of materials
    numMaterials = 1
    for i in range(1, numTriangles):
        if triangles[i-1].material != triangles[i].material:
            numMaterials += 1
    meshes = RwMalloc(numMaterials * len(RpTriStripMesh *), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    # create a mesh for each material and tristrip it
    materialNum = 0
    materialStart = 0
    for i in range(1, numTriangles):
        if triangles[i-1].material != triangles[i].material:
            meshes[materialNum] =
            _rpTriStripMeshCreate(triangles + materialStart, i - materialStart)
            (triStripData.stripCB)(meshes[materialNum], triStripData.data)

            materialNum += 1
            materialStart = i
    meshes[materialNum] =
    _rpTriStripMeshCreate(triangles + materialStart, i - materialStart)
    (triStripData.stripCB)(meshes[materialNum], triStripData.data)

    # create output mesh header
    header = RwMalloc(len(RpMeshHeader) + numMaterials * len(RpMesh) + 6 * numTriangles * len(RxVertexIndex), rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
    header.flags = rpMESHHEADERTRISTRIP
    header.numMeshes = numMaterials
    header.serialNum = 0
    header.totalIndicesInMesh = 0
    header.firstMeshOffset = 0

    # create output meshes
    mesh = (header + 1)
    indices = (mesh + numMaterials)
    materialNum = 0
    for i in range(1, numTriangles):
        if triangles[i-1].material != triangles[i].material:
            mesh.indices = indices
            mesh.material = triangles[i-1].material
            _rpTriStripMeshCreateOutput(meshes[materialNum], mesh, triStripData)
            indices += mesh.numIndices
            header.totalIndicesInMesh += mesh.numIndices
            mesh += 1
            materialNum += 1
    mesh.indices = indices
    mesh.material = triangles[i-1].material
    _rpTriStripMeshCreateOutput(meshes[materialNum], mesh, triStripData)
    indices += mesh.numIndices
    header.totalIndicesInMesh += mesh.numIndices
    mesh += 1

    # resize header
    header = RwRealloc(header, indices - header, rwMEMHINTDUR_EVENT | rwID_MESHMODULE)
    mesh = (header + 1)
    indices = (mesh + numMaterials)
    for i in range(0, numMaterials):
        mesh.indices = indices
        indices += mesh.numIndices
        mesh += 1

    # tidy up
    for i in range(0, numMaterials):
        RwFree(meshes[i])
    RwFree(meshes)
    RwFree(triangles)

    RWRETURN(header)


#
# \ingroup rpmesh
# \ref RpMeshSetTriStripMethod is used to register the specified
# triangle strip generation function. The specified callback
# function is executed when the the geometry or world sectors
# are unlocked. If NULL is specified for the callback, then
# \ref RpBuildMeshGenerateDefaultTriStrip is registered as the default
# function and the user-supplied data is set to NULL.
#
# The format of the callback is
# \verbatim
# RpMeshHeader *
# (*RpTriStripMeshCallBack)(RpBuildMesh *buildMesh, void *data);
# \endverbatim
#
# \param callback  pointer to the callback function.
# \param data  pointer to user-supplied data to pass to callback function.
# \return TRUE.
#
# \see RpMeshGetTriStripMethod
# \see RpBuildMeshGenerateTriStrip
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
RwBool
def RpMeshSetTriStripMethod(callback, data):
    RWAPIFUNCTION(RWSTRING("RpMeshSetTriStripMethod"))

    if callback:
        MeshopStatic.meshTristripMethod = callback
        MeshopStatic.data = data
    else:
        MeshopStatic.meshTristripMethod = RpBuildMeshGenerateDefaultTriStrip
        MeshopStatic.data = None

    RWRETURN(True)


#
# \ingroup rpmesh
# \ref RpMeshGetTriStripMethod is used to query the specified
# triangle strip generation function and user-supplied data.
#
# The format of the callback is
# \verbatim
# RpMeshHeader *
# (*RpTriStripMeshCallBack)(RpBuildMesh *buildMesh, void *data);
# \endverbatim
#
# \param callback  pointer to receive the callback function. If NULL then
# ignored.
# \param data  pointer to recieve the user-supplied data which is passed
# to the callback function. If NULL then ignored.
# \return TRUE.
#
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateTriStrip
# \see RpBuildMeshGenerateDefaultTriStrip
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultIgnoreWindingTriStrip
# \see RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
#
RwBool
def RpMeshGetTriStripMethod(callback, data):
    RWAPIFUNCTION(RWSTRING("RpMeshGetTriStripMethod"))

    if callback:
        *callback = MeshopStatic.meshTristripMethod

    if data:
        *data = MeshopStatic.data

    RWRETURN(True)


#
# Stealth functions
#
# No longer seems to crash the Intel compiler !!!

#
#
# Turn off optimization for _rpTriListMeshGenerate for Intel compilers. For
# unknown reasons it caused the compiler to crash in opti builds.
#
# #if (0 && defined(__ICL))
# #if (450==__ICL)
# #pragma message ( __FILE__ ":" RW_STRINGIFY_EXPANDED(__LINE__) ":" RW_STRINGIFY_EXPANDED(__ICL) "==__ICL - turning off optimization")
# #pragma optimize("", off)
# #endif /* (450==__ICL) */
# #endif /* (0 && defined(__ICL)) */

#
# _rpTriListMeshGenerate
#
# On entry   :
# On exit    :
RpMeshHeader *
_rpTriListMeshGenerate(RpBuildMesh * buildMesh, void * data __RWUNUSED__)
    triPointers: "RpBuildMeshTriangle" = None

    RWFUNCTION(RWSTRING("_rpTriListMeshGenerate"))
    RWASSERT(buildMesh)

    triPointers = (RpBuildMeshTriangle **)
    RwMalloc(buildMesh.numTriangles * len(RpBuildMeshTriangle *), rwMEMHINTDUR_FUNCTION | rwID_MESHMODULE)

    if triPointers:
        result: "RpMeshHeader" = None
        i: "RwUInt32" = None
        numMats: "RwUInt32" = None
        meshSize: "RwUInt32" = None
        meshEl: "RpMesh" = None
        meshTriInds: "RxVertexIndex" = None

        # Fill in pointers so that we can sort
        for i in range(0, buildMesh.numTriangles):
            triPointers[i] = &(buildMesh.meshTriangles[i])

        # Now sort the pointers by material
        qsort(triPointers, buildMesh.numTriangles, len(RpBuildMeshTriangle *), SortPolygons)

        # Figure out how many different materials there are
        numMats = 1
        if buildMesh.numTriangles >= 2:
            lastMat = triPointers[0].material

            for i in range(1, buildMesh.numTriangles):
                if triPointers[i].material != lastMat:
                    # We found another different one
                    lastMat = triPointers[i].material
                    numMats += 1

        # And generate an output mesh
        # (allow a bit per material for alignment)
        meshSize =
        (len(RpMeshHeader)) +
        (len(RpMesh) * numMats) +
        (len(RxVertexIndex) * 3 * buildMesh.numTriangles)

        result = _rpMeshHeaderCreate(meshSize)
        if not result:
            RwFree(triPointers)
            RWERROR((E_RW_NOMEM, meshSize))
            RWRETURN(None)

        result.flags = 0
        result.numMeshes = 1
        result.serialNum = RPMESHGLOBAL(nextSerialNum)
        result.firstMeshOffset = 0
        # Nothing clever done for tri lists re connecting triangles
        result.totalIndicesInMesh = buildMesh.numTriangles * 3
        RPMESHGLOBAL(nextSerialNum)++

        meshEl = (result + 1)
        meshTriInds = (meshEl + numMats)

        # Start here
        meshEl.numIndices = 0
        meshEl.material = triPointers[0].material
        meshEl.indices = meshTriInds
        i = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if triPointers[i].material != meshEl.material:
                meshEl += 1

                meshEl.numIndices = 0
                meshEl.material = triPointers[i].material
                meshEl.indices = meshTriInds

                result += 1.numMeshes

            *meshTriInds += 1 =
            triPointers[i].vertIndex[0]
            *meshTriInds += 1 =
            triPointers[i].vertIndex[1]
            *meshTriInds += 1 =
            triPointers[i].vertIndex[2]

            meshEl.numIndices += 3

            i += 1
        while i < buildMesh.numTriangles:

            # We can do more to optimise this mesh.  By separating polygons which
            # share vertices, we can dispatch more polygons in one go when we have
            # a situation where polygons are supplying the texture coordinates,
            # eg.

            _rpMeshHeaderForAllMeshes(result, SortPolygonsInTriListMesh, None)

        # Free the workspace
        RwFree(triPointers)

        # Return the new mesh
        RWRETURN(result)

    # Failed to allocate workspace
    RWERROR( (E_RW_NOMEM, buildMesh.numTriangles * len(RpBuildMeshTriangle *)))
    RWRETURN(None)

#
#
# Re-enable optimization after _rpTriListMeshGenerate for Intel compilers.
# For unknown reasons it caused the compiler to crash in opti builds.
#
# #if (0 && defined(__ICL))
# #if (450==__ICL)
# #pragma message ( __FILE__ ":" RW_STRINGIFY_EXPANDED(__LINE__) ":" RW_STRINGIFY_EXPANDED(__ICL) "==__ICL - turning on optimization")
# #pragma optimize("", on)
# #endif /* (450==__ICL) */
# #endif /* (0 && defined(__ICL)) */

# 


#
# _rpMeshOptimise
#
# On entry   : Mesh to optimise, flags indicating type of mesh to build
# On exit    : New mesh list on success, or NULL on failure
RpMeshHeader *
_rpMeshOptimise(RpBuildMesh * mesh, RwUInt32 flags)
    func = None
    data = None

    RWFUNCTION(RWSTRING("_rpMeshOptimise"))
    RWASSERT(mesh)

    if mesh:
        if mesh.numTriangles == 0:
            # Flags don't matter, with 0 triangles, it makes no difference!
            _rpBuildMeshDestroy(mesh)
            RWRETURN(MeshopStatic.nullMeshHeader)
        else:
            newMesh: "RpMeshHeader" = None

            if flags & rpMESHHEADERTRISTRIP:
                # How have we been told to tristrip the meshes?
                func = MeshopStatic.meshTristripMethod
                data = MeshopStatic.data
            else:
                func = _rpTriListMeshGenerate
                data = None

            RWASSERT((None) != func)

            newMesh = func(mesh, data)

            if newMesh:
                _rpBuildMeshDestroy(mesh)

                RWRETURN(newMesh)

            # Failed to generate the mesh, error already output

    RWRETURN(None)
