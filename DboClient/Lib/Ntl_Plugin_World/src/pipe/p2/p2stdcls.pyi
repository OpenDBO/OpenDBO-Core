# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2stdcls.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2stdcls.h` (363 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Types for standard PowerPipe clusters
#
# Copyright (c) Criterion Software Limited
#
# *
# module : p2stdcls.h                                                      *
# *
# purpose: declare standard core pipeline clusters and associated types    *
# *

# #ifndef P2STDCLS_H  (preprocessor? i barely know her)
P2STDCLS_H = True

#
# includes

from bacolor import *  # noqa: F403 (it is fine)
from batextur.h_.__For_RwTexture__. import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)

from p2core import *  # noqa: F403 (it is fine)

#
# global types

# RWPUBLIC

#
# Current:
#
# wait on Simon for instructions to do cluster renaming thing,
# or go thru and  change all cluster type names and cluster
# names (add CSL?)
#

# CamVerts.csl

# clip flags

#
# \ingroup rwcoregeneric
# \ref RwClipFlag
# Flags specifying the clipping status of a vertex
class RwClipFlag(IntEnum):
    rwXLOCLIP = 0x01
    /**<The vertex is outside the low X clip-plane */ = auto()
    rwXHICLIP = 0x02
    /**<The vertex is outside the high X clip-plane */ = auto()
    rwXCLIP = 0x03
    /**<The vertex is outside an X clip-plane */ = auto()

    rwYLOCLIP = 0x04
    /**<The vertex is outside the low Y clip-plane */ = auto()
    rwYHICLIP = 0x08
    /**<The vertex is outside the high Z clip-plane */ = auto()
    rwYCLIP = 0x0C
    /**<The vertex is outside a Y clip-plane */ = auto()

    rwZLOCLIP = 0x10
    /**<The vertex is outside the low Z clip-plane */ = auto()
    rwZHICLIP = 0x20
    /**<The vertex is outside the high Z clip-plane */ = auto()
    rwZCLIP = 0x30
    /**<The vertex is outside a Z clip-plane */ = auto()

    rwCLIPMASK = 0x3F
    /**<Mask covering all used bits in the clip flags = auto()
    * in case a plugin  wants free ones to use (e.g RpGloss) */ = auto()

    rwCLIPFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
#
# Typedef for RwClipFlag enumeration specifying the clipping status of a vertex
RwClipFlag = enum RwClipFlag



RxCamSpace3DVertex = struct RxCamSpace3DVertex

#
# \ingroup rwcoregeneric
# \struct RxCamSpace3DVertex
# Structure describing a camera-space 3D vertex.
@dataclass  # was a struct
class RxCamSpace3DVertex:
    # Position in sheared camera-space (pre-projection)
    self.cameraVertex: "RwV3d" = None
    /**< \ref RwV3d camera-space position of the vertex */
    # Clip flags on this vertex
    self.clipFlags: "RwUInt8" = None
    /**< Clip flags for the vertex generated during transformation into camera-space, see \ref RwClipFlag */
    self.pad = [None] * 3  # was RwUInt8[3]
    /**< Alignment padding */
    # Lit color
    RwRGBAReal col; /**< Accumulated \ref RwReal light values (initialized to zero or prelight colors) */
    # Only used by the clipper
    self.u: "RwReal" = None
    /**< Texture U coordinate */
    self.v: "RwReal" = None
    /**< Texture V coordinate */

# Supports pipeline1 apps:
#
# \ingroup rwcoregeneric
# \ref RwCameraVertex
# typedef for a structure describing a camera-space 3D vertex.
RwCameraVertex = RxCamSpace3DVertex

