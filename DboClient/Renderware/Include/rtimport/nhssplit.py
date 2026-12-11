# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhssplit.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhssplit.c` (2058 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# The world structure is an Axis aligned BSP tree - essentially
# a median K-D tree.
# It is constructed automatically from the TkWorldImport structure.
# It is also a 'compressed' format such that the world storage is
# approximately 10th of the normal size.
#
# See
# www.cs.sunysb.edu/~algorith/files/kd-trees.shtml
# and
#
# * Naive k-d -- the original kd-tree defined by Bentley,
# "Multidimensional Binary Search Trees Used for Associative Searching"
# ACM Sept. 1975 Vol. 18. No. 9
# * Median k-d -- A refined kd-tree, using median cuts and bucketing,
# discussed in J.H. Friedman, J.L. Bentley, R.A. Finkel "An Algorithm
# for Finding Best Matches in Logarithmic Expected Time" ACM
# Transactions of Mathematical Software Vol 3 No. 3 Sept. 1977 pp.
# 209-226
# * Sproull k-d -- Sproull's variant of the kd-tree. The choice of
# partition plane is not orthogonal, rather, it is selected by the
# principal eigenvector of the covariance matrix of the points. R.F.
# Sproull "Refinements to Nearest-Neighbor Searching in k-Dimensional
# Trees" J. Algorithmica 1990. pp. 579-589
# * VP-tree - The vantage point tree is a data structure that chooses
# vantage points to perform a spherical decomposition of the search
# space. Yianilos claims this method is suited for non-Minkowski metrics
# (unlike kd-trees) and for lower dimensional objects embedded in a
# higher dimensional space. P.N. Yianilos "Data Structures and
# Algorithms for Nearest Neighbor Search in General Metric Spaces" SODA
# '93
#

#
# Includes

import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from nhsstats import *  # noqa: F403 (it is fine)
from nhsutil import *  # noqa: F403 (it is fine)
from nhsworld import *  # noqa: F403 (it is fine)
from rtgcond import *  # noqa: F403 (it is fine)
##include "rtwing.h"

from nhssplit import *  # noqa: F403 (it is fine)
from nhsscheme import *  # noqa: F403 (it is fine)


# Splitting up the world
_rwCut = struct _rwCut
@dataclass  # was a struct
class _rwCut:
    self.lAll: "RwLLLink" = None
    RtWorldImportVertex *v1, *v2
    self.delta: "RwReal" = None
    self.vInterp: "RtWorldImportVertex" = None

_rwCutVertex = struct _rwCutVertex
@dataclass  # was a struct
class _rwCutVertex:
    self.vpVert: "RtWorldImportVertex" = None
    self.type: "RwInt32" = None
    self.value: "RwReal" = None



# #if (!defined(SPLIT_EPSILON))  (preprocessor? i barely know her)
SPLIT_EPSILON = (((RwReal)1)/((1<<10)))
# #endif /* (!defined(SPLIT_EPSILON)) */

EQ = lambda a,b: (a - b < SPLIT_EPSILON and a - b > -SPLIT_EPSILON)

_rwSListGetNumEntriesMacro = lambda _sList: None
((_sList).numElementsFilled)

