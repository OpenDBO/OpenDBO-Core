# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/bageomet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/bageomet.h` (613 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : bageomet.h                                                    *
# *
# Purpose : Geometry handling                                             *
# *

# #ifndef RWGEOMET_H  (preprocessor? i barely know her)
RWGEOMET_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from bamateri import *  # noqa: F403 (it is fine)
from bamatlst import *  # noqa: F403 (it is fine)
from bamesh import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Handling atomic's geometry
# Geometry describe objects, and are the building blocks for atomics
#
# Copyright (c) 1998 Criterion Software Ltd.


#
# Defines

# Type ID
rpGEOMETRY = 8

#
# \ingroup rpgeometry
# RpGeometryFlag
# Geometry type flags
#
# When creating a geometry, these flags can be OR'ed together to
# specify the format along with the rpGEOMETRYTEXCOORDSETS(n) macro if more
# than two sets of texture coordinates are required. See \ref RpGeometryCreate
# for more details.
#
# \see RpGeometryCreate().
class RpGeometryFlag(IntEnum):
    rpGEOMETRYTRISTRIP = 0x00000001
    /**<This geometry's meshes can be = auto()
    rendered as strips. = auto()
    \ref RpMeshSetTriStripMethod is = auto()
    used to change this method.*/ = auto()
    rpGEOMETRYPOSITIONS = 0x00000002
    /**<This geometry has positions */ = auto()
    rpGEOMETRYTEXTURED = 0x00000004
    /**<This geometry has only one set of = auto()
    texture coordinates. Texture = auto()
    coordinates are specified on a per = auto()
    vertex basis */ = auto()
    rpGEOMETRYPRELIT = 0x00000008
    /**<This geometry has pre-light colors */ = auto()
    rpGEOMETRYNORMALS = 0x00000010
    /**<This geometry has vertex normals */ = auto()
    rpGEOMETRYLIGHT = 0x00000020
    /**<This geometry will be lit */ = auto()
    rpGEOMETRYMODULATEMATERIALCOLOR = 0x00000040
    /**<Modulate material color = auto()
    with vertex colors = auto()
    (pre-lit + lit) */ = auto()

    rpGEOMETRYTEXTURED2 = 0x00000080
    /**<This geometry has at least 2 sets of = auto()
    texture coordinates. */ = auto()

    #
    # These above flags were stored in the flags field in an RwObject, they
    # are now stored in the flags file of the RpGeometry.

    rpGEOMETRYNATIVE = 0x01000000
    rpGEOMETRYNATIVEINSTANCE = 0x02000000

    rpGEOMETRYFLAGSMASK = 0x000000FF
    rpGEOMETRYNATIVEFLAGSMASK = 0x0F000000

    rpGEOMETRYFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpGeometryFlag = enum RpGeometryFlag

# Multi texture coordinate format specifier for RpGeometryCreate()
rpGEOMETRYTEXCOORDSETS = lambda _num: ((_num & 0xff) << 16)

#
# \ingroup rpgeometry
# RpGeometryLockMode
# Geometry lock flags
class RpGeometryLockMode(IntEnum):
    rpGEOMETRYLOCKPOLYGONS = 0x01
    /**<Lock the polygons (triangle list) */ = auto()
    rpGEOMETRYLOCKVERTICES = 0x02
    /**<Lock the vertex positional data */ = auto()
    rpGEOMETRYLOCKNORMALS = 0x04
    /**<Lock the vertex normal data */ = auto()
    rpGEOMETRYLOCKPRELIGHT = 0x08
    /**<Lock the pre-light values */ = auto()
    rpGEOMETRYLOCKTEXCOORDS = 0x10
    /**<Lock the texture coordinates set 1*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS1 = 0x10
    /**<Lock the texture coordinates set 1*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS2 = 0x20
    /**<Lock the texture coordinates set 2*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS3 = 0x40
    /**<Lock the texture coordinates set 3*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS4 = 0x80
    /**<Lock the texture coordinates set 4*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS5 = 0x0100
    /**<Lock the texture coordinates set 5*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS6 = 0x0200
    /**<Lock the texture coordinates set 6*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS7 = 0x0400
    /**<Lock the texture coordinates set 7*/ = auto()
    rpGEOMETRYLOCKTEXCOORDS8 = 0x0800
    /**<Lock the texture coordinates set 8*/ = auto()
    rpGEOMETRYLOCKTEXCOORDSALL = 0x0ff0
    /**<Lock all texture coordinate sets*/ = auto()
    rpGEOMETRYLOCKALL = 0x0fff
    /**<Combination of all the above */ = auto()

    rpGEOMETRYLOCKMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpGeometryLockMode = enum RpGeometryLockMode

