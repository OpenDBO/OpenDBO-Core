# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Collis/collis/colldata.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Collis/collis/colldata.c` (805 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    colldata.c
# Purpose: Collision data management

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpcollis.rpe import *  # noqa: F403 (it is fine)
from ctdata import *  # noqa: F403 (it is fine)

from colldata import *  # noqa: F403 (it is fine)


#
# Global vars
# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
_rpCollisionStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

_rpCollisionNumInstances = 0
_rpCollisionGlobalRefOffset = 0
_rpCollisionAtomicRefOffset = 0
_rpCollisionGeometryDataOffset = 0
_rpCollisionWorldSectorDataOffset = 0

#


static void *
def CollisionOpen(instance, offset, size):
    RWFUNCTION(RWSTRING("CollisionOpen"))
    RWASSERT(instance)

    _rpCollisionNumInstances += 1

    # Init atomic collision reference counter
    _rpCollisionGlobalRefMacro() = 0

    RWRETURN(instance)


static void *
def CollisionClose(instance, offset, size):
    RWFUNCTION(RWSTRING("CollisionClose"))
    RWASSERT(instance)

    _rpCollisionNumInstances -= 1

    RWRETURN(instance)



#
#
# CollisionData plugin to world sectors and geometries
#

static void *
def CollisionDataDestructor(object, offset, size):
    collData: "RpCollisionData" = None

    RWFUNCTION(RWSTRING("CollisionDataDestructor"))
    RWASSERT(object)

    collData = RWPLUGINOFFSET(RpCollisionData, object, offset)
    if collData.tree:
        _rpCollTreeDestroy(collData.tree)
        collData.tree = None

    RWRETURN(object)


static void *
def CollisionDataConstructor(object, offset, size):
    collData: "RpCollisionData" = None

    RWFUNCTION(RWSTRING("CollisionDataConstructor"))
    RWASSERT(object)

    collData = RWPLUGINOFFSET(RpCollisionData, object, offset)
    collData.tree = None

    RWRETURN(object)


RwInt32: "static" = None
def CollisionDataStreamGetSize(object, offsetInObject, sizeInObject):
    collData: "RpCollisionData" = None
    binarySize: "RwUInt32" = None

    RWFUNCTION(RWSTRING("CollisionDataStreamGetSize"))
    RWASSERT(object)

    collData = RWPLUGINOFFSETCONST(RpCollisionData, object, offsetInObject)
    if collData.tree:
        binarySize = len(RwUInt32)
        + rwCHUNKHEADERSIZE
        + _rpCollTreeStreamGetSize(collData.tree)
    else:
        # Specifying zero means that no plugin extension is written
        binarySize = 0

    RWRETURN(binarySize)


