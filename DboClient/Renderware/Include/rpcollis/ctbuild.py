# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcollis/ctbuild.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpcollis/ctbuild.c` (1148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    ctbuild.h
# Purpose: Collision split tree generation

#
# Include files

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpcollis.rpe import *  # noqa: F403 (it is fine)
from ctdata import *  # noqa: F403 (it is fine)
from ctbuild import *  # noqa: F403 (it is fine)

#
# Defines

rpCOLLTREE_MIN_POLYGONS_FOR_SPLIT = 4

CLIPVERTEXLEFT = (1)
CLIPVERTEXRIGHT = (2)
CLIPPOLYGONLEFT = (1)
CLIPPOLYGONRIGHT = (2)

#
# Types

# Following types used just for build process

BuildSector = struct BuildSector
@dataclass  # was a struct
class BuildSector:
    self.type: "RwInt32" = None
    /* = -1 for poly sector, >=0 for plane sector */

BuildPolySector = struct BuildPolySector
@dataclass  # was a struct
class BuildPolySector:
    self.type: "RwInt32" = None
    /* = -1 for poly sector */
    self.numPolygons: "RwUInt16" = None
    /* num polys in sector */
    self.iFirstPolygon: "RwUInt16" = None
    /* index of first poly in polyMap[] */

BuildPlaneSector = struct BuildPlaneSector
@dataclass  # was a struct
class BuildPlaneSector:
    self.type: "RwInt32" = None
    /* plane type */
    self.leftSubTree: "BuildSector" = None
    self.rightSubTree: "BuildSector" = None
    self.leftValue: "RwReal" = None
    self.rightValue: "RwReal" = None

BuildVertex = struct BuildVertex
@dataclass  # was a struct
class BuildVertex:
    self.pos: "RwV3d" = None
    self.flags: "RwUInt32" = None
    self.dist: "RwReal" = None

BuildPoly = struct BuildPoly
@dataclass  # was a struct
class BuildPoly:
    self.poly: "RpTriangle" = None
    self.flags: "RwUInt32" = None

BuildData = struct BuildData
@dataclass  # was a struct
class BuildData:
    # Data for whole tree
    self.numVertices: "RwUInt32" = None
    self.vertices: "BuildVertex" = None
    self.polygons: "BuildPoly" = None
    /* Sorted on completion */
    self.origPolys: "RpTriangle" = None

    # Data for current sector in build process
    self.bspDepth: "RwUInt32" = None
    self.bbox: "RwBBox" = None
    self.numPolygons: "RwUInt32" = None
    self.polygonOffset: "RwUInt32" = None
    /* Offset into polygons[] */

    # Pointer array for sorting the subset of vertices for polygons in
    # current sector
    self.numSortVerts: "RwUInt32" = None
    self.sortVerts: "BuildVertex" = None

ClipStats = struct ClipStats
@dataclass  # was a struct
class ClipStats:
    self.nLeft: "RwInt32" = None
    self.nRight: "RwInt32" = None
    self.leftValue: "RwReal" = None
    self.rightValue: "RwReal" = None

#
# Macros

