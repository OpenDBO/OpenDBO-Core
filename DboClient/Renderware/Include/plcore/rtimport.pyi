# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtimport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtimport.h` (1303 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rtimport.h                                                    *
# *
# Purpose : World handling functions.                                     *
# *

# #ifndef RTIMPORT_H  (preprocessor? i barely know her)
RTIMPORT_H = True

# #if (defined(RWDEBUG) && defined(RWVERBOSE))
RWMONITOR = lambda _x: RWMESSAGE(_x)
# #endif /* (defined(RWDEBUG) && defined(RWVERBOSE)) */

# #if (!defined(RWMONITOR))
RWMONITOR = lambda _x: /* No op */
# #endif /* (!defined(RWMONITOR)) */

#
# \defgroup rtworldimport RtWorldImport
# \ingroup basicgeometry
#
# World Import Toolkit for RenderWare.

#
# \defgroup selectors RtWorldImportPartitionSelectors
# \ingroup rtworldimport
#
# The set of provided RtWorldImportPartitionSelectors:
# Selects a good partition by calling one of the
# \ref iterators and then
# one of the \ref evaluators to
# see which is best.

#
# \defgroup iterators RtWorldImportPartitionIterators
# \ingroup rtworldimport
#
# The set of provided RtWorldImportPartitionIterators:
# Iterates through a set of candidate partitions, possibly
# using the geometric information in the build sector, or perhaps
# using some other criteria.

#
# \defgroup evaluators RtWorldImportPartitionEvaluators
# \ingroup rtworldimport
#
# The set of provided RtWorldImportPartitionEvaluators:
# Uses a combination of statistics, build sector, build status, and
# possibly other criteria to evaluate a partition. While the value
# returned can be any real value, all provided evaluators are return
# lower values for better partitioners, and are in the range [0..1]
# where appropriate

#
# \defgroup terminators RtWorldImportPartitionTerminators
# \ingroup rtworldimport
#
# The set of provided RtWorldImportPartitionTerminators:
# Checks given criteria about the statistics, build sector, build status, and
# possibly other criteria to see whether the building process should be
# allowed to terminate, or whether more parititoning is necessary.

#
# \defgroup kd RtWorldImportGuideKD
# \ingroup rtworldimport
#
# Tools to manipulate the \ref RtWorldImportGuideKDTree that is used to
# manually build the sectors of a world.

#
# \defgroup hints RtWorldImportHints
# \ingroup rtworldimport
#
# Tools to aid the build process by giving hints as to what geometry should
# not be split, and what geometry makes for a good partitioning guide.

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rtgcond import *  # noqa: F403 (it is fine)
from rtimport.rpe________.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Defines

# Progress callback message types
rtWORLDIMPORTPROGRESSBSPBUILDSTART = 0
rtWORLDIMPORTPROGRESSBSPBUILDUPDATE = 1
rtWORLDIMPORTPROGRESSBSPBUILDEND = 2
rtWORLDIMPORTPROGRESSBSPCOMPRESSSTART = 3
rtWORLDIMPORTPROGRESSBSPCOMPRESSUPDATE = 4
rtWORLDIMPORTPROGRESSBSPCOMPRESSEND = 5

#
# \ingroup rtworldimport
# \def rtWORLDIMPORTINVALIDPARTITION
#
# This value means that no partition was found, or that the partition was
# invalid or impractical. The value represents infinity.
rtWORLDIMPORTINVALIDPARTITION = RwRealMAXVAL


#
# Global types
# #if (!defined(DOXYGEN))
RtWorldImportVertex = struct RtWorldImportVertex

RtWorldImportBuildVertex = struct RtWorldImportBuildVertex

# Internal use only
RtWorldImportVertexState = union RtWorldImportVertexState

# Internal use only
class RtWorldImportVertexState:
    # clipFlags, two types, first is based on partition only, 2nd is
    # also based on partition, but takes overlaps into consideration. i.e.
    # number splits is usually higher in clipFlags[0] than [1]
    self.clipFlags = [None] * 2  # was RwInt32[2]
    /* Internal use only */
    self.forwardingAddress: "RwInt32" = None
    /* Internal use only */
    self.vpVert: "RtWorldImportVertex" = None
    /* Internal use only */
    self.vpBuildVert: "RtWorldImportBuildVertex" = None
    /* Internal use only */
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rtworldimport
# \struct RtWorldImportVertex
# Holds data for each vertex in the import world.
#
@dataclass  # was a struct
class RtWorldImportVertex:
    self.OC: "RwV3d" = None
    /**< World space vertex position */
    self.normal: "RwV3d" = None
    /**< World space vertex normal */
    self.preLitCol: "RwRGBA" = None
    /**< Vertex Prelight color */
    self.texCoords = [None] * rwMAXTEXTURECOORDS  # was RwTexCoords[rwMAXTEXTURECOORDS]
    # < Vertex texture coordinates
    self.state: "RtWorldImportVertexState" = None
    /**< Internal use only */
    self.matIndex: "RwInt32" = None
    /**< Vertex material index */
    self.pUserdata: "void" = None
    /**< Pointer to unspecified per vertex user data */