static RwStream *
def CollisionDataStreamWrite(stream, binaryLength, object, offset, size):
    collData: "RpCollisionData" = None

    RWFUNCTION(RWSTRING("CollisionDataStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)

    collData = RWPLUGINOFFSETCONST(RpCollisionData, object, offset)
    if collData.tree:
        version = RwEngineGetVersion()

        if not RwStreamWriteInt32(stream, (const RwInt32 *) version, len(RwInt32)):
            RWRETURN(None)

        if not _rpCollTreeStreamWrite(collData.tree, stream):
            RWRETURN(None)

    RWRETURN(stream)


static RwStream *
def CollisionDataStreamRead(stream, binaryLength, object, offset, size):
    version: "RwUInt32" = None
    collData: "RpCollisionData" = None

    RWFUNCTION(RWSTRING("CollisionDataStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)

    collData = RWPLUGINOFFSET(RpCollisionData, object, offset)

    # Get version
    if not RwStreamReadInt(stream, (RwInt32 *)&version, len(RwInt32)):
        RWRETURN(None)

    # Because we aren't passed the version from the chunk header, we
    # need to resort to this slight hack to deal with old data that
    # doesn't contain the version number. In this case the value
    # we've just read is actually the number of leaves in the partition
    # tree (restricted to 16bit number so doesn't clash with versions).
    if version < 0x36001:
        RwUInt32 numTriangles, numSplits
        failConv: "RwBool" = None
        bbox: "RwBBox" = None

        if not RwStreamReadInt(stream, (RwInt32 *)&numTriangles, len(RwInt32)):
            RWRETURN(None)

        if RwObjectGetType(object) == rpGEOMETRY:
            mt: "RpMorphTarget" = None
            sph: "RwSphere" = None

            mt = RpGeometryGetMorphTarget(object, 0)
            sph = RpMorphTargetGetBoundingSphere(mt)
            bbox.inf.x = sph.center.x - sph.radius
            bbox.inf.y = sph.center.y - sph.radius
            bbox.inf.z = sph.center.z - sph.radius
            bbox.sup.x = sph.center.x + sph.radius
            bbox.sup.y = sph.center.y + sph.radius
            bbox.sup.z = sph.center.z + sph.radius
        else:
            bbox = *RpWorldSectorGetTightBBox(object)

        numSplits = version - 1
        failConv = False
        collData.tree = _rpCollTreeStreamReadPre36001( stream, numTriangles, numSplits, bbox, failConv)

        if failConv:
            # Conversion failed, but don't return NULL, since we need to
            # give the app a chance to read in the rest of the stream and
            # rebuild collision data. We don't rebuild automatically since
            # that would add an object file dependency which we don't want
            RWRETURN(stream)
    else:
        if not RwStreamFindChunk(stream, rwID_COLLTREE, None, None):
            RWRETURN(None)

        collData.tree = _rpCollTreeStreamRead(stream)

    RWRETURN(collData.tree ? stream : None)

RwBool: "static" = None
def CollisionGeometryPluginAttach():
    result: "RwBool" = None
    offset: "RwInt32" = None

    RWFUNCTION(RWSTRING("CollisionGeometryPluginAttach"))

    _rpCollisionGeometryDataOffset =
    RpGeometryRegisterPlugin(len(RpCollisionData *), rwID_COLLISPLUGIN, CollisionDataConstructor, CollisionDataDestructor, None)

    result = (_rpCollisionGeometryDataOffset >= 0)

    if result:

        offset =
        RpGeometryRegisterPluginStream(rwID_COLLISPLUGIN, CollisionDataStreamRead, CollisionDataStreamWrite, CollisionDataStreamGetSize)

        result = (offset >= 0)


    RWRETURN(result)


RwBool: "static" = None
def CollisionWorldSectorPluginAttach():
    result: "RwBool" = None
    offset: "RwInt32" = None

    RWFUNCTION(RWSTRING("CollisionWorldSectorPluginAttach"))

    _rpCollisionWorldSectorDataOffset =
    RpWorldSectorRegisterPlugin(len(RpCollisionData *), rwID_COLLISPLUGIN, CollisionDataConstructor, CollisionDataDestructor, None)

    result = (_rpCollisionWorldSectorDataOffset >= 0)

    if result:

        offset = RpWorldSectorRegisterPluginStream(rwID_COLLISPLUGIN, CollisionDataStreamRead, CollisionDataStreamWrite, CollisionDataStreamGetSize)

        result = (offset >= 0)


    RWRETURN(result)


#
#
# Plugin to atomics
#

static void *
def CollisionAtomicInit(object, offset, size):
    RWFUNCTION(RWSTRING("CollisionAtomicInit"))

    # Collision atomic extension - holds a collision reference which is
    # updated when an atomic is intersected so that it can be eliminated if
    # later found in the same intersection test (due to attachment to
    # multiple world sectors).

    _rpCollisionAtomicRefMacro(object) = 0

    RWRETURN(object)



#


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


#
# ingroup rpcollis
# _rpCollisionGeometrySetCollTree
# attaches collision tree to a geometry.
#
# param geometry Pointer to the geometry.
# param collTree Pointer to the collTree (can be NULL).
#
# return Pointer to the geometry.
#
# see RpCollisionGeometryGetData
# see RpCollisionGeometryBuildData
# see RpCollisionGeometryDestroyData
# see RpCollisionGeometryQueryData
RpGeometry *
_rpCollisionGeometrySetCollTree(RpGeometry *geometry, RpCollTree *collTree)
    collData: "RpCollisionData" = None

    RWFUNCTION(RWSTRING("_rpCollisionGeometrySetCollTree"))
    RWASSERT(geometry)

    collData = _rpCollisionGeometryGetDataMacro(geometry)
    collData.tree = collTree

    RWRETURN(geometry)

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rpcollis
# \ref RpCollisionGeometryGetCollTree retrieves the collision
# tree attached to a geometry.
#
# \param geometry   Pointer to the geometry
#
# \return Pointer to the collision tree or NULL if the geometry
# has no collision tree attached.
#
# \note This function is a macro in release builds.
#
# \see RpCollisionGeometryBuildData
# \see RpCollisionGeometryDestroyData
# \see RpCollisionGeometryQueryData
# \see RpCollSectorLineItInit
# \see RpCollSectorBBoxItInit
# \see \ref rpcollisoverview
RpCollTree *
def RpCollisionGeometryGetCollTree(geometry):
    collData: "RpCollisionData" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionGeometryGetCollTree"))
    RWASSERT(geometry)

    collData = _rpCollisionGeometryGetDataMacro(geometry)
    RWRETURN(collData.tree)

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


#
# \ingroup rpcollis
# \ref RpCollisionGeometryDestroyData is called to destroy
# collision data for a geometry.
#
# The collision and world plug-ins must be attached before using this
# function. The header file rpcollis.h is required.
#
# \param geometry   Pointer to the geometry
#
# \return Pointer to the geometry if successful, NULL otherwise.
#
# \see RpCollisionPluginAttach
# \see RpCollisionGeometryBuildData
# \see RpCollisionGeometryQueryData
# \see \ref rpcollisoverview
#
RpGeometry *
def RpCollisionGeometryDestroyData(geometry):
    collData: "RpCollisionData" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionGeometryDestroyData"))
    RWASSERT(geometry)

    # Destroy any collision data
    collData = _rpCollisionGeometryGetDataMacro(geometry)
    if collData.tree:
        _rpCollTreeDestroy(collData.tree)
        collData.tree = None

    RWRETURN(geometry)


#
# \ingroup rpcollis
# \ref RpCollisionGeometryQueryData is called to query if
# collision data exists for the given geometry.
#
# The collision and world plug-ins must be attached before using this
# function. The header file rpcollis.h is required.
#
# \param geometry   Pointer to the geometry
#
# \return TRUE if collision data is present, FALSE otherwise.
#
# \see RpCollisionPluginAttach
# \see RpCollisionGeometryBuildData
# \see RpCollisionGeometryDestroyData
# \see RpCollisionGeometryGetCollTree
# \see \ref rpcollisoverview
#
RwBool
def RpCollisionGeometryQueryData(geometry):
    collData: "RpCollisionData" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionGeometryQueryData"))
    RWASSERT(geometry)

    collData = _rpCollisionGeometryGetDataMacro(geometry)
    RWRETURN(collData.tree != None)


#
# ingroup rpcollis
# _rpCollisionWorldSectorSetCollTree
# attaches collision tree to a world sector.
#
# param worldSector Pointer to the world sector
# param collTree Pointer to the collTree (can be NULL).
#
# return Pointer to the world sector.
#
# see RpCollisionWorldSectorGetCollTree
# see RpCollisionWorldSectorBuildData
# see RpCollisionWorldSectorDestroyData
# see RpCollisionWorldSectorQueryData
RpWorldSector *
_rpCollisionWorldSectorSetCollTree(RpWorldSector *worldSector, RpCollTree *collTree)
    collData: "RpCollisionData" = None

    RWFUNCTION(RWSTRING("_rpCollisionWorldSectorSetCollTree"))
    RWASSERT(worldSector)

    collData = _rpCollisionWorldSectorGetDataMacro(worldSector)
    collData.tree = collTree

    RWRETURN(worldSector)

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rpcollis
# \ref RpCollisionWorldSectorGetCollTree retrieves the collision
# tree attached to a world sector.
#
# \param worldSector   Pointer to the world sector
#
# \return Pointer to the collision tree or NULL if the world sector
# has no collision tree attached.
#
# \note This function is a macro in release builds.
#
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionWorldSectorDestroyData
# \see RpCollisionWorldSectorQueryData
# \see RpCollSectorLineItInit
# \see RpCollSectorBBoxItInit
# \see \ref rpcollisoverview
RpCollTree *
def RpCollisionWorldSectorGetCollTree(worldSector):
    collData: "RpCollisionData" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionWorldSectorGetCollTree"))
    RWASSERT(worldSector)

    collData = _rpCollisionWorldSectorGetDataMacro(worldSector)
    RWRETURN(collData.tree)

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


#
# \ingroup rpcollis
# \ref RpCollisionWorldSectorDestroyData is called to destroy
# collision data for a world sector.
#
# The collision and world plug-ins must be attached before using this
# function. The header file rpcollis.h is required.
#
# \param worldSector   Pointer to the world sector
#
# \return Pointer to the world sector if successful, NULL otherwise.
#
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionWorldSectorQueryData
# \see RpCollisionWorldBuildData
# \see RpCollisionWorldDestroyData
# \see RpCollisionWorldQueryData
# \see RpCollisionPluginAttach
# \see \ref rpcollisoverview
#
RpWorldSector *
def RpCollisionWorldSectorDestroyData(worldSector):
    collData: "RpCollisionData" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionWorldSectorDestroyData"))
    RWASSERT(worldSector)

    # Destroy any collision data
    collData = _rpCollisionWorldSectorGetDataMacro(worldSector)
    if collData.tree:
        _rpCollTreeDestroy(collData.tree)
        collData.tree = None

    RWRETURN(worldSector)


#
# \ingroup rpcollis
# \ref RpCollisionWorldSectorQueryData is called to query if
# collision data exists for the given world sector.
#
# The collision and world plug-ins must be attached before using this
# function. The header file rpcollis.h is required.
#
# \param worldSector   Pointer to the world sector
#
# \return TRUE if collision data is present, FALSE otherwise.
#
# \see RpCollisionPluginAttach
# \see RpCollisionWorldBuildData
# \see RpCollisionWorldQueryData
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionWorldSectorGetCollTree
# \see \ref rpcollisoverview
#
RwBool
def RpCollisionWorldSectorQueryData(worldSector):
    collData: "RpCollisionData" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionWorldSectorQueryData"))
    RWASSERT(worldSector)

    collData = _rpCollisionWorldSectorGetDataMacro(worldSector)
    RWRETURN(collData.tree != None)


static RpWorldSector *
def WorldSectorDestroyDataCallBack(worldSector, __RWUNUSED__):
    RWFUNCTION(RWSTRING("WorldSectorDestroyDataCallBack"))
    RWASSERT(worldSector)

    # Skip empty sectors
    if worldSector.numTriangles:
        RpCollisionWorldSectorDestroyData(worldSector)

    RWRETURN(worldSector)

#
# \ingroup rpcollis
# \ref RpCollisionWorldDestroyData is called to destroy the attached
# collision data for the given world.
#
# The collision and world plug-ins must be attached before using this
# function. The header file rpcollis.h is required.
#
# \param world   Pointer to the world
#
# \return Pointer to the world if successful, NULL otherwise.
#
# \see RpCollisionPluginAttach
# \see RpCollisionWorldBuildData
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionWorldSectorDestroyData
# \see \ref rpcollisoverview

RpWorld *
def RpCollisionWorldDestroyData(world):
    RWAPIFUNCTION(RWSTRING("RpCollisionWorldDestroyData"))
    RWASSERT(world)

    # Destroy collision tree for all sectors
    RpWorldForAllWorldSectors(world, WorldSectorDestroyDataCallBack, None)

    RWRETURN(world)



static RpWorldSector *
def WorldSectorQueryDataCallBack(worldSector, data):
    result = data

    RWFUNCTION(RWSTRING("WorldSectorQueryDataCallBack"))
    RWASSERT(worldSector)

    # Skip empty sectors
    if worldSector.numTriangles:
        if RpCollisionWorldSectorQueryData(worldSector):
            *result = True
            RWRETURN(None)

    RWRETURN(worldSector)

#
# \ingroup rpcollis
# \ref RpCollisionWorldQueryData is called to query for collision data for
# the given world.
#
# The result is TRUE if any world sectors contains collision data. FALSE if
# no world sectors contains collision data.
#
# The collision and world plug-ins must be attached before using this
# function. The header file rpcollis.h is required.
#
# \param world   Pointer to the world
#
# \return TRUE if collision data are present. FALSE otherwise.
#
# \see RpCollisionPluginAttach
# \see RpCollisionWorldBuildData
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionWorldSectorQueryData
# \see \ref rpcollisoverview

RwBool
def RpCollisionWorldQueryData(world):
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionWorldQueryData"))
    RWASSERT(world)

    # Assume no data.
    result = False

    # Query the collision tree for all sectors
    RpWorldForAllWorldSectors(world, WorldSectorQueryDataCallBack, result)

    RWRETURN(result)

#
# \ingroup rpcollis
# \ref RpCollisionPluginAttach is called by the application to indicate
# that the collision plugin should be used. The call
# to this function should be placed between \ref RwEngineInit and
# \ref RwEngineOpen and the world plugin must already be attached.
#
# The library rpcollis and the header file rpcollis.h are required.
#
# \return True on success, false otherwise
#
# \see RpWorldPluginAttach
# \see RpWorldForAllWorldSectorIntersections
# \see RpWorldForAllAtomicIntersections
# \see RpCollisionWorldForAllIntersections
# \see RpCollisionWorldSectorBuildData
# \see RpCollisionWorldBuildData
# \see RpAtomicForAllIntersections
# \see RpCollisionGeometryForAllIntersections
# \see RpCollisionGeometryBuildData
# \see \ref rpcollisoverview
RwBool
def RpCollisionPluginAttach():
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpCollisionPluginAttach"))

    # Global instance data
    _rpCollisionGlobalRefOffset =
    RwEngineRegisterPlugin(len(RwUInt32), rwID_COLLISPLUGIN, CollisionOpen, CollisionClose)

    result = (_rpCollisionGlobalRefOffset > 0)

    # Atomic plugin - for storing collision reference ID
    if result:
        _rpCollisionAtomicRefOffset =
        RpAtomicRegisterPlugin(len(RwInt32), rwID_COLLISPLUGIN, CollisionAtomicInit, None, None)

        result = (_rpCollisionAtomicRefOffset > 0)
        def CollisionWorldSectorPluginAttach() -> "&":
            and CollisionGeometryPluginAttach()

    RWRETURN(result)
