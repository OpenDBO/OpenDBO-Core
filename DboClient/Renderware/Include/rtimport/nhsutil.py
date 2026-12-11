# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhsutil.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhsutil.c` (940 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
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
from rpworld import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from nhsstats import *  # noqa: F403 (it is fine)
from nhsutil import *  # noqa: F403 (it is fine)

#
# Local Types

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

#
#
# Utilities to help with converting a world
#

#
# _rtImportBuildSectorCreate
#
# On entry   :
# On exit    : New build sector

RtWorldImportBuildSector *
_rtImportBuildSectorCreate(void)
    buildSector: "RtWorldImportBuildSector" = None

    RWFUNCTION(RWSTRING("_rtImportBuildSectorCreate"))

    buildSector =
    (RtWorldImportBuildSector *)
    RwMalloc(len(RtWorldImportBuildSector), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    if not buildSector:
        RWERROR((E_RW_NOMEM, len(RtWorldImportBuildSector)))
        RWRETURN(None)

    # Set up the new sector
    buildSector.type = rwSECTORBUILD
    buildSector.vertices = None
    buildSector.numVertices = 0
    buildSector.boundaries = None
    buildSector.numBoundaries = 0
    buildSector.numPolygons = 0
    buildSector.overlap = 0.0

    RWRETURN(buildSector)

#
# _rtImportBuildSectorDestroy
#
# On entry  : BuildSector
# On exit   : TRUE on success

RwBool
_rtImportBuildSectorDestroy(RtWorldImportBuildSector * buildSector, RtWorldImportUserdataCallBacks * UserDataCallBacks)
    boundaries: "RtWorldImportBuildVertex" = None
    vertices: "RtWorldImportVertex" = None

    RWFUNCTION(RWSTRING("_rtImportBuildSectorDestroy"))
    RWASSERT(buildSector)

    vertices = buildSector.vertices

    if vertices:
        RtWorldImportDestroyVertexUserdataCallBack: "const" = None
        destroyVertexUserdata =
        UserDataCallBacks.destroyVertexUserdata

        if destroyVertexUserdata:
            numVertices = buildSector.numVertices
            i: "RwInt32" = None

            for i in range(0, numVertices):
                if vertices[i].pUserdata:
                    destroyVertexUserdata(vertices[i].pUserdata)
        RwFree(vertices)
    boundaries = buildSector.boundaries

    if boundaries:
        RtWorldImportDestroyPolygonUserdataCallBack: "const" = None
        destroyPolygonUserdata =
        UserDataCallBacks.destroyPolygonUserdata

        if destroyPolygonUserdata:
            const RwInt32 numBoundaries =
            buildSector.numBoundaries
            i: "RwInt32" = None

            for i in range(0, numBoundaries):
                RtWorldImportBuildVertexMode *const mode =
                &boundaries[i].mode

                if not mode.vpVert and boundaries[i].pinfo.pUserdata:
                    destroyPolygonUserdata(boundaries[i].pinfo. pUserdata)
        RwFree(boundaries)

    RwFree(buildSector)

    RWRETURN(True)

RwReal
_rtWorldImportBuildSectorAreaOfWall(RwBBox *boundingBox, RwInt32 type)
    # area of selected face
    diag: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rtWorldImportBuildSectorAreaOfWall"))

    diag.x = (boundingBox.sup.x - boundingBox.inf.x)
    diag.y = (boundingBox.sup.y - boundingBox.inf.y)
    diag.z = (boundingBox.sup.z - boundingBox.inf.z)

    if type == 8:
        RWRETURN(diag.x * diag.y)
    elif type == 4:
        RWRETURN(diag.x * diag.z)
    else:
        RWRETURN(diag.y * diag.z)


RwReal
_rtImportBuildSectorFindBBoxArea(RwBBox *boundingBox)
    # area of smallest face
    diag: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rtImportBuildSectorFindBBoxArea"))

    diag.x = (boundingBox.sup.x - boundingBox.inf.x)
    diag.y = (boundingBox.sup.y - boundingBox.inf.y)
    diag.z = (boundingBox.sup.z - boundingBox.inf.z)

    if (diag.x < diag.z) and (diag.y < diag.z):
        RWRETURN(diag.x * diag.y)
    elif (diag.x < diag.y) and (diag.z < diag.y):
        RWRETURN(diag.x * diag.z)
    else:
        RWRETURN(diag.y * diag.z)

RwReal
_rtImportBuildSectorFindBBoxDiagonal(RwBBox *boundingBox)
    diag: "RwV3d" = None
    size: "RwReal" = None

    RWFUNCTION(RWSTRING("_rtImportBuildSectorFindBBoxDiagonal"))

    diag.x = (boundingBox.sup.x - boundingBox.inf.x)
    diag.y = (boundingBox.sup.y - boundingBox.inf.y)
    diag.z = (boundingBox.sup.z - boundingBox.inf.z)
    size = RwV3dLength(diag)

    RWRETURN(size)

RwReal
_rtImportBuildSectorFindBBoxVolume(RwBBox *boundingBox)
    diag: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rtImportBuildSectorFindBBoxVolume"))

    diag.x = (boundingBox.sup.x - boundingBox.inf.x)
    diag.y = (boundingBox.sup.y - boundingBox.inf.y)
    diag.z = (boundingBox.sup.z - boundingBox.inf.z)
    RWRETURN(diag.x * diag.y * diag.z)

#
# _rtImportBuildSectorFindBBox
#
# Only considers the extent dictated by the vertices used by polygons
# NB This is important because the CollSector creation alters the boundaries
# pointer.
# On entry   : BuildSector
# : BBox holding the extent (OUT)
# On exit    : TRUE on success

RwBool
_rtImportBuildSectorFindBBox(RtWorldImportBuildSector * buildSector, RwBBox * bbpOut)
    RWFUNCTION(RWSTRING("_rtImportBuildSectorFindBBox"))
    RWASSERT(buildSector)
    RWASSERT(bbpOut)

    if buildSector.vertices:
        nI: "RwInt32" = None
        numBoundaries = buildSector.numBoundaries
        boundaries = buildSector.boundaries
        mode: "RtWorldImportBuildVertexMode" = None

        mode = boundaries.mode
        RwBBoxInitialize(bbpOut, mode.vpVert.OC)

        while True:  # was: for(nI = 0; nI < numBoundaries; nI++, boundaries++)  TODO(snake): figure out what this loop does
            mode = boundaries.mode
            if mode.vpVert:
                # IF YOU CRASH HERE, THERE'S A PROBLEM WITH VERTICES AND POLYGONS
                # PROBS SOME REDUNDANT VERTS
                RwBBoxAddPointMacro(bbpOut, mode.vpVert.OC)

    else:
        # just copy it
        *bbpOut = buildSector.boundingBox
    RWRETURN(True)

#
# _rtImportBuildSectorFindNumTriangles
#
# On entry   : sector
# On exit    : number of triangles

RwInt32
_rtImportBuildSectorFindNumTriangles(RtWorldImportBuildSector * buildSector)
    boundaries: "RtWorldImportBuildVertex" = None
    RwInt32 sides, nJ, tricount

    RWFUNCTION(RWSTRING("_rtImportBuildSectorFindNumTriangles"))
    RWASSERT(buildSector)

    tricount = sides = 0
    boundaries = buildSector.boundaries
    while True:  # was: for(nJ = 0; nJ < buildSector->numBoundaries; nJ++, boundaries++)  TODO(snake): figure out what this loop does
        RtWorldImportBuildVertexMode *const mode = boundaries.mode

        if not mode.vpVert:
            tricount += sides - 2
            sides = 0
        else:
            sides += 1

    RWRETURN(tricount)

#
# _rtImportBuildSectorTriangulize
#
# On entry   : sector
# On exit    : sector of just triangles

RtWorldImportBuildSector *
_rtImportBuildSectorTriangulize(RtWorldImportBuildSector * buildSector, RwInt32 numTriangles, RtWorldImportUserdataCallBacks * UserDataCallBacks)
    triangulatedBuildSector: "RtWorldImportBuildSector" = None
    RtWorldImportBuildVertex *vpFirst, *vpCurr, *boundaries
    nI: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rtImportBuildSectorTriangulize"))
    RWASSERT(buildSector)

    triangulatedBuildSector = _rtImportBuildSectorCreate()
    if not triangulatedBuildSector:
        RWRETURN(None)

    # copy over the vertices
    triangulatedBuildSector.numVertices = buildSector.numVertices
    triangulatedBuildSector.vertices =
    RwMalloc(len(RtWorldImportVertex) * triangulatedBuildSector. numVertices, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    if not triangulatedBuildSector.vertices:
        RWERROR((E_RW_NOMEM, len(RtWorldImportVertex) * buildSector.numVertices))
        _rtImportBuildSectorDestroy(triangulatedBuildSector, UserDataCallBacks)
        RWRETURN(None)
    memcpy(triangulatedBuildSector.vertices, buildSector.vertices, len(RtWorldImportVertex) * triangulatedBuildSector.numVertices)
    if UserDataCallBacks.cloneVertexUserdata:
        for nI in range(0, buildSector.numVertices):
            triangulatedBuildSector.vertices[nI].pUserdata = None
            UserDataCallBacks.
            cloneVertexUserdata(triangulatedBuildSector. vertices[nI].pUserdata, buildSector.vertices[nI]. pUserdata)

    # Create the polygon refs
    triangulatedBuildSector.numPolygons = numTriangles
    triangulatedBuildSector.numBoundaries = numTriangles * (3 + 1)
    triangulatedBuildSector.boundaries =
    (RtWorldImportBuildVertex *)
    RwMalloc(len(RtWorldImportBuildVertex) * triangulatedBuildSector.numBoundaries, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    if not buildSector.boundaries:
        RWERROR((E_RW_NOMEM, len(RtWorldImportBuildVertex) * triangulatedBuildSector.numBoundaries))
        _rtImportBuildSectorDestroy(triangulatedBuildSector, UserDataCallBacks)
        RWRETURN(None)

    vpFirst = buildSector.boundaries
    vpCurr = vpFirst + 1
    boundaries = triangulatedBuildSector.boundaries
    if UserDataCallBacks.splitPolygonUserdata:
        while True:  # was: for(nI = 1; nI < buildSector->numBoundaries; nI++, vpCurr++)  TODO(snake): figure out what this loop does
            RtWorldImportBuildVertexMode *const mode = vpCurr.mode

            if not mode.vpVert:
                vpLast = vpFirst + 1
                nJ: "RwInt32" = None

                vpLast = vpCurr - 1

                # emit triangles in a strip-friendly way (not a fan!)
                nJ = 0
                while vpLast - vpFirst > 1:
                    if nJ & 1:
                        *boundaries += 1 = *vpLast
                        *boundaries += 1 = *vpFirst += 1
                        *boundaries += 1 = *vpFirst
                        # terminator
                        *boundaries = *vpCurr
                        boundaries.pinfo.pUserdata = None
                        if vpCurr.pinfo.pUserdata:
                            UserDataCallBacks.
                            splitPolygonUserdata(boundaries.pinfo. pUserdata, vpCurr.pinfo. pUserdata)

                        boundaries += 1
                    else:
                        *boundaries += 1 = *vpFirst
                        *boundaries += 1 = *(vpLast - 1)
                        *boundaries += 1 = *vpLast -= 1
                        # terminator
                        *boundaries = *vpCurr
                        boundaries.pinfo.pUserdata = None
                        if vpCurr.pinfo.pUserdata:
                            UserDataCallBacks.
                            splitPolygonUserdata(boundaries.pinfo. pUserdata, vpCurr.pinfo. pUserdata)

                        boundaries += 1

                    nJ += 1

                # beginning of next polygon
                vpFirst = vpCurr + 1
    else:
        while True:  # was: for(nI = 1; nI < buildSector->numBoundaries; nI++, vpCurr++)  TODO(snake): figure out what this loop does
            RtWorldImportBuildVertexMode *const mode = vpCurr.mode

            if not mode.vpVert:
                vpLast = vpFirst + 1
                nJ: "RwInt32" = None

                vpLast = vpCurr - 1

                # emit triangles in a strip-friendly way (not a fan!)
                nJ = 0
                while vpLast - vpFirst > 1:
                    if nJ & 1:
                        *boundaries += 1 = *vpLast
                        *boundaries += 1 = *vpFirst += 1
                        *boundaries += 1 = *vpFirst
                        # terminator
                        *boundaries += 1 = *vpCurr
                    else:
                        *boundaries += 1 = *vpFirst
                        *boundaries += 1 = *(vpLast - 1)
                        *boundaries += 1 = *vpLast -= 1
                        # terminator
                        *boundaries += 1 = *vpCurr

                    nJ += 1

                # beginning of next polygon
                vpFirst = vpCurr + 1

    # lastly redirect the boundary vertex pointers
    boundaries = triangulatedBuildSector.boundaries
    while True:  # was: for(nI = 0; nI < triangulatedBuildSector->numBoundaries; nI++, boundaries++)  TODO(snake): figure out what this loop does
        RtWorldImportBuildVertexMode *const mode = boundaries.mode

        if mode.vpVert:
            index: "RwInt32" = None

            index = mode.vpVert - buildSector.vertices
            mode.vpVert = triangulatedBuildSector.vertices + index

    triangulatedBuildSector.boundingBox = buildSector.boundingBox
    RWRETURN(triangulatedBuildSector)

#
# _rtImportBuildPlaneSectorCreate
#
# On entry   : Plane
# : Value
# On exit    :

RtWorldImportBuildPlaneSector *
_rtImportBuildPlaneSectorCreate(RwInt32 type, RwReal value)
    buildPlaneSector: "RtWorldImportBuildPlaneSector" = None

    RWFUNCTION(RWSTRING("_rtImportBuildPlaneSectorCreate"))

    buildPlaneSector =
    (RtWorldImportBuildPlaneSector *)
    RwMalloc(len(RtWorldImportBuildPlaneSector), rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
    if not buildPlaneSector:
        RWERROR((E_RW_NOMEM, len(RtWorldImportBuildPlaneSector)))
        RWRETURN(None)

    # Plane
    buildPlaneSector.planeSector.type = type
    buildPlaneSector.planeSector.value = value
    buildPlaneSector.planeSector.leftSubTree = None
    buildPlaneSector.planeSector.rightSubTree = None
    buildPlaneSector.planeSector.leftValue = 0.0
    buildPlaneSector.planeSector.rightValue = 0.0

    RWRETURN(buildPlaneSector)

#
# rwPlaneSectorDestroy
#
# On entry   : Plane sector
# On exit    : TRUE on success

RwBool
_rtImportPlaneSectorDestroy(RtWorldImportBuildPlaneSector * buildPlaneSector)
    RWFUNCTION(RWSTRING("_rtImportPlaneSectorDestroy"))
    RWASSERT(buildPlaneSector)

    RwFree(buildPlaneSector)

    RWRETURN(True)

#
# _rtImportPlaneSectorDestroyTree
#
# On entry  : Sector
# On exit   :

void
_rtImportPlaneSectorDestroyTree(RtWorldImportBuildPlaneSector * sector, RtWorldImportUserdataCallBacks * UserDataCallBacks)
    RWFUNCTION(RWSTRING("_rtImportPlaneSectorDestroyTree"))

    if sector:
        match sector.planeSector.type:
            case rwSECTORBUILD:
                RtWorldImportBuildSector *const buildSector =
                sector

                _rtImportBuildSectorDestroy(buildSector, UserDataCallBacks)
                break
            case rwSECTORATOMIC:
                break
            case rwXPLANE:
                case rwYPLANE:
                    case rwZPLANE:
                        RtWorldImportBuildPlaneSector *leftSubTree =
                        (RtWorldImportBuildPlaneSector *)
                        sector.planeSector.leftSubTree

                        RtWorldImportBuildPlaneSector *rightSubTree =
                        (RtWorldImportBuildPlaneSector *)
                        sector.planeSector.rightSubTree

                        _rtImportPlaneSectorDestroyTree(leftSubTree, UserDataCallBacks)
                        _rtImportPlaneSectorDestroyTree(rightSubTree, UserDataCallBacks)

                        _rtImportPlaneSectorDestroy(sector)
                        break

    RWRETURNVOID()

#
# _rtImportWorldSectorInitialize
#
# Allocates everything you need for a world sector
#
# On entry   : World sector
# : World
# : Bounding box of the sector
# : Amount of polygons
# : Amount of vertices
# On exit    : world sector pointer on success

RpWorldSector *
_rtImportWorldSectorInitialize(RpWorldSector * worldSector, RpWorld * world, RwBBox * bbpBox, RwInt32 numTriangles, RwInt32 numVertices)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rtImportWorldSectorInitialize"))
    RWASSERT(worldSector)
    RWASSERT(world)
    RWASSERT(bbpBox)

    # Mark it as a world sector
    worldSector.type = rwSECTORATOMIC

    # Copy over its size. The 'loose' bounding boxes should be
    # generated from the BSP planes once the import process has
    # finished.
    worldSector.tightBoundingBox = (*bbpBox)

    # Not instanced !!!
    worldSector.repEntry = None
    worldSector.mesh = None

    # Set so it contains nothing
    rwLinkListInitialize(worldSector.collAtomicsInWorldSector)
    rwLinkListInitialize(worldSector.lightsInWorldSector)

    # Set up the pointers
    worldSector.numVertices = 0
    worldSector.numTriangles = 0
    worldSector.vertices = None
    worldSector.triangles = None
    worldSector.normals = None
    worldSector.matListWindowBase = 0

    for i in range(0, rwMAXTEXTURECOORDS):
        worldSector.texCoords[i] = None

    worldSector.preLitLum = None
    # Use the default world sector object pipeline
    worldSector.pipeline = None

    # No point in doing anything unless we have both polygons and vertices.
    # Silly to have polygons without vertices.
    # Pointless to have vertices without polygons.
    if numTriangles and numVertices:
        # Initialize the memory blocks
        worldSector.numVertices = numVertices
        worldSector.numTriangles = numTriangles

        # Vertices themselves - always have these
        worldSector.vertices =
        RwMalloc(len(RwV3d) * numVertices, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not worldSector.vertices:
            RWERROR((E_RW_NOMEM, (len(RwV3d) * numVertices)))
            RWRETURN(None)

        # Normals - dependant on whether we have these
        if rpWORLDNORMALS & RpWorldGetFlags(world):
            worldSector.normals =
            RwMalloc(len(RpVertexNormal) * numVertices, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
            if not worldSector.normals:
                RwFree(worldSector.vertices)
                worldSector.vertices = None
                RWERROR((E_RW_NOMEM, (len(RpVertexNormal) * numVertices)))
                RWRETURN(None)

        # Pre lighting information  - dependant on whether we have these
        if rpWORLDPRELIT & RpWorldGetFlags(world):
            worldSector.preLitLum =
            RwMalloc(len(RwRGBA) * numVertices, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
            if not worldSector.preLitLum:
                if worldSector.normals:
                    RwFree(worldSector.normals)
                    worldSector.normals = None
                RwFree(worldSector.vertices)
                worldSector.vertices = None
                RWERROR((E_RW_NOMEM, (len(RwRGBA) * numVertices)))
                RWRETURN(None)

        # Vertex tex coords - dependant on whether we have these
        if world.numTexCoordSets > 0:
            # Vertex tex coords
            vertexTexCoordSize: "RwInt32" = None
            i: "RwInt32" = None

            vertexTexCoordSize = len(RwTexCoords) * numVertices

            for i in range(0, world.numTexCoordSets):
                worldSector.texCoords[i] =
                RwMalloc(vertexTexCoordSize, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
                if not worldSector.texCoords[i]:
                    j = i

                    while j -= 1:
                        RwFree(worldSector.texCoords[j])
                        worldSector.texCoords[j] = None
                    if worldSector.preLitLum:
                        RwFree(worldSector.preLitLum)
                        worldSector.preLitLum = None
                    if worldSector.normals:
                        RwFree(worldSector.normals)
                        worldSector.normals = None
                    RwFree(worldSector.vertices)
                    worldSector.vertices = None
                    RWERROR((E_RW_NOMEM, vertexTexCoordSize))
                    RWRETURN(None)

        # Polygons themselves
        worldSector.triangles =
        RwMalloc(len(RpTriangle) * numTriangles, rwID_NOHSWORLDPLUGIN | rwMEMHINTDUR_EVENT)
        if not worldSector.triangles:
            i: "RwInt32" = None

            for i in range(0, rwMAXTEXTURECOORDS):
                if worldSector.texCoords[i]:
                    RwFree(worldSector.texCoords[i])
                    worldSector.texCoords[i] = None
            if worldSector.preLitLum:
                RwFree(worldSector.preLitLum)
                worldSector.preLitLum = None
            if worldSector.normals:
                RwFree(worldSector.normals)
                worldSector.normals = None
            RwFree(worldSector.vertices)
            worldSector.vertices = None
            RWERROR((E_RW_NOMEM, (len(RpTriangle) * numTriangles)))
            RWRETURN(None)

    # Done
    RWRETURN(worldSector)

#
# _rtImportWorldSectorCheck
#
# On entry      : World sector
# On exit       : TRUE if ok

RwBool
_rtImportWorldSectorCheck(RpWorldSector * worldSector)
    RwInt32 nI, nJ
    triangles: "RpTriangle" = None

    RWFUNCTION(RWSTRING("_rtImportWorldSectorCheck"))
    RWASSERT(worldSector)

    # How about the polygons proper
    triangles = worldSector.triangles
    for nI in range(0, worldSector.numTriangles):
        for nJ in range(0, 3):
            if (triangles[nI]).vertIndex[nJ] >= worldSector.numVertices:
                RWERROR((E_RW_RANGE))
                RWRETURN(False)

    RWRETURN(True)

#
# _rtImportBuildSectorCheck
#
# On entry      : Build sector
# On exit       : TRUE if ok

void
_rtImportBuildSectorCheck(RtWorldImportBuildSector * buildSector)
    RwInt32 nI, sides, pcount
    boundaries: "RtWorldImportBuildVertex" = None

    RWFUNCTION(RWSTRING("_rtImportBuildSectorCheck"))
    RWASSERT(buildSector)

    # validate boundary vertex pointers
    boundaries = buildSector.boundaries
    sides = 0
    pcount = 0
    while True:  # was: for(nI = 0; nI < buildSector->numBoundaries; nI++, boundaries++)  TODO(snake): figure out what this loop does

        RtWorldImportBuildVertexMode *const mode = boundaries.mode

        if mode.vpVert:
            index = (mode.vpVert - buildSector.vertices)

            if (index < 0) or (index >= buildSector.numVertices):
                pass  # TODO(snake): port the rest of this
                # AppTerminalPrintf("index\n");

            sides += 1
        else:
            if (sides < 3) or (sides > 128):
                pass  # TODO(snake): port the rest of this
                # AppTerminalPrintf("sides\n");

            sides = 0
            pcount += 1

    if pcount != buildSector.numPolygons:
        pass  # TODO(snake): port the rest of this
        # AppTerminalPrintf("numPolygons\n");

    RWRETURNVOID()