# Convenience macro for generating a tex coord lock flag
rpGEOMETRYLOCKTEXCOORDSIDX = lambda _idx: (rpGEOMETRYLOCKTEXCOORDS1 << (_idx))


#
# Global Types

rpGeometryGlobals = struct rpGeometryGlobals

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpGeometryGlobals:
    self.geomFreeList: "RwFreeList" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpgeometry
# \struct RpGeometry
# Geometry object. This should be considered an opaque type.
# Use the RpGeometry API functions to access.
RpGeometry = struct RpGeometry

#
# \ingroup rpmorphtarget
# \struct RpMorphTarget
# Morph target -- vertex positions and normals.
# This should be considered an opaque type.
# Use RpMorphTarget API functions to access.
RpMorphTarget = struct RpMorphTarget

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpMorphTarget:
    self.parentGeom: "RpGeometry" = None
    self.boundingSphere: "RwSphere" = None
    self.verts: "RwV3d" = None
    self.normals: "RwV3d" = None
# #endif /* (!defined(DOXYGEN)) */

RpTriangle = struct RpTriangle

#
# \ingroup rpgeomtry
# \struct RpTriangle
# This type represents a triangle in a geometry specified
# by three indices into the geometry's vertex list (vertIndex)
# together with an  index in to the geometry's
# material list (matIndex) (see API function \ref RpGeometryGetTriangles)
@dataclass  # was a struct
class RpTriangle:
    self.vertIndex = [None] * 3  # was RwUInt16[3]
    /**< vertex indices */
    self.matIndex: "RwUInt16" = None
    /**< Index into material list */

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpGeometry:
    self.object: "RwObject" = None
    /* Generic type */

    self.flags: "RwUInt32" = None
    /* Geometry flags */

    self.lockedSinceLastInst: "RwUInt16" = None
    /* What has been locked since we last instanced - for re-instancing */
    RwInt16 refCount; /* Reference count (for keeping track of atomics referencing geometry) */

    RwInt32 numTriangles; /* Quantity of various things (polys, verts and morph targets) */
    self.numVertices: "RwInt32" = None
    self.numMorphTargets: "RwInt32" = None
    self.numTexCoordSets: "RwInt32" = None

    self.matList: "RpMaterialList" = None

    self.triangles: "RpTriangle" = None
    /* The triangles */

    self.preLitLum: "RwRGBA" = None
    /* The pre-lighting values */

    self.texCoords = [None] * rwMAXTEXTURECOORDS  # was RwTexCoords[rwMAXTEXTURECOORDS]
    /* Texture coordinates */

    self.mesh: "RpMeshHeader" = None
    /* The mesh - groups polys of the same material */

    self.repEntry: "RwResEntry" = None
    /* Information for an instance */

    self.morphTarget: "RpMorphTarget" = None
    /* The Morph Target */

    #@{ 20050513 DDonSS : Threadsafe
    # #if defined USE_THREADSAFE_GEOMETRY
    # #if defined WIN32
    self.criticalSection: "CRITICAL_SECTION" = None
    # #else // defined WIN32
    self.criticalSection: "void" = None
    # #endif // defined WIN32
    # #endif // defined USE_THREADSAFE_GEOMETRY

RpGeometryChunkInfo = struct RpGeometryChunkInfo
_rpGeometry = struct RpGeometryChunkInfo

@dataclass  # was a struct
class RpGeometryChunkInfo:
    self.format: "RwInt32" = None
    /* Compression flags and number of texture coord sets */

    self.numTriangles: "RwInt32" = None
    self.numVertices: "RwInt32" = None

    self.numMorphTargets: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */

