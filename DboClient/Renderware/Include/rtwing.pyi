# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtwing.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtwing.h` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : rtwing.h                                                      *
# *
# Purpose : Winged-edge (half-edge) algorithms                            *
# *

# #ifndef RTWING_H  (preprocessor? i barely know her)
RTWING_H = True

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rtimport import *  # noqa: F403 (it is fine)
from rtgcond import *  # noqa: F403 (it is fine)

# RWPUBLIC


#
# Defines

#
# \defgroup rtwing RtWing
# \ingroup basicgeometry
#
# Winged edge/half-edge toolkit for RenderWare Graphics.


#
# Typedefs
RtWings = struct RtWings
/* container for the faces, vertices and edges */
RtWingFace = struct RtWingFace
RtWingVertex = struct RtWingVertex
RtWingEdge = struct RtWingEdge

#
# \ingroup rtwing
# \struct RtWingFace
# Holds data for each face in the winged edge data structure.
@dataclass  # was a struct
class RtWingFace:
    self.edge: "RtWingEdge" = None
    /**< pointer to one of the edges */
    self.polygonInfo: "RtGCondPolygon" = None
    /**< pointer to RtGCond polygon rep. */
    self.normal: "RwV3d" = None
    /**< INTERNAL USE ONLY */
    self.value: "RwReal" = None
    /**< INTERNAL USE ONLY */

#
# \ingroup rtwing
# \struct RtWingVertex
# Holds data for each vertex in the winged edge data structure.
@dataclass  # was a struct
class RtWingVertex:
    self.edge: "RtWingEdge" = None
    /**< pointer to one of the edges */
    self.vertexInfo: "RtGCondVertex" = None
    /**< pointer to RtGCond vertex rep. */
    self.value: "RwReal" = None
    /**< INTERNAL USE ONLY */

#
# \ingroup rtwing
# \ref RtWingEdgeNeighborRelation
#
# An enumeration that tags an edge with neighbor information to help
# queries and filter operations.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    rtWINGEDGENULL = 0, /**< The edge has no neighbor */
    rtWINGEDGECREASE, /**< The edge has a neighbor with mismatching attributes, e.g. face normal or material */
    rtWINGEDGECONTINUOUS, /**< The edge has a neighbor with matching attributes */
    rtWINGEDGEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtWingEdgeNeighborRelation

#
# \ingroup rtwing
# \ref RtWingEdgePartitioning
#
# An enumeration that provides a value for the convex partitioner.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    rtWINGEDGEPARTITIONFAN = 0, /**< Polygon is partitioned to help tri-fanning */
    rtWINGEDGEPARTITIONTACK, /**< Polygon is partitioned to help tri-stripping */
    rtWINGEDGEPARTITIONEAR, /**< Polygon is partitioned successfully if concave */
    rtWINGEDGEPARTITIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtWingEdgePartitioning

#
# \ingroup rtwing
# \ref RtWingDecimationApproach
#
# An enumeration that provides a value for edge decimation. Note, this is only
# a tie-breaker and should not be considered a high control priority.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    rtWINGEDGEDECIMATIONFEW = 0, /**< Polygon is partitioned to reduce triangles */
    rtWINGEDGEDECIMATIONSMALL, /**< Polygon is partitioned to reduce size */
    rtWINGEDGEDECIMATIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtWingDecimationApproach

#
# \ingroup rtwing
# \struct RtWingEdge
# Holds data for each edge in the winged edge data structure.
@dataclass  # was a struct
class RtWingEdge:
    self.neighbor: "RtWingEdge" = None
    /**< pointer to neighbor, if any */
    self.neighborRelation: "RtWingEdgeNeighborRelation" = None
    /**< relationship info */

    self.vertex: "RtWingVertex" = None
    /**< pointer to vertex */
    self.face: "RtWingFace" = None
    /**< pointer to face */

    self.next: "RtWingEdge" = None
    /**< pointer to next edge */
    RtWingEdge* prev; /**< pointer to previous edge (non-manifold requirement) */

    self.value: "RwReal" = None
    /**< INTERNAL USE ONLY */

#
# \ingroup rtwing
# \struct RtWings
# Wrapper for wing each faces, edges and vertices.
@dataclass  # was a struct
class RtWings:
    self.wingFaces: "RtWingFace" = None
    /**< contiguous list of faces */
    RwInt32 wingFacesSize; /**< number of (space allocated for) faces */
    self.wingVertices: "RtWingVertex" = None
    /**< contiguous list of vertices */
    RwInt32 wingVerticesSize; /**< number of (space allocated for) vertices */
    self.wingEdges: "RtWingEdge" = None
    /**< contiguous list of edges */
    RwInt32 wingEdgesSize; /**< number of (space allocated for) edges */

# typedef RtWingEdge*
(*RtWingEdgeCallBack) (RtWingEdge* wingEdge, void* userData)
# typedef RtWingFace*
(*RtWingFaceCallBack) (RtWingFace* wingFace, void* userData)
# typedef RtWingVertex*
(*RtWingVertexCallBack) (RtWingVertex* wingVertex, void* userData)

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    extern RtWingFace *RtWingFaceForAllEdges(RtWingFace* wingFace, RtWingEdgeCallBack callBack, void* userData)
    extern RtWingFace *RtWingFaceForAllFaces(RtWingFace* wingFace, RtWingFaceCallBack callBack, void* userData)
    extern RtWingVertex *RtWingVertexForAllEdges(RtWingVertex* wingVertex, RtWingEdgeCallBack callBack, void* userData)
    extern RtWingVertex *RtWingVertexForAllFaces(RtWingVertex* wingVertex, RtWingFaceCallBack callBack, void* userData)

    void RtWingMatchUVsAndPromoteContinuity(RtWings* wings, RtGCondGeometryList* geometryList)
    void RtWingUpdateInternalRepresentation(RtWingFace* face, RtWingEdge* edge, RtWingVertex* vertex)

    extern RwBool RtWingCreate(RtWings* wings, RtGCondGeometryList* geometryList)
    extern void RtWingEdgeDecimation(RtWings* wings, RtGCondGeometryList *geometryList)
    extern void RtWingDestroy(RtWings* wings)
    extern void RtWingPartitionPolygon(RtWings* wings, RtWingFace* face, RtGCondGeometryList* geometryList, RtWingEdgePartitioning how, RwInt32 ctr)
    extern void RtWingConvexPartitioning(RtWings* wings, RtGCondGeometryList *geometryList, RtWingEdgePartitioning how)
    extern RtWingEdge *RtWingReallocateWingEdges(RtWings* wings, RwInt32 extraEdges)
    extern RtWingVertex *RtWingReallocateWingVertices(RtWings* wings, RtGCondGeometryList *geometryList, RwInt32 extraVertices)
    extern RtWingFace *RtWingReallocateWingFaces(RtWings* wings, RtGCondGeometryList *geometryList, RwInt32 extraFaces)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# #endif                          /* RTWING_H */

# RWPUBLICEND