RtWorldImportBuildPolyInfo = struct RtWorldImportBuildPolyInfo
#
# \ingroup rtworldimport
# \struct RtWorldImportBuildPolyInfo
#
# Information about a polygon
@dataclass  # was a struct
class RtWorldImportBuildPolyInfo:
    self.matIndex: "RwInt16" = None
    # < The material index
    self.clipFlags: "RwUInt8" = None
    # < Clipping flags
    self.hasAlpha: "RwUInt8" = None
    # < Alpha status
    self.pUserdata: "void" = None
    # < Userdata

RtWorldImportBuildVertexMode = union RtWorldImportBuildVertexMode
#
# \ingroup rtworldimport
# \struct RtWorldImportBuildVertexMode
#
# Mode of the vertex.
#
class RtWorldImportBuildVertexMode:
    self.vpVert: "RtWorldImportVertex" = None
    # < The vertex
    self.index: "RwInt32" = None
    # < The index

#
# \ingroup rtworldimport
# \struct RtWorldImportBuildVertex
#
# A list of polygons as a list of vertices where the end of poly boundary
# is marked by mode.vpVert == NULL.
#
@dataclass  # was a struct
class RtWorldImportBuildVertex:
    self.mode: "RtWorldImportBuildVertexMode" = None
    # < The mode of the element

    self.pinfo: "RtWorldImportBuildPolyInfo" = None
    # < we store some poly info in the end marker of a boundary

# NB Merged RtWorldImportPartition with RtWorldImportBuildClipStatistics because
# there was a unique one-to-one relationship between them, and it made things easier
# just updating one stucture, without having to update both in sequence...


RtWorldImportBuildClipStatistics = struct RtWorldImportBuildClipStatistics

#
# \ingroup rtworldimport
# \struct RtWorldImportBuildClipStatistics
#
# Holds statistics about a partition or candidate partition during
# the build process.
@dataclass  # was a struct
class RtWorldImportBuildClipStatistics:
    self.numPotentialSplit: "RwInt32" = None
    # < The number of polygons split by the partition,
    # disregarding overlaps

    self.numPotentialLeft: "RwInt32" = None
    # < The number of potential polygons and fragments on the
    # left of the partition, disregarding overlaps

    self.numPotentialRight: "RwInt32" = None
    # < The number of potential polygons and fragments on the
    # right of the partition, disregarding overlaps


    self.numActualSplit: "RwInt32" = None
    # < The number of polygons split by the partition

    self.numActualLeft: "RwInt32" = None
    # < The number of polygons and fragments on the
    # left of the partition

    self.numActualRight: "RwInt32" = None
    # < The number of polygons and fragments on the
    # right of the partition


    self.numMaterialLeft: "RwInt32" = None
    # < The number of materials on the left of the partition

    self.numMaterialRight: "RwInt32" = None
    # < The number of materials on the right of the partition

    self.numMaterialSplits: "RwInt32" = None
    # < The number of materials split by the partition


    self.numMaterialSector: "RwInt32" = None
    # < The total number of materials in the sector containing
    # the partition


    self.overlapLeft: "RwReal" = None
    # < The actual, relative size of the overlap on the left of the partition

    self.overlapRight: "RwReal" = None
    # < The actual, relative size of the overlap on the right of the partition

#
# typedef for struct RtWorldImportPartition
RtWorldImportPartition = struct RtWorldImportPartition

#
# \ingroup rtworldimport
# \struct RtWorldImportPartition
#
# A partitioning plane.
@dataclass  # was a struct
class RtWorldImportPartition:
    self.type: "RwInt32" = None
    # < Plane type, i.e. 0,4,8 for being normal to the x,y,z axes respectively.

    self.value: "RwReal" = None
    # < The distance of the plane from the origin

    self.maxLeftValue: "RwReal" = None
    # < The maximum value of the left face of the overlap. This is derived
    # from the maxOverlapPercent value in \ref RtWorldImportParameters

    self.maxRightValue: "RwReal" = None
    # < The maximum value of the right face of the overlap. This is derived
    # from the maxOverlapPercent value in \ref RtWorldImportParameters

    self.buildStats: "RtWorldImportBuildClipStatistics" = None
    # < The statistics for the partition