# Callbacks

#
# \ingroup rpgeometry
# \ref RpGeometryCallBack represents the simple callback function for the \ref RpGeometry object.
# The callback may return NULL to terminate further callbacks on
# the geometry.
#
# \param  geometry   Pointer to the current geometry, supplied by iterator.
# \param  data       Pointer to developer-defined data structure.
#
# \return Pointer to the current geometry, or NULL If not found.
# typedef RpGeometry *(*RpGeometryCallBack)(RpGeometry *geometry, void *data)

#
# \ingroup rpgeometry
# \ref RpGeometrySortByMaterialCallBack
# \ref RpGeometrySortByMaterialCallBack is used by
# \ref RpGeometrySortByMaterial in order to preserve the validity of plugin
# data when the vertices in an \ref RpGeometry are sorted (and some possibly
# duplicated).
#
# A vertex map table is provided to the callback - this contains, for each
# vertex in the new geometry, the index of the corresponding vertex in the
# original geometry.
#
# \param  oldGeom           Pointer to the source geometry.
# \param  newGeom           Pointer to the new, sorted geometry.
# \param  remapTable        Pointer to the vertex map table
# \param  numberOfEntries   Number of vertices in the new
# geometry (size of the map table)
# typedef void (*RpGeometrySortByMaterialCallBack)(const RpGeometry *oldGeom, RpGeometry *newGeom, RwUInt16 *remapTable, RwUInt16 numberOfEntries)


#
# <macro/inline functionality

RpMorphTargetSetBoundingSphereMacro = lambda _mt, _sphere: None
(RwSphereAssign(&((_mt).boundingSphere), (_sphere)), (_mt))

RpMorphTargetGetBoundingSphereMacro = lambda _mt: None
(&((_mt).boundingSphere))

RpGeometryGetNumMorphTargetsMacro = lambda _geometry: None
((_geometry).numMorphTargets)

RpGeometryGetMorphTargetMacro = lambda _geometry, _index: None
(&((_geometry).morphTarget[(_index)]))

RpGeometryGetPreLightColorsMacro = lambda _geometry: None
((_geometry).preLitLum)

RpGeometryGetVertexTexCoordsMacro = lambda _geometry, _uvIndex: None
((_geometry).texCoords[(_uvIndex) - 1])

RpGeometryGetNumTexCoordSetsMacro = lambda _geometry: None
((_geometry).numTexCoordSets)

RpGeometryGetNumVerticesMacro = lambda _geometry: None
((_geometry).numVertices)

RpMorphTargetGetVerticesMacro = lambda _mt: None
((_mt).verts)

RpMorphTargetGetVertexNormalsMacro = lambda _mt: None
((_mt).normals)

RpGeometryGetTrianglesMacro = lambda _geometry: None
((_geometry).triangles)

RpGeometryGetNumTrianglesMacro = lambda _geometry: None
((_geometry).numTriangles)

RpGeometryGetMaterialMacro = lambda _geometry, _num: None
(((_geometry).matList.materials)[(_num)])

RpGeometryGetNumMaterialsMacro = lambda _geometry: None
((_geometry).matList.numMaterials)

RpGeometryGetFlagsMacro = lambda _geometry: None
((_geometry).flags)

