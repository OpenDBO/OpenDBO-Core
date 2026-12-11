# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgcond/rtgcond.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtgcond/rtgcond.h` (402 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File :     rtgcond.h
#
# Abstract : Allows geometric (vertex and polygon) and attribute
# (uvs, prelights, etc.) operations in a simple function independent
# manner.
#
# Author: Adam James
#
# Copyright (c) 2002 Criterion Software Ltd.

# #ifndef RTGCOND_H  (preprocessor? i barely know her)
RTGCOND_H = True

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)

GCONDR1TOL = 0.0001 /* Geometry within self tolerance is touching */
GCONDZERO = 0.005 /* Virtual zero for results of cross products, for example */

# #if (!defined(DOXYGEN))

GCondLimits = struct GCondLimits
@dataclass  # was a struct
class GCondLimits:
    self.min: "RwReal" = None
    self.max: "RwReal" = None

GCondUVLimits = struct GCondUVLimits
@dataclass  # was a struct
class GCondUVLimits:
    self.u: "GCondLimits" = None
    self.v: "GCondLimits" = None

GCondMaterialData = struct GCondMaterialData
@dataclass  # was a struct
class GCondMaterialData:
    self.uvLimits = [None] * rwMAXTEXTURECOORDS  # was GCondUVLimits[rwMAXTEXTURECOORDS]

GCONDGETMATERIALDATA = lambda material: None
((GCondMaterialData *) \ ((material)+ \ GCondMaterialDataOffset))

GCONDGETCONSTMATERIALDATA = lambda material: None
((const GCondMaterialData *) \ ((material)+ \ GCondMaterialDataOffset))

# #endif /* (!defined(DOXYGEN)) */

# RWPUBLIC

#
# \defgroup rtgcond RtGCond
# \ingroup basicgeometry
#
# Geometry Conditioning toolkit for RenderWare Graphics.

#
# Global types

#
# \ingroup rtgcond
# \ref RtGCondFlag
#
# An enumeration of geometry attribute flags.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    rtGCONDNORMALS = 0x01, /**<has normals */
    rtGCONDTEXTURES = 0x02, /**<has texture coordinates */
    rtGCONDPRELIT = 0x04, /**<has luminance values */
    rtGCONDFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT



#
# typedef for struct \ref RtGCondParameters
RtGCondParameters = struct RtGCondParameters

#
# \ingroup rtgcond
# \struct RtGCondParameters
# Parameters used with provided geometry conditioning pipeline(s).
# They are initialized to default values using \ref RtGCondParametersInit.
#
@dataclass  # was a struct
class RtGCondParameters:
    self.flags: "RwInt32" = None
    /**< geometry attribute flags */

    self.weldThreshold: "RwReal" = None
    /**< positional threshold for vertex welding, -1.0 disables the test */
    self.angularThreshold: "RwReal" = None
    /**< angular threshold for vertex welding, in degrees, -1.0 disables the test */
    self.uvThreshold: "RwReal" = None
    /**< uv threshold for vertex welding, -1.0 disables the test */
    self.preLitThreshold: "RwReal" = None
    /**< prelight threshold for vertex welding, -1.0 disables the test */
    self.areaThreshold: "RwReal" = None
    /**< area threshold for removal of zero area polygons, -1.0 disables the test */

    self.uvLimitMin: "RwReal" = None
    /**< minimum limit for uv coords */
    self.uvLimitMax: "RwReal" = None
    /**< maximum limit for uv coords */
    self.texelLimits: "RwBool" = None
    /**< Specifies if texel based UV limits should be used */

    self.textureMode = [None] * rwMAXTEXTURECOORDS  # was RwTextureAddressMode[rwMAXTEXTURECOORDS]
    # < For each element set to rwTEXTUREADDRESSWRAP, weld vertices according to
    # mod(1) congruent texture coordinates
    # |0-1|0-1|0-1| -> |0-1|1-2|2-3| -> |0      3|

    self.polyNormalsThreshold: "RwReal" = None
    /**< fractional range which polygons normal area have to fall within to be welded, -1.0 disables the test */
    self.polyUVsThreshold: "RwReal" = None
    /**< fractional range which polygons uv area have to fall within to be welded, -1.0 disables the test */
    self.polyPreLitsThreshold: "RwReal" = None
    /**< fractional range which polygons prelit area have to fall within to be welded, -1.0 disables the test */

    self.decimationMode: "RwInt32" = None
    /**< Controls the way edge decimation proceeds, 1 is default, 2 is alternative */

    self.decimationPasses: "RwInt32" = None
    # < Determines the number of passes through the geometry looking for
    # opportunities to weld polygon pairs

    self.convexPartitioningMode: "RwInt32" = None
    # < Controls the way polygons are subdivided into triangles. Choose one
    # of \ref RtWingEdgePartitioning


