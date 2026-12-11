# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/bamesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/bamesh.h` (343 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bamesh.h                                                      *
# *
# Purpose : Mesh handling functions.                                      *
# *

# #ifndef RWMESH_H  (preprocessor? i barely know her)
RWMESH_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from bamateri import *  # noqa: F403 (it is fine)
from bamatlst import *  # noqa: F403 (it is fine)

#
# Global defines

# RWPUBLIC

#
#
# Purpose: Provide construction and enumeration facilities for meshes.
#
# Copyright (c) 1998 Criterion Software Ltd.

RPMESHGLOBAL = lambda var: None
(RWPLUGINOFFSET(rpMeshGlobals, \ RwEngineInstance, \ meshModule.globalsOffset).var)

rwPRIMTYPEOR = True
(rwPRIMTYPELINELIST | \ rwPRIMTYPEPOLYLINE | \ rwPRIMTYPETRILIST | \ rwPRIMTYPETRISTRIP | \ rwPRIMTYPETRIFAN | \ rwPRIMTYPEPOINTLIST)

rpMESHHEADERPRIMTYPEOR = True
(0 /* rpMESHHEADERTRILIST*/ | \ rpMESHHEADERTRISTRIP | \ rpMESHHEADERTRIFAN | \ rpMESHHEADERLINELIST | \ rpMESHHEADERPOLYLINE | \ rpMESHHEADERPOINTLIST)

#
# Global variables

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    meshModule: "RwModuleInfo" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

#
# Global types

#
# typedef for header structure listing all meshes
# constituting a single RpGeometry or RpWorldSector
RpMeshHeader = struct RpMeshHeader

#
# \ingroup rpmesh
# \ref RpMeshHeaderFlags
# represents the different types of mesh.
# \see RpMeshHeader
class RpMeshHeaderFlags(IntEnum):
    # NOTE: trilists are denoted by absence of any other
    # primtype flags, so be careful that you test:
    # (triListFlag == (flags&triListFlag))
    # or:
    # (0 == (flags&rpMESHHEADERPRIMMASK))
    # and not:
    # (flags&triListFlag)
    rpMESHHEADERTRISTRIP = 0x0001
    /**< Render as tristrips */ = auto()
    rpMESHHEADERTRIFAN = 0x0002
    /**< On PlayStation 2 these will be converted to trilists */ = auto()
    rpMESHHEADERLINELIST = 0x0004
    /**< Render as linelists */ = auto()
    rpMESHHEADERPOLYLINE = 0x0008
    /**< On PlayStation 2 these will be converted to linelists */ = auto()
    rpMESHHEADERPOINTLIST = 0x0010
    /**< Pointlists are supported only if rendered by = auto()
    *   custom pipelines = auto()
    there is no default RenderWare = auto()
    *   way to render pointlists. */ = auto()

    rpMESHHEADERPRIMMASK = 0x00FF
    /**< All bits reserved for specifying primitive type */ = auto()
    rpMESHHEADERUNINDEXED = 0x0100
    /**< Topology is defined implicitly by vertex = auto()
    *   order = auto()
    ergo the mesh contains no indices */ = auto()
    rpMESHHEADERFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# Typedef for RpMeshHeaderFlags enumeration
# representing the different types of mesh
RpMeshHeaderFlags = enum RpMeshHeaderFlags

rpMeshGlobals = struct rpMeshGlobals

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpMeshGlobals:
    self.nextSerialNum: "RwInt16" = None
    self.triStripListEntryFreeList: "RwFreeList" = None
    self.meshFlagsToPrimType = [None] * rpMESHHEADERPRIMTYPEOR  # was RwUInt8[rpMESHHEADERPRIMTYPEOR]
    self.primTypeToMeshFlags = [None] * rwPRIMTYPEOR  # was RwUInt8[rwPRIMTYPEOR]
# #endif /* (!defined(DOXYGEN)) */

RpBuildMeshTriangle = struct RpBuildMeshTriangle

#
# \ingroup rpmesh
# \struct RpBuildMeshTriangle
# This type represents an array of indices into
# the object vertex array. Used during the construction
# of tristrips.
#
# See API functions
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultTriStrip
# and
# \see RpMeshSetTriStripMethod
# \see RpMeshGetTriStripMethod
@dataclass  # was a struct
class RpBuildMeshTriangle:
    self.vertIndex = [None] * 3  # was RwUInt16[3]
    /**< indices into object vertex
    * array. */
    self.material: "RpMaterial" = None
    /**< pointer to material used to
    * render the mesh. */
    self.matIndex: "RwUInt16" = None
    /**< unique index for material used */
    self.textureIndex: "RwUInt16" = None
    /**< unique index for texture used */
    self.rasterIndex: "RwUInt16" = None
    /**< unique index for raster used */
    self.pipelineIndex: "RwUInt16" = None
    /**< unique index for pipeline used */

RpBuildMesh = struct RpBuildMesh

#
# \ingroup rpmesh
# \struct RpBuildMesh
# This type represents a mesh ready for tri stripping.
#
# See API functions
# \see RpBuildMeshGeneratePreprocessTriStrip
# \see RpBuildMeshGenerateExhaustiveTriStrip
# \see RpBuildMeshGenerateTrivialTriStrip
# \see RpBuildMeshGenerateDefaultTriStrip
# and
# \see RpMeshSetTriStripMethod
# \see RpMeshGetTriStripMethod
@dataclass  # was a struct
class RpBuildMesh:
    self.triangleBufferSize: "RwUInt32" = None
    /**< number of triangles
    * space has been allocated
    * for. */
    self.numTriangles: "RwUInt32" = None
    /**< number of triangles to be
    * tristripped. */
    self.meshTriangles: "RpBuildMeshTriangle" = None
    /**< pointer to build mesh
    * triangles. */