RpGeometrySetFlagsMacro = lambda _geometry, _flags: None
(((_geometry).flags = (_flags)), (_geometry))


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RpMorphTargetSetBoundingSphere = lambda _geometry, _sphere: None
def RpMorphTargetSetBoundingSphereMacro(_geometry, _sphere):

    RpMorphTargetGetBoundingSphere = lambda _geometry: None
    def RpMorphTargetGetBoundingSphereMacro(_geometry):

        RpGeometryGetNumMorphTargets = lambda _geometry: None
        def RpGeometryGetNumMorphTargetsMacro(_geometry):

            RpGeometryGetMorphTarget = lambda _geometry, _index: None
            def RpGeometryGetMorphTargetMacro(_geometry, _index):

                RpGeometryGetPreLightColors = lambda _geometry: None
                def RpGeometryGetPreLightColorsMacro(_geometry):

                    RpGeometryGetVertexTexCoords = lambda _geometry, _uvIndex: None
                    def RpGeometryGetVertexTexCoordsMacro(_geometry, _uvIndex):

                        RpGeometryGetNumTexCoordSets = lambda _geometry: None
                        def RpGeometryGetNumTexCoordSetsMacro(_geometry):

                            RpGeometryGetNumVertices = lambda _geometry: None
                            def RpGeometryGetNumVerticesMacro(_geometry):

                                RpMorphTargetGetVertices = lambda _mt: None
                                def RpMorphTargetGetVerticesMacro(_mt):

                                    RpMorphTargetGetVertexNormals = lambda _mt: None
                                    def RpMorphTargetGetVertexNormalsMacro(_mt):

                                        RpGeometryGetTriangles = lambda _geometry: None
                                        def RpGeometryGetTrianglesMacro(_geometry):

                                            RpGeometryGetNumTriangles = lambda _geometry: None
                                            def RpGeometryGetNumTrianglesMacro(_geometry):

                                                RpGeometryGetMaterial = lambda _geometry, _num: None
                                                def RpGeometryGetMaterialMacro(_geometry, _num):

                                                    RpGeometryGetNumMaterials = lambda _geometry: None
                                                    def RpGeometryGetNumMaterialsMacro(_geometry):

                                                        RpGeometryGetFlags = lambda _geometry: None
                                                        def RpGeometryGetFlagsMacro(_geometry):

                                                            RpGeometrySetFlags = lambda _geometry, _flags: None
                                                            def RpGeometrySetFlagsMacro(_geometry, _flags):

                                                                # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                                                                #
                                                                # Function prototypes

                                                                # #ifdef    __cplusplus
                                                                extern "C"
    # #endif                          /* __cplusplus */

    # RWPUBLICEND

    # Opening and closing the geometry

    extern void *
    _rpGeometryClose(void *instance, RwInt32 offset, RwInt32 size)

    extern void *
    _rpGeometryOpen(void *instance, RwInt32 offset, RwInt32 size)

    extern RwPluginRegEntry *
    _rpGeometryGetTKListFirstRegEntry(void)

    # RWPUBLIC

    # Transforms geometry morph target vertices

    extern RpGeometry *
    RpGeometryTransform(RpGeometry *geometry, const RwMatrix *matrix)

    # Create geometry for a 'space' marker

    extern RpGeometry *
    RpGeometryCreateSpace(RwReal radius)

    # Morph targets - Accessing geometry contents

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    extern RpMorphTarget *
    RpMorphTargetSetBoundingSphere(RpMorphTarget *morphTarget, const RwSphere *boundingSphere)

    extern RwSphere *
    RpMorphTargetGetBoundingSphere(RpMorphTarget *morphTarget)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern const RpMorphTarget *
    RpMorphTargetCalcBoundingSphere(const RpMorphTarget *morphTarget, RwSphere *boundingSphere)

    RwInt32: "extern" = None
    RpGeometryAddMorphTargets(RpGeometry *geometry, RwInt32 mtcount)

    RwInt32: "extern" = None
    RpGeometryAddMorphTarget(RpGeometry *geometry)

    extern RpGeometry *
    RpGeometryRemoveMorphTarget(RpGeometry *geometry, RwInt32 morphTarget)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    RwInt32: "extern" = None
    RpGeometryGetNumMorphTargets(const RpGeometry *geometry)

    extern RpMorphTarget *
    RpGeometryGetMorphTarget(const RpGeometry *geometry, RwInt32 morphTarget)

    extern RwRGBA *
    RpGeometryGetPreLightColors(const RpGeometry *geometry)

    extern RwTexCoords *
    RpGeometryGetVertexTexCoords(const RpGeometry *geometry, RwTextureCoordinateIndex uvIndex)

    RwInt32: "extern" = None
    RpGeometryGetNumTexCoordSets(const RpGeometry *geometry)

    RwInt32: "extern" = None
    RpGeometryGetNumVertices (const RpGeometry *geometry)

    extern RwV3d *
    RpMorphTargetGetVertices(const RpMorphTarget *morphTarget)

    extern RwV3d *
    RpMorphTargetGetVertexNormals(const RpMorphTarget *morphTarget)

    extern RpTriangle *
    RpGeometryGetTriangles(const RpGeometry *geometry)

    RwInt32: "extern" = None
    RpGeometryGetNumTriangles(const RpGeometry *geometry)

    extern RpMaterial *
    RpGeometryGetMaterial(const RpGeometry *geometry, RwInt32 matNum)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern const RpGeometry *
    RpGeometryTriangleSetVertexIndices(const RpGeometry *geometry, RpTriangle *triangle, RwUInt16 vert1, RwUInt16 vert2, RwUInt16 vert3)

    extern RpGeometry *
    RpGeometryTriangleSetMaterial(RpGeometry *geometry, RpTriangle *triangle, RpMaterial *material)

    extern const RpGeometry *
    RpGeometryTriangleGetVertexIndices(const RpGeometry *geometry, const RpTriangle *triangle, RwUInt16 *vert1, RwUInt16 *vert2, RwUInt16 *vert3)

    extern RpMaterial *
    RpGeometryTriangleGetMaterial(const RpGeometry *geometry, const RpTriangle *triangle)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    RwInt32: "extern" = None
    RpGeometryGetNumMaterials(const RpGeometry *geometry)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern RpGeometry *
    RpGeometryForAllMaterials(RpGeometry *geometry, RpMaterialCallBack fpCallBack, void *pData)

    # Accessing the inards of geometry
    extern RpGeometry *
    RpGeometryLock(RpGeometry *geometry, RwInt32 lockMode)

    extern RpGeometry *
    RpGeometryUnlock(RpGeometry *geometry)

    #. 2006. 1. 16. Nonstopdj
    #. Geometry Critical Section external Lock/UnLock
    void: "extern" = None
    RpGeometryCSLock(RpGeometry *geometry)

    void: "extern" = None
    RpGeometryCSUnLock(RpGeometry *geometry)

    extern const RpGeometry *
    RpGeometryForAllMeshes(const RpGeometry *geometry, RpMeshCallBack fpCallBack, void *pData)

    # Creation and destruction
    extern RpGeometry *
    RpGeometryCreate(RwInt32 numVert, RwInt32 numTriangles, RwUInt32 format)

    RwBool: "extern" = None
    RpGeometryDestroy(RpGeometry *geometry)

    extern RpGeometry *
    RpGeometryAddRef(RpGeometry *geometry)

    # Attaching toolkits
    RwInt32: "extern" = None
    RpGeometryRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)

    RwInt32: "extern" = None
    RpGeometryRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RpGeometrySetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)

    RwInt32: "extern" = None
    RpGeometryGetPluginOffset(RwUInt32 pluginID)

    RwBool: "extern" = None
    RpGeometryValidatePlugins(const RpGeometry *geometry)

    # Binary format
    RwUInt32: "extern" = None
    RpGeometryStreamGetSize(const RpGeometry *geometry)

    extern const RpGeometry *
    RpGeometryStreamWrite(const RpGeometry *geometry, RwStream *stream)

    extern RpGeometry *
    RpGeometryStreamRead(RwStream *stream)

    extern RpGeometryChunkInfo *
    _rpGeometryChunkInfoRead(RwStream *stream, RpGeometryChunkInfo *geometryChunkInfo, RwInt32 *bytesRead)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    # Flags
    RwUInt32: "extern" = None
    RpGeometryGetFlags(const RpGeometry *geometry)

    extern RpGeometry *
    RpGeometrySetFlags(RpGeometry *geometry, RwUInt32 flags)

    # #endif

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

rpGeometryAddRef = lambda _geometry: None
def RpGeometryAddRef(_geometry):

    RpGeometryChunkInfoRead = lambda stream, geometryChunkInfo, bytesRead: None
    _rpGeometryChunkInfoRead(stream, geometryChunkInfo, bytesRead)

# RWPUBLICEND

# #endif                          /* RWGEOMET_H */