SetClipCodes = lambda numVert, sortVerts, plane, value: None
MACRO_START \
{ \
iVert: "RwUInt32" = None
\
\
for iVert in range(0, numVert):
    \
{ \
test = GETCOORD(*(sortVerts[iVert].pos), plane) - value; \
\
sortVerts[iVert].flags = 0
\
\
# \
# NOTE: if the vertex is within the plane it                   \
# will be classifed as being on both sides of the plane,       \
# this is intentional.                                         \
\
if test <= ((RwReal)0):
    \
{ \
sortVerts[iVert].flags |= CLIPVERTEXLEFT
\
\
\
if test >= ((RwReal)0):
    \
{ \
sortVerts[iVert].flags |= CLIPVERTEXRIGHT
\
\
\
\
MACRO_STOP

#
#
# Get clip statistics.
#
# Return stats:
#
# stats->leftValue        extent of left sector
# stats->rightValue       extent of right sector
# stats->nLeft            number of polys on left
# stats->nRight           number of polys on right

void: "static" = None
def GetClipStats(data, plane, value, stats):
    overlapLeft: "RwReal" = None
    overlapRight: "RwReal" = None
    numPolygons: "RwInt32" = None
    polygons: "BuildPoly" = None
    vertices: "BuildVertex" = None
    nLeft = 0
    nRight = 0

    RWFUNCTION(RWSTRING("GetClipStats"))
    RWASSERT(data)
    RWASSERT(stats)

    polygons = data.polygons[data.polygonOffset]
    vertices = data.vertices

    nLeft = nRight = 0
    overlapLeft = overlapRight = (RwReal) 0

    # For each polygon
    while True:  # was: for(numPolygons = data->numPolygons; --numPolygons >=0; ++polygons)  TODO(snake): figure out what this loop does
        const RwUInt16 *const vertIndex = polygons.poly.vertIndex
        RwUInt32 clip, iTriVert
        RwReal distLeft, distRight

        clip = CLIPVERTEXLEFT | CLIPVERTEXRIGHT
        distLeft = distRight = ((RwReal) 0)

        # For each vertex
        for iTriVert in range(0, 3):
            iVert = vertIndex[iTriVert]
            RwV3d * const pos = vertices[iVert].pos
            dist = GETCOORD(*pos, plane) - value
            mdist = -dist

            # Mask clip flags for polygon
            clip &= vertices[iVert].flags

            # Extent of poly either side of the plane
            if mdist > distLeft:
                distLeft = mdist
            elif dist > distRight:
                distRight = dist

        # figure stats for this polygon
        match clip & (CLIPVERTEXLEFT | CLIPVERTEXRIGHT):
            case CLIPVERTEXLEFT:

                # Poly is entirely on the left
                polygons.flags = CLIPPOLYGONLEFT
            nLeft += 1
            break

            case CLIPVERTEXLEFT | CLIPVERTEXRIGHT:
                case CLIPVERTEXRIGHT:

                    # Poly is entirely on the right
                    polygons.flags = CLIPPOLYGONRIGHT
            nRight += 1
            break

            case 0:

                # Decide which overlapping sector poly belongs to
                if distRight > distLeft:
                    nRight += 1
                    polygons.flags = CLIPPOLYGONRIGHT
                    if distLeft > overlapRight:
                        overlapRight = distLeft
            else:
                nLeft += 1
                polygons.flags = CLIPPOLYGONLEFT
                if distRight > overlapLeft:
                    overlapLeft = distRight
            break

    # All done
    stats.nLeft = nLeft
    stats.nRight = nRight
    stats.leftValue = value + overlapLeft
    stats.rightValue = value - overlapRight

    RWRETURNVOID()

#
#
# Calculate average depth of leaf nodes in a binary tree, assuming that
# all nodes have equal lookup probability, and the tree is as symmetric as
# possible.
#
# In the case of choosing BSP sectors, this assumption gives maximum
# significance to the choice we are making at the current level of
# building the tree.
RwReal: "static" = None
def AverageTreeDepth(numLeaves):
    aveDepth: "RwReal" = None
    depth: "RwInt32" = None
    temp: "RwUInt32" = None

    RWFUNCTION(RWSTRING("AverageTreeDepth"))
    RWASSERT(numLeaves)

    # Depth is MSB
    depth = -1
    temp = numLeaves
    while temp:
        depth += 1
        temp >>= 1

    # Average over all leaf nodes
    aveDepth =
    (depth + 2) - (1 << (depth + 1)) / numLeaves

    RWRETURN(aveDepth)

#
#
# Score the division of the sector for current plane and value,
# based on the clip statistics.
RwReal: "static" = None
def DivisionScore(data, stats, plane):
    RwReal leftExtent, rightExtent, sectorExtent
    score: "RwReal" = None

    RWFUNCTION(RWSTRING("DivisionScore"))

    # These factors are proportional to the volumes of the left and
    # right sectors, so that we effectively weight the scores for
    # subsectors by volume, which makes sense for point-like collision
    # tests. This also weights fairly against overlap.
    sectorExtent = GETCOORD(data.bbox.sup, plane)
    - GETCOORD(data.bbox.inf, plane)
    leftExtent = stats.leftValue - GETCOORD(data.bbox.inf, plane)
    rightExtent = GETCOORD(data.bbox.sup, plane) - stats.rightValue

    score = ((leftExtent * AverageTreeDepth(stats.nLeft) + rightExtent * AverageTreeDepth(stats.nRight)) / sectorExtent)

    RWRETURN(score)

#
#
# Create list of pointers sortVerts[numSortVerts] to all vertices
# referenced by polygons in data. This will, in general, be a subset
# of vertices[numVertices].
void: "static" = None
def SetSortVertices(data):
    iPoly: "RwUInt32" = None
    iVert: "RwUInt32" = None
    iSort: "RwUInt32" = None
    polygons: "BuildPoly" = None

    RWFUNCTION(RWSTRING("SetSortVertices"))

    polygons = data.polygons + data.polygonOffset

    # Reset flags for all vertices
    for iVert in range(0, data.numVertices):
        data.vertices[iVert].flags = 0

    # For each polygon
    for iPoly in range(0, data.numPolygons):
        iPolyVert: "RwInt32" = None

        # For each polygon vertex
        for iPolyVert in range(0, 3):
            # Flag as required
            data.vertices[polygons[iPoly].poly.vertIndex[iPolyVert]].
            flags += 1

    # Create a sort vertex pointer for each vertex required
    iSort = 0
    for iVert in range(0, data.numVertices):
        if data.vertices[iVert].flags:
            data.sortVerts[iSort] = data.vertices[iVert]
            iSort += 1

    data.numSortVerts = iSort

    RWRETURNVOID()

#
#
# Weight against splitting of sectors in smallest dimension. It is more
# efficient to have cube shaped sectors than slabs when testing lines.
RwReal: "static" = None
def FuzzyExtentScore(extent, maxExtent):
    value: "RwReal" = None

    RWFUNCTION(RWSTRING("FuzzyExtentScore"))

    value = extent / maxExtent
    if value > ((RwReal) 0.5):
        value = ((RwReal) 1)
    else:
        # bias against cutting small extent
        value = ((RwReal) 0.5) + value

    value = (RwReal) 1 / value
    RWRETURN(value)

#
#
# Find the best plane that splits the current sets of polygons into two.
# This is based on the world sector cut plane algorithm.

MAXCLOSESTCHECK = 50
RANGEEPS = 0.0001

int: "static" = None
def BuildVertexCmp(a, b):
    diff: "RwSplitBits" = None
    result: "int" = None

    RWFUNCTION(RWSTRING("BuildVertexCmp"))
    RWASSERT(a)
    RWASSERT(b)

    diff.nReal = ((*((const BuildVertex * const *) a)).dist - (*((const BuildVertex * const *) b)).dist)
    result = diff.nInt

    RWRETURN(result)

RwBool: "static" = None
def FindDividingPlane(data, plane, value):
    bestScore = RwRealMAXVAL
    /* Haven't found any */
    bestPlane = (RwInt32) 0
    bestValue = (RwReal) 0
    bestStats: "ClipStats" = None
    RwInt32 tryPlane, maxExtentPlane
    vSize: "RwV3d" = None

    RWFUNCTION(RWSTRING("FindDividingPlane"))

    # Find the maximum extent for this sector
    RwV3dSub(vSize, data.bbox.sup, data.bbox.inf)

    maxExtentPlane = 0
    while True:  # was: for(tryPlane = 0; tryPlane < 12; tryPlane += sizeof(RwReal))  TODO(snake): figure out what this loop does
        if GETCOORD(vSize, tryPlane) > GETCOORD(vSize, maxExtentPlane):
            maxExtentPlane = tryPlane

    # Go through the planes -> try and find the best one
    while True:  # was: for(tryPlane = 0; tryPlane < (RwInt32) (3 * sizeof(RwReal)); tryPlane += sizeof(RwReal))  TODO(snake): figure out what this loop does
        quantThresh: "RwReal" = None
        median: "RwReal" = None
        interQuartileRange: "RwReal" = None
        lastquantValue: "RwInt32" = None
        lowerQuartile: "RwUInt32" = None
        upperQuartile: "RwUInt32" = None
        numUniq: "RwInt32" = None
        nI: "RwUInt32" = None
        extentScore: "RwReal" = None

        extentScore = FuzzyExtentScore(GETCOORD(vSize, tryPlane), GETCOORD(vSize, maxExtentPlane))

        # find median of population
        for nI in range(0, data.numSortVerts):
            data.sortVerts[nI].dist =
            GETCOORD(*(data.sortVerts[nI].pos), tryPlane)
        qsort(data.sortVerts, data.numSortVerts, len(BuildVertex *), BuildVertexCmp)

        # value that bisects population in tryPlane axis
        median = data.sortVerts[nI >> 1].dist
        lowerQuartile = nI >> 2
        /* 25% */
        upperQuartile = (nI >> 1) + (nI >> 2); /* 75% */

        # granularity by which we move plane around +/-25% of median
        interQuartileRange = data.sortVerts[upperQuartile].dist -
        data.sortVerts[lowerQuartile].dist

        # Is inter-quartile range very small?
        if interQuartileRange < (RANGEEPS * GETCOORD(vSize, maxExtentPlane)):
            # Just test median value for split
            lowerQuartile = upperQuartile = (nI >> 1)
            quantThresh = ((RwReal) 0)
        else:
            quantThresh = MAXCLOSESTCHECK / interQuartileRange

            # sort just this subarray on abs dist from median
            for nI in range(lowerQuartile, upperQuartile + 1):
                RwReal dist =
                median - data.sortVerts[nI].dist

                if dist < ((RwReal) 0):
                    data.sortVerts[nI].dist = -dist
                else:
                    data.sortVerts[nI].dist = dist
            qsort((void *) data.sortVerts[lowerQuartile], upperQuartile - lowerQuartile + 1, len(BuildVertex *), BuildVertexCmp)

        # score test planes
        lastquantValue = -1
        numUniq = MAXCLOSESTCHECK
        for nI in range(lowerQuartile, upperQuartile and numUniq > 0 + 1):
            tryValue: "RwReal" = None
            quantValue: "RwInt32" = None

            # fetch the next unique distance
            tryValue = GETCOORD(*(data.sortVerts[nI].pos), tryPlane)
            quantValue = RwInt32FromRealMacro(tryValue * quantThresh)
            if quantValue != lastquantValue:
                stats: "ClipStats" = None

                # Set the clip codes
                SetClipCodes(data.numSortVerts, data.sortVerts, tryPlane, tryValue)

                # Check what would be resultant polygons with this clip plane
                # Including a look at overlaps
                GetClipStats(data, tryPlane, tryValue, stats)

                # does it actually divide the geometry?
                if stats.nLeft and stats.nRight:
                    score: "RwReal" = None

                    score = DivisionScore(data, stats, tryPlane)
                    score *= extentScore

                    # is it a winner?
                    if score < bestScore:
                        bestScore = score
                        bestPlane = tryPlane
                        bestValue = tryValue
                        bestStats = stats

                # onto next test plane
                lastquantValue = quantValue
                numUniq -= 1

    # Check if a suitable plane was found at all
    if bestScore < RwRealMAXVAL:
        (*plane) = bestPlane
        (*value) = bestValue
        RWRETURN(True)

    RWRETURN(False)

#
#
# Sort the polygons according to whether they are in left or right
# sector using flags set by GetClipStats(). On exit, the
# flags are no longer valid.
void: "static" = None
def SortPolygons(data):
    polygons = data.polygons + data.polygonOffset
    leftCount: "RwUInt32" = None
    iPoly: "RwUInt32" = None

    RWFUNCTION(RWSTRING("SortPolygons"))

    leftCount = 0

    # For each polygon
    for iPoly in range(0, data.numPolygons):
        # Is polygon on the left?
        if polygons[iPoly].flags == CLIPPOLYGONLEFT:
            # Move it to first section of array.
            if iPoly > leftCount:
                RpTriangle *const swap = polygons[leftCount].poly

                polygons[leftCount].poly = polygons[iPoly].poly
                polygons[iPoly].poly = swap

            leftCount += 1

    RWRETURNVOID()

#
#
# BSP leaf node: Polygon sector.
static BuildPolySector *
def BuildPolySectorCreate(numPolygons, firstPolygon):
    sector: "BuildPolySector" = None

    RWFUNCTION(RWSTRING("BuildPolySectorCreate"))

    sector = RwMalloc(len(BuildPolySector), 0)
    if not sector:
        RWRETURN(None)

    sector.type = -1
    sector.numPolygons = numPolygons
    sector.iFirstPolygon = firstPolygon

    RWRETURN(sector)

#
#
# BSP tree node: Plane sector.
static BuildPlaneSector *
def BuildPlaneSectorCreate(type, leftValue, rightValue):
    sector: "BuildPlaneSector" = None

    RWFUNCTION(RWSTRING("BuildPlaneSectorCreate"))

    sector = RwMalloc(len(BuildPlaneSector), 0)
    if not sector:
        RWRETURN(None)

    sector.type = type
    sector.leftValue = leftValue
    sector.rightValue = rightValue

    RWRETURN(sector)

#
#
# Destroy the build tree. May be part built.
void: "static" = None
def BuildTreeDestroy(sector):
    RWFUNCTION(RWSTRING("BuildTreeDestroy"))

    if sector:
        if sector.type < 0:
            # Leaf node
            RwFree(sector)
        else:
            # Branch node
            planeSector = sector

            BuildTreeDestroy(planeSector.leftSubTree)
            BuildTreeDestroy(planeSector.rightSubTree)

            RwFree(planeSector)

    RWRETURNVOID()

#
#
# Split the sector recursively, returning a BSP tree.
static BuildSector *
def BuildTreeGenerate(data):
    plane: "RwUInt32" = None
    value: "RwReal" = None
    stats: "ClipStats" = None

    RWFUNCTION(RWSTRING("BuildTreeGenerate"))
    RWASSERT(data)

    if data.numPolygons < rpCOLLTREE_MIN_POLYGONS_FOR_SPLIT:
        # Can stop splitting now
        RWRETURN(BuildPolySectorCreate(data.numPolygons, data.polygonOffset))
    elif data.bspDepth < rpCOLLTREE_MAXDEPTH:
        # Try finding a dividing plane, but first set up pointers to polygon
        # vertices ready for processing
        SetSortVertices(data)

        if FindDividingPlane(data, (RwInt32 *)&plane, value):
            # Set the clip codes on the vertices
            SetClipCodes(data.numSortVerts, data.sortVerts, plane, value)

            # Check what would be resultant polygons with this clip plane.
            # This flags data->polygons ready for sorting
            GetClipStats(data, plane, value, stats)

            # Sort polygons into bunch on left and bunch on right
            SortPolygons(data)
        else:
            # If we failed to find a plane it probably means a bunch of
            # triangles are lying on top of each other. We can just put them
            # into a leaf node.
            if data.numPolygons <= rpCOLLSECTOR_CONTENTS_MAXCOUNT:
                RWRETURN(BuildPolySectorCreate(data.numPolygons, data.polygonOffset))
            else:
                # There are too many for a leaf node! This should never happen,
                # but we handle it just in case. We pretend to do a split, but
                # it's actually 100% overlapping.
                plane = 0
                stats.leftValue = data.bbox.sup.x
                stats.rightValue = data.bbox.inf.x
                stats.nLeft = data.numPolygons >> 1
                stats.nRight = data.numPolygons - stats.nLeft
    else:
        # We've reached maximum tree depth. If this happens then something
        # might be going wrong.
        if data.numPolygons <= rpCOLLSECTOR_CONTENTS_MAXCOUNT:
            # Put all remaining polys in this branch in a leaf node
            RWRETURN(BuildPolySectorCreate(data.numPolygons, data.polygonOffset))
        else:
            RWMESSAGE((RWSTRING("Max tree depth reached with too many ") RWSTRING("triangles remaining for a leaf node.")))

            RWERROR((E_RP_COLLIS_BUILD_FAILURE))
            RWRETURN(None)

    # Make a plane sector
    if True:  # scoped block (python does not have those, so here is an if)
        subdata: "BuildData" = None
        planeSector: "BuildPlaneSector" = None

        # Split space
        data += 1.bspDepth

        # Create the plane sector
        planeSector =
        BuildPlaneSectorCreate(plane, stats.leftValue, stats.rightValue)
        if not planeSector:
            RWRETURN(None)

        # Left polygons
        subdata = *data
        subdata.numPolygons = stats.nLeft
        SETCOORD(subdata.bbox.sup, plane, stats.leftValue)
        planeSector.leftSubTree = BuildTreeGenerate(subdata)
        if not planeSector.leftSubTree:
            RwFree(planeSector)
            RWRETURN(None)

        # Right polygons
        subdata = *data
        subdata.numPolygons = stats.nRight
        subdata.polygonOffset = data.polygonOffset + stats.nLeft
        SETCOORD(subdata.bbox.inf, plane, stats.rightValue)
        planeSector.rightSubTree = BuildTreeGenerate(subdata)
        if not planeSector.rightSubTree:
            BuildTreeDestroy(planeSector)
            RWRETURN(None)

        RWRETURN(planeSector)

#
#
# Destroy the build data structure.
void: "static" = None
def BuildDataDestroy(data):
    RWFUNCTION(RWSTRING("BuildDataDestroy"))

    if data:
        if data.vertices:
            RwFree(data.vertices)
        if data.polygons:
            RwFree(data.polygons)
        if data.sortVerts:
            RwFree(data.sortVerts)
        RwFree(data)

    RWRETURNVOID()

#
#
# Create and initialize the temporary data structure used during
# the BSP build process.
static BuildData *
def BuildDataCreate(numVertices, vertices, numPolygons, polygons):
    RwInt32 iVert, iPoly
    data: "BuildData" = None

    RWFUNCTION(RWSTRING("BuildDataCreate"))

    data = RwMalloc(len(BuildData), 0)
    if not data:
        BuildDataDestroy(data)
        RWRETURN(None)

    data.vertices =
    RwMalloc(numVertices * len(BuildVertex), 0)
    if not data.vertices:
        BuildDataDestroy(data)
        RWRETURN(None)

    data.sortVerts =
    RwMalloc(numVertices * len(BuildVertex *), 0)
    if not data.sortVerts:
        BuildDataDestroy(data)
        RWRETURN(None)

    data.polygons =
    RwMalloc(numPolygons * len(BuildPoly), 0)
    if not data.polygons:
        BuildDataDestroy(data)
        RWRETURN(None)

    # Initialize data
    data.numPolygons = numPolygons
    data.polygonOffset = 0
    data.numVertices = numVertices
    data.bspDepth = 0
    data.origPolys = polygons

    # Set up bounding box and
    # Initialize pointer tables for vertices and polygons
    RwBBoxInitialize(data.bbox, vertices[0])
    for iVert in range(0, numVertices):
        RwBBoxAddPoint(data.bbox, vertices[iVert])
        data.vertices[iVert].pos = vertices[iVert]

    for iPoly in range(0, numPolygons):
        data.polygons[iPoly].poly = polygons[iPoly]

    RWRETURN(data)

#
# Count the number of leaf nodes in the BSP tree
RwInt32: "static" = None
def BuildTreeCountLeafNodes(tree):
    sector = tree
    sectorStack = [None] * rpCOLLTREE_MAXDEPTH + 1  # was BuildSector[rpCOLLTREE_MAXDEPTH + 1]
    nStack = 0
    nLeaves = 0

    RWFUNCTION(RWSTRING("BuildTreeCountLeafNodes"))

    sectorStack[0] = None

    while sector:
        if sector.type < 0:
            /* Leaf node */
            nLeaves += 1
            sector = sectorStack[nStack]
            nStack -= 1
        else:
            /* Branch node */
            BuildPlaneSector *planeSector =
            sector

            # Put right on stack, and go left
            nStack += 1
            sectorStack[nStack] = planeSector.rightSubTree
            sector = planeSector.leftSubTree

    RWRETURN(nLeaves)

#

static RpCollTree *
def CreateCollTreeFromBuildTree(buildData, rootSector, map):
    nStack: "RwInt32" = None

    struct
        ref: "RwUInt16" = None
        sector: "BuildSector" = None

    stack[rpCOLLTREE_MAXDEPTH + 1]

    RwUInt32 iSplit, iTri
    totalNumPolys: "RwUInt32" = None
    dummy: "RwUInt16" = None
    collTree: "RpCollTree" = None

    RWFUNCTION(RWSTRING("CreateCollTreeFromBuildTree"))
    RWASSERT(rootSector)
    RWASSERT(buildData)

    # Create collision tree
    if True:  # scoped block (python does not have those, so here is an if)
        RwUInt32 numSplits, flags

        numSplits = BuildTreeCountLeafNodes(rootSector) - 1
        flags = map ? 0 : rpCOLLTREE_USEMAP

        RWASSERT(buildData.numPolygons <= 0xffff)
        RWASSERT(numSplits <= 0xffff)
        collTree = _rpCollTreeCreate( buildData.numPolygons, numSplits, buildData.bbox, flags)

        if not collTree:
            RWRETURN(None)

    # Build triangle sort map
    if not map:
        map = collTree.map

    for iTri in range(0, buildData.numPolygons):
        map[iTri] =
        (buildData.polygons[iTri].poly - buildData.origPolys)

    # Handle case of simple leaf node with no splits
    if rootSector.type < 0:
        RWRETURN(collTree)

    # Need to recurse tree and pickup array of splits
    stack[0].ref = dummy
    stack[0].sector = rootSector
    nStack = 0
    iSplit = 0
    totalNumPolys = 0
    while nStack >= 0:
        planeSector: "BuildPlaneSector" = None
        polySector: "BuildPolySector" = None
        split: "RpCollSplit" = None

        split = collTree.splits + iSplit
        planeSector = stack[nStack].sector

        # Shouldn't be a leaf node
        RWASSERT(planeSector.type >= 0)

        # Fill in the index of this split in its parent
        *(stack[nStack].ref) = iSplit

        split.rightSector.type = planeSector.type
        split.leftSector.type =
        (planeSector.type | rpCOLLSECTOR_TYPE_NEG)
        split.leftSector.value = planeSector.leftValue
        split.rightSector.value = planeSector.rightValue

        # When putting subtrees on the stack, we must end up processing in
        # order of left before right

        if planeSector.rightSubTree.type < 0:
            polySector = planeSector.rightSubTree
            RWASSERT(polySector.numPolygons <= rpCOLLSECTOR_CONTENTS_MAXCOUNT)
            split.rightSector.contents = polySector.numPolygons
            split.rightSector.index = polySector.iFirstPolygon
            totalNumPolys += split.rightSector.contents
        else:
            split.rightSector.contents = rpCOLLSECTOR_CONTENTS_SPLIT
            stack[nStack].sector = planeSector.rightSubTree
            stack[nStack].ref = split.rightSector.index
            nStack += 1

        if planeSector.leftSubTree.type < 0:
            polySector = planeSector.leftSubTree
            RWASSERT(polySector.numPolygons <= rpCOLLSECTOR_CONTENTS_MAXCOUNT)
            split.leftSector.contents = polySector.numPolygons
            split.leftSector.index = polySector.iFirstPolygon
            totalNumPolys += split.leftSector.contents
        else:
            split.leftSector.contents = rpCOLLSECTOR_CONTENTS_SPLIT
            stack[nStack].sector = planeSector.leftSubTree
            stack[nStack].ref = split.leftSector.index
            nStack += 1

        iSplit += 1
        nStack -= 1

    RWASSERT(iSplit == collTree.numSplits)
    RWASSERT(totalNumPolys == buildData.numPolygons)

    RWRETURN(collTree)


#
# _rpCollTreeBuild
#
# Generate collision tree from list of vertices and triangles
#
# If map is non-NULL, then the remapping is stored there, otherwise the
# collision tree is created with a built in map (less efficient).
#
# returns collision tree on success
#
RpCollTree *
_rpCollTreeBuild(RwInt32 numVerts, RwV3d *verts, RwInt32 numTris, RpTriangle *tris, RwUInt16 *map)
    collTree = None
    BuildData *BuildData
    rootSector: "BuildSector" = None

    RWFUNCTION(RWSTRING("_rpCollTreeBuild"))
    RWASSERT(numVerts)
    RWASSERT(verts)
    RWASSERT(numTris)
    RWASSERT(tris)

    # Create build data structure
    BuildData = BuildDataCreate(numVerts, verts, numTris, tris)
    if BuildData:
        # Make the build tree (split geometry recursively)
        rootSector = BuildTreeGenerate(BuildData)
        if rootSector:
            # Make the final working collision tree
            collTree = CreateCollTreeFromBuildTree(BuildData, rootSector, map)
            BuildTreeDestroy(rootSector)

        BuildDataDestroy(BuildData)

    RWRETURN(collTree)
