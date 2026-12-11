# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtworld/optimise.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtworld/optimise.c` (1316 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Optimization of clumps and geometries for rendering.
# Maximize the mesh dispatch size by combining materials, eg.
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rtworld import *  # noqa: F403 (it is fine)

#
# Local Types
rwVertexNorm = struct rwVertexNorm
@dataclass  # was a struct
class rwVertexNorm:
    self.vertex: "RwV3d" = None
    self.normal: "RwV3d" = None

rwVertexInfo = struct rwVertexInfo
@dataclass  # was a struct
class rwVertexInfo:
    self.index: "RwInt32" = None
    self.vertNormList: "rwVertexNorm" = None
    self.prelight: "RwRGBA" = None
    self.texCoord: "RwTexCoords" = None
    self.sameAs: "rwVertexInfo" = None

rwUniqueVertices = struct rwUniqueVertices
@dataclass  # was a struct
class rwUniqueVertices:
    self.numVertices: "RwInt32" = None
    self.numFrames: "RwInt32" = None
    self.vertNormList: "rwVertexNorm" = None
    self.prelights: "RwRGBA" = None
    self.texCoords: "RwTexCoords" = None

#
# Local (Static) Prototypes

#
# Local Defines

# #if (!defined(__RWCDECL))  (preprocessor? i barely know her)
# #if (defined(_WINDOWS))
__RWCDECL = __cdecl
# #else /* (defined(_WINDOWS)) */
__RWCDECL = /* No op */
# #endif /* (defined(_WINDOWS)) */
# #endif /* (!defined(__RWCDECL)) */

#
# Globals (across program)

#
# Local (static) Globals
GPlane: "RwPlaneType" = None

#
# Functions

#
# OptimizeGeometryAreMaterialsSame
#
# On entry   : Material A, material B
# On exit    : TRUE if materials are same and can be combined

RwBool: "static" = None
def OptimizeGeometryAreMaterialsSame(matA, matB, flags):
    RWFUNCTION(RWSTRING("OptimizeGeometryAreMaterialsSame"))
    RWASSERT(matA)
    RWASSERT(matB)

    # If textures don't match, reject it
    if matA.texture != matB.texture:
        RWRETURN(False)

    # #if (0)
    if not matA.texture and not matB.texture:
        # Color must match if not textured

        if (matA.color.red != matB.color.red) or (matA.color.green != matB.color.green) or (matA.color.blue != matB.color.blue):
            RWRETURN(False)
    # #endif /* (0) */

    if flags & rpGEOMETRYMODULATEMATERIALCOLOR:
        # color must match if modulated by it
        if (matA.color.red != matB.color.red) or (matA.color.green != matB.color.green) or (matA.color.blue != matB.color.blue) or (matA.color.alpha != matB.color.alpha):
            RWRETURN(False)

    # #if (0)
    # If opacity doesn't match, throw it out

    if matA.color.alpha != matB.color.alpha:
        RWRETURN(False)
    # #endif /* (0) */

    if (matA.surfaceProps.ambient != matB.surfaceProps.ambient) or (matA.surfaceProps.diffuse != matB.surfaceProps.diffuse) or (matA.surfaceProps.specular != matB.surfaceProps.specular):
        RWRETURN(False)

    # Oh well, it must be true then
    RWRETURN(True)

#
# OptimizeGeometryReplaceMaterial
#
# On entry   : geometry, material to replace, material to replace with
# On exit    : Geometry pointer on success
static RpGeometry *
def OptimizeGeometryReplaceMaterial(geometry, replaceThis, withThis):
    numTriangles: "RwInt32" = None
    triangle: "RpTriangle" = None
    RpMaterial *materialOld, *materialNew

    RWFUNCTION(RWSTRING("OptimizeGeometryReplaceMaterial"))
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)

    numTriangles = RpGeometryGetNumTriangles(geometry)
    triangle = RpGeometryGetTriangles(geometry)
    materialOld = rpMaterialListGetMaterial(geometry.matList, replaceThis)
    materialNew = rpMaterialListGetMaterial(geometry.matList, withThis)

    while numTriangles -= 1:
        if triangle.matIndex == replaceThis:
            RpMaterialDestroy(materialOld)
            RpMaterialAddRef(materialNew)
            triangle.matIndex = withThis

        triangle += 1

    # Once this is done, there will be materials in the material list with a
    # reference count of one - they will live on for the duration of the
    # geometry's life
    RWRETURN(geometry)

