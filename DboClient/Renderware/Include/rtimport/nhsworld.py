# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhsworld.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhsworld.c` (507 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Converting no hs worlds to real binary worlds (with bsps).
# No HS worlds are used in the generation process of worlds
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from nhsstats import *  # noqa: F403 (it is fine)
from nhsutil import *  # noqa: F403 (it is fine)
from nhsworld import *  # noqa: F403 (it is fine)

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines

# #if (defined(_WINDOWS))  (preprocessor? i barely know her)
RWCDECL = __cdecl
# #endif /* (defined(_WINDOWS)) */

# #if (!defined(RWCDECL))
RWCDECL = /* No op */
# #endif /* (!defined(RWCDECL)) */

#
# Globals (across program)

#
# Local (static) Globals

#
# Functions

#
#
# Converting the world from build sectors to world sectors
#

#
# ImportBuildSectorCompress
#
# Compresses the build sector into the world sector
# Has to find the appropriate texture map tiling
#
# On entry   : World sector
# : Build sector
# : World
# : Material List (from noHsWorld)
# On exit    : World sector on success

static RpWorldSector *
def ImportBuildSectorCompress(worldSector, buildSector, world, noHsMatList, UserDataCallBacks):
    RwInt32 nI, nJ

    RWFUNCTION(RWSTRING("ImportBuildSectorCompress"))
    RWASSERT(worldSector)
    RWASSERT(buildSector)

    # Compress the sector
    if buildSector.numPolygons:
        boundaries: "RtWorldImportBuildVertex" = None
        destTriangle: "RpTriangle" = None
        vertMapSize = (len(RwInt32) * buildSector.numVertices)
        vertMap = RwMalloc(vertMapSize, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_FUNCTION)

        if vertMap:
            currentIndex = 0

            # clear the map
            for nJ in range(0, buildSector.numVertices):
                vertMap[nJ] = -1

            # NOTE:any redundant vertices in the world can
            # cause vertMap to contain -1 values

            # first build a vertex map
            for nJ in range(0, rpMaterialListGetNumMaterials(noHsMatList)):
                boundaries = buildSector.boundaries
                while True:  # was: for(nI = 0; nI < buildSector->numPolygons; nI++, boundaries += 4)  TODO(snake): figure out what this loop does
                    if boundaries[3].pinfo.matIndex == nJ:
                        mode: "RtWorldImportBuildVertexMode" = None
                        index: "RwInt32" = None

                        # the indices
                        mode = boundaries[0].mode
                        index = mode.vpVert - buildSector.vertices

                        if -1 == vertMap[index]:
                            vertMap[index] = currentIndex += 1

                        mode = boundaries[1].mode
                        index = mode.vpVert - buildSector.vertices

                        if -1 == vertMap[index]:
                            vertMap[index] = currentIndex += 1

                        mode = boundaries[2].mode
                        index = mode.vpVert - buildSector.vertices
                        if -1 == vertMap[index]:
                            vertMap[index] = currentIndex += 1
        else:
            RWERROR((E_RW_NOMEM, vertMapSize))
            RWRETURN(None)

        # Copy over the coords
        if True:  # scoped block (python does not have those, so here is an if)
            vertices = worldSector.vertices

            for nI in range(0, buildSector.numVertices):
                pos: "RwV3d" = None

                pos = buildSector.vertices[nI].OC

                # vertMap[nI] could be -1
                if vertMap[nI] >= 0:
                    vertices[vertMap[nI]] = pos

        # Copy over the normal info if necessary
        if rpWORLDNORMALS & RpWorldGetFlags(world):
            normals = worldSector.normals
            anormal: "RwV3d" = None
            length2: "RwReal" = None
            factor: "RwReal" = None

            for nI in range(0, buildSector.numVertices):
                anormal = buildSector.vertices[nI].normal

                length2 = RwV3dDotProduct(anormal, anormal)

                if 0 < length2:
                    # #if (defined(RW_USE_SPF))
                    factor = ((RwReal)1) / (sqrtf(length2))
                    # #else /* (defined(RW_USE_SPF)) */
                    factor = ((RwReal)1) / (sqrt(length2))
                    # #endif /* (defined(RW_USE_SPF)) */
                else:
                    factor = (RwReal)0.0

                RwV3dScale(anormal, anormal, factor)

                # vertMap[nI] could be -1
                if vertMap[nI] >= 0:
                    RPVERTEXNORMALFROMRWV3D(normals[vertMap[nI]], anormal)

        # Copy over the prelighting info if necessary
        if rpWORLDPRELIT & RpWorldGetFlags(world):
            preLitLum = worldSector.preLitLum

            for nI in range(0, buildSector.numVertices):
                # vertMap[nI] could be -1
                if vertMap[nI] >= 0:
                    preLitLum[vertMap[nI]] =
                    buildSector.vertices[nI].preLitCol

        # Copy over vertex texture coords if necessary
        for nI in range(0, world.numTexCoordSets):
            texCoords = worldSector.texCoords[nI]

            for nJ in range(0, buildSector.numVertices):
                # vertMap[nJ] could be -1
                if vertMap[nJ] >= 0:
                    texCoords[vertMap[nJ]].u =
                    buildSector.vertices[nJ].texCoords[nI].u
                    texCoords[vertMap[nJ]].v =
                    buildSector.vertices[nJ].texCoords[nI].v

        # Call vertex userdata callback on each vertex
        if UserDataCallBacks.sectorSetVertexUserdata:
            for nI in range(0, buildSector.numVertices):
                # vertMap[nI] could be -1
                if vertMap[nI] >= 0:
                    UserDataCallBacks.
                    sectorSetVertexUserdata(buildSector.vertices[nI]. pUserdata, worldSector, vertMap[nI])

        # Establish a base window address
        worldSector.matListWindowBase = 0

        # compress the triangles
        destTriangle = worldSector.triangles

        boundaries = buildSector.boundaries
        while True:  # was: for(nI = 0; nI < buildSector->numPolygons; nI++, boundaries += 4)  TODO(snake): figure out what this loop does
            RtWorldImportSectorSetPolygonUserdataCallBack
            sectorSetPolygonUserdata
            mode: "RtWorldImportBuildVertexMode" = None
            index: "RwInt32" = None

            # the indices
            mode = boundaries[0].mode
            index = mode.vpVert - buildSector.vertices
            destTriangle.vertIndex[0] = vertMap[index]

            mode = boundaries[1].mode
            index = mode.vpVert - buildSector.vertices
            destTriangle.vertIndex[1] = vertMap[index]

            mode = boundaries[2].mode
            index = mode.vpVert - buildSector.vertices
            destTriangle.vertIndex[2] = vertMap[index]

            # we can safely copy over the material index since we
            # no longer remap into material windows but take a copy
            # of the source material list instead
            destTriangle.matIndex = boundaries[3].pinfo.matIndex

            RWASSERT(UserDataCallBacks)

            sectorSetPolygonUserdata =
            UserDataCallBacks.sectorSetPolygonUserdata

            # Call polygon userdata callback on each vertex
            if sectorSetPolygonUserdata:
                void **pUserdata =
                (void **) boundaries[3].pinfo.pUserdata

                sectorSetPolygonUserdata(pUserdata, worldSector, nI)


            # Onto the next triangle
            destTriangle += 1

        RwFree(vertMap)
        if (destTriangle - worldSector.triangles) != worldSector.numTriangles:
            RWERROR((E_RW_SECTORINVNOPOLYGONS))
            RWRETURN(None)
    else:
        worldSector.numVertices = 0
        worldSector.numTriangles = 0

    RWRETURN(worldSector)

