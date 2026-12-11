# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtvcat/rtvcat.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtvcat/rtvcat.cpp` (440 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \defgroup rtvcat RtVCAT
# \ingroup meshes
#
# Vertex Cache Aware Tristripping Toolkit for RenderWare.

#
# \ingroup rtvcat
# \page rtvcatoverview RtVCAT Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rtvcat.h
# \li \b Libraries: rwcore, rpworld.h, rtvcat
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach
#
# \subsection vcatoverview Overview
# The RtVCAT (Vertex Cache Aware Tristripper) toolkit provides a
# custom tristripping callback for
# generating tristrips that respect a vertex cache of a given size.
# By generating tristrips that re-use vertices which are already
# in the post transform and light cache as much as possible, large
# rendering performance increases can be gained
# (as much as 200% in some cases!) over models stripped with
# other RenderWare tristrippers which were designed for platforms
# such as PlayStation 2 which do not have a post transform and light cache.
# However, this comes at the cost of additional degenerate triangles
# so RtVCAT is not the best tristripper to choose for those platforms.
#
# For a detailed explanation see the XDK whitepaper "Xbox Vertex Performance.doc".
#
# Currently, RtVCAT is hardcoded to optimize for the Xbox and
# GeForce 3 post transform and light cache size.
#
# RtVCAT is activated in the RenderWare exporters by selecting the
# "Cache Aware (Xbox and GeForce 3)" tristrip method option.
#
# RtVCAT is implemented with xbStrip, Microsoft's
# tristripping code available on the Xbox XDK.
#
# Copyright Criterion Software Limited

#
#
# File :     rtvcat.cpp
#
# Abstract : Generates vertex cache aware tristrips
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpworld import *  # noqa: F403 (it is fine)

# #ifndef SKY2_DRVMODEL_H  (preprocessor? i barely know her)

from xbstrip import *  # noqa: F403 (it is fine)

from rtvcat import *  # noqa: F403 (it is fine)

#
# Defines

# #if (defined(_WINDOWS))
__RWCDECL = __cdecl
# #endif /* (defined(_WINDOWS)) */

# #if (!defined(__RWCDECL))
__RWCDECL = /* No op */
# #endif /* (!defined(__RWCDECL)) */

RasterHasAlpha = lambda _type: None
( ((_type) == rwRASTERFORMAT1555) or \ ((_type) == rwRASTERFORMAT4444) or \ ((_type) == rwRASTERFORMAT8888) )


#
# Local Types

rpMesh16 = struct rpMesh16
@dataclass  # was a struct
class rpMesh16:
    self.indices: "RwUInt16" = None
    self.numIndices: "RwUInt32" = None
    self.material: "RpMaterial" = None

PrimitiveGroup = struct PrimitiveGroup
@dataclass  # was a struct
class PrimitiveGroup:
    self.dwNumIndices: "RwUInt32" = None  # Number of output indices
    self.pStripIndices: "RwUInt16" = None  # Output indices