CLIPV3D = lambda out, in1, in2, t: None
MACRO_START \
{ \
RwV3dSub((out), (in2), (in1)); \
RwV3dScale((out), (out), (t)); \
RwV3dAdd((out), (out), (in1)); \
\
MACRO_STOP

# Clipping
CLIPREAL = lambda out, in1, in2, t: None
(out) = (((in2) - (in1)) * (t)) + (in1)

CLIPCOLOR = lambda out, in1, in2, t: None
MACRO_START \
{ \
RwRGBAReal clippedCol, inpA
\
\
RwRGBARealFromRwRGBA(inpA, (in1)); \
RwRGBARealFromRwRGBA(clippedCol, (in2)); \
RwRGBARealSub(clippedCol, clippedCol, inpA); \
RwRGBARealScale(clippedCol, clippedCol, (t)); \
RwRGBARealAdd(clippedCol, clippedCol, inpA); \
RwRGBAFromRwRGBAReal((out), clippedCol); \
\
MACRO_STOP




# 



static RtWorldImportBuildVertex *
def ImportAddVertToBoundaries(buildSector, vpVert, index):
    i: "RwInt32" = None
    newBoundaries: "RtWorldImportBuildVertex" = None
    newVertices: "RtWorldImportVertex" = None
    mode: "RtWorldImportBuildVertexMode" = None

    RWFUNCTION(RWSTRING("ImportAddVertToBoundaries"))

    newBoundaries = (RtWorldImportBuildVertex *)
    RwMalloc(len(RtWorldImportBuildVertex) * (buildSector.numBoundaries + 1), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    newVertices = (RtWorldImportVertex *)
    RwMalloc(len(RtWorldImportVertex) * (buildSector.numVertices + 1), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    memcpy(newVertices, buildSector.vertices, len(RtWorldImportVertex) * buildSector.numVertices)

    for i in range(0, buildSector.numVertices):
        buildSector.vertices[i].state.vpVert = &(newVertices[i])

    for i in range(0, buildSector.numBoundaries):
        RtWorldImportBuildVertex *boundary =
        &buildSector.boundaries[i]
        RtWorldImportBuildVertexMode *const mode = boundary.mode

        if mode.vpVert:
            mode.vpVert = mode.vpVert.state.vpVert

    RwFree(buildSector.vertices)
    buildSector.vertices = newVertices

    buildSector.vertices[buildSector.numVertices] = *vpVert
    buildSector.numVertices += 1

    for i in range(0, index):
        newBoundaries[i] = buildSector.boundaries[i]

    mode = newBoundaries[index].mode
    mode.vpVert = buildSector.vertices[buildSector.numVertices - 1]

    for i in range(index, buildSector.numBoundaries):
        newBoundaries[i + 1] = buildSector.boundaries[i]

    buildSector.numBoundaries += 1
    RwFree(buildSector.boundaries)
    buildSector.boundaries = newBoundaries
    RWRETURN(newBoundaries)

# We use this version when the vertex is being added as the
# 2nd vertex in the boundary since we fan on vertex 1 and the
# standard insertion would cause degenerate triangles
static RtWorldImportBuildVertex *
def ImportAddVertToBoundariesAfter1stVert(buildSector, vpVert, index):
    i: "RwInt32" = None
    lastVert: "RwInt32" = None
    numVertices: "RwInt32" = None
    vertices: "RtWorldImportVertex" = None
    newVertices: "RtWorldImportVertex" = None
    numBoundaries: "RwInt32" = None
    boundaries: "RtWorldImportBuildVertex" = None
    newBoundaries: "RtWorldImportBuildVertex" = None
    mode: "RtWorldImportBuildVertexMode" = None

    RWFUNCTION(RWSTRING("ImportAddVertToBoundariesAfter1stVert"))

    numVertices = buildSector.numVertices
    vertices = buildSector.vertices
    newVertices = (RtWorldImportVertex *)
    RwMalloc(len(RtWorldImportVertex) * (numVertices + 1), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    numBoundaries = buildSector.numBoundaries
    boundaries = buildSector.boundaries
    newBoundaries = (RtWorldImportBuildVertex *)
    RwMalloc(len(RtWorldImportBuildVertex) * (numBoundaries + 1), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    memcpy(newVertices, vertices, len(RtWorldImportVertex) * numVertices)

    for i in range(0, numVertices):
        vertices[i].state.vpVert = &(newVertices[i])

    for i in range(0, numBoundaries):
        RtWorldImportBuildVertex *const boundary = boundaries[i]

        mode = boundary.mode

        if mode.vpVert:
            mode.vpVert = mode.vpVert.state.vpVert
    RwFree(vertices)
    buildSector.vertices = newVertices

    buildSector.vertices[buildSector.numVertices] = *vpVert
    buildSector.numVertices += 1

    for i in range(0, index):
        newBoundaries[i] = boundaries[i]

    # find last vertex in boundary
    lastVert = index

    while True:  # was: for(mode = &boundaries[lastVert + 1].mode; mode->vpVert; mode = &boundaries[lastVert + 1].mode)  TODO(snake): figure out what this loop does
        lastVert += 1

    newBoundaries[index] = boundaries[lastVert]
    newBoundaries[index + 1] = boundaries[index]

    mode = newBoundaries[index + 2].mode
    mode.vpVert = buildSector.vertices[buildSector.numVertices - 1]

    for i in range(index + 1, lastVert):
        newBoundaries[i + 2] = boundaries[i]

    for i in range(lastVert + 1, buildSector.numBoundaries):
        newBoundaries[i + 1] = boundaries[i]

    buildSector.numBoundaries += 1
    RwFree(boundaries)
    buildSector.boundaries = newBoundaries

    RWRETURN(newBoundaries)

# We use this version when the vertex is being added as the
# 1st vertex in the boundary since we fan on vertex 1 and the
# standard insertion would cause degenerate triangles
static RtWorldImportBuildVertex *
def ImportAddVertToBoundariesBefore1stVert(buildSector, vpVert, index):
    i: "RwInt32" = None
    lastVert: "RwInt32" = None
    mode: "RtWorldImportBuildVertexMode" = None
    newBoundaries: "RtWorldImportBuildVertex" = None
    newVertices: "RtWorldImportVertex" = None

    RWFUNCTION(RWSTRING("ImportAddVertToBoundariesBefore1stVert"))

    newBoundaries = (RtWorldImportBuildVertex *)
    RwMalloc(len(RtWorldImportBuildVertex) * (buildSector.numBoundaries + 1), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    newVertices = (RtWorldImportVertex *)
    RwMalloc(len(RtWorldImportVertex) * (buildSector.numVertices + 1), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    memcpy(newVertices, buildSector.vertices, len(RtWorldImportVertex) * buildSector.numVertices)
    for i in range(0, buildSector.numVertices):
        buildSector.vertices[i].state.vpVert = &(newVertices[i])
    for i in range(0, buildSector.numBoundaries):
        RtWorldImportBuildVertex *const boundary =
        &buildSector.boundaries[i]
        RtWorldImportBuildVertexMode *const mode = boundary.mode

        if mode.vpVert:
            mode.vpVert = mode.vpVert.state.vpVert
    RwFree(buildSector.vertices)
    buildSector.vertices = newVertices

    buildSector.vertices[buildSector.numVertices] = *vpVert
    buildSector.numVertices += 1

    for i in range(0, index):
        newBoundaries[i] = buildSector.boundaries[i]

    # find last vertex in boundary
    lastVert = index

    while True:  # was: for(mode = &buildSector->boundaries[lastVert + 1].mode; mode->vpVert; mode = &buildSector->boundaries[lastVert + 1].mode)  TODO(snake): figure out what this loop does
        lastVert += 1

    newBoundaries[index] = buildSector.boundaries[lastVert - 1]
    newBoundaries[index + 1] = buildSector.boundaries[lastVert]

    mode = newBoundaries[index + 2].mode
    mode.vpVert = buildSector.vertices[buildSector.numVertices - 1]
    for i in range(index, lastVert - 1):
        newBoundaries[i + 3] = buildSector.boundaries[i]

    for i in range(lastVert + 1, buildSector.numBoundaries):
        newBoundaries[i + 1] = buildSector.boundaries[i]

    buildSector.numBoundaries += 1
    RwFree(buildSector.boundaries)
    buildSector.boundaries = newBoundaries
    RWRETURN(newBoundaries)

# #ifdef RWDEBUG
gAnalysis = 0
# #endif

void: "static" = None
def ImportCutVertFixupTJunctions(cutVert, buildSector, UserDataCallBacks):
    firstVertInBoundary = 0
    nI: "RwInt32" = None
    conversionParams = RtWorldImportParametersGet()

    RWFUNCTION(RWSTRING("ImportCutVertFixupTJunctions"))

    for nI in range(0, buildSector.numBoundaries):
        vert2: "RwInt32" = None
        modenI: "RtWorldImportBuildVertexMode" = None
        modevert2: "RtWorldImportBuildVertexMode" = None

        modenI = buildSector.boundaries[nI].mode
        if not modenI.vpVert:
            firstVertInBoundary = nI + 1
            continue

        modevert2 = buildSector.boundaries[nI + 1].mode
        if modevert2.vpVert:
            vert2 = nI + 1
        else:
            vert2 = firstVertInBoundary
        modevert2 = buildSector.boundaries[vert2].mode

        if (GETCOORD(modenI.vpVert.OC, cutVert.type) < cutVert.value and GETCOORD(modevert2.vpVert.OC, cutVert.type) > cutVert.value) or (GETCOORD(modenI.vpVert.OC, cutVert.type) > cutVert.value and GETCOORD(modevert2.vpVert.OC, cutVert.type) < cutVert.value):
            # ok it's an edge crossing the plane which the split
            # vertex was split by. Are they along the same line?
            # First check for differing vertices so we actually
            # have 2 edges
            if (not EQ(modenI.vpVert.OC.x, modevert2.vpVert.OC.x) or not EQ(modenI.vpVert.OC.y, modevert2.vpVert.OC.y) or not EQ(modenI.vpVert.OC.z, modevert2.vpVert.OC.z)) and (not EQ(modenI.vpVert.OC.x, cutVert.vpVert.OC.x) or not EQ(modenI.vpVert.OC.y, cutVert.vpVert.OC.y) or not EQ(modenI.vpVert.OC.z, cutVert.vpVert.OC.z)):
                RwV3d lineVector, lineVector2
                normalizedLineVector: "RwV3d" = None
                normalizedLineVector2: "RwV3d" = None
                RwReal val1, val2

                RwV3dSub(lineVector, modevert2.vpVert.OC, modenI.vpVert.OC)
                val1 =
                RwV3dNormalize(normalizedLineVector, lineVector)

                RwV3dSub(lineVector2, cutVert.vpVert.OC, modenI.vpVert.OC)
                val2 = RwV3dNormalize(normalizedLineVector2, lineVector2)

                if val2 < val1 and val2 > 0.0 and EQ(normalizedLineVector.x, normalizedLineVector2.x) and EQ(normalizedLineVector.y, normalizedLineVector2.y) and EQ(normalizedLineVector.z, normalizedLineVector2.z):
                    nJ: "RwInt32" = None

                    # along the line, splitting the verts,
                    # so this is a T-Junction
                    RtWorldImportVertex *const vpVertnI =
                    modenI.vpVert
                    RtWorldImportVertex *const vpVertvert2 =
                    modevert2.vpVert
                    delta = val2 / val1
                    newVert: "RtWorldImportVertex" = None

                    RtWorldImportInterpVertexUserdataCallBack
                    interpVertexUserdata

                    # ensure it has the same (identical)
                    # position as the cut
                    newVert.OC = cutVert.vpVert.OC
                    CLIPV3D(newVert.normal, vpVertnI.normal, vpVertvert2.normal, delta)
                    CLIPCOLOR(newVert.preLitCol, vpVertnI.preLitCol, vpVertvert2.preLitCol, delta)

                    for nJ in range(0, conversionParams.numTexCoordSets):
                        CLIPREAL(newVert.texCoords[nJ].u, vpVertnI.texCoords[nJ].u, vpVertvert2.texCoords[nJ].u, delta)
                        CLIPREAL(newVert.texCoords[nJ].v, vpVertnI.texCoords[nJ].v, vpVertvert2.texCoords[nJ].v, delta)

                    newVert.pUserdata = None

                    interpVertexUserdata =
                    UserDataCallBacks.interpVertexUserdata
                    if interpVertexUserdata:
                        interpVertexUserdata(newVert.pUserdata, vpVertnI.pUserdata, vpVertvert2.pUserdata, delta)

                    if nI == firstVertInBoundary:
                        buildSector.boundaries =
                        ImportAddVertToBoundariesAfter1stVert
                        (buildSector, newVert, firstVertInBoundary)
                        # and jump back to retest whole boundary
                        nI = firstVertInBoundary - 1
                    elif vert2 == firstVertInBoundary:
                        buildSector.boundaries =
                        ImportAddVertToBoundariesBefore1stVert
                        (buildSector, newVert, firstVertInBoundary)
                        # and jump back to retest whole boundary
                        nI = firstVertInBoundary - 1
                    else:
                        buildSector.boundaries =
                        ImportAddVertToBoundaries(buildSector, newVert, vert2)

    RWRETURNVOID()




void: "static" = None
def ImportAddCut(flpCuts, cuts, v1, v2, type, value, vpInterp, UserDataCallBacks):
    mode: "RtWorldImportBuildVertexMode" = None
    RwLLLink *cur, *end
    cut: "_rwCut" = None
    conversionParams = RtWorldImportParametersGet()

    RWFUNCTION(RWSTRING("ImportAddCut"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    # condition endpoints
    if v1 > v2:
        vTmp: "RtWorldImportBuildVertex" = None

        vTmp = v1
        v1 = v2
        v2 = vTmp

    # first see if we've done this edge already
    cut = None
    cur = rwLinkListGetFirstLLLink(cuts)
    end = rwLinkListGetTerminator(cuts)
    while cur != end:
        RtWorldImportBuildVertexMode const *modev1 = v1.mode
        RtWorldImportBuildVertexMode const *modev2 = v2.mode

        cut = rwLLLinkGetData(cur, _rwCut, lAll)
        if (cut.v1 == modev1.vpVert) and (cut.v2 == modev2.vpVert):
            break
        cut = None

        # Onto the next cut
        cur = rwLLLinkGetNext(cur)

    # ok so create a new one
    if not cut:
        nI: "RwInt32" = None

        RtWorldImportBuildVertexMode const *modev1 = v1.mode
        RtWorldImportBuildVertexMode const *modev2 = v2.mode
        interpVertexUserdata: "RtWorldImportInterpVertexUserdataCallBack" = None

        cut = RwFreeListAlloc(flpCuts, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        rwLLLinkInitialize(cut.lAll)
        rwLinkListAddLLLink(cuts, cut.lAll)

        cut.v1 = modev1.vpVert
        cut.v2 = modev2.vpVert
        cut.delta = (value - GETCOORD(modev1.vpVert.OC, type)) /
        (GETCOORD(modev2.vpVert.OC, type) - GETCOORD(modev1.vpVert.OC, type))

        # clip vertex data
        CLIPV3D(cut.vInterp.OC, modev1.vpVert.OC, modev2.vpVert.OC, cut.delta)
        CLIPV3D(cut.vInterp.normal, modev1.vpVert.normal, modev2.vpVert.normal, cut.delta)
        CLIPCOLOR(cut.vInterp.preLitCol, modev1.vpVert.preLitCol, modev2.vpVert.preLitCol, cut.delta)

        nI = conversionParams.numTexCoordSets
        while nI -= 1:
            CLIPREAL(cut.vInterp.texCoords[nI].u, modev1.vpVert.texCoords[nI].u, modev2.vpVert.texCoords[nI].u, cut.delta)
            CLIPREAL(cut.vInterp.texCoords[nI].v, modev1.vpVert.texCoords[nI].v, modev2.vpVert.texCoords[nI].v, cut.delta)

        cut.vInterp.pUserdata = None
        interpVertexUserdata = UserDataCallBacks.interpVertexUserdata

        if interpVertexUserdata:
            interpVertexUserdata(cut.vInterp.pUserdata, modev1.vpVert.pUserdata, modev2.vpVert.pUserdata, cut.delta)

    mode = vpInterp.mode
    mode.vpVert = cut.vInterp

    RWRETURNVOID()

static RtWorldImportVertex *
def ImportRemapVertices(boundaries, total, UserDataCallBacks):
    RwInt32 nI, vcount
    vpTmp: "RtWorldImportBuildVertex" = None
    vertices: "RtWorldImportVertex" = None
    cloneVertexUserdata: "RtWorldImportCloneVertexUserdataCallBack" = None

    RWFUNCTION(RWSTRING("ImportRemapVertices"))

    if _rwSListGetNumEntriesMacro(boundaries) == 0:
        *total = 0
        RWRETURN(None)

    # clear all
    vpTmp = rwSListGetEntry(boundaries, 0)
    while True:  # was: for(nI = 0; nI < _rwSListGetNumEntriesMacro(boundaries); nI++, vpTmp++)  TODO(snake): figure out what this loop does
        RtWorldImportBuildVertexMode *const mode = vpTmp.mode

        if mode.vpVert:
            mode.vpVert.state.forwardingAddress = -1

    # mark and count
    vcount = 0
    vpTmp = rwSListGetEntry(boundaries, 0)
    while True:  # was: for(nI = 0; nI < _rwSListGetNumEntriesMacro(boundaries); nI++, vpTmp++)  TODO(snake): figure out what this loop does
        RtWorldImportBuildVertexMode *const mode = vpTmp.mode

        if mode.vpVert:
            if mode.vpVert.state.forwardingAddress < 0:
                mode.vpVert.state.forwardingAddress = vcount += 1
    *total = vcount

    vertices = (RtWorldImportVertex *)
    RwMalloc(len(RtWorldImportVertex) * vcount, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    vpTmp = rwSListGetEntry(boundaries, 0)

    cloneVertexUserdata = UserDataCallBacks.cloneVertexUserdata

    if cloneVertexUserdata:
        while True:  # was: for(nI = 0; nI < _rwSListGetNumEntriesMacro(boundaries); nI++, vpTmp++)  TODO(snake): figure out what this loop does
            RtWorldImportBuildVertexMode *const mode = vpTmp.mode

            if mode.vpVert:
                # copy over vertex
                vertices[mode.vpVert.state.forwardingAddress] =
                *mode.vpVert

                # clone the userdata
                cloneVertexUserdata(vertices [mode.vpVert.state. forwardingAddress].pUserdata, mode.vpVert.pUserdata)

                # point to new vertex
                mode.vpVert =
                &vertices[mode.vpVert.state.forwardingAddress]
    else:
        while True:  # was: for(nI = 0; nI < _rwSListGetNumEntriesMacro(boundaries); nI++, vpTmp++)  TODO(snake): figure out what this loop does
            RtWorldImportBuildVertexMode *const mode = vpTmp.mode

            if mode.vpVert:
                # copy over vertex
                vertices[mode.vpVert.state.forwardingAddress] =
                *mode.vpVert

                # point to new vertex
                mode.vpVert =
                &vertices[mode.vpVert.state.forwardingAddress]

    RWRETURN(vertices)

void: "static" = None
def ImportDestroyCuts(flpCuts, list, UserDataCallBacks):
    RwLLLink *cur, *end
    destroyVertexUserdata: "RtWorldImportDestroyVertexUserdataCallBack" = None

    RWFUNCTION(RWSTRING("ImportDestroyCuts"))
    RWASSERT(flpCuts)
    RWASSERT(list)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    cur = rwLinkListGetFirstLLLink(list)
    end = rwLinkListGetTerminator(list)
    destroyVertexUserdata = UserDataCallBacks.destroyVertexUserdata

    if destroyVertexUserdata:
        while cur != end:
            _rwCut *cut =
            rwLLLinkGetData(cur, _rwCut, lAll)

            destroyVertexUserdata(cut.vInterp.pUserdata)

            cur = rwLLLinkGetNext(cur)
            RwFreeListFree(flpCuts, cut)
    else:
        while cur != end:
            _rwCut *cut =
            rwLLLinkGetData(cur, _rwCut, lAll)

            cur = rwLLLinkGetNext(cur)
            RwFreeListFree(flpCuts, cut)

    RWRETURNVOID()


#
# ImportBuildSectorSplit
#
# Partitions the polygon set amongst
# two new BuildSectors
# according to the previous setup clip Flags
#
RwBool: "static" = None
def ImportBuildSectorSplit(buildSector, partition, buildSectorOutLeft, buildSectorOutRight, cutVertexList, UserDataCallBacks):
    nI: "RwInt32" = None
    newleft: "RtWorldImportBuildSector" = None
    newright: "RtWorldImportBuildSector" = None
    vpFirst: "RtWorldImportBuildVertex" = None
    vpCurr: "RtWorldImportBuildVertex" = None
    vpPrev: "RtWorldImportBuildVertex" = None
    vpTri: "RtWorldImportBuildVertex" = None
    vpTmp: "RtWorldImportBuildVertex" = None
    RwSList *leftboundaries, *rightboundaries
    RwFreeList *flpLeftCuts, *flpRightCuts
    RwLinkList leftcuts, rightcuts
    bbox: "RwBBox" = None
    RwInt32 clip, leftcount, rightcount
    RwReal distLeft, distRight
    side: "RwInt32" = None
    mustClipAll = False
    RwReal leftClipExtent, rightClipExtent
    conversionParams = RtWorldImportParametersGet()
    edge = [None] * 3  # was RwV3d[3]
    triNormal: "RwV3d" = None
    RtWorldImportVertex *v0, *v1, *v2
    pointing: "RwReal" = None

    RWFUNCTION(RWSTRING("ImportBuildSectorSplit"))

    # Clip extents...This is the positive relative maximum overlap gap between
    # the central partition and the face of its overlap. E.g....
    #
    # (L-inf)   0  right=3  val=6     left=16          26   (R+sup)
    # |        |      |          |           |
    # |        |lce=3 |   rce=10 |           |
    # #-----------------------------#
    # #==========================#
    #
    # NB right=3 and left=16 are on the correct sides, 'right' is ultimately
    # one of the faces that belongs to the right bbox #-#. Likewise for left and #=#.
    leftClipExtent = partition.value - partition.maxRightValue
    rightClipExtent = partition.maxLeftValue - partition.value

    leftboundaries = rwSListCreate(len(RtWorldImportBuildVertex), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    rightboundaries = rwSListCreate(len(RtWorldImportBuildVertex), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)

    flpLeftCuts = RwFreeListCreate(len(_rwCut), 100, len(RwUInt32), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
    flpRightCuts = RwFreeListCreate(len(_rwCut), 100, len(RwUInt32), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
    rwLinkListInitialize(leftcuts)
    rwLinkListInitialize(rightcuts)

    leftcount = rightcount = 0
    distLeft = distRight = 0.0
    clip = rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT
    vpFirst = vpCurr = buildSector.boundaries

    # Cycle through all the vertices and polygons, putting them in the left
    # or right sectors. If split by the central partition, they are placed
    # on the majority side - if they span the entire overlap, they are split
    while True:  # was: for(nI = 0; nI < buildSector->numBoundaries; nI++, vpCurr++)  TODO(snake): figure out what this loop does
        RtWorldImportBuildVertexMode *const modevpCurr = vpCurr.mode

        if modevpCurr.vpVert:
            RwReal dist =
            GETCOORD(modevpCurr.vpVert.OC, partition.type) - partition.value

            # track total clip flags
            clip &= modevpCurr.vpVert.state.clipFlags[0]

            # track distances from plane
            if modevpCurr.vpVert.state.clipFlags[0] == rwCLIPVERTEXLEFT:
                if -dist > distLeft:
                    distLeft = -dist
            elif modevpCurr.vpVert.state.clipFlags[0] == rwCLIPVERTEXRIGHT:
                if dist > distRight:
                    distRight = dist
            continue
            /* NB: here we skip everything else, until we have all our vertsnot */

        # to do, add this to stats!!! ref:aj
        if clip==(rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT):
            # Here, we have a triangle that is coplanar with a partition
            # We place it in the sector that's on its front, since this is
            # ideal for PVS
            tempCurr = vpCurr

            v0 = (tempCurr-3).mode.vpVert
            v1 = (tempCurr-2).mode.vpVert
            v2 = (tempCurr-1).mode.vpVert

            RwV3dSub(edge[0], v1.OC, v0.OC)
            RwV3dSub(edge[1], v2.OC, v1.OC)
            RwV3dSub(edge[2], v0.OC, v2.OC)

            # Calculate the polygon normal
            RwV3dCrossProduct(triNormal, edge[0], edge[1])

            # must be tangent to an orthogonal plane, thus have only one non-zero
            # value in the normal



            if partition.type == 0:
                pointing = triNormal.x + v0.OC.x
            elif partition.type == 4:
                pointing = triNormal.y + v0.OC.y
            else:
                pointing = triNormal.z + v0.OC.z


            if pointing < partition.value:
                /* NB, self promotes polys to their facing side */
                clip = rwCLIPVERTEXLEFT
            else:
                clip = rwCLIPVERTEXRIGHT

        if distLeft + distRight > conversionParams.worldSectorMaxSize and clip == 0:
            # this polygon crosses the plane and will never fit in a finalised
            # sector so force it to be split now
            distLeft = leftClipExtent + 1.0
            distRight = rightClipExtent + 1.0

        # ok we've got to end of polygon's vertices
        match clip:
            # wholly on the left
            case rwCLIPVERTEXLEFT:

                vpTri = vpFirst
            while vpTri != vpCurr:
                vpTmp = (RtWorldImportBuildVertex *)
                rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                *vpTmp = *vpTri
                vpTri += 1
            vpTmp = (RtWorldImportBuildVertex *)
            rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
            *vpTmp = *vpCurr
            leftcount += 1
            break

            # wholly on the right
            case rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT:
                case rwCLIPVERTEXRIGHT:

                    vpTri = vpFirst
            while vpTri != vpCurr:
                vpTmp = (RtWorldImportBuildVertex *)
                rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                *vpTmp = *vpTri
                vpTri += 1
            vpTmp = (RtWorldImportBuildVertex *)
            rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
            *vpTmp = *vpCurr
            rightcount += 1
            break

            # its a split
            case 0:

                # which side should we stick it on
                if mustClipAll or (distLeft > leftClipExtent and distRight > rightClipExtent):
                    side = -1
            else:
                if distLeft > distRight:
                    if distRight > rightClipExtent:
                        side = -1
                        /* split */
                    else:
                        side = 0
                        /* left */
                else:
                    if distLeft > leftClipExtent:
                        side = -1
                        /* split */
                    else:
                        side = 1
                        /* right */

            if side == 0:
                /* put it on left */
                vpTri = vpFirst
                while vpTri != vpCurr:
                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    *vpTmp = *vpTri
                    vpTri += 1
                vpTmp = (RtWorldImportBuildVertex *)
                rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                *vpTmp = *vpCurr
                leftcount += 1
            elif side == 1:
                /* put it on right */
                vpTri = vpFirst
                while vpTri != vpCurr:
                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    *vpTmp = *vpTri
                    vpTri += 1
                vpTmp = (RtWorldImportBuildVertex *)
                rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                *vpTmp = *vpCurr
                rightcount += 1
            else:
                /* split the damn thing thennot */
                RtWorldImportBuildVertexMode *const modevpFirst =
                &vpFirst.mode
                modevpPrev: "RtWorldImportBuildVertexMode" = None
                modevpTri: "RtWorldImportBuildVertexMode" = None

                RtWorldImportSplitPolygonUserdataCallBack
                splitPolygonUserdata

                clip = 0

                vpPrev = vpFirst
                vpTri = vpFirst + 1
                while vpTri != vpCurr:
                    modevpPrev = vpPrev.mode
                    modevpTri = vpTri.mode

                    clip |= modevpPrev.vpVert.state.clipFlags[0]
                    if modevpPrev.vpVert.state.clipFlags[0] & rwCLIPVERTEXLEFT:
                        vpTmp = (RtWorldImportBuildVertex *)
                        rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                        *vpTmp = *vpPrev
                    if modevpPrev.vpVert.state.clipFlags[0] & rwCLIPVERTEXRIGHT:
                        vpTmp = (RtWorldImportBuildVertex *)
                        rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                        *vpTmp = *vpPrev
                    if not (modevpPrev.vpVert.state.clipFlags[0] & modevpTri.vpVert.state.clipFlags[0]):
                        vpTmp = (RtWorldImportBuildVertex *)
                        rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                        ImportAddCut(flpLeftCuts, leftcuts, vpPrev, vpTri, partition.type, partition.value, vpTmp, UserDataCallBacks)
                        vpTmp = (RtWorldImportBuildVertex *)
                        rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                        ImportAddCut(flpRightCuts, rightcuts, vpPrev, vpTri, partition.type, partition.value, vpTmp, UserDataCallBacks)

                        # track all cuts
                        if True:  # scoped block (python does not have those, so here is an if)
                            _rwCutVertex *temp =
                            (_rwCutVertex *)
                            rwSListGetNewEntry(cutVertexList, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
                            const: "RtWorldImportBuildVertexMode" = None
                            modevpTmp = vpTmp.mode

                            temp.type = partition.type
                            temp.value = partition.value
                            temp.vpVert = *(modevpTmp.vpVert)

                    vpPrev += 1
                    vpTri += 1

                # do closing edge too
                modevpPrev = vpPrev.mode

                clip |= modevpPrev.vpVert.state.clipFlags[0]
                if modevpPrev.vpVert.state. clipFlags[0] & rwCLIPVERTEXLEFT:
                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    *vpTmp = *vpPrev
                if modevpPrev.vpVert.state. clipFlags[0] & rwCLIPVERTEXRIGHT:
                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    *vpTmp = *vpPrev
                if not (modevpPrev.vpVert.state.clipFlags[0] & modevpFirst.vpVert.state.clipFlags[0]):
                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    ImportAddCut(flpLeftCuts, leftcuts, vpPrev, vpFirst, partition.type, partition.value, vpTmp, UserDataCallBacks)

                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    ImportAddCut(flpRightCuts, rightcuts, vpPrev, vpFirst, partition.type, partition.value, vpTmp, UserDataCallBacks)

                    # track all cuts
                    if True:  # scoped block (python does not have those, so here is an if)
                        _rwCutVertex *temp =
                        (_rwCutVertex *)
                        rwSListGetNewEntry(cutVertexList, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
                        const: "RtWorldImportBuildVertexMode" = None
                        modevpTmp = vpTmp.mode

                        temp.type = partition.type
                        temp.value = partition.value
                        temp.vpVert = *(modevpTmp.vpVert)

                splitPolygonUserdata =
                UserDataCallBacks.splitPolygonUserdata

                # mark end of polygons (if we created any)
                if splitPolygonUserdata and (clip & rwCLIPVERTEXLEFT) and (clip & rwCLIPVERTEXRIGHT) and vpCurr.pinfo.pUserdata:
                    # if splitting the polygon and the callback is
                    # set split the polyinfo
                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    *vpTmp = *vpCurr
                    vpTmp.pinfo.pUserdata = None
                    splitPolygonUserdata(vpTmp.pinfo. pUserdata, vpCurr.pinfo.pUserdata)
                    leftcount += 1

                    vpTmp = (RtWorldImportBuildVertex *)
                    rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                    *vpTmp = *vpCurr
                    vpTmp.pinfo.pUserdata = None
                    splitPolygonUserdata(vpTmp.pinfo. pUserdata, vpCurr.pinfo.pUserdata)
                    rightcount += 1

                else:
                    if clip & rwCLIPVERTEXLEFT:
                        vpTmp = (RtWorldImportBuildVertex *)
                        rwSListGetNewEntry(leftboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                        *vpTmp = *vpCurr
                        leftcount += 1
                    if clip & rwCLIPVERTEXRIGHT:
                        vpTmp = (RtWorldImportBuildVertex *)
                        rwSListGetNewEntry(rightboundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                        *vpTmp = *vpCurr
                        rightcount += 1
            break


        vpFirst = vpCurr + 1
        clip = rwCLIPVERTEXLEFT | rwCLIPVERTEXRIGHT
        distLeft = distRight = 0.0



    #
    # We have now classified all the polygons as left or right, and we can finish
    # by building the sectors per se...

    #
    # new left build sector...
    newleft = _rtImportBuildSectorCreate()
    newleft.vertices =
    ImportRemapVertices(leftboundaries, newleft.numVertices, UserDataCallBacks)
    newleft.numBoundaries = _rwSListGetNumEntriesMacro(leftboundaries)
    newleft.boundaries =
    rwSListToArray(leftboundaries)
    newleft.numPolygons = leftcount
    newleft.boundingBox = buildSector.boundingBox
    SETCOORD(newleft.boundingBox.sup, partition.type, partition.value)

    # Now we have classified the polygons, we can (hopefully) shrink the overlap
    # to tightly fit the extreme polygons
    _rtImportBuildSectorFindBBox(newleft, bbox)
    if GETCOORD(bbox.sup, partition.type) > GETCOORD(newleft.boundingBox.sup, partition.type):
        newleft.overlap = (GETCOORD(bbox.sup, partition.type) - GETCOORD(newleft.boundingBox.sup, partition.type))
        SETCOORD(newleft.boundingBox.sup, partition.type, GETCOORD(bbox.sup, partition.type))
    else:
        newleft.overlap = 0.0
    # should be recalculated, for now copy
    newleft.maxNumMaterials = buildSector.maxNumMaterials
    *buildSectorOutLeft = newleft




    #
    # new right build sector...
    newright = _rtImportBuildSectorCreate()
    newright.vertices =
    ImportRemapVertices(rightboundaries, newright.numVertices, UserDataCallBacks)
    newright.numBoundaries =
    _rwSListGetNumEntriesMacro(rightboundaries)
    newright.boundaries =
    rwSListToArray(rightboundaries)

    newright.numPolygons = rightcount
    newright.boundingBox = buildSector.boundingBox
    SETCOORD(newright.boundingBox.inf, partition.type, partition.value)

    # Now we have classified the polygons, we can (hopefully) shrink the overlap
    # to tightly fit the extreme polygons
    _rtImportBuildSectorFindBBox(newright, bbox)
    if GETCOORD(bbox.inf, partition.type) < GETCOORD(newright.boundingBox.inf, partition.type):
        newright.overlap =
        ( GETCOORD(newright.boundingBox.inf, partition.type) - GETCOORD(bbox.inf, partition.type) )
        SETCOORD(newright.boundingBox.inf, partition.type, GETCOORD(bbox.inf, partition.type))
    else:
        newright.overlap = 0.0
    # should be recalculated, for now copy
    newright.maxNumMaterials = buildSector.maxNumMaterials
    *buildSectorOutRight = newright

    # Increase poly in world count
    _rtWorldImportTotalPolysInWorld +=
    (leftcount + rightcount) - buildSector.numPolygons




    #
    # clean up...
    ImportDestroyCuts(flpLeftCuts, leftcuts, UserDataCallBacks)
    ImportDestroyCuts(flpRightCuts, rightcuts, UserDataCallBacks)
    RwFreeListDestroy(flpLeftCuts)
    RwFreeListDestroy(flpRightCuts)



    # Now we have used left and right values (maximal), copy in the new (optimal) values...
    # NB: This is an optional thing we're doing, since the part is now stored in the bsp
    # and the partition here is not needed anymore, but for the sake of sanity, it's a good
    # idea to update it, it help debuggging, and the values should be assumed to have been
    # updated
    partition.maxLeftValue = GETCOORD(newright.boundingBox.inf, partition.type)
    partition.maxRightValue = GETCOORD(newleft.boundingBox.sup, partition.type)
    RWRETURN(True)





static RtWorldImportBuildPlaneSector *
def ImportBuildSectorSplitRecurse(buildSector, currentBSPDepth, cutVertexList, ExitRequested, UserDataCallBacks):
    partition: "RtWorldImportPartition" = None
    buildPlaneSector: "RtWorldImportBuildPlaneSector" = None
    newLeftBuildSector: "RtWorldImportBuildSector" = None
    newRightBuildSector: "RtWorldImportBuildSector" = None
    buildStatus: "RtWorldImportBuildStatus" = None
    conversionParams = RtWorldImportParametersGet()
    terminate: "RwBool" = None
    terminateDefault = True
    ignoreHints = True

    RWFUNCTION(RWSTRING("ImportBuildSectorSplitRecurse"))
    RWASSERT(buildSector)


    if *ExitRequested:
        RWRETURN(None)

    # Keep track of the maximum BSP depth
    if currentBSPDepth > rpWORLDMAXBSPDEPTH:
        RWERROR((E_RW_MAXBSPDEPTHEXCEEDED))
        RWRETURN(None)
    buildStatus.depth = currentBSPDepth


    # CHECK FOR LEAF NODE...
    # Have we reached our acceptance criteria for the sectors yet?
    # We either have requested termination, or the selector failed and we
    # must force termination...

    # Have we reached the user termination criteria yet?
    terminate = (BuildCallBacks.terminationBuild(buildSector, buildStatus, BuildCallBacks.terminationUserData))

    # Just make sure we are not going to exceed the maximum tree depth with our
    # own terminator...
    if not terminate:
        terminate = (buildStatus.depth >= rpWORLDMAXBSPDEPTH)

    if conversionParams.terminatorCheck:
        # is the default terminator is ok with terminating
        terminateDefault = RtWorldImportDefaultPartitionTerminator(buildSector, buildStatus, conversionParams)


    # If we should not terminate, or the (overriding) default says no, call the selector
    if ((not terminate) or (not terminateDefault)) or ((buildSector.numPolygons > 65535) or (buildSector.numVertices > 65535)):
        terminate = (BuildCallBacks.partitionBuild(buildSector, buildStatus, partition, BuildCallBacks.partitionUserData)==rtWORLDIMPORTINVALIDPARTITION)


        if ((terminate) and (not terminateDefault)) or /* No partition but we mustn't terminate */ ((buildSector.numPolygons > 65535) or (buildSector.numVertices > 65535)):
            # Pick one that is guaranteed to success
            terminate = (RtWorldImportMaximumExtentPartitionSelector(buildSector, buildStatus, partition, (void*)&ignoreHints)==rtWORLDIMPORTINVALIDPARTITION)

            RWASSERT(not terminate)



    if terminate:

        # Got a good sector
        _rtWorldImportNumPolysInLeaves += buildSector.numPolygons
        _rtImportWorldSendProgressMessage
        (rtWORLDIMPORTPROGRESSBSPBUILDUPDATE, (_rtWorldImportNumPolysInLeaves / _rtWorldImportTotalPolysInWorld) * 100)

        RWRETURN(buildSector)


    # PROCESS THE PARTITION (Split the build sector in two)

    if not ImportBuildSectorSplit(buildSector, partition, newLeftBuildSector, newRightBuildSector, cutVertexList, UserDataCallBacks):
        # Ooops
        RWRETURN(None)

    # Create a new plane sector
    buildPlaneSector = _rtImportBuildPlaneSectorCreate(partition.type, partition.value)
    if not buildPlaneSector:
        # Ooops
        _rtImportBuildSectorDestroy(newLeftBuildSector, UserDataCallBacks)
        _rtImportBuildSectorDestroy(newRightBuildSector, UserDataCallBacks)
        RWRETURN(None)
    buildPlaneSector.planeSector.leftValue =
    buildPlaneSector.planeSector.value +
    newLeftBuildSector.overlap
    buildPlaneSector.planeSector.rightValue =
    buildPlaneSector.planeSector.value -
    newRightBuildSector.overlap

    # Recurse left
    buildPlaneSector.planeSector.leftSubTree =
    ImportBuildSectorSplitRecurse(newLeftBuildSector, currentBSPDepth + 1, cutVertexList, ExitRequested, UserDataCallBacks)
    if buildPlaneSector.planeSector.leftSubTree == None:
        # An error has occurred -> destroy it
        _rtImportBuildSectorDestroy(newLeftBuildSector, UserDataCallBacks)
        _rtImportBuildSectorDestroy(newRightBuildSector, UserDataCallBacks)
        _rtImportPlaneSectorDestroy(buildPlaneSector)

        RWRETURN(None)

    # Recurse right
    buildPlaneSector.planeSector.rightSubTree =
    ImportBuildSectorSplitRecurse(newRightBuildSector, currentBSPDepth + 1, cutVertexList, ExitRequested, UserDataCallBacks)
    if buildPlaneSector.planeSector.rightSubTree == None:
        # An error has occurred -> destroy it

        RtWorldImportBuildPlaneSector *leftSubTree =
        (RtWorldImportBuildPlaneSector *)
        buildPlaneSector.planeSector.leftSubTree

        _rtImportPlaneSectorDestroyTree(leftSubTree, UserDataCallBacks)
        _rtImportBuildSectorDestroy(newRightBuildSector, UserDataCallBacks)
        _rtImportPlaneSectorDestroy(buildPlaneSector)

        RWRETURN(None)

    # only now destroy the original
    _rtImportBuildSectorDestroy(buildSector, UserDataCallBacks)

    # Return the sector
    RWRETURN(buildPlaneSector)


static RpSector *
def ImportWorldFixupTJunctions(rootSector, cutVertexList, currentDepth, resplit, ExitRequested, UserDataCallBacks):
    buildStatus: "RtWorldImportBuildStatus" = None
    conversionParams = RtWorldImportParametersGet()
    terminate: "RwBool" = None
    terminateDefault: "RwBool" = None

    RWFUNCTION(RWSTRING("ImportWorldFixupTJunctions"))

    if rootSector.type >= 0:
        planeSector = rootSector

        planeSector.leftSubTree =
        ImportWorldFixupTJunctions(planeSector.leftSubTree, cutVertexList, currentDepth+1, resplit, ExitRequested, UserDataCallBacks)
        planeSector.rightSubTree =
        ImportWorldFixupTJunctions(planeSector.rightSubTree, cutVertexList, currentDepth+1, resplit, ExitRequested, UserDataCallBacks)
    else:
        cut: "RwInt32" = None
        RtWorldImportBuildSector *buildSector =
        rootSector

        for cut in range(0, _rwSListGetNumEntriesMacro(cutVertexList)):

            cutVert = (_rwCutVertex *)
            rwSListGetEntry(cutVertexList, cut)

            # Only call this is cutVert is not disjoint from buildSector...
            if (cutVert.vpVert.OC.x <= buildSector.boundingBox.sup.x + SPLIT_EPSILON) and (cutVert.vpVert.OC.x >= buildSector.boundingBox.inf.x - SPLIT_EPSILON) and (cutVert.vpVert.OC.z <= buildSector.boundingBox.sup.z + SPLIT_EPSILON) and (cutVert.vpVert.OC.z >= buildSector.boundingBox.inf.z - SPLIT_EPSILON) and (cutVert.vpVert.OC.y <= buildSector.boundingBox.sup.y + SPLIT_EPSILON) and (cutVert.vpVert.OC.y >= buildSector.boundingBox.inf.y - SPLIT_EPSILON):
                ImportCutVertFixupTJunctions(cutVert, buildSector, UserDataCallBacks)

        # ref:aj
        buildStatus.depth = currentDepth

        # Have we reached the user termination criteria yet?
        terminate = True
        #
        # terminate = (BuildCallBacks.terminationBuild(buildSector, &buildStatus, (void*)BuildCallBacks.terminationUserData));
        # lets see if the default terminator is ok with terminating
        if conversionParams.terminatorCheck:
            terminateDefault = RtWorldImportDefaultPartitionTerminator(buildSector, buildStatus, conversionParams)
        else:
            terminateDefault = True
            /* exit when the user terminator says so */

        terminate = (terminate and terminateDefault) ? True : False

        if not terminate:
            rootSector = (RpSector *)
            ImportBuildSectorSplitRecurse(buildSector, currentDepth, cutVertexList, ExitRequested, UserDataCallBacks)
            *resplit = True

    RWRETURN(rootSector)

#
# _rtImportBuildSectorCreateFromNoHSWorld
#
# On entry   : NoHSWorld
# On exit    : Build sector

RtWorldImportBuildSector *
_rtImportBuildSectorCreateFromNoHSWorld(RtWorldImport * wpNoHS, RpMaterialList * matList, RtWorldImportUserdataCallBacks * UserDataCallBacks)
    buildSector: "RtWorldImportBuildSector" = None
    boundaries: "RtWorldImportBuildVertex" = None
    RwInt32 nI, nJ
    conversionParams = RtWorldImportParametersGet()

    RWFUNCTION(RWSTRING("_rtImportBuildSectorCreateFromNoHSWorld"))

    RWASSERT(wpNoHS)

    buildSector = _rtImportBuildSectorCreate()
    if not buildSector:
        RWRETURN(None)

    # copy over the vertices
    buildSector.numVertices = wpNoHS.numVertices
    if wpNoHS.numVertices:
        buildSector.vertices = (RtWorldImportVertex *)
        RwMalloc(len(RtWorldImportVertex) * buildSector.numVertices, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not buildSector.vertices:
            RWERROR((E_RW_NOMEM, len(RtWorldImportVertex) * buildSector.numVertices))
            _rtImportBuildSectorDestroy(buildSector, UserDataCallBacks)
            RWRETURN(None)
        memcpy(buildSector.vertices, wpNoHS.vertices, len(RtWorldImportVertex) * buildSector.numVertices)
        # does not have preliting

        # Clear any texture coordinates that aren't being used
        if conversionParams.numTexCoordSets < rwMAXTEXTURECOORDS:
            for nI in range(0, buildSector.numVertices):
                for nJ in range(conversionParams.numTexCoordSets, rwMAXTEXTURECOORDS):
                    buildSector.vertices[nI].texCoords[nJ].u = 0.0
                    buildSector.vertices[nI].texCoords[nJ].v = 0.0

        if (conversionParams.flags & rpWORLDPRELIT) == 0:
            for nI in range(0, buildSector.numVertices):
                buildSector.vertices[nI].preLitCol.red = 0
                buildSector.vertices[nI].preLitCol.green = 0
                buildSector.vertices[nI].preLitCol.blue = 0
                buildSector.vertices[nI].preLitCol.alpha = 0

        # initialise material indices
        for nI in range(0, buildSector.numVertices):
            buildSector.vertices[nI].matIndex = 0xFFFF

    # build polygon boundaries
    buildSector.numPolygons = wpNoHS.numPolygons
    buildSector.numBoundaries = wpNoHS.numPolygons * (3 + 1)
    if wpNoHS.numPolygons:
        buildSector.boundaries = (RtWorldImportBuildVertex *)
        RwMalloc(len(RtWorldImportBuildVertex) * buildSector.numBoundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not buildSector.boundaries:
            RWERROR((E_RW_NOMEM, len(RtWorldImportBuildVertex) * buildSector.numBoundaries))
            _rtImportBuildSectorDestroy(buildSector, UserDataCallBacks)
            RWRETURN(None)
        boundaries = buildSector.boundaries

        # #if (0 && defined(RWVERBOSE))
        if True:  # scoped block (python does not have those, so here is an if)
            RwInt32 matIndex =
            wpNoHS.matList.numMaterials - 1
            for nI in range(0, wpNoHS.numPolygons):
                wpNoHS.polygons[nI].matIndex = matIndex
        # #endif /* (0 && defined(RWVERBOSE)) */

        for nI in range(0, wpNoHS.numPolygons):
            # From RtWorldImportTriangle
            RwInt32 matIndex =
            wpNoHS.polygons[nI].matIndex
            mat = rpMaterialListGetMaterial(matList, matIndex)
            tex = RpMaterialGetTexture(mat)
            tname = (tex ? RwTextureGetMaskName(tex) : None)

            for nJ in range(0, 3):
                RtWorldImportBuildVertexMode *const mode =
                &boundaries.mode
                const RwInt32 index =
                wpNoHS.polygons[nI].vertIndex[nJ]

                mode.vpVert = buildSector.vertices[index]
                boundaries += 1

            # mark end of polygon boundary (and store polygon info)
            boundaries.mode.vpVert = None
            boundaries.pinfo.matIndex =
            wpNoHS.polygons[nI].matIndex
            boundaries.pinfo.hasAlpha =
            (mat.color.alpha != 255) or (tex and tname and tname[0])
            # assign the userdata pointer to the boundaries and
            # remove it from the polygons
            boundaries.pinfo.pUserdata =
            wpNoHS.polygons[nI].pUserdata
            wpNoHS.polygons[nI].pUserdata = None

            boundaries += 1
        #
        # if (conversionParams->fixAndFilterGeometry || conversionParams->decimateAndWeldGeometry || conversionParams->specializeGeometry)
        # {
        # _rtImportBuildSectorConditionGeometry(buildSector, matList);
        # }
        # Calculate the bounding box
        _rtImportBuildSectorFindBBox(buildSector, buildSector.boundingBox)

        if conversionParams.userSpecifiedBBox:
            RwBBox *const sectorBox =
            &buildSector.boundingBox
            const RwBBox *const userBox =
            &conversionParams.userBBox

            if sectorBox.sup.x < userBox.sup.x:
                sectorBox.sup.x = userBox.sup.x
            if sectorBox.sup.y < userBox.sup.y:
                sectorBox.sup.y = userBox.sup.y
            if sectorBox.sup.z < userBox.sup.z:
                sectorBox.sup.z = userBox.sup.z
            if sectorBox.inf.x > userBox.inf.x:
                sectorBox.inf.x = userBox.inf.x
            if sectorBox.inf.y > userBox.inf.y:
                sectorBox.inf.y = userBox.inf.y
            if sectorBox.inf.z > userBox.inf.z:
                sectorBox.inf.z = userBox.inf.z
    elif conversionParams.userSpecifiedBBox:
        buildSector.boundingBox = conversionParams.userBBox

    # setup the max number of materials
    buildSector.maxNumMaterials = rpMaterialListGetNumMaterials(wpNoHS.matList)

    # All done
    RWRETURN(buildSector)

RpWorld *
_rtImportWorldCreateWorld(RtWorldImport * nohsworld, RwBool * ExitRequested, RtWorldImportUserdataCallBacks * UserDataCallBacks)
    buildSector: "RtWorldImportBuildSector" = None
    RpSector *rootSector, *rootWorldSector
    world: "RpWorld" = None
    nI: "RwInt32" = None
    newSplits = True
    cutVertexList = None
    conversionParams = RtWorldImportParametersGet()

    RWFUNCTION(RWSTRING("_rtImportWorldCreateWorld"))
    RWASSERT(nohsworld)
    RWASSERT(conversionParams)

    # reset ExitRequested to FALSE
    *ExitRequested = False

    # verify RtWorldImport
    for nI in range(0, nohsworld.numPolygons):
        nK: "RwInt32" = None
        matIndex = nohsworld.polygons[nI].matIndex
        RwInt32 *const vertIndex =
        nohsworld.polygons[nI].vertIndex
        if matIndex < 0:
            RWRETURN(None)
        if matIndex >= rpMaterialListGetNumMaterials(nohsworld.matList):
            RWRETURN(None)

        for nK in range(0, 3):
            if vertIndex[nK] < 0:
                RWRETURN(None)
            if vertIndex[nK] >= nohsworld.numVertices:
                RWRETURN(None)

    # Create a sector ready for some partitioning
    buildSector =
    _rtImportBuildSectorCreateFromNoHSWorld(nohsworld, nohsworld.matList, UserDataCallBacks )

    if not buildSector:
        RWRETURN(None)

    #
    # * create a world to store the tree
    # * (trash default single sector at root)
    world = RpWorldCreate(buildSector.boundingBox)

    # Reset the progress counts
    _rtWorldImportTotalPolysInWorld = 0
    _rtWorldImportNumPolysInLeaves = 0
    _rtWorldImportNumPolysInCompressedLeaves = 0
    cutVertexList = rwSListCreate(len(_rwCutVertex), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)

    # Start splitting up the world
    _rtWorldImportTotalPolysInWorld = buildSector.numPolygons
    _rtImportWorldSendProgressMessage
    (rtWORLDIMPORTPROGRESSBSPBUILDSTART, 0.0)

    rootSector = (RpSector *)
    ImportBuildSectorSplitRecurse(buildSector, 1, cutVertexList, ExitRequested, UserDataCallBacks)

    # clear up the tree building scheme cache
    _rtWorldImportBuildSchemeCacheCleanUp()

    if not rootSector:

        # Hasn't been able to split the world
        RpWorldDestroy(world)
        _rtImportBuildSectorDestroy(buildSector, UserDataCallBacks)
        RWRETURN(None)

    # check on T-Junctions created and fix 'em up
    if conversionParams.fixTJunctions:

        while newSplits:
            newSplits = False
            # #ifdef RWDEBUG
            gAnalysis = 0
            # #endif
            rootSector =
            ImportWorldFixupTJunctions(rootSector, cutVertexList, 1, newSplits, ExitRequested, UserDataCallBacks)

    # #ifdef RWDEBUG

    # In case anyone is tracking SList entry allocations
    while _rwSListGetNumEntriesMacro(cutVertexList):
        rwSListDestroyEntry(cutVertexList, _rwSListGetNumEntriesMacro(cutVertexList) - 1)
    # #endif
    # RWDEBUG
    rwSListDestroy(cutVertexList)
    _rtImportWorldSendProgressMessage
    (rtWORLDIMPORTPROGRESSBSPBUILDEND, 0.0)

    # Compress into the use format
    _rtImportWorldSendProgressMessage
    (rtWORLDIMPORTPROGRESSBSPCOMPRESSSTART, 0.0)
    RpWorldSetFlags(world, conversionParams.flags)
    world.numTexCoordSets = conversionParams.numTexCoordSets

    # we no longer perform any material duplication or use material
    # windows etc, so simply copy over the materials
    for nI in range(0, rpMaterialListGetNumMaterials(nohsworld.matList)):
        mat = rpMaterialListGetMaterial(nohsworld.matList, nI)
        rpMaterialListAppendMaterial(world.matList, mat)

    rootWorldSector =
    _rtImportWorldSectorCompressTree
    (rootSector, world, nohsworld.matList, UserDataCallBacks)

    if not rootWorldSector:

        # Hasn't been able to compress the world
        RpWorldDestroy(world)
        _rtImportPlaneSectorDestroyTree
        (rootSector, UserDataCallBacks)
        RWRETURN(None)
    _rtImportWorldSendProgressMessage
    (rtWORLDIMPORTPROGRESSBSPCOMPRESSEND, 0.0)

    # ok so kill default sector in world
    rwPluginRegistryDeInitObject(sectorTKList, world.rootSector)
    RwFree(world.rootSector)
    world.rootSector = rootWorldSector

    # Store the bounding box
    rpWorldFindBBox(world, world.boundingBox)
    # Making sure the userBBox is respected
    if conversionParams.userSpecifiedBBox:
        RwBBox *const sectorBox =
        &world.boundingBox
        const RwBBox *const userBox =
        &conversionParams.userBBox

        if sectorBox.sup.x < userBox.sup.x:
            sectorBox.sup.x = userBox.sup.x
        if sectorBox.sup.y < userBox.sup.y:
            sectorBox.sup.y = userBox.sup.y
        if sectorBox.sup.z < userBox.sup.z:
            sectorBox.sup.z = userBox.sup.z
        if sectorBox.inf.x > userBox.inf.x:
            sectorBox.inf.x = userBox.inf.x
        if sectorBox.inf.y > userBox.inf.y:
            sectorBox.inf.y = userBox.inf.y
        if sectorBox.inf.z > userBox.inf.z:
            sectorBox.inf.z = userBox.inf.z




    # Setup the 'loose' sector bounding boxes from the BSP planes
    _rpWorldSetupSectorBoundingBoxes(world)

    # Make it usable (create meshes, etc)
    rpWorldUnlock(world)

    # All done
    RWRETURN(world)