#
# typedef for struct \ref RtWorldImportGuideKDTree
RtWorldImportGuideKDTree = struct RtWorldImportGuideKDTree


#
# \ingroup rtworldimport
# \struct RtWorldImportGuideKDTree
# Represents the structure of a binary tree with
# no contents per se. It is used to build a BSP in a user specified
# manner instead of using any heuristic.
#
@dataclass  # was a struct
class RtWorldImportGuideKDTree:
    self.partition: "RtWorldImportPartition" = None
    # < A partitioning plane

    self.bbox: "RwBBox" = None
    # < Bounding box of the sector or super-sector

    self.parent: "RtWorldImportGuideKDTree" = None
    # < Pointer to its parent

    self.order: "RwInt32" = None
    # < Relationship information - 0 for left child, 1 for right child

    self.left: "RtWorldImportGuideKDTree" = None
    # < Left child

    self.right: "RtWorldImportGuideKDTree" = None
    # < Right child

_rtWorldImportGuideKDStackElement = struct _rtWorldImportGuideKDStackElement

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class _rtWorldImportGuideKDStackElement:
    self.terminal: "RwBool" = None
    self.node: "RtWorldImportGuideKDTree" = None
    self.next: "_rtWorldImportGuideKDStackElement" = None

_rtWorldImportGuideKDStack = struct _rtWorldImportGuideKDStack

@dataclass  # was a struct
class _rtWorldImportGuideKDStack:
    self.top: "_rtWorldImportGuideKDStackElement" = None
    self.current: "_rtWorldImportGuideKDStackElement" = None
    self.bottom: "_rtWorldImportGuideKDStackElement" = None
# #endif /* (!defined(DOXYGEN)) */

#
# typedef for struct RtWorldImportBuildSector
RtWorldImportBuildSector = struct RtWorldImportBuildSector

#
# \ingroup rtworldimport
# \struct RtWorldImportBuildSector
#
# Holds information about the sector that is being subdivided
@dataclass  # was a struct
class RtWorldImportBuildSector:
    self.type: "RwInt32" = None
    # < Sector type (so can handle in an RpWorld)

    self.vertices: "RtWorldImportVertex" = None
    # < A pointer to the list of vertices

    self.numVertices: "RwInt32" = None
    # < The number of vertices

    self.boundaries: "RtWorldImportBuildVertex" = None
    # < A list of boundaries \see RtWorldImportBuildVertex

    self.numBoundaries: "RwInt32" = None
    # < The number of boundaries

    self.numPolygons: "RwInt32" = None
    # < The number of polygons (triangles)

    self.boundingBox: "RwBBox" = None
    # < Sector's bounding box

    self.overlap: "RwReal" = None
    # < The percentage that the sector overlaps with its neighbor

    self.maxNumMaterials: "RwUInt32" = None
    # < Maximum number of materials in the in the world

#
# typedef for struct RtWorldImportBuildStatus
RtWorldImportBuildStatus = struct RtWorldImportBuildStatus

#
# \ingroup rtworldimport
# \struct RtWorldImportBuildStatus
# World Import Build Status Structure
# Used to store the current tree's build status
@dataclass  # was a struct
class RtWorldImportBuildStatus:
    self.depth: "RwInt32" = None
    /**< current depth in the tree */

RwRGBAUInt32 = struct RwRGBAUInt32


#
# Holds data for each triangle in the import world.
RtWorldImportTriangle = struct RtWorldImportTriangle

#
# \ingroup rtworldimport
# \struct RtWorldImportTriangle
# Holds data for each triangle in the import world.
#
# \see RtWorldImportTriangle
@dataclass  # was a struct
class RtWorldImportTriangle:
    self.matIndex: "RwInt32" = None
    /**< Index into material list */
    self.vertIndex = [None] * 3  # was RwInt32[3]
    /**< Indices into vertex list */
    self.pUserdata: "void" = None
    /**< Pointer to unspecified per triangle user data */




#
# typedef for struct RtWorldImportBBoxHintDesc
RtWorldImportBBoxHintDesc = struct RtWorldImportBBoxHintDesc
#
# \ingroup rtworldimport
# \struct RtWorldImportBBoxHintDesc
# Bounding box hints and (priority) values used to control the world
# sectorization process.
@dataclass  # was a struct
class RtWorldImportBBoxHintDesc:
    RwBBox bBox; /**< The (necessarily orthogonal) bounding box */
    RwReal value; /**< The value or priority of the hint (highest is most important) */

#
# typedef for struct RtWorldImportHints
RtWorldImportHints = struct RtWorldImportHints