#
# Local (static) Functions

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
# \ingroup rtvcat
# \ref RpBuildMeshGenerateCacheAwareTriStrip generates a vertex cache aware
# triangle strip.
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
# \see RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip
#
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    RpMeshHeader *
def RpBuildMeshGenerateCacheAwareTriStrip(buildMesh, data):
    result: "RpMeshHeader" = None
    triPointers: "RpBuildMeshTriangle" = None
    i: "RwUInt32" = None
    numMeshes: "RwUInt16" = None
    meshSize: "RwUInt32" = None
    stripMeshInds: "RxVertexIndex" = None

    RWAPIFUNCTION(RWSTRING("RpBuildMeshGenerateCacheAwareTriStrip"))
    RWASSERT(buildMesh)

    triPointers = RwMalloc(buildMesh.numTriangles * len(RpBuildMeshTriangle *), rwID_VCATPLUGIN | rwMEMHINTDUR_FUNCTION)
    if not triPointers:
        RWRETURN(None)

    # Fill in pointers so that we can sort
    for i in range(0, buildMesh.numTriangles):
        triPointers[i] = &(buildMesh.meshTriangles[i])

    # Now sort them
    qsort(triPointers, buildMesh.numTriangles, len(RpBuildMeshTriangle *), SortPolygons)

    # Figure out how many meshes there are
    numMeshes = 1
    if buildMesh.numTriangles >= 2:
        lastMat = triPointers[0].material

        for i in range(1, buildMesh.numTriangles):
            if triPointers[i].material != lastMat:
                # We found another material
                lastMat = triPointers[i].material
                numMeshes += 1


    # Allocate an mesh array
    inMeshIndices = RwMalloc(buildMesh.numTriangles * 3 * len(RwUInt16), rwID_VCATPLUGIN | rwMEMHINTDUR_FUNCTION)
    inMeshes = RwMalloc(numMeshes * len(rpMesh16), rwID_VCATPLUGIN | rwMEMHINTDUR_FUNCTION)

    tempMesh = inMeshes
    index = 0

    lastMat = triPointers[0].material

    tempMesh.indices = inMeshIndices
    tempMesh.numIndices = 0
    tempMesh.material = triPointers[0].material

    for i in range(0, buildMesh.numTriangles):
        if triPointers[i].material != lastMat:
            tempMesh += 1

            # We found another material so store off mesh information
            tempMesh.indices = inMeshIndices + index
            tempMesh.numIndices = 0
            tempMesh.material = triPointers[i].material

            lastMat = triPointers[i].material

        inMeshIndices[index += 1] = triPointers[i].vertIndex[0]
        inMeshIndices[index += 1] = triPointers[i].vertIndex[1]
        inMeshIndices[index += 1] = triPointers[i].vertIndex[2]

        tempMesh.numIndices += 3

    # Don't need these any more
    RwFree(triPointers)
    triPointers = None

    primGroups = RwMalloc(numMeshes * len(PrimitiveGroup), rwID_VCATPLUGIN | rwMEMHINTDUR_FUNCTION)
    if data == 0:
        for i in range(0, numMeshes):
            Stripify(inMeshes[i].numIndices / 3, inMeshes[i].indices, &(primGroups[i].dwNumIndices), &(primGroups[i].pStripIndices), OPTIMIZE_FOR_CACHE | OUTPUT_TRISTRIP)
    else:
        for i in range(0, numMeshes):
            Stripify(inMeshes[i].numIndices / 3, inMeshes[i].indices, &(primGroups[i].dwNumIndices), &(primGroups[i].pStripIndices), OPTIMIZE_FOR_CACHE | OUTPUT_TRILIST)

    # Work out how big the mesh header needs to be
    numOutIndices = 0
    for i in range(0, numMeshes):
        numOutIndices += primGroups[i].dwNumIndices

    # Allocate the meshes
    meshSize = len(RpMeshHeader) +
    len(RpMesh) * numMeshes +
    len(RxVertexIndex) * numOutIndices

    # Should really use PMESHGLOBAL(nextSerialNum)
    nextSerialNum = 0

    result = _rpMeshHeaderCreate(meshSize)
    if data == 0:
        result.flags = rpMESHHEADERTRISTRIP
    else:
        result.flags = 0

    result.numMeshes = numMeshes
    result.serialNum = nextSerialNum
    result.firstMeshOffset = 0
    result.totalIndicesInMesh = numOutIndices
    nextSerialNum += 1

    # Fill in destination meshes
    outMesh: "RpMesh" = None
    outMesh = (result + 1)
    stripMeshInds = (outMesh + numMeshes)
    for i in range(0, numMeshes):
        j: "RwUInt32" = None

        # Add in the next mesh
        outMesh.indices = stripMeshInds
        outMesh.numIndices = primGroups[i].dwNumIndices
        outMesh.material = inMeshes[i].material

        # And the indices
        for j in range(0, primGroups[i].dwNumIndices):
            *stripMeshInds += 1 = primGroups[i].pStripIndices[j]

        # Skip to next
        outMesh += 1

    # Blow away our NvTriStrip resources
    for i in range(0, numMeshes):
        del primGroups[i].pStripIndices

    RwFree(primGroups)
    primGroups = None

    RwFree(inMeshIndices)
    inMeshIndices = None

    RwFree(inMeshes)
    inMeshes = None

    RWRETURN(result)

# #endif