#
# \ingroup rtgcond
# \ref RtGCondDestroyVertexUserdataCallBack is the type for the callback function
# for vertex destruction, for example, those welded
#
# \param pUserdata A handle to the userdata
#
# \return TRUE on success, FALSE otherwise
#
# \see RtGCondSetUserdataCallBacks
# typedef RwBool (*RtGCondDestroyVertexUserdataCallBack)(void **pUserdata)

#
# \ingroup rtgcond
# \ref RtGCondCloneVertexUserdataCallBack Callback for vertex
# cloning, for example, on unsharing
#
# \param pUserdataDst A handle to the userdata for the destination
# \param pUserdataSrc A handle to the userdata for the source
#
# \return TRUE on success, FALSE otherwise
#
# \see RtGCondSetUserdataCallBacks
# typedef RwBool (*RtGCondCloneVertexUserdataCallBack)(void **pUserdataDst, void **pUserdataSrc)

#
# \ingroup rtgcond
# \ref RtGCondInterpVertexUserdataCallBack Callback for vertex
# interpolation, for example, sliver removal
#
# \param pUserdataDst A handle to the userdata for the destination
# \param pUserdata1 A handle to the first source
# \param pUserdata2 A handle to the second source
# \param delta The delta between the two sources
#
# \return TRUE on success, FALSE otherwise
#
# \see RtGCondSetUserdataCallBacks
# typedef RwBool (*RtGCondInterpVertexUserdataCallBack)(void **pUserdataDst, void **pUserdata1, void **pUserdata2, RwReal delta)

#
# \ingroup rtgcond
# \ref RtGCondDestroyPolygonUserdataCallBack Callback for polygon
# destruction, for example, zero areas
#
# \param pUserdata A handle to the userdata
#
# \return TRUE on success, FALSE otherwise
#
# \see RtGCondSetUserdataCallBacks
# typedef RwBool (*RtGCondDestroyPolygonUserdataCallBack)(void **pUserdata)

#
# \ingroup rtgcond
# \ref RtGCondSplitPolygonUserdataCallBack Callback for polygon
# division, for example, convex partitioning
#
# \param pUserdataDst A handle to the userdata for the destination
# \param pUserdataSrc A handle to the userdata for the source
#
# \return TRUE on success, FALSE otherwise
#
# \see RtGCondSetUserdataCallBacks
# typedef RwBool (*RtGCondSplitPolygonUserdataCallBack)(void **pUserdataDst, void **pUserdataSrc)

#
# typedef for struct \ref RtGCondUserdataCallBacks
RtGCondUserdataCallBacks = struct RtGCondUserdataCallBacks

#
# \ingroup rtgcond
# \struct RtGCondUserdataCallBacks
# Collection of callbacks
@dataclass  # was a struct
class RtGCondUserdataCallBacks:
    self.cloneVertexUserdata: "RtGCondCloneVertexUserdataCallBack" = None
    /**< Callback on vertex cloning */
    self.interpVertexUserdata: "RtGCondInterpVertexUserdataCallBack" = None
    /**< Callback on vertex interpolation */
    self.splitPolygonUserdata: "RtGCondSplitPolygonUserdataCallBack" = None
    /**< Callback on polygon division */
    self.destroyVertexUserdata: "RtGCondDestroyVertexUserdataCallBack" = None
    /**< Callback on vertex destruction */
    self.destroyPolygonUserdata: "RtGCondDestroyPolygonUserdataCallBack" = None
    /**< Callback on polygon destruction */