#
# \ingroup rtworld
# \ref RtAtomicOptimize is used to optimize the specified atomic for
# rendering by eliminating duplicated materials in the atomic뭩 geometry. It
# also searches the atomic뭩 geometry for vertices that are within the given
# distance of each other and replaces them with a single vertex. Their normals
# must also be within the given tolerance for the replacement to occur. This
# function may be used to eliminate vertices from the geometry that are
# considered coincident within the specified tolerance.
#
# Note that only vertices that have the same pre-light color and texture
# coordinates can be replaced with a single vertex. Also, if there is more
# than one morph target within the geometry, the position and normal of a
# specific vertex must be within the specified tolerance over all morph
# targets for this optimization to be performed.
#
# The world plugin must be attached before using this function. The include
# file rtworld.h and the library file rtworld.lib are also required.
#
# \param atomic  Pointer to the atomic.
# \param dist  A RwReal value equal to the tolerance.
#
# \return Returns a pointer to the atomic if successful or
# NULL if there is an error.
#
# \see RtClumpOptimize
# \see RpWorldPluginAttach
#
RpAtomic *
def RtAtomicOptimize(atomic, dist):
    RWAPIFUNCTION(RWSTRING("RtAtomicOptimize"))
    RWASSERT(atomic)
    RWASSERTISTYPE(atomic, rpATOMIC)

    if atomic:
        geometry: "RpGeometry" = None

        geometry = RpAtomicGetGeometry(atomic)
        if geometry:
            RWASSERTISTYPE(geometry, rpGEOMETRY)
            RtGeometryOptimize(geometry, dist)

        RWRETURN(atomic)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

#
# OptimizeOptimizeAtomic
#
# On entry   : Atomic
# : User data pointer (not used)
# On exit    : Atomic on success

static RpAtomic *
def OptimizeOptimizeAtomic(atomic, pData):
    dist: "RwReal" = None

    RWFUNCTION(RWSTRING("OptimizeOptimizeAtomic"))
    RWASSERT(atomic)
    RWASSERT(pData)
    RWASSERTISTYPE(atomic, rpATOMIC)

    dist = *pData
    RWRETURN(RtAtomicOptimize(atomic, dist))

#
# \ingroup rtworld
# \ref RtClumpOptimize is used to optimize the specified clump for
# rendering by eliminating duplicated materials in geometry referenced by
# each atomic constituting the clump. It also searches the geometry for
# vertices that are within the given distance of each other and replaces
# them with a single vertex. Their normals must also be within the given
# tolerance for the replacement to occur. This function may be used to
# eliminate vertices from the geometry that are considered coincident within
# the specified tolerance.
#
# Note that only vertices that have the same pre-light color and texture
# coordinates can be replaced with a single vertex. Also, if there is more
# than one morph target within the geometry, the position and normal of a
# specific vertex must be within the specified tolerance over all morph
# targets for this optimization to be performed.
#
# The world plugin must be attached before using this function. The include
# file rtworld.h and the library file rtworld.lib are also required.
#
# \param clump  Pointer to the clump.
# \param dist  A RwReal value equal to the tolerance.
#
# \return Returns pointer to the clump if successful or
# NULL if there is an error.
#
# \see RtAtomicOptimize
# \see RpWorldPluginAttach
#
RpClump *
def RtClumpOptimize(clump, dist):
    RWAPIFUNCTION(RWSTRING("RtClumpOptimize"))
    RWASSERT(clump)
    RWASSERTISTYPE(clump, rpCLUMP)

    if clump:
        clumpRet: "RpClump" = None

        clumpRet = RpClumpForAllAtomics(clump, OptimizeOptimizeAtomic, dist)
        RWRETURN(clumpRet)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

