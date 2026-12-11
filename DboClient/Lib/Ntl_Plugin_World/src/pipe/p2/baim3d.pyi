# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/baim3d.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/baim3d.h` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# IM3DH                                                                  *
# *
# Module  : baim3d.h                                                      *
# *
# Purpose : See baim3d.c                                                  *
# *

# #ifndef BAIM3D_H  (preprocessor? i barely know her)
BAIM3D_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)

from p2core import *  # noqa: F403 (it is fine)
from pip2model import *  # noqa: F403 (it is fine)
from p2stdcls import *  # noqa: F403 (it is fine)
from p2renderstate import *  # noqa: F403 (it is fine)

#
# Global Defines

# RWPUBLIC

#
# \ingroup rwim3d
# RwIm3DTransformFlags
# The bit-field type  RwIm3DTransformFlags
# specifies options available for controlling execution of the 3D immediate
# mode pipeline (see API function \ref RwIm3DTransform):
class RwIm3DTransformFlags(IntEnum):
    rwIM3D_VERTEXUV = 1
    /**<Texture coordinates in source vertices should be used */ = auto()
    rwIM3D_ALLOPAQUE = 2
    /**<All source vertices are opaque (alpha is 255) */ = auto()
    rwIM3D_NOCLIP = 4
    /**<No clipping should be performed on the geometry (the * app may know it is all onscreen or within the guard band clipping * region for the current hardware = auto()
    so clipping can be skipped) */ = auto()
    rwIM3D_VERTEXXYZ = 8
    /**<Vertex positions */ = auto()
    rwIM3D_VERTEXRGBA = 16
    /**<Vertex color */ = auto()

    rwIM3DTRANSFORMFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwIm3DTransformFlags = enum RwIm3DTransformFlags


# RWPUBLICEND

#
# Global Types

# MODULE REGISTRATION

# RWPUBLIC

rwIm3DPool = struct rwIm3DPool
rwImmediGlobals = struct rwImmediGlobals
rwIm3DRenderPipelines = struct rwIm3DRenderPipelines
_rwIm3DPoolStash = struct _rwIm3DPoolStash

# #if (0 && defined(SKY2))
RwIm3DVertexCache = struct rwIm3DVertexCache
# #endif /* (0&& defined(SKY2)) */

# complete information to reconstruct post-transform Im3D "mesh" packet

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class _rwIm3DPoolStash:
    self.flags: "RwUInt32" = None
    /* rwIM3D_VERTEXUV, rwIM3D_ALLOPAQUE, rwIM3D_NOCLIP etc */
    self.ltm: "RwMatrix" = None
    /* world-space frame of the vertices, if they have one */
    self.numVerts: "RwUInt32" = None
    self.objVerts: "RxObjSpace3DVertex" = None
    self.camVerts: "RxCamSpace3DVertex" = None
    self.devVerts: "RxScrSpace2DVertex" = None
    self.meshState: "RxMeshStateVector" = None
    self.renderState: "RxRenderStateVector" = None
    self.pipeline: "RxPipeline" = None
    self.primType: "RwPrimitiveType" = None
    self.indices: "RxVertexIndex" = None
    self.numIndices: "RwUInt32" = None

# Used as a cache of transformed vertices
@dataclass  # was a struct
class rwIm3DPool:
    self.numElements: "RwUInt16" = None
    /* could become RwUInt32 nowadays */
    self.pad: "RwUInt16" = None
    /* alignment padding */
    void *elements; /* the original array of verts (or whatever...) - referenced not copied */
    self.stride: "RwInt32" = None
    /* the stride of the element */
    self.stash: "_rwIm3DPoolStash" = None

@dataclass  # was a struct
class rwIm3DRenderPipelines:
    # One Im3D render pipeline pointer per rwPRIMTYPE
    # (several pointers may point to the same pipeline though)
    self.triList: "RxPipeline" = None
    self.triFan: "RxPipeline" = None
    self.triStrip: "RxPipeline" = None
    self.lineList: "RxPipeline" = None
    self.polyLine: "RxPipeline" = None
    self.pointList: "RxPipeline" = None

@dataclass  # was a struct
class rwImmediGlobals:
    self.im3DTransformPipeline: "RxPipeline" = None
    self.im3DRenderPipelines: "rwIm3DRenderPipelines" = None

    # Platforms that have their own non-generic pipelines
    # (OPENGL, D3D8, SKY2, KAMUI2, DOLPHIN) put them here:
    self.platformIm3DTransformPipeline: "RxPipeline" = None
    self.platformIm3DRenderPipelines: "rwIm3DRenderPipelines" = None

    # #if (defined(SKY2_DRVMODEL_H))
    # The triangle PS2All render pipe automatically
    # calls this PS2AllMat pipeline:
    self.ps2AllMatIm3DTrianglePipeline: "RxPipeline" = None
    # The line PS2All render pipe automatically
    # calls this PS2AllMat pipeline:
    self.ps2AllMatIm3DLinePipeline: "RxPipeline" = None
    # #endif /* (defined(SKY2_DRVMODEL_H)) */

    self.curPool: "rwIm3DPool" = None
    /* The current cache of transformed vertices */
# #endif /* (!defined(DOXYGEN)) */

# RWPUBLICEND

#
# Function prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern void *_rwIm3DOpen( void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwIm3DClose(void *instance, RwInt32 offset, RwInt32 size)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern rwIm3DPool *_rwIm3DGetPool( void )

    extern void *RwIm3DTransform(RwIm3DVertex *pVerts, RwUInt32 numVerts, RwMatrix *ltm, RwUInt32 flags)
    extern RwBool RwIm3DEnd(void)

    extern RwBool RwIm3DRenderLine(RwInt32 vert1, RwInt32 vert2)
    extern RwBool RwIm3DRenderTriangle(RwInt32 vert1, RwInt32 vert2, RwInt32 vert3)
    extern RwBool RwIm3DRenderIndexedPrimitive(RwPrimitiveType primType, RwImVertexIndex *indices, RwInt32 numIndices)
    extern RwBool RwIm3DRenderPrimitive(RwPrimitiveType primType)

    extern RxPipeline *RwIm3DGetTransformPipeline(void)
    extern RxPipeline *RwIm3DGetRenderPipeline( RwPrimitiveType primType)
    extern RxPipeline *RwIm3DSetTransformPipeline(RxPipeline *pipeline)
    extern RxPipeline *RwIm3DSetRenderPipeline( RxPipeline *pipeline, RwPrimitiveType primType)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* BAIM3D_H */
