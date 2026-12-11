# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Collis/collis/collbuild.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Collis/collis/collbuild.c` (362 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    collbuild.c
# Purpose: Collision data generation

#
# Include files

import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from ctdata import *  # noqa: F403 (it is fine)
from ctbuild import *  # noqa: F403 (it is fine)
from colldata import *  # noqa: F403 (it is fine)

from collbuild import *  # noqa: F403 (it is fine)


#
# Functions

#
# Generic Build function
static RpCollTree *
def BuildTriListCollTree(object, numVerts, verts, numTris, tris, sortTris, param):
    tree: "RpCollTree" = None
    defaultParam: "RpCollisionBuildParam" = None

    RWFUNCTION(RWSTRING("BuildTriListCollTree"))
    RWASSERT(object)
    RWASSERT(numVerts)
    RWASSERT(numTris)
    RWASSERT(verts)
    RWASSERT(tris)
    RWASSERT(sortTris)

    # Handle NULL param
    if not param:
        RpCollisionBuildParamInitDefaults(defaultParam)
        param = defaultParam

    # Are we sorting triangles?
    if rpCOLLISIONBUILD_SORTTRIANGLES & param.flags:
        size: "RwUInt32" = None
        map: "RwUInt16" = None
        copyTris: "RpTriangle" = None

        # Create buffer for sort map and copy of originals
        size = numTris * (len(RwUInt16) + len(RpTriangle))
        map = (RwUInt16 *)
        RwMalloc(size, rwID_COLLISPLUGIN | rwMEMHINTDUR_FUNCTION)
        if not map:
            RWERROR((E_RW_NOMEM, size))
            RWRETURN(None)

        copyTris = (map + numTris)
        memcpy(copyTris, sortTris, numTris*len(RpTriangle))

        # Create collision tree
        tree = _rpCollTreeBuild(numVerts, verts, numTris, tris, map)
        if tree:
            i: "RwUInt32" = None

            for i in range(0, numTris):
                sortTris[i] = copyTris[map[i]]

            if param.sortCallBack:
                param.sortCallBack(object, tree, map, param.sortCallBackData)

        RwFree(map)
    else:
        # Create collision tree
        tree = _rpCollTreeBuild(numVerts, verts, numTris, tris, None)

    RWRETURN(tree)