RpMesh = struct RpMesh

#
# \ingroup rpmesh
# \struct RpMesh
# This type represents a single polygon mesh.
# A mesh is defined as a collection of triangles derived from an RpGeometry
# or RpWorldSector which have a common material.
#
# See API functions \see RpGeometryForAllMeshes and
# \see RpWorldSectorForAllMeshes and
# the corresponding function callback types:
@dataclass  # was a struct
class RpMesh:
    self.indices: "RxVertexIndex" = None
    /**< vertex indices defining the mesh */
    self.numIndices: "RwUInt32" = None
    /**< number of vertices in mesh */
    self.material: "RpMaterial" = None
    /**< pointer to material used to
    * render the mesh. */

#
# \ingroup rpmesh
# \struct RpMeshHeader
# Header for all meshes that constitute a single RpGeometry or RpWorldSector
@dataclass  # was a struct
class RpMeshHeader:
    self.flags: "RwUInt32" = None
    /**< \see RpMeshHeaderFlags */
    self.numMeshes: "RwUInt16" = None
    /**< Number of meshes in object */
    self.serialNum: "RwUInt16" = None
    /**< Determine if mesh has changed
    * since last instance */
    self.totalIndicesInMesh: "RwUInt32" = None
    /**< Total triangle index
    * count in all meshes
    */
    self.firstMeshOffset: "RwUInt32" = None
    /**< Offset in bytes from end self
    * structure RpMeshHeader
    * to the first mesh
    */

#
# \ingroup rpmesh
# \ref RpMeshCallBack is the callback
# function supplied to \ref RpGeometryForAllMeshes and
# \ref RpWorldSectorForAllMeshes for all meshes in a given geometry.
#
# This function should return a pointer to the current mesh to indicate
# success. The callback may return NULL to terminate further callbacks
# on the meshes.
#
# \param  mesh        Pointer to the current mesh, supplied by
# iterator.
# \param  meshHeader  Pointer to the meshes header
# \param  data        Pointer to developer-defined data structure.
#
# \return Returns a pointer to the current mesh if successful or NULL
# if an error occurred.
# typedef RpMesh     *(*RpMeshCallBack) (RpMesh * mesh, RpMeshHeader * meshHeader, void *pData)

#
# Function prototypes

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RpMeshHeaderGetPrimType = lambda _mshHdr: None
( RPMESHGLOBAL(meshFlagsToPrimType)[(_mshHdr).flags & \ rpMESHHEADERPRIMMASK] )

RpMeshHeaderSetPrimType = lambda _mshHdr, _prmTyp: None
( (_mshHdr).flags = \ ((_mshHdr).flags & ~rpMESHHEADERPRIMMASK) | \ (rpMESHHEADERPRIMMASK & \ RPMESHGLOBAL(primTypeToMeshFlags)[(_prmTyp) & \ rpMESHHEADERPRIMMASK]), \ (_mshHdr) )

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Opening and closing module
    extern void *_rpMeshOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rpMeshClose(void *instance, RwInt32 offset, RwInt32 size)

    extern RwInt16 _rpMeshGetNextSerialNumber(void)

    # Create a build mesh with nothing in
    extern RpBuildMesh *_rpBuildMeshCreate(RwUInt32 bufferSize)

    # Destroy a build mesh
    extern RwBool _rpBuildMeshDestroy(RpBuildMesh * mesh)

    # Destroy a build mesh
    extern RwBool _rpMeshDestroy(RpMeshHeader * mesh)

    # Add a triangle to a mesh
    extern RpBuildMesh *_rpBuildMeshAddTriangle(RpBuildMesh * mesh, RpMaterial * material, RwInt32 vert1, RwInt32 vert2, RwInt32 vert3, RwUInt16 matIndex, RwUInt16 textureIndex, RwUInt16 rasterIndex, RwUInt16 pipelineIndex)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    # Get primtype from a mesh header
    extern RwPrimitiveType RpMeshHeaderGetPrimType(RpMeshHeader * meshHeader)

    # Set primtype for a mesh header
    extern RpMeshHeader *RpMeshHeaderSetPrimType(RpMeshHeader * meshHeader, RwPrimitiveType primType)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # Enumerate meshes within a mesh header
    extern RpMeshHeader *_rpMeshHeaderForAllMeshes(RpMeshHeader * meshHeader, RpMeshCallBack fpCallBack, void *pData)

    # Mesh serialisation functions
    extern RwStream *_rpMeshWrite(const RpMeshHeader * meshHeader, const void *object, RwStream * stream, const RpMaterialList * matList)
    extern RpMeshHeader *_rpMeshRead(RwStream * stream, const void *object, const RpMaterialList * matList)
    extern RwInt32 _rpMeshSize(const RpMeshHeader *meshHeader, const void *object)
    # Mesh header create/destroy functions
    extern void _rpMeshHeaderDestroy(RpMeshHeader * meshHeader)
    extern RpMeshHeader * _rpMeshHeaderCreate(RwUInt32 size)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif                          /* RWMESH_H */