#
# \ingroup rtworldimport
# \struct RtWorldImportHints
# Bounding box hints used to control the world sectorization process.
# \see RtWorldImportHintsSetGroup
@dataclass  # was a struct
class RtWorldImportHints:
    self.boundingBoxes: "RtWorldImportBBoxHintDesc" = None
    /**< The bounding box hints */
    self.numBoundingBoxes: "RwInt32" = None
    /**< The number of bounding box hints */


#
# \ingroup rtworldimport
# \ref RtWorldImportHintGroup
#
# An enumeration that can be passed to
# \ref RtWorldImportHintsSetGroup and \ref RtWorldImportHintsGetGroup to determine
# whether hints will contribute towards the shield hint group or partition hint group
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    rtWORLDIMPORTSHIELDHINT = 0,
    # < Hint type shield
    rtWORLDIMPORTPARTITIONHINT,
    # < Hint type partition

    rtWORLDIMPORTFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RtWorldImportHintGroup




#
# typedef for struct \ref RtWorldImportParameters
RtWorldImportParameters = struct RtWorldImportParameters

#
# \ingroup rtworldimport
# \struct RtWorldImportParameters
# Parameters used with \ref RtWorldImportCreateWorld.
# They are initialized to default values using \ref RtWorldImportParametersInit.
#
@dataclass  # was a struct
class RtWorldImportParameters:
    self.worldSectorMaxSize: "RwReal" = None
    # < The maximum world sector size.
    self.maxWorldSectorPolygons: "RwInt32" = None
    # < The maximum number of polygons in a world sector.
    self.maxOverlapPercent: "RwReal" = None
    # < Total fraction of world sector overlap allowed.
    self.userSpecifiedBBox: "RwBool" = None
    # < If TRUE allows user to specify minimum bounding-box for the
    # world using the userBBox parameter.
    self.userBBox: "RwBBox" = None
    # < User specified world bounding-box if userSpecifiedBBox is TRUE.
    self.fixTJunctions: "RwBool" = None
    # < If TRUE then T-junctions are fixed in the geometry.
    # NB: This ONLY fixes T-junctions introduces by the partitioning
    # and not those introduced by the artist.
    self.flags: "RwInt32" = None
    # < Conversion flags (see RpWorldFlag).
    self.numTexCoordSets: "RwInt32" = None
    # < The number of texture coordinate sets to use. If set to zero, then
    # the number is taken from the flags parameter which, for backward
    # compatibility, can include the \ref rpWORLDTEXTURED or \ref rpWORLDTEXTURED2
    # flags. These specify one or two sets respectively.
    self.terminatorCheck: "RwBool" = None
    # < If TRUE the world will be checked for validity during the build process.
    self.calcNormals: "RwBool" = None
    # < If TRUE the vertex normals are wiped and recalculated (this might also happen
    # if conditionGeometry is TRUE).
    self.conditionGeometry: "RwBool" = None
    # < If TRUE, any geometry conditioning pipeline that has been set up
    # will be called before sectorization

#
# typedef for struct RtWorldImport
RtWorldImport = struct RtWorldImport

#
# \ingroup rtworldimport
# \struct RtWorldImport
# World Import State Structure
@dataclass  # was a struct
class RtWorldImport:
    self.matList: "RpMaterialList" = None
    /**< Material list */
    self.vertices: "RtWorldImportVertex" = None
    /**< Vertex array */
    self.numVertices: "RwInt32" = None
    /**< Vertex count */

    self.polygons: "RtWorldImportTriangle" = None
    /**< Triangle array */
    self.numPolygons: "RwInt32" = None
    /**< Triangle count */

#
# \ingroup rtworldimport
# \ref RtWorldImportProgressCallBack is the type for the callback function supplied to
# \ref RtWorldImportSetProgressCallBack.
#
# \param  msg   Message type corresponding to one of the following:
# \li rtWORLDIMPORTPROGRESSBSPBUILDSTART -
# The BSP creation process is about to start.
# The argument value is equal to 0.0.
# \li rtWORLDIMPORTPROGRESSBSPBUILDUPDATE -
# The BSP creation process has finished processing a subsection of
# the world. The argument value is equal to the percentage of the
# world processed up to this point.
# \li rtWORLDIMPORTPROGRESSBSPBUILDEND -
# The BSP creation process has ended.
# The argument value is equal to 100.0.
# \li rtWORLDIMPORTPROGRESSBSPCOMPRESSSTART -
# The BSP compression process is about to start. The argument value
# is equal to 0.0.
# \li rtWORLDIMPORTPROGRESSBSPCOMPRESSUPDATE -
# The BSP compression has finished processing a subsection of the
# world. The argument value is equal to the percentage of the world
# processed up to this point.
# \li rtWORLDIMPORTPROGRESSBSPCOMPRESSEND -
# The BSP compression process has ended. The argument value is equal
# to 100.0.
#
# \param  value   The percentage of the progress made in either BSP
# building or BSP compression.
#
# \return TRUE to continue BSP processing, FALSE to abort.
#
# \see RtWorldImportSetProgressCallBack
# typedef RwBool (*RtWorldImportProgressCallBack)(RwInt32 msg, RwReal value)