#
# \ingroup rpcollis
# \ref RpCollisionBuildParamInitDefaults initializes an
# \ref RpCollisionBuildParam structure with the default values.
#
# \param param Pointer to the parameter block.
#
# \return Pointer to the parameter block.
#
# The defaults are
#
# \li \c flags = 0
# \li \c sortCallBack = \c NULL
# \li \c sortCallBackData = \c NULL
#
# After calling this function, modifications may be made in the application
# before calling a collision data build function.
#
# \see RpCollisionWorldBuildData
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionGeometryBuildData
#
RpCollisionBuildParam *
def RpCollisionBuildParamInitDefaults(param):
    RWAPIFUNCTION(RWSTRING("RpCollisionBuildParamInitDefaults"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(param)

    param.flags = 0
    param.sortCallBack = None
    param.sortCallBackData = None

    RWRETURN(param)


#
# \ingroup rpcollis
# \ref RpCollisionGeometryBuildData builds collision extension data for a
# geometry.
#
# \param geometry   Pointer to the geometry
# \param param      Pointer to build parameters. If set to NULL
# then defaults are used (see
# \ref RpCollisionBuildParamInitDefaults)
#
# \return Pointer to the geometry if successful, NULL otherwise.
#
# The data contains a 'collision tree' which is used to do
# efficient collision tests with the triangles of the geometry
# (see \ref rpcollisoverview). It is only applicable to rigid geometries
# with a single morph target and must be rebuilt if the geometry is modified.
#
# This function is intended for offline use. The collision data is
# streamed with the geometry as plugin extension data.
#
# \see RpCollisionGeometryForAllIntersections
# \see RpAtomicForAllIntersections
# \see RpCollisionGeometryGetCollTree
# \see RpCollisionGeometryDestroyData
# \see RpCollisionGeometryQueryData
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionPluginAttach
RpGeometry *
def RpCollisionGeometryBuildData(geometry, param):
    RpCollTree *oldTree, *collTree

    RWAPIFUNCTION(RWSTRING("RpCollisionGeometryBuildData"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(geometry)

    collTree = BuildTriListCollTree( geometry, geometry.numVertices, geometry.morphTarget.verts, geometry.numTriangles, geometry.triangles, geometry.triangles, /*Triangles for sorting */ param)

    if not collTree:
        RWRETURN(None)

    # Attach collision tree to geometry (removing any old one)
    oldTree = RpCollisionGeometryGetCollTree(geometry)
    if oldTree:
        _rpCollTreeDestroy(oldTree)

    _rpCollisionGeometrySetCollTree(geometry, collTree)

    RWRETURN(geometry)


#
# \ingroup rpcollis
# \ref RpCollisionWorldSectorBuildData builds collision extension data for a
# world sector.
#
# \param worldSector   Pointer to the world sector
# \param param         Pointer to build parameters. If set to NULL
# then defaults are used (see
# \ref RpCollisionBuildParamInitDefaults)
#
# \return Pointer to the world sector if successful, NULL otherwise.
#
# The data contains a 'collision tree' which is used to do
# efficient collision tests with the triangles of the world sector
# (see \ref rpcollisoverview).
#
# The function \ref RpCollisionWorldBuildData may alternatively be used to
# generate collision data for all world sectors of an \ref RpWorld.
#
# The build functions are intended for offline use in exporters and tools.
#
# \see RpCollisionWorldForAllIntersections
# \see RpCollisionWorldSectorGetCollTree
# \see RpCollisionWorldSectorQueryData
# \see RpCollisionWorldSectorDestroyData
# \see RpCollisionWorldBuildData
# \see RpCollisionGeometryBuildData
# \see RpCollisionPluginAttach
RpWorldSector *
def RpCollisionWorldSectorBuildData(worldSector, param):
    RWAPIFUNCTION(RWSTRING("RpCollisionWorldSectorBuildData"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(worldSector)

    # Check that sector actually contains something
    if worldSector.numTriangles and worldSector.triangles:
        RpCollTree *oldTree, *collTree

        # Build collision tree
        collTree = BuildTriListCollTree( worldSector, worldSector.numVertices, worldSector.vertices, worldSector.numTriangles, worldSector.triangles, worldSector.triangles, /* Array for sorting */ param)

        if not collTree:
            RWRETURN(None)

        # Attach collision tree to world sector (removing any old one)
        oldTree = RpCollisionWorldSectorGetCollTree(worldSector)
        if oldTree:
            _rpCollTreeDestroy(oldTree)

        _rpCollisionWorldSectorSetCollTree(worldSector, collTree)

    RWRETURN(worldSector)


#
#
# RpCollisionWorldBuildData:-
#
# worldsector callback and callback data.
buildCallBackData = struct buildCallBackData
@dataclass  # was a struct
class buildCallBackData:
    self.param: "RpCollisionBuildParam" = None
    self.error: "RwBool" = None

static RpWorldSector *
def WorldSectorBuildDataCallBack(worldSector, data):
    buildData = data

    RWFUNCTION(RWSTRING("WorldSectorBuildDataCallBack"))
    RWASSERT(worldSector)
    RWASSERT(buildData)

    # Skip empty sectors
    if worldSector.numTriangles:
        if not RpCollisionWorldSectorBuildData(worldSector, buildData.param):
            # Failed to build collision tree
            buildData.error = True
            RWRETURN(None)

    RWRETURN(worldSector)

#
# \ingroup rpcollis
# \ref RpCollisionWorldBuildData is a convenience function which calls
# \ref RpCollisionWorldSectorBuildData for all world sectors in a world.
#
# \param world   Pointer to the world
# \param param   Pointer to the build parameters. If set to NULL
# then defaults are used (see
# \ref RpCollisionBuildParamInitDefaults)
#
# \return Pointer to the world if successful, NULL otherwise.
#
# \see RpCollisionPluginAttach
# \see RpCollisionWorldForAllIntersections
# \see RpCollisionWorldQueryData
# \see RpCollisionWorldDestroyData
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionGeometryBuildData
RpWorld *
def RpCollisionWorldBuildData(world, param):
    buildData: "buildCallBackData" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionWorldBuildData"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(world)

    buildData.param = param
    buildData.error = False

    # Build collision tree for all sectors
    RpWorldForAllWorldSectors(world, WorldSectorBuildDataCallBack, buildData)

    # Check for any errors
    if buildData.error:
        RWRETURN(None)

    RWRETURN(world)
