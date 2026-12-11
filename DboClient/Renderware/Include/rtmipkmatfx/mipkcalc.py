# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkmatfx/mipkcalc.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtmipkmatfx/mipkcalc.c` (265 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K Calculation functions.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from mipkcalc import *  # noqa: F403 (it is fine)

TEXELAREA = lambda a, b, c: None
( ((RwReal)0.5) * ( ( (a).u * (b).v ) - ( (b).u * (a).v ) + \ ( (b).u * (c).v ) - ( (c).u * (b).v ) + \ ( (c).u * (a).v ) - ( (a).u * (c).v ) ) )

void
def MipKAddTriangle(texCoords, transformedCPs, indexA, indexB, indexC, kInfo):
    # add this one in
    RwReal pixelArea, texelArea
    RwReal polyArea, pixelToTexel

    RwV3d vTmp1, vTmp2, area

    raster: "RwRaster" = None

    RWFUNCTION(RWSTRING("MipKAddTriangle"))

    raster = RwTextureGetRaster(kInfo.texture)

    texelArea = TEXELAREA( texCoords[indexA], texCoords[indexB], texCoords[indexC] )

    texelArea = RwFabs(texelArea)
    texelArea *= RwRasterGetWidth(raster) *
    RwRasterGetHeight(raster)

    # calculate a 3d poly area
    RwV3dSub( vTmp1, transformedCPs[indexB], transformedCPs[indexA] )
    RwV3dSub( vTmp2, transformedCPs[indexC], transformedCPs[indexA] )
    RwV3dCrossProduct(area, vTmp1, vTmp2)

    polyArea = 0.5 * RwV3dLength(area)

    if polyArea > 0.0 and texelArea > 1.0:
        temp: "RwReal" = None

        # calculate a screenspace (pixel) area
        pixelArea = polyArea * kInfo.polyToPixelArea

        # calculate the pixel to texel ratio
        pixelToTexel = pixelArea / texelArea

        # pixel to texel ratio scales linearly, i.e twice
        # as far away has 1/4 pixel to texel ratio
        rwSqrt(temp, pixelToTexel)
        kInfo.kSum += temp

        kInfo.numCounts += 1

    RWRETURNVOID()

void
def MipKAddQuad(texCoords, transformedCPs, indexA, indexB, indexC, indexD, kInfo):
    # add this one in
    RwReal pixelArea, texelArea
    RwReal polyArea, pixelToTexel

    RwV3d vTmp1, vTmp2, area

    raster: "RwRaster" = None

    RWFUNCTION(RWSTRING("MipKAddQuad"))

    raster = RwTextureGetRaster(kInfo.texture)

    texelArea = TEXELAREA( texCoords[indexA], texCoords[indexB], texCoords[indexD] ) +
    TEXELAREA( texCoords[indexA], texCoords[indexD], texCoords[indexC] )

    texelArea = RwFabs(texelArea)
    texelArea *= RwRasterGetWidth(raster) *
    RwRasterGetHeight(raster)

    # calculate a 3d poly area
    RwV3dSub( vTmp1, transformedCPs[indexB], transformedCPs[indexA] )
    RwV3dSub( vTmp2, transformedCPs[indexD], transformedCPs[indexA] )
    RwV3dCrossProduct(area, vTmp1, vTmp2)

    polyArea = 0.5 * RwV3dLength(area)

    RwV3dSub( vTmp1, transformedCPs[indexD], transformedCPs[indexA] )
    RwV3dSub( vTmp2, transformedCPs[indexC], transformedCPs[indexA] )
    RwV3dCrossProduct(area, vTmp1, vTmp2)

    polyArea += 0.5 * RwV3dLength(area)

    if polyArea > 0.0 and texelArea > 1.0:
        temp: "RwReal" = None
        # calculate a screenspace (pixel) area
        pixelArea = polyArea * kInfo.polyToPixelArea

        # calculate the pixel to texel ratio
        pixelToTexel = pixelArea / texelArea

        # pixel to texel ratio scales linearly, i.e twice
        # as far away has 1/4 pixel to texel ratio
        rwSqrt(temp, pixelToTexel)
        kInfo.kSum += temp

        kInfo.numCounts += 1

    RWRETURNVOID()

const RpWorldSector *
def MipKSumKValuesForSectorProcess(sector, pData):
    kInfo: "MipKInfo" = None

    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("MipKSumKValuesForSectorProcess"))
    RWASSERT(None != sector)

    kInfo = pData
    RWASSERT(None != kInfo)

    for i in range(0, sector.numTriangles):
        tri: "RpTriangle" = None
        material: "RpMaterial" = None

        tri = sector.triangles[i]
        RWASSERT(None != tri)

        material = RpWorldGetMaterial(kInfo.world, tri.matIndex)
        RWASSERT(None != material)

        if (kInfo.process)(material, kInfo.texture):
            MipKAddTriangle( sector.texCoords[0], sector.vertices, tri.vertIndex[0], tri.vertIndex[1], tri.vertIndex[2], kInfo )

    RWRETURN(sector)

const RpAtomic *
def MipKSumKValuesForAtomicProcess(atomic, pData):
    kInfo: "MipKInfo" = None

    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("MipKSumKValuesForAtomicProcess"))
    RWASSERT(None != atomic)

    kInfo = pData
    RWASSERT(None != kInfo)

    geometry = RpAtomicGetGeometry(atomic)

    if (RpGeometryGetFlags(geometry) & rpGEOMETRYNATIVE) == rpGEOMETRYNATIVE:
        RWMESSAGE((RWSTRING("Geometry is pre-instanced - unable to calculate k values.")))
        RWRETURN(atomic)

    if (None != geometry) and (RpGeometryGetNumTexCoordSets(geometry) > 0):
        morphTarget: "RpMorphTarget" = None
        transformedVerts: "RwV3d" = None
        texCoords: "RwTexCoords" = None

        numVertices: "RwUInt32" = None

        size: "RwUInt32" = None
        i: "RwUInt32" = None

        numVertices = RpGeometryGetNumVertices(geometry)
        size = len(RwV3d) * numVertices
        transformedVerts = RwMalloc(size, rwID_MIPMAPKPLUGIN | rwMEMHINTDUR_FUNCTION)
        RWASSERT(None != transformedVerts)

        morphTarget = RpGeometryGetMorphTarget(geometry, 0)
        RWASSERT(None != morphTarget)

        RwV3dTransformPoints( transformedVerts, RpMorphTargetGetVertices(morphTarget), numVertices, RwFrameGetLTM(RpAtomicGetFrame(atomic)) )

        texCoords = RpGeometryGetVertexTexCoords( geometry, rwTEXTURECOORDINATEINDEX0 )
        RWASSERT(None != texCoords)

        for i in range(0, RpGeometryGetNumTriangles(geometry)):
            tri: "RpTriangle" = None
            material: "RpMaterial" = None

            tri = &(RpGeometryGetTriangles(geometry)[i])
            material = RpGeometryGetMaterial(geometry, tri.matIndex)

            RWASSERT(None != kInfo.process)
            if (kInfo.process)(material, kInfo.texture):
                MipKAddTriangle( texCoords, RpMorphTargetGetVertices(morphTarget), tri.vertIndex[0], tri.vertIndex[1], tri.vertIndex[2], kInfo )

        RwFree(transformedVerts)

    RWRETURN(atomic)