#
# \ingroup rtworldimport
# \ref RtWorldImportDestroyVertexUserdataCallBack
#
# A pointer to the CallBack function that will be called during
# vertex destruction.
#
# \param pUserdata A handle to the userdata
#
# \return TRUE on success, FALSE otherwise
# typedef RwBool (*RtWorldImportDestroyVertexUserdataCallBack)(void **pUserdata)

#
# \ingroup rtworldimport
# \ref RtWorldImportCloneVertexUserdataCallBack
#
# A pointer to the CallBack function that will be called during
# vertex cloning.
#
# \param pUserdataDst A handle to the userdata for the destination
# \param pUserdataSrc A handle to the userdata for the source
#
# \return TRUE on success, FALSE otherwise
# typedef RwBool (*RtWorldImportCloneVertexUserdataCallBack)(void **pUserdataDst, void **pUserdataSrc)

#
# \ingroup rtworldimport
# \ref RtWorldImportInterpVertexUserdataCallBack
#
# A pointer to the CallBack function that will be called during
# vertex interpolation.
#
# \param pUserdataDst A handle to the userdata for the destination
# \param pUserdata1 A handle to the first source
# \param pUserdata2 A handle to the second source
# \param delta The delta between the two sources
#
# \return TRUE on success, FALSE otherwise
# typedef RwBool (*RtWorldImportInterpVertexUserdataCallBack)(void **pUserdataDst, void **pUserdata1, void **pUserdata2, RwReal delta)

#
# \ingroup rtworldimport
# \ref RtWorldImportDestroyPolygonUserdataCallBack
#
# A pointer to the CallBack function that will be called during
# polygon destruction.
#
# \param pUserdata A handle to the userdata
#
# \return TRUE on success, FALSE otherwise
# typedef RwBool (*RtWorldImportDestroyPolygonUserdataCallBack)(void **pUserdata)

#
# \ingroup rtworldimport
# \ref RtWorldImportSplitPolygonUserdataCallBack
#
# A pointer to the CallBack function that will be called during
# polygon division.
#
# \param pUserdataDst A handle to the userdata for the destination
# \param pUserdataSrc A handle to the userdata for the source
#
# \return TRUE on success, FALSE otherwise
# typedef RwBool (*RtWorldImportSplitPolygonUserdataCallBack)(void **pUserdataDst, void **pUserdataSrc)

#
# \ingroup rtworldimport
# \ref RtWorldImportSectorSetVertexUserdataCallBack
#
# A pointer to the CallBack function that will be called during
# the setting of the vertex user data.
#
# \param pUserdata A handle to the userdata
# \param sector A pointer to the sector
# \param index Index to the vertex
#
# \return TRUE on success, FALSE otherwise
# typedef RwBool (*RtWorldImportSectorSetVertexUserdataCallBack)(void **pUserdata, RpWorldSector *sector, RwInt32 index)

#
# \ingroup rtworldimport
# \ref RtWorldImportSectorSetPolygonUserdataCallBack
#
# A pointer to the CallBack function that will be called during
# the setting of the polygon user data.
#
# \param pUserdata A handle to the userdata
# \param sector A pointer to the sector
# \param index Index to the vertex
#
# \return TRUE on success, FALSE otherwise
# typedef RwBool (*RtWorldImportSectorSetPolygonUserdataCallBack)(void **pUserdata, RpWorldSector *sector, RwInt32 index)




#
# \ingroup rtworldimport
# \ref RtWorldImportTerminationBuildCallBack
#
# A pointer to the function that will be called during the
# build process to determine whether the current sector should
# be subdivided further, or terminated.
#
# \param buildSector A pointer to the Build Sector.
# \param buildStatus A pointer to the Build Status.
# \param pData A point to the unknown additional data
#
# \return TRUE if termination is valid (all criteria have been met, FALSE otherwise
# typedef RwBool (*RtWorldImportTerminationBuildCallBack)
(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, void *pData)

#
# \ingroup rtworldimport
# \ref RtWorldImportPartitionBuildCallBack
#
# A pointer to the function that will be called during the
# build process to select a suitable sector partition.
#
# \param buildSector A pointer to the Build Sector.
# \param buildStatus A pointer to the Build Status.
# \param partition A pointer to the partition that is found.
#
# \return The cost value of the partitioner.
# typedef RwReal (*RtWorldImportPartitionBuildCallBack)
(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *pData)