# (used during lighting) Doesn't use alpha yet, but it will
RxCamSpace3DVertexSetRGBA = lambda camvert, r, g, b, a: None
MACRO_START \
{ \
((camvert).col.red = (r)); \
((camvert).col.green = (g)); \
((camvert).col.blue = (b)); \
((camvert).col.alpha = (a)); \
\
MACRO_STOP

RxCamSpace3DVertexAddRGBA = lambda camvert, r, g, b, a: None
MACRO_START \
{ \
((camvert).col.red += (r)); \
((camvert).col.green += (g)); \
((camvert).col.blue += (b)); \
((camvert).col.alpha += (a)); \
\
MACRO_STOP

# LEGACY-SUPPORT macros
RXCAMSPACE3DVERTEXSetRGBA = lambda camvert, r, g, b, a: None
def RxCamSpace3DVertexSetRGBA(camvert, r, g, b, a):
    RXCAMSPACE3DVERTEXAddRGBA = lambda camvert, r, g, b, a: None
    def RxCamSpace3DVertexAddRGBA(camvert, r, g, b, a):

        # MeshState.csl

        # RWPUBLICEND
        # Geometry type flags, mirroring the flags in rwsdk/world/bageomet.h and
        # baworld.h so we can just copy them across. Hopefully, there'll only be
        # RxGeometryFlags eventually...
        # RWPUBLIC

        #
        # \ingroup rwcoregeneric
        # \ref RxGeometryFlag
        # Flags describing geometry properties
        class RxGeometryFlag(IntEnum):
            rxGEOMETRY_TRISTRIP = 0x01
            /**<This geometry's meshes can be rendered as tri-strips */ = auto()
            rxGEOMETRY_POSITIONS = 0x02
            /**<This geometry has positions */ = auto()
            rxGEOMETRY_TEXTURED = 0x04
            /**<This geometry has textures applied */ = auto()
            rxGEOMETRY_PRELIT = 0x08
            /**<This geometry has luminance values */ = auto()
            rxGEOMETRY_NORMALS = 0x10
            /**<This geometry has normals */ = auto()
            rxGEOMETRY_LIGHT = 0x20
            /**<This geometry will be lit */ = auto()
            rxGEOMETRY_MODULATE = 0x40
            /**<This geometry will modulate the material color with the vertex colors (prelit + lit) */ = auto()
            rxGEOMETRY_TEXTURED2 = 0x80
            /**<This geometry has 2 set of texture coordinates */ = auto()

            rxGEOMETRY_COLORED = 0x100
            /**<This mesh specifies per-vertex colors. NB: ONLY USED IN IM3D */ = auto()

            rxGEOMETRYFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
#
# Typedef for RxGeometryFlag enumeration describing geometry properties
RxGeometryFlag = enum RxGeometryFlag

RxMeshStateVector = struct RxMeshStateVector

#
# \ingroup rwcoregeneric
# \struct RxMeshStateVector
# Structure describing a mesh-state vector,
# used by the RxClMeshState cluster
@dataclass  # was a struct
class RxMeshStateVector:
    self.Flags: "RwInt32" = None
    /**< \ref RxGeometryFlag Flags from the source geometry */
    # RWPUBLICEND
    # SourceObject is the object which owns the *current* pipeline - in
    # immediate mode it points to a rwIm3DPool struct (an internal structure) and in
    # atomic/worldsector object or material pipelines it points to
    # a RpMaterial (yes I know atomics/worldsectors own instancing
    # pipelines but their pointers can be got from the "(void *)data"
    # passed into every node - a material's pointer can't and we may
    # need to get RpMaterial plugin data)
    # RWPUBLIC
    self.SourceObject: "void" = None
    /**< A void pointer. In immediate mode it points to an
    * internal structure and in atomic/world-sector object
    * or material pipelines it points to an \ref RpMaterial. */
    self.Obj2World: "RwMatrix" = None
    /**< \ref RwMatrix to transform from object-space to world-space */
    self.Obj2Cam: "RwMatrix" = None
    /**< \ref RwMatrix to transform from object-space to camera-space */
    self.SurfaceProperties: "RwSurfaceProperties" = None
    /**< \ref RwSurfaceProperties */
    # We can't necessarily reference an RpMaterial in here (i.e with Im3D),
    # because RpMaterials are defined in RpWorld not RwCore
    self.Texture: "RwTexture" = None
    /**< A pointer to a \ref RwTexture */
    self.MatCol: "RwRGBA" = None
    /**< \ref RwRGBA material color */
    self.Pipeline: "RxPipeline" = None
    /**< A pointer to the material pipeline where appropriate */
    # rwPRIMTYPETRILIST/TRIFAN/TRISTRIP/LINELIST/POLYLINE
    self.PrimType: "RwPrimitiveType" = None
    /**< \ref RwPrimitiveType primitive type */
    # Interpretation based on PrimType
    RwUInt32 NumElements; /**< \ref RwUInt32 number of elements (triangles, lines...) */
    self.NumVertices: "RwUInt32" = None
    /**< \ref RwUInt32 number of vertices */
    self.ClipFlagsOr: "RwInt32" = None
    /**< Boolean OR of the \ref RwClipFlag clip flags of all vertices in the mesh */
    self.ClipFlagsAnd: "RwInt32" = None
    /**< Boolean AND of the \ref RwClipFlag clip flags of all vertices in the mesh */
    self.SourceMesh: "void" = None
    /**< A void pointer to the source \ref RpMesh */
    self.DataObject: "void" = None
    /**< Mirrors the void data pointer of \ref RxPipelineExecute */

# RxScatter.csl
RxScatter = struct RxScatter
#
# \ingroup rwcoregeneric
# \struct RxScatter
# Structure used by the RxClScatter cluster
@dataclass  # was a struct
class RxScatter:
    self.pipeline: "RxPipeline" = None
    /**< \ref RxPipeline pointer, causes Scatter.csl
    * to spit the packet out to the specified pipeline */
    self.node: "RxPipelineNode" = None
    /**< \ref RxPipelineNode pointer, causes Scatter.csl
    * to send the packet to the specified PipelineNode
    * (as long as it is actually one of its outputsnot ) */

# RxInterpolants.csl
RxInterp = struct RxInterp
#
# \ingroup rwcoregeneric
# \struct RxInterp
# Structure used by the RxClInterp cluster
@dataclass  # was a struct
class RxInterp:
    self.originalVert: "RxVertexIndex" = None
    /**< \ref RxVertexIndex index to the vertex generated on the clipped edge */
    self.parentVert1: "RxVertexIndex" = None
    /**< \ref RxVertexIndex index to the first vertex of the clipped edge */
    self.parentVert2: "RxVertexIndex" = None
    /**< \ref RxVertexIndex index to the second vertex of the clipped edge */
    self.interp: "RwReal" = None
    /**< \ref RwReal interpolant along the clipped edge */

# RxUVs.csl
RxUV = struct RxUV
#
# \ingroup rwcoregeneric
# \struct RxUV
# Structure used by the RxClUV cluster
@dataclass  # was a struct
class RxUV:
    self.u: "RwReal" = None
    /**< \ref RwReal U texture coordinate */
    self.v: "RwReal" = None
    /**< \ref RwReal V texture coordinate */

# RxTriPlanes.csl
RxTriPlane = struct RxTriPlane

#
# \ingroup rwcoregeneric
# \struct RxTriPlane
# for the packed plane structure used in RpWorlds and by the RxClTriPlane cluster
# NOTE: this is currently not used in any nodes that ship with the SDK
@dataclass  # was a struct
class RxTriPlane:
    # Packed plane format used in RpWorlds
    self.N: "RwUInt32" = None
    /**< \ref RwUInt32 Packed normal */
    self.w: "RwReal" = None
    /**< \ref RwReal distance from origin */

# RxVSteps.csl

# #if (defined(_MSC_VER))
# #if (_MSC_VER>=1000)
# #pragma pack(push, 1)
# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */

RxVStep = struct RxVStep
# RWPUBLICEND
# TODO: RxVStep should just be a typedef, not a struct...
# RWPUBLIC
#
# \ingroup rwcoregeneric
# \struct RxVStep
# Structure used by the RxClVStep cluster.
# To use the step values in the RxClVStep cluster, start at the beginning
# of the RxVStep and vertex arrays and proceed as follows: (a) Process one
# vertex, (b) Skip 'step' vertices, (c) Increment the cursor of the RxClVStep
# cluster. Repeat (a)-(c) until the entire vertex array has been processed.
# If the RxVStep array contains valid data, you should not have to bounds-check
# its cursor.
@dataclass  # was a struct
class RxVStep:
    self.step: "RwUInt8" = None
    /**< \ref RwUInt8 The number of vertices after the current one
    * which can be skipped in lighting and other calculations because,
    * for example, they belong only to back-facing triangles */

# #if (defined(_MSC_VER))
# #if (_MSC_VER>=1000)
# #pragma pack(pop)
# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */

# CamNorms.csl
#
# \ingroup rwcoregeneric
# \ref RxCamNorm
# typedef for \ref RwV3d used by the RxClVStep cluster
RxCamNorm = RwV3d

# RWPUBLICEND

#
# global prototypes

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Uses the RxObjSpace3DVertex type (see pipmodel.h)
    RxClObjSpace3DVertices: "RxClusterDefinition" = None
    # Uses the RxCamSpace3DVertex type
    RxClCamSpace3DVertices: "RxClusterDefinition" = None
    # Uses the RxScrSpace2DVertex type (see pipmodel.h)
    RxClScrSpace2DVertices: "RxClusterDefinition" = None
    # Uses the RxInterp type
    RxClInterpolants: "RxClusterDefinition" = None
    # Uses the RxMeshStateVector type
    RxClMeshState: "RxClusterDefinition" = None
    # Uses the RxRenderStateVector type (p2renderstate.c/h)
    RxClRenderState: "RxClusterDefinition" = None
    # Uses the RxVertexIndex type
    RxClIndices: "RxClusterDefinition" = None
    # Uses the RxScatter type
    RxClScatter: "RxClusterDefinition" = None
    # Uses the RxUV type
    RxClUVs: "RxClusterDefinition" = None
    # Uses the RxVStep type
    RxClVSteps: "RxClusterDefinition" = None
    # Uses the RwRGBAReal type
    RxClRGBAs: "RxClusterDefinition" = None
    # Uses the RxCamNorm type
    RxClCamNorms: "RxClusterDefinition" = None

    # Uses the RxTriPlane type.
    # NOTE: this is currently not used in any nodes that ship with the SDK
    RxClTriPlanes: "RxClusterDefinition" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* P2STDCLS_H */