RtGCondVertex = struct RtGCondVertex
#
# \ingroup rtgcond
# \struct RtGCondVertex
# Holds data for each vertex.
#
@dataclass  # was a struct
class RtGCondVertex:
    self.position: "RwV3d" = None
    /**< World space vertex position */
    self.index: "RwInt32" = None
    /**< unique id */
    self.normal: "RwV3d" = None
    /**< World space vertex normal */
    self.preLitCol: "RwRGBA" = None
    /**< Prelight color */
    self.matIndex: "RwInt32" = None
    /**< Vertex material index */
    self.brauxIndices: "RwInt32" = None
    /**< Internal use only. */
    self.numBrauxIndices: "RwInt32" = None
    /**< Internal use only. */
    self.pUserData: "void" = None
    /**< Pointer to unspecified per vertex user data */
    self.texCoords = [None] * rwMAXTEXTURECOORDS  # was RwTexCoords[rwMAXTEXTURECOORDS]
    /**< Vertex texture coordinates */

RtGCondPolygon = struct RtGCondPolygon
#
# \ingroup rtgcond
# \struct RtGCondPolygon
# Holds data for each polygon.
#
@dataclass  # was a struct
class RtGCondPolygon:
    self.id: "RwInt32" = None
    /**< unique id */
    self.matIndex: "RwInt32" = None
    /**< The material index */

    self.indices: "RwInt32" = None
    /**< contiguous list of vertex indices */
    self.numIndices: "RwInt32" = None
    /**< number of vertex indices */

    self.pUserData: "void" = None
    /**< Pointer to unspecified per polygon user data */
    self.pInternalData: "void" = None
    /**< Internal use only */

RtGCondGeometryList = struct RtGCondGeometryList
#
# \ingroup rtgcond
# \struct RtGCondGeometryList
# Container for vertices and polygons
#
@dataclass  # was a struct
class RtGCondGeometryList:
    self.matList: "RpMaterialList" = None
    /**< Material list */
    self.numUVs: "RwInt32" = None
    /**< Number of UV sets in the geometry */

    self.vertices: "RtGCondVertex" = None
    /**< Vertex list */
    self.numVertices: "RwInt32" = None
    /**< Number of vertices in list */

    self.polygons: "RtGCondPolygon" = None
    /**< Polygon list */
    self.numPolygons: "RwInt32" = None
    /**< Number of polygons in list */

# typedef void (*RtGCondGeometryConditioningPipeline) (RtGCondGeometryList *geometryList)
GCUserDataCallBacks: "RtGCondUserdataCallBacks" = None