#
# typedef for struct \ref RtWorldImportBuildCallBacks
RtWorldImportBuildCallBacks = struct RtWorldImportBuildCallBacks

#
# \ingroup rtworldimport
# \struct RtWorldImportBuildCallBacks
# Sectorization callbacks
@dataclass  # was a struct
class RtWorldImportBuildCallBacks:
    self.partitionBuild: "RtWorldImportPartitionBuildCallBack" = None
    # < Callback for choosing partition
    self.partitionUserData: "void" = None
    # < Partition callback user data
    self.terminationBuild: "RtWorldImportTerminationBuildCallBack" = None
    # < Callback for termination of further partitioning
    self.terminationUserData: "void" = None
    # < Termination callback user data

#
# typedef for struct \ref RtWorldImportUserdataCallBacks
RtWorldImportUserdataCallBacks = struct RtWorldImportUserdataCallBacks

#
# \ingroup rtworldimport
# \struct RtWorldImportUserdataCallBacks
# Bundle of callbacks
@dataclass  # was a struct
class RtWorldImportUserdataCallBacks:
    self.destroyVertexUserdata: "RtWorldImportDestroyVertexUserdataCallBack" = None
    # < Callback on vertex destruction
    self.cloneVertexUserdata: "RtWorldImportCloneVertexUserdataCallBack" = None
    # < Callback on vertex cloning
    self.interpVertexUserdata: "RtWorldImportInterpVertexUserdataCallBack" = None
    # < Callback on vertex interpolation
    self.destroyPolygonUserdata: "RtWorldImportDestroyPolygonUserdataCallBack" = None
    # < Callback on polygon destruction
    self.splitPolygonUserdata: "RtWorldImportSplitPolygonUserdataCallBack" = None
    # < Callback on polygon division
    self.sectorSetVertexUserdata: "RtWorldImportSectorSetVertexUserdataCallBack" = None
    # < Callback on setting vertex user data
    self.sectorSetPolygonUserdata: "RtWorldImportSectorSetPolygonUserdataCallBack" = None
    # < Callback on setting polygon user data

#
# \ingroup rtworldimport
# \ref RtWorldImportBuildPartitionSelector
#
# An enumeration that can be passed to
# \ref RtWorldImportSetStandardBuildPartitionSelector to determine
# whether partitioning will be achieved automatically, using the
# default partition selected, or manually using the \ref RtWorldImportGuideKDTree
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    rwBUILDPARTITIONSELECTOR_DEFAULT,
    # < Sets the default automated process
    rwBUILDPARTITIONSELECTOR_GUIDED
    # < Sets the guided manual process
RtWorldImportBuildPartitionSelector