#
# _rwImportWorldSectorCreate
#
# Compresses a Build sector into an world sector
#
# On entry       : RtWorldImportBuildSector
# On exit        : RpWorldSector

static RpWorldSector *
def ImportWorldSectorCreate(buildSector, world, noHsMatList, UserDataCallBacks):
    worldSector: "RpWorldSector" = None
    numTriangles: "RwInt32" = None
    triangulatedBuildSector: "RtWorldImportBuildSector" = None
    tightBBox: "RwBBox" = None

    RWFUNCTION(RWSTRING("ImportWorldSectorCreate"))
    RWASSERT(buildSector)

    numTriangles = _rtImportBuildSectorFindNumTriangles(buildSector)

    worldSector = RwMalloc(sectorTKList.sizeOfStruct, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    if not worldSector:
        RWERROR((E_RW_NOMEM, sectorTKList.sizeOfStruct))
        RWRETURN(None)


    tightBBox = buildSector.boundingBox
    # generate a tight bbox
    if buildSector.numVertices:
        i: "RwInt32" = None
        bbox: "RwBBox" = None

        RwBBoxInitialize(bbox, buildSector.vertices[0].OC)
        for i in range(1, buildSector.numVertices):
            RwBBoxAddPointMacro(bbox, buildSector.vertices[i].OC)
        tightBBox = bbox
    else:
        # Empty sector, so make tight bbox zero volume
        # and for tidyness, centre of the loose bbox
        tightBBox.inf.x = (buildSector.boundingBox.inf.x + buildSector.boundingBox.sup.x) / 2.0
        tightBBox.inf.y = (buildSector.boundingBox.inf.y + buildSector.boundingBox.sup.y) / 2.0
        tightBBox.inf.z = (buildSector.boundingBox.inf.z + buildSector.boundingBox.sup.z) / 2.0
        tightBBox.sup.x = tightBBox.inf.x
        tightBBox.sup.y = tightBBox.inf.y
        tightBBox.sup.z = tightBBox.inf.z


    if not _rtImportWorldSectorInitialize (worldSector, world, tightBBox, numTriangles, buildSector.numVertices):
        RwFree(worldSector)
        RWRETURN(None)

    # Initialize memory allocated to toolkits
    rwPluginRegistryInitObject(sectorTKList, worldSector)

    if numTriangles:
        # Set up the triangle array
        triangulatedBuildSector =
        _rtImportBuildSectorTriangulize(buildSector, numTriangles, UserDataCallBacks)

        # Copy over the information
        ImportBuildSectorCompress(worldSector, triangulatedBuildSector, world, noHsMatList, UserDataCallBacks)

        # Done with the triangulized one
        _rtImportBuildSectorDestroy(triangulatedBuildSector, UserDataCallBacks)

    # Sanity check
    _rtImportWorldSectorCheck(worldSector)

    # Done
    RWRETURN(worldSector)

#
# _rtImportWorldSectorCompressTree
#
# On entry       : Sector tree
# On exit        : Pointer to root node

RpSector *
_rtImportWorldSectorCompressTree(RpSector * rootSector, RpWorld * world, RpMaterialList * noHsMatList, RtWorldImportUserdataCallBacks * UserDataCallBacks)
    RWFUNCTION(RWSTRING("_rtImportWorldSectorCompressTree"))
    RWASSERT(rootSector)

    # Handle the cases
    match rootSector.type:
        case rwSECTORATOMIC:
            # This sector is already a world sector -> do nothing
            break
        case rwSECTORBUILD:
            spNew: "RpSector" = None
            RtWorldImportBuildSector *buildSector =
            rootSector

            # This is a build sector -> make it a world sector
            spNew =
            ImportWorldSectorCreate(buildSector, world, noHsMatList, UserDataCallBacks)

            # Record that more polygons have been compressed
            _rtWorldImportNumPolysInCompressedLeaves +=
            buildSector.numPolygons
            _rtImportWorldSendProgressMessage
            (rtWORLDIMPORTPROGRESSBSPCOMPRESSUPDATE, (_rtWorldImportNumPolysInCompressedLeaves / _rtWorldImportTotalPolysInWorld) * 100)

            # Destroy the old
            _rtImportBuildSectorDestroy(buildSector, UserDataCallBacks)

            # Return the new sector
            RWRETURN(spNew)
        case _:
            RpPlaneSector *planeSector =
            rootSector

            # There is some junk after the structure,
            # but we can live with that ;>
            planeSector.leftSubTree =
            _rtImportWorldSectorCompressTree(planeSector. leftSubTree, world, noHsMatList, UserDataCallBacks)
            planeSector.rightSubTree =
            _rtImportWorldSectorCompressTree(planeSector. rightSubTree, world, noHsMatList, UserDataCallBacks)

            # Return the sector
            break

    RWRETURN(rootSector)