#
# Function prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    void: "extern" = None
    RtGCondSetUserdataCallBacks(RtGCondCloneVertexUserdataCallBack cloneVertexUserdataCB, RtGCondInterpVertexUserdataCallBack interpVertexUserdataCB, RtGCondSplitPolygonUserdataCallBack splitPolygonUserdataCB, RtGCondDestroyVertexUserdataCallBack destroyVertexUserdataCB, RtGCondDestroyPolygonUserdataCallBack destroyPolygonUserdataCB)

    extern void RtGCondSetGeometryConditioningPipeline( RtGCondGeometryConditioningPipeline pipeline)
    RtGCondGeometryConditioningPipeline: "extern" = None
    RtGCondGetGeometryConditioningPipeline( void )
    extern void RtGCondApplyGeometryConditioningPipeline(RtGCondGeometryList *geometryList)

    # Pipeline node functions...
    extern void RtGCondSnapPipelineNode(RtGCondGeometryList *geometryList, RwReal weldThreshold)
    extern void RtGCondSnapUVsPipelineNode(RtGCondGeometryList *geometryList, RwReal weldThreshold)
    extern void RtGCondCullZeroAreaPolygonsPipelineNode(RtGCondGeometryList *geometryList, RwReal areaThreshold)
    extern void RtGCondLimitUVsPipelineNode(RtGCondGeometryList * geometryList, RwReal limitUVMin, RwReal limitUVMax, RwBool texelLimits)
    extern void RtGCondRemapVerticesPipelineNode(RtGCondGeometryList * geometryList)
    extern void RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode( RtGCondGeometryList* geometryList)
    extern RwBool RtGCondUnshareVerticesPipelineNode(RtGCondGeometryList *geometryList)
    extern void RtGCondRemoveSliversPipelineNode(RtGCondGeometryList* geometryList)
    extern void RtGCondRemoveIdenticalPolygonsPipelineNode(RtGCondGeometryList* geometryList)
    extern void RtGCondSortVerticesOnMaterialPipelineNode(RtGCondGeometryList * geometryList)
    extern RwInt32 *RtGCondWeldVerticesPipelineNode(RtGCondGeometryList *geometryList, RwReal weldThreshold, RwReal normalWeldThreshold, RwReal uvThreshold, RwReal preLitThreshold, RwBool ignoreTextures, RwBool remap, RwBool implicit, RwBool averageAttributes)
    extern void RtGCondBuildNormalsPipelineNode(RtGCondGeometryList * geometryList)

    # Supplied pipelines...
    extern RwBool RtGCondFixAndFilterGeometryPipeline(RtGCondGeometryList *geometryList)
    extern RwBool RtGCondDecimateAndWeldGeometryPipeline(RtGCondGeometryList *geometryList)

    # Allocation functions.
    extern RwBool RtGCondAllocateVertices(RtGCondGeometryList* geometryList, RwInt32 num)
    extern RwBool RtGCondReallocateVertices(RtGCondGeometryList* geometryList, RwInt32 num)
    extern RwBool RtGCondAllocatePolygons(RtGCondGeometryList* geometryList, RwInt32 num)
    extern RwBool RtGCondReallocatePolygons(RtGCondGeometryList* geometryList, RwInt32 num)
    extern RwBool RtGCondAllocateIndices(RtGCondPolygon* polygon, RwInt32 num)
    extern RwBool RtGCondReallocateIndices(RtGCondPolygon* polygon, RwInt32 num)

    # Parameter functions.
    extern void RtGCondParametersInit(RtGCondParameters* gcParams)
    extern void RtGCondParametersSet(RtGCondParameters* gcParams)
    RtGCondParameters: "extern" = None
    *RtGCondParametersGet(void)

    # Utility functions.
    extern RwBool RtGCondNormalize(RwV3d* vec)
    extern RwReal RtGCondLength(RwV3d* vec)
    extern RwReal RtGCondAreaOfPolygon(RtGCondGeometryList* geometryList, RtGCondPolygon* polygon)
    extern void _rtGCondCopyVertexInfo(RtGCondVertex* from, RtGCondVertex* to, RwInt32 index)
    extern void RtGCondFreeIndices(RtGCondPolygon* polygon)
    extern void RtGCondFreeVertices(RtGCondGeometryList* geometryList)
    extern void RtGCondFreePolygons(RtGCondGeometryList* geometryList)
    extern void _rtGCondDestroyVertexPolygonReference(RtGCondGeometryList* geometryList)
    extern void _rtGCondCreateVertexPolygonReference(RtGCondGeometryList* geometryList, RwInt32* remapper)
    extern RwBool RtGCondColinearVertices(RwV3d* v1, RwV3d* v2, RwV3d* v3, RwBool strictOrder, RwReal tol)
    extern RwBool RtGCondVectorsEqual(RwV3d* v1, RwV3d* v2, RwReal tol)
    extern void RtGCondGroundUVs(RtGCondGeometryList * geometryList)

    extern RwBool RtGCondInitialize(void)
    extern void RtGCondMaterialGetUVLimits(RpMaterial *mat, RwInt32 uvSet, RwReal *uMin, RwReal *uMax, RwReal *vMin, RwReal *vMax)
    extern void RtGCondMaterialSetUVLimits(RpMaterial *mat, RwInt32 uvSet, RwReal uMin, RwReal uMax, RwReal vMin, RwReal vMax)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

_rtImportBuildSectorGetWeldThresholdPositional = lambda : None
_rtGCondGetWeldThresholdPositional()

_rtImportBuildSectorGetWeldThresholdAngular = lambda : None
_rtGCondGetWeldThresholdAngular()

_rtImportBuildSectorSetWeldThresholdPositional = lambda _componentThreshold: None
_rtGCondSetWeldThresholdPositional(_componentThreshold)

_rtImportBuildSectorSetWeldThresholdAngular = lambda _cosineThreshold: None
_rtGCondSetWeldThresholdAngular(_cosineThreshold)

# #endif /* RTGCOND_H */

# RWPUBLICEND