# Builds overlaps from plane and conversion params
BuildSectorSetOverlapsMacro = lambda _boundingBox, _partition, _conversionParams: None
MACRO_START \
{ \
sup = GETCOORD((_boundingBox).sup, (_partition).type); \
inf = GETCOORD((_boundingBox).inf, (_partition).type); \
\
(_partition).maxLeftValue = \
(_partition).value + \
((sup - (_partition).value) * (_conversionParams).maxOverlapPercent); \
\
(_partition).maxRightValue = \
(_partition).value - \
((((_partition).value) - inf) * (_conversionParams).maxOverlapPercent); \
\
MACRO_STOP

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rtImportBuildSectorFindBBox(RtWorldImportBuildSector *buildSector, RwBBox *bbpOut)

    void: "extern" = None
    _rtWorldImportGuideKDCopy(RtWorldImportGuideKDTree *KD, RpSector *spSector, RwInt32 depth)
    extern void _rtWorldImportGuideKDStackDestroy(_rtWorldImportGuideKDStack *stack)
    void: "extern" = None
    _rtWorldImportGuideKDEncodeAsStack(RtWorldImportGuideKDTree *tree, _rtWorldImportGuideKDStack *stack)

    extern RtWorldImportGuideKDTree *RtWorldImportGuideKDCreate(RwBBox *bbox)
    RtWorldImportGuideKDAddPartition: "RtWorldImportGuideKDTree" = None
    (RtWorldImportGuideKDTree *KD, RwInt32 type, RwReal value)
    extern void RtWorldImportGuideKDDeletePartition(RtWorldImportGuideKDTree *KD)
    extern void RtWorldImportGuideKDDestroy(RtWorldImportGuideKDTree *KD)

    extern RtWorldImportGuideKDTree *RtWorldImportGuideKDWrite( RtWorldImportGuideKDTree *guideKD, const RwChar *filename)
    extern RtWorldImportGuideKDTree * RtWorldImportGuideKDRead( const RwChar *filename, const RwBBox *bbox)


    #
    # PARTITION SELECTORS - These callbacks for used to select a partition
    # from a sector.

    RwReal: "extern" = None
    RtWorldImportBalancedCullPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    RtWorldImportMaterialCountPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    RtWorldImportMaterialSeparatePartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)
    RwReal: "extern" = None
    RtWorldImportPartitionHintPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData __RWUNUSED__)


    RwReal: "extern" = None
    RtWorldImportMaximumOccluderPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportDisjointOccluderPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportLeastCutAndBalancedPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportMaximumExtentPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportCullMiddleSpacePartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    RtWorldImportCullEndSpacePartitionSelector(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    RtWorldImportCullSpacePartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    RtWorldImportHintBBoxPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    RtWorldImportGeneralOccluderPartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportBalancedTreePartitionSelector(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    #
    # PARTITION ITERATORS - These callbacks iterate though a set of partitions

    RwBool: "extern" = None
    RtWorldImportOrthogonalAutoPartitionIterator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData, RwInt32* loopCounter)


    RwBool: "extern" = None
    RtWorldImportRegularIntervalPartitionIterator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData, RwInt32* loopCounter)


    RwBool: "extern" = None
    RtWorldImportMiddleAxisPartitionIterator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData, RwInt32 * loopCounter)


    RwBool: "extern" = None
    RtWorldImportMedianPercentagePartitionIterator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData, RwInt32 *loopCounter)


    RwBool: "extern" = None
    RtWorldImportHintBBoxPartitionIterator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData, RwInt32* loopCounter)

    RwBool: "extern" = None
    RtWorldImportHighestVertexAccommodatingPlanePartitionIterator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus * buildStatus, RtWorldImportPartition *partition, void * userData, RwInt32* loopCounter)

    RwBool: "extern" = None
    RtWorldImportMaterialBoundsPartitionIterator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus * buildStatus, RtWorldImportPartition *partition, void *userData, RwInt32 *loopCounter)

    #
    # PARTITION EVALUATORS - These callbacks iterate though a set of partitions

    RwReal: "extern" = None
    RtWorldImportFuzzyBalancedPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)


    RwReal: "extern" = None
    RtWorldImportPotentialSplitPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)


    RwReal: "extern" = None
    RtWorldImportBalancedPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)


    RwReal: "extern" = None
    RtWorldImportExtentPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)


    RwReal: "extern" = None
    RtWorldImportOccluderPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)


    RwReal: "extern" = None
    RtWorldImportWeightedOccluderPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportHintBBoxPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void *userData)

    RwReal: "extern" = None
    RtWorldImportVolumeBalancedPartitionEvaluator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportWeightedDisjointOccluderPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportMaterialCutsPartitionEvaluator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportMaterialBalancedPartitionEvaluator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus *buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportAspectPartitionEvaluator(RtWorldImportBuildSector *buildSector, RtWorldImportBuildStatus * buildStatus, RtWorldImportPartition *partition, void * userData)

    RwReal: "extern" = None
    RtWorldImportMaterialSeparatorPartitionEvaluator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, RtWorldImportPartition *partition, void * userData)
    #
    # PARTITION TERMINATORS - These callbacks are used to decide when
    # partitioning of a sector should stop
    RwBool: "extern" = None
    RtWorldImportNeverPartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, void * userData)

    RwBool: "extern" = None
    RtWorldImportMaximumLegalPartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus __RWUNUSED__, void * userData __RWUNUSED__)

    RwBool: "extern" = None
    RtWorldImportDefaultPartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, void * pData)


    RwBool: "extern" = None
    RtWorldImportDepthPartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, void * userData)


    RwBool: "extern" = None
    RtWorldImportSectorHeightPartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, void * userData)

    RwBool: "extern" = None
    RtWorldImportSizePartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, void * userData)

    RwBool: "extern" = None
    RtWorldImportSectorAspectSizePartitionTerminator(RtWorldImportBuildSector * buildSector, RtWorldImportBuildStatus * buildStatus, void * userData)




    # WorldImport hints
    void: "extern" = None
    RtWorldImportHintsSetGroup(RtWorldImportHints *hints, RtWorldImportHintGroup group)

    extern RtWorldImportHints *
    RtWorldImportHintsGetGroup(RtWorldImportHintGroup group)

    extern RtWorldImportHints *
    RtWorldImportHintsCreate(void)

    RwBool: "extern" = None
    RtWorldImportHintsDestroy(RtWorldImportHints *hints)

    extern RtWorldImportHints *
    RtWorldImportHintsAddBoundingBoxes(RtWorldImportHints *hints, RwInt32 numBoundingBoxes)

    void: "extern" = None
    RtWorldImportMaterialGroupHintGenerator(RtWorldImportBuildSector *buildSector, RtWorldImportHints *materialGroupHints)

    # Initializing the conversion structure
    extern void RtWorldImportParametersInit(RtWorldImportParameters* params)
    extern void RtWorldImportParametersSet(RtWorldImportParameters* params)
    extern RtWorldImportParameters* RtWorldImportParametersGet(void)


    extern RpWorld *RtWorldImportCreateWorld(RtWorldImport * nohsworld, RtWorldImportParameters * conversionParams)

    extern RpGeometry *
    RtWorldImportCreateGeometry(RtWorldImport * nohsworld, RtWorldImportParameters * conversionParams)


    extern RtWorldImport *RtWorldImportCreate(void)

    extern RwBool RtWorldImportDestroy(RtWorldImport * nohsworld)

    extern RtWorldImport *RtWorldImportAddNumVertices(RtWorldImport * nohsworld, RwInt32 numNewVertices)

    extern RtWorldImport *RtWorldImportAddNumTriangles(RtWorldImport * nohsworld, RwInt32 numNewTriangles)

    extern RpMaterial *RtWorldImportGetMaterial(RtWorldImport * nohsworld, RwInt32 matInd)

    extern RwInt32 RtWorldImportGetNumVertices(RtWorldImport * nohsworld)

    extern RtWorldImportVertex *RtWorldImportGetVertices(RtWorldImport * nohsworld)

    extern RwInt32 RtWorldImportGetNumTriangles(RtWorldImport * nohsworld)

    extern RtWorldImportTriangle *
    RtWorldImportGetTriangles(RtWorldImport * nohsworld)


    # Progress callbacks
    void: "extern" = None
    RtWorldImportSetProgressCallBack(RtWorldImportProgressCallBack CB)

    void: "extern" = None
    _rtImportWorldSendProgressMessage(RwInt32 msgtype, RwReal value)

    # Reading and Writing

    extern RtWorldImport *RtWorldImportWrite(RtWorldImport * world, RwChar * filename)

    extern RtWorldImport *RtWorldImportRead(RwChar * filename)

    extern RwInt32 RtWorldImportAddMaterial(RtWorldImport * nohsworld, RpMaterial * material)

    extern RwInt32 RtWorldImportGetMaterialIndex(RtWorldImport * nohsworld, RpMaterial * material)

    extern RtWorldImport *RtWorldImportForAllMaterials(RtWorldImport * nohsworld, RpMaterialCallBack fpCallBack, void *pData)

    void: "extern" = None
    RtWorldImportSetUserdataCallBacks(RtWorldImportDestroyVertexUserdataCallBack destroyVertexUserdataCB, RtWorldImportCloneVertexUserdataCallBack cloneVertexUserdataCB, RtWorldImportInterpVertexUserdataCallBack interpVertexUserdataCB, RtWorldImportSectorSetVertexUserdataCallBack sectorSetVertexUserdata, RtWorldImportDestroyPolygonUserdataCallBack destroyPolygonUserdataCB, RtWorldImportSplitPolygonUserdataCallBack splitPolygonUserdataCB, RtWorldImportSectorSetPolygonUserdataCallBack sectorSetPolygonUserdata)

    void: "extern" = None
    RtWorldImportSetBuildCallBacks(RtWorldImportPartitionBuildCallBack partitionBuildCB, RtWorldImportTerminationBuildCallBack terminationBuildCB)

    void: "extern" = None
    RtWorldImportSetPartitionStatistics(RtWorldImportBuildSector * buildSector, RtWorldImportPartition * partition)

    void: "extern" = None
    RtWorldImportSetBuildCallBacksUserData(void *partitionUserData, void *terminateUserData)


    void: "extern" = None
    RtWorldImportSetStandardBuildPartitionSelector(RtWorldImportBuildPartitionSelector partitionSelector, void* userData)


    # strictly internal use only
    void: "extern" = None
    _rtImportWorldGetDimensions(RtWorldImport* importWorld, RwReal* min, RwReal* max, RwReal* diagonal)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# Back compatibility with former hints which only permitted type zero (shield) hints...
RtWorldImportHintsSet = lambda _hints: None
def RtWorldImportHintsSetGroup(_hints, rtWORLDIMPORTSHIELDHINT): ...

RtWorldImportHintsGet = lambda : None
def RtWorldImportHintsGetGroup(rtWORLDIMPORTSHIELDHINT): ...


# #endif                          /* RTIMPORT_H */