#
# OptimizeVertexInfoCreate
#
# On entry   : geometry
# On exit    : rwVertexInfo

static rwVertexInfo *
def OptimizeVertexInfoCreate(geometry):
    RWFUNCTION(RWSTRING("OptimizeVertexInfoCreate"))

    if geometry:
        rwVertexInfo *vi, *vertInfo
        vertNormList: "rwVertexNorm" = None
        numMorphTargets: "RwInt32" = None
        frameNum: "RwInt32" = None
        RwInt32 vertNum, numVertices
        prelights: "RwRGBA" = None
        texCoords: "RwTexCoords" = None

        numVertices = RpGeometryGetNumVertices(geometry)
        vi = RwMalloc(len(rwVertexInfo) * numVertices, rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not vi:
            RWRETURN(None)

        numMorphTargets = RpGeometryGetNumMorphTargets(geometry)
        vertNormList = RwMalloc(len(rwVertexNorm) * numVertices * numMorphTargets, rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not vertNormList:
            RwFree(vi)
            RWRETURN(None)

        # set up the vertNorm list pointers
        vertInfo = vi
        for vertNum in range(0, numVertices):
            vertInfo[vertNum].vertNormList = vertNormList
            vertNormList += numMorphTargets

        # get the vertex and normals from each key frame
        for frameNum in range(0, numMorphTargets):
            vertNum: "RwInt32" = None
            morphTarget: "RpMorphTarget" = None
            vertices: "RwV3d" = None
            normals: "RwV3d" = None

            morphTarget = RpGeometryGetMorphTarget(geometry, frameNum)
            vertices = RpMorphTargetGetVertices(morphTarget)
            normals = RpMorphTargetGetVertexNormals(morphTarget)

            for vertNum in range(0, numVertices):
                vertInfo[vertNum].vertNormList[frameNum].vertex = vertices[vertNum]
                if normals:
                    vertInfo[vertNum].vertNormList[frameNum].normal = normals[vertNum]
                else:
                    vertInfo[vertNum].vertNormList[frameNum].normal = None

        # get the colour, prelight, & texture information
        prelights = RpGeometryGetPreLightColors(geometry)
        texCoords = RpGeometryGetVertexTexCoords(geometry, rwTEXTURECOORDINATEINDEX0)
        vertInfo = vi
        for vertNum in range(0, numVertices):
            vertInfo.sameAs = None

            vertInfo.index = -1

            # prelights
            if prelights:
                vertInfo.prelight = prelights[vertNum]
            else:
                vertInfo.prelight = None

            # texCoords
            if texCoords:
                vertInfo.texCoord = texCoords[vertNum]
            else:
                vertInfo.texCoord = None

            vertInfo += 1

        RWRETURN(vi)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

#
# OptimizeVertexInfoDestroy
#
# On entry   : rwVertexInfo
# On exit    : TRUE on success

RwBool: "static" = None
def OptimizeVertexInfoDestroy(vi):
    RWFUNCTION(RWSTRING("OptimizeVertexInfoDestroy"))
    RWASSERT(vi)

    if vi:
        if vi.vertNormList:
            RwFree(vi.vertNormList)
            vi.vertNormList = None

        RwFree(vi)
        RWRETURN(True)

    RWERROR((E_RW_NULLP))
    RWRETURN(False)

#
# _rtVertexInfoSort
#
# On entry   : rwVertexInfo A, rwVertexInfo B
# On exit    : -1 less,0 same +1 larger
#

__RWCDECL: "int" = None
_rtVertexInfoSort(const void *pA, const void *pB)
    RwV3d *vertA, *vertB
    RwReal a, b
    vpA = (*(const rwVertexInfo * const *) pA)
    vpB = (*(const rwVertexInfo * const *) pB)

    RWFUNCTION(RWSTRING("_rtVertexInfoSort"))
    RWASSERT(vpA)
    RWASSERT(vpB)

    vertA = vpA.vertNormList.vertex
    vertB = vpB.vertNormList.vertex

    a = GETCOORD(*vertA, GPlane)
    b = GETCOORD(*vertB, GPlane)

    if a == b:
        RWRETURN(0)
    elif a > b:
        RWRETURN(1)
    else:
        RWRETURN(-1)

#
# OptimizeVertexInfoCompare
#
# On entry   : rwVertexInfo A, rwVertexInfo B, num key frames,
# distance in x, y, & z between vertices and normals to merge
# On exit    : TRUE if equal

RwBool: "static" = None
def OptimizeVertexInfoCompare(viA, viB, numMorphTargets, dist):
    frameNum: "RwInt32" = None

    RWFUNCTION(RWSTRING("OptimizeVertexInfoCompare"))
    RWASSERT(viA)
    RWASSERT(viB)

    # compare the vertices in each of the remaining morph targets
    if numMorphTargets > 1:
        RwV3d *vertA, *vertB

        for frameNum in range(1, numMorphTargets):
            vertA = viA.vertNormList[frameNum].vertex
            vertB = viB.vertNormList[frameNum].vertex

            if (RwRealAbs((vertA.x) - (vertB.x)) > dist) or (RwRealAbs((vertA.y) - (vertB.y)) > dist) or (RwRealAbs((vertA.z) - (vertB.z)) > dist):
                RWRETURN(False)

    # compare normals
    for frameNum in range(0, numMorphTargets):
        RwV3d *normA, *normB

        normA = viA.vertNormList[frameNum].normal
        normB = viB.vertNormList[frameNum].normal

        if normA and normB:
            if (RwRealAbs((normA.x) - (normB.x)) > dist) or (RwRealAbs((normA.y) - (normB.y)) > dist) or (RwRealAbs((normA.z) - (normB.z)) > dist):
                RWRETURN(False)

    # compare prelight
    if (viA.prelight) and (viB.prelight):
        if (viA.prelight.red != viB.prelight.red) or (viA.prelight.green != viB.prelight.green) or (viA.prelight.blue != viB.prelight.blue) or (viA.prelight.alpha != viB.prelight.alpha):
            RWRETURN(False)

    # compare texture coordinates
    if (viA.texCoord) and (viB.texCoord):
        if (viA.texCoord.u != viB.texCoord.u) or (viA.texCoord.v != viB.texCoord.v):
            RWRETURN(False)

    RWRETURN(True)

#
# OptimizeVertexInfoChain
#
# On entry   : rwVertexInfo A, rwVertexInfo B
# On exit    :

void: "static" = None
def OptimizeVertexInfoChain(viA, viB):
    RWFUNCTION(RWSTRING("OptimizeVertexInfoChain"))
    RWASSERT(viA)
    RWASSERT(viB)

    while viA.sameAs:
        viA = viA.sameAs

    while viB.sameAs:
        viB = viB.sameAs

    if viA != viB:
        if viA < viB:
            viB.sameAs = viA
        else:
            viA.sameAs = viB

    RWRETURNVOID()

#
# OptimizeVertexInfoSortArray
#
# On entry   : rwVertexInfo A, number of vertices, number of faces,
# distance in x, y, & z between vertices and normals to merge
# On exit    : TRUE on success

RwBool: "static" = None
def OptimizeVertexInfoSortArray(vi, numVertices, numFrames, dist):
    RWFUNCTION(RWSTRING("OptimizeVertexInfoSortArray"))
    RWASSERT(vi)

    if vi:
        vertInfoSort: "rwVertexInfo" = None
        i: "RwInt32" = None
        RwInt32 xCur, xPrev

        # used to sort the vertInfo array
        vertInfoSort = RwMalloc(len(rwVertexInfo *) * numVertices, rwID_TLWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)
        if not vertInfoSort:
            RWRETURN(False)

        # setup the initail values
        for i in range(0, numVertices):
            vertInfoSort[i] = vi[i]

        # we now have all of the vertices -> lets sort them
        GPlane = rwXPLANE
        qsort(vertInfoSort, numVertices, len(rwVertexInfo *), _rtVertexInfoSort)

        xCur = xPrev = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            RwInt32 yCur, yPrev

            while (xCur < numVertices) and (vertInfoSort[xCur].vertNormList.vertex.x <= vertInfoSort[xPrev].vertNormList.vertex.x + dist):
                xCur += 1

            GPlane = rwYPLANE
            qsort(vertInfoSort[xPrev], xCur - xPrev, len(rwVertexInfo *), _rtVertexInfoSort)

            yCur = xPrev
            yPrev = xPrev

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                zCur: "RwInt32" = None
                zPrev: "RwInt32" = None

                while (yCur < xCur) and (vertInfoSort[yCur].vertNormList.vertex.y <= vertInfoSort[yPrev].vertNormList.vertex.y + dist):
                    yCur += 1

                GPlane = rwZPLANE
                qsort(vertInfoSort[yPrev], yCur - yPrev, len(rwVertexInfo *), _rtVertexInfoSort)

                zCur = yPrev
                zPrev = yPrev

                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    RwInt32 indA, indB
                    rwVertexInfo *viA, *viB

                    while (zCur < yCur) and (vertInfoSort[zCur].vertNormList.vertex. z <= vertInfoSort[zPrev].vertNormList.vertex. z + dist):
                        zCur += 1

                    # Between nZPrev and nZCur-1 we have all of the vertices
                    # at the same position
                    # Compare each vertex in this interval with every other vertex
                    # The interval will normally be small, so this
                    # isn't as ineffiecient as it at fisrt seems
                    for indA in range(zPrev, zCur - 1):
                        viA = vertInfoSort[indA]

                        for indB in range(indA, zCur):
                            viB = vertInfoSort[indB]

                            if OptimizeVertexInfoCompare (viA, viB, numFrames, dist):
                                OptimizeVertexInfoChain(viA, viB)

                    # Onto the next
                    zPrev = zCur
                while zCur < yCur:

                    yPrev = yCur
            while yCur < xCur:

                xPrev = xCur
        while xCur < numVertices:

            # No longer need the mapping array
            RwFree(vertInfoSort)

        RWRETURN(True)

    RWERROR((E_RW_NULLP))
    RWRETURN(False)

#
# OptimizeVertexInfoCalcUniqueVertices
#
# On entry   : rwVertexInfo A, number of vertices
# On exit    : number of unique vertices

RwInt32: "static" = None
def OptimizeVertexInfoCalcUniqueVertices(vi, numVertices):
    RWFUNCTION(RWSTRING("OptimizeVertexInfoCalcUniqueVertices"))
    RWASSERT(vi)

    if vi:
        RwInt32 i, numUniqueVertices

        # find out how many new vertices we have
        numUniqueVertices = 0
        for i in range(0, numVertices):
            if vi.sameAs == None:
                vi.index = numUniqueVertices
                numUniqueVertices += 1

            vi += 1

        RWRETURN(numUniqueVertices)

    RWERROR((E_RW_NULLP))
    RWRETURN(False)

#
# OptimizeUniqueVerticesDestroy
#
# On entry   : rwVertexInfo A
# On exit    : TRUE on success

RwBool: "static" = None
def OptimizeUniqueVerticesDestroy(uv):
    RWFUNCTION(RWSTRING("OptimizeUniqueVerticesDestroy"))
    RWASSERT(uv)

    if uv:
        frameNum: "RwInt32" = None

        if uv.vertNormList:
            for frameNum in range(0, uv.numFrames):
                if uv.vertNormList.vertex:
                    RwFree(uv.vertNormList.vertex)
                    uv.vertNormList.vertex = None

            RwFree(uv.vertNormList)
            uv.vertNormList = None

        if uv.prelights:
            RwFree(uv.prelights)
            uv.prelights = None

        if uv.texCoords:
            RwFree(uv.texCoords)
            uv.texCoords = None

        RwFree(uv)

        RWRETURN(True)

    RWERROR((E_RW_NULLP))
    RWRETURN(False)

#
# OptimizeUniqueVerticesCreate
#
# On entry   : rwVertexInfo A, number of vertices, number of morph targets
# On exit    : rwUniqueVertices

static rwUniqueVertices *
def OptimizeUniqueVerticesCreate(vi, numVertices, numFrames):
    RWFUNCTION(RWSTRING("OptimizeUniqueVerticesCreate"))
    RWASSERT(vi)

    if vi:
        frameNum: "RwInt32" = None
        numUniqueVertices: "RwInt32" = None
        uv: "rwUniqueVertices" = None

        # rwUniqueVertices structure
        uv = RwMalloc(len(rwUniqueVertices), rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not uv:
            RWRETURN(None)

        # verNormList
        uv.vertNormList = RwMalloc(len(rwVertexNorm) * numFrames, rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not uv.vertNormList:
            OptimizeUniqueVerticesDestroy(uv)

            RWRETURN(None)

        numUniqueVertices = OptimizeVertexInfoCalcUniqueVertices(vi, numVertices)

        # vertices & normals for each morph target
        for frameNum in range(0, numFrames):
            vertices: "RwV3d" = None

            # add the vertices
            vertices = RwMalloc(len(RwV3d) * numUniqueVertices, rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
            if not vertices:
                OptimizeUniqueVerticesDestroy(uv)

                RWRETURN(None)

            # add optional normals
            if vi.vertNormList[frameNum].normal:
                normals: "RwV3d" = None

                vertices = RwRealloc(vertices, len(RwV3d) * (numUniqueVertices << 1), rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
                if not vertices:
                    OptimizeUniqueVerticesDestroy(uv)

                    RWRETURN(None)
                normals = vertices + numUniqueVertices
                uv.vertNormList[frameNum].normal = normals

            uv.vertNormList[frameNum].vertex = vertices

        uv.numVertices = numUniqueVertices
        uv.numFrames = numFrames

        # prelights
        if vi.prelight:
            uv.prelights = (RwMalloc(len(RwRGBA) * numUniqueVertices, rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT))
            if not uv.prelights:
                OptimizeUniqueVerticesDestroy(uv)

                RWRETURN(None)
        else:
            uv.prelights = None

        # texture coords
        if vi.texCoord:
            uv.texCoords = RwMalloc(len(RwTexCoords) * numUniqueVertices, rwID_TLWORLDPLUGIN | rwMEMHINTDUR_EVENT)
            if not uv.texCoords:
                OptimizeUniqueVerticesDestroy(uv)
                RWRETURN(None)
        else:
            uv.texCoords = None

        # now initialize the values
        if True:  # scoped block (python does not have those, so here is an if)
            RwInt32 i, currentVert
            vertInfo: "rwVertexInfo" = None

            # set up the vertices & normals
            vertInfo = vi
            for frameNum in range(0, numFrames):
                uniqueVertNorms: "rwVertexNorm" = None

                vertInfo = vi
                currentVert = 0
                uniqueVertNorms = uv.vertNormList[frameNum]
                for i in range(0, numVertices):
                    # unique so create a new vertex
                    if vertInfo.sameAs == None:
                        if vertInfo.vertNormList[frameNum].vertex:
                            uniqueVertNorms.vertex[currentVert] =
                            *vertInfo.vertNormList[frameNum].vertex

                        if vertInfo.vertNormList[frameNum].normal:
                            uniqueVertNorms.normal[currentVert] =
                            *vertInfo.vertNormList[frameNum].normal

                        currentVert += 1

                    vertInfo += 1

            # setup any prelights, and texture coordinates
            vertInfo = vi
            currentVert = 0
            for i in range(0, numVertices):
                # unique so create a new vertex
                if vertInfo.sameAs == None:
                    if uv.prelights:
                        uv.prelights[currentVert] = *vertInfo.prelight

                    if uv.texCoords:
                        uv.texCoords[currentVert] = *vertInfo.texCoord

                    currentVert += 1

                vertInfo += 1

        RWRETURN(uv)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

#
# OptimizeGeometrySetUniqueVertices
#
# On entry   : geometry, rwUniqueVertices, numUniqueVertices
# On exit    : TRUE on success

RwBool: "static" = None
def OptimizeGeometrySetUniqueVertices(geometry, uv, numUniqueVertices):
    RWFUNCTION(RWSTRING("OptimizeGeometrySetUniqueVertices"))
    RWASSERT(geometry)
    RWASSERT(uv)
    if geometry and uv:
        if RpGeometryLock (geometry, rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS | rpGEOMETRYLOCKTEXCOORDS):
            RwInt32 numFrames, frameNum

            geometry.numVertices = numUniqueVertices
            # set the vertices & normals for each frame
            numFrames = RpGeometryGetNumMorphTargets(geometry)
            for frameNum in range(0, numFrames):
                morphTarget: "RpMorphTarget" = None

                morphTarget = RpGeometryGetMorphTarget(geometry, frameNum)

                memcpy(morphTarget.verts, uv.vertNormList[frameNum].vertex, len(RwV3d)*numUniqueVertices)
                if morphTarget.normals:
                    memcpy(morphTarget.normals, uv.vertNormList[frameNum].normal, len(RwV3d)*numUniqueVertices)

            # set any prelights, texture coordinates
            if uv.prelights:
                memcpy(geometry.preLitLum, uv.prelights, len(RwRGBA)*numUniqueVertices)

            if uv.texCoords:
                memcpy(geometry.texCoords[0], uv.texCoords, len(RwTexCoords)*numUniqueVertices)

            RpGeometryUnlock(geometry)
            RWRETURN(True)

        # couldn't lock the geometry
        RWRETURN(False)

    RWERROR((E_RW_NULLP))
    RWRETURN(False)

#
# OptimizeGeometryReMappFaces
#
# On entry   : geometry, rwUniqueVertices
# On exit    : RpGeometry on success

static RpGeometry *
def OptimizeGeometryReMapFaces(geometry, vi):
    RWFUNCTION(RWSTRING("OptimizeGeometryReMapFaces"))
    RWASSERT(geometry)
    RWASSERT(vi)
    if geometry and vi:
        if RpGeometryLock(geometry, rpGEOMETRYLOCKPOLYGONS):
            RwInt32 i, numTriangles
            numNewTriangles = 0
            RpTriangle *triangles, *src, *dst

            numTriangles = RpGeometryGetNumTriangles(geometry)
            triangles = RpGeometryGetTriangles(geometry)
            src = dst = triangles
            for i in range(0, numTriangles):
                j: "RwInt32" = None
                vert = [None] * 3  # was RwUInt16[3]

                RpGeometryTriangleGetVertexIndices(geometry, src, vert[0], vert[1], vert[2])
                for j in range(0, 3):
                    vertInfo: "rwVertexInfo" = None

                    vertInfo = vi[vert[j]]
                    while vertInfo.sameAs:
                        vertInfo = vertInfo.sameAs

                    vert[j] = vertInfo.index

                if (vert[0] != vert[1]) and (vert[1] != vert[2]) and (vert[0] != vert[2]):
                    RpGeometryTriangleSetVertexIndices(geometry, dst, vert[0], vert[1], vert[2])
                    numNewTriangles += 1
                    dst += 1
                # tis the triangle of Satan, renounce it now
                src += 1

            # reset the number of triangles
            geometry.numTriangles = numNewTriangles

            RpGeometryUnlock(geometry)
            RWRETURN(geometry)

        # couldn't lock the geometry
        RWRETURN(False)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

#
# OptimizeGeometryOptimize
#
# On entry   : geometry, distance in x, y, & z between vertices and normals to merge
# On exit    : RpGeometry on success

static RpGeometry *
def OptimizeGeometryOptimize(geometry, dist):
    RWFUNCTION(RWSTRING("OptimizeGeometryOptimize"))
    if geometry:
        RwInt32 numVertices, numUniqueVertices
        numFrames: "RwInt32" = None
        vertInfo: "rwVertexInfo" = None
        uv: "rwUniqueVertices" = None

        vertInfo = OptimizeVertexInfoCreate(geometry)
        if not vertInfo:
            RWRETURN(None)

        numVertices = RpGeometryGetNumVertices(geometry)
        numFrames = RpGeometryGetNumMorphTargets(geometry)
        if not OptimizeVertexInfoSortArray(vertInfo, numVertices, numFrames, dist):
            OptimizeVertexInfoDestroy(vertInfo)
            RWRETURN(None)

        numUniqueVertices = OptimizeVertexInfoCalcUniqueVertices(vertInfo, numVertices)
        uv = OptimizeUniqueVerticesCreate(vertInfo, numVertices, numFrames)
        if not uv:
            OptimizeVertexInfoDestroy(vertInfo)
            RWRETURN(None)

        OptimizeGeometrySetUniqueVertices(geometry, uv, numUniqueVertices)
        OptimizeGeometryReMapFaces(geometry, vertInfo)
        OptimizeUniqueVerticesDestroy(uv)
        OptimizeVertexInfoDestroy(vertInfo)
        RWRETURN(geometry)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

#
# \ref _rtGeometryOptimize is used to optimize the specified geometry
# for rendering by eliminating duplicated materials. It also searches the
# specified geometry for vertices that are within the given distance of
# each other and replaces them with a single vertex. Their normals must
# also be within the given tolerance for the replacement to occur. This
# function may be used to eliminate vertices from the geometry that are
# considered coincident within the specified tolerance.
#
# Note that only vertices that have the same pre-light color and texture
# coordinates can be replaced with a single vertex. Also, if there is more
# than one morph target within the geometry, the position and normal of a
# specific vertex must be within the specified tolerance over all morph
# targets for this optimization to be performed.
#
# The world plugin must be attached before using this function. The include
# file rtworld.h and the library file rtworld.lib are also required.
#
# \param geometry  Pointer to the geometry.
# \param dist  A RwReal value equal to the tolerance.
#
# \return Returns pointer to the geometry if successful or
# NULL if there is an error.
#
# \see RtClumpOptimize
# \see RtAtomicOptimize
# \see RpWorldPluginAttach
RpGeometry *
_rtGeometryOptimize(RpGeometry * geometry, RwReal dist)
    RWFUNCTION(RWSTRING("_rtGeometryOptimize"))
    RWASSERT(geometry)
    if geometry:
        meshHeader: "RpMeshHeader" = None

        RWASSERTISTYPE(geometry, rpGEOMETRY)
        # first remove duplicate vertices and degenerate triangles
        if not OptimizeGeometryOptimize(geometry, dist):
            RWRETURN(None)

        # Find materials which are the same, and combine them

        # First build a list of materials that exist in the geometry
        meshHeader = geometry.mesh
        if meshHeader:
            numMaterials = meshHeader.numMeshes
            geometryFlags: "RwUInt32" = None

            if numMaterials < 2:
                # Can't optimize with less than 2 materials
                RWRETURN(geometry)

            geometryFlags = RpGeometryGetFlags(geometry)
            # Now we can start finding duplicate materials
            # and removing them
            if RpGeometryLock(geometry, rpGEOMETRYLOCKPOLYGONS):
                # Do material compares up the list
                matA = 0

                while matA < (numMaterials - 1):
                    matB = matA + 1

                    while matB < numMaterials:
                        if OptimizeGeometryAreMaterialsSame (rpMaterialListGetMaterial(geometry.matList, matA), rpMaterialListGetMaterial(geometry.matList, matB), geometryFlags):
                            # Materials are the same, so replace B with A and remove B
                            OptimizeGeometryReplaceMaterial(geometry, matB, matA)

                        matB += 1
                    matA += 1

                # Unlock and return
                RpGeometryUnlock(geometry)
                RWRETURN(geometry)

            # Can't optimize because we have a lock failure
            RWRETURN(None)

        # Can't optimize because it seems to be locked
        RWRETURN(None)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)
