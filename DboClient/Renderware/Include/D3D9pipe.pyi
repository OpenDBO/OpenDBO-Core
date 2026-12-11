# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/D3D9pipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/D3D9pipe.h` (299 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9pipe.h                                                     *
# *
# Purpose : See D3D9pipe.c                                                 *
# *

# #ifndef D3D9PIPE_H  (preprocessor? i barely know her)
D3D9PIPE_H = True

#
# Includes

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

# RWPUBLIC
#
# Global Defines
RWD9DOBJECTGETTYPE = lambda _object: (*((_object)))

RWD9DOBJECTISGEOMETRY = lambda _object: (RWD9DOBJECTGETTYPE(_object) == rpGEOMETRY)
RWD9DOBJECTISATOMIC = lambda _object: (RWD9DOBJECTGETTYPE(_object) == rpATOMIC)
RWD9DOBJECTISWORLDSECTOR = lambda _object: (RWD9DOBJECTGETTYPE(_object) == (RwUInt8)-1)

#
# Global Types
# RWPUBLICEND

LPVERTEXBUFFER = LPDIRECT3DVERTEXBUFFER9
LPINDEXBUFFER = LPDIRECT3DINDEXBUFFER9

# RWPUBLIC

RxD3D9ResEntryHeader = struct RxD3D9ResEntryHeader
#
# \ingroup worldextensionsd3d9
# \struct RxD3D9ResEntryHeader
# This structure contains D3D9 resource specific components.
@dataclass  # was a struct
class RxD3D9ResEntryHeader:
    self.serialNumber: "RwUInt32" = None
    /**< The mesh headers serial number */

    self.numMeshes: "RwUInt32" = None
    /**< The number of meshes */

    self.indexBuffer: "void" = None
    /**< Index buffer */

    self.vertexStream = [None] * RWD3D9_MAX_VERTEX_STREAMS  # was RxD3D9VertexStream[RWD3D9_MAX_VERTEX_STREAMS]
    /**< Vertex streams */

    self.vertexDeclaration: "void" = None
    /**< Vertex declaration */

    self.totalNumIndex: "RwUInt32" = None
    /**< Total number of indices. Needed for
    reinstancing, not for rendering */

    self.totalNumVertex: "RwUInt32" = None
    /**< Total number of vertices. Needed for
    reinstancing, not for rendering */

    # 메모리 절약 2005.3.31 gemani
    #RwUInt32    primType;       /**< Primitive type */
    #RwBool      useOffsets;      /**< Use vertex buffer offsets when setting the streams */

    self.primType: "RwUInt8" = None
    /**< Primitive type */
    self.useOffsets: "RwUInt8" = None
    /**< Use vertex buffer offsets when setting the streams */

    self.isLive: "RwUInt8" = None  # is Data Validate? for thread safe	2005.3.31 gemani
    self.pad: "RwUInt8" = None

    #@{ 20050513 DDonSS : Threadsafe
    # #if defined USE_THREADSAFE_RESENTRYHEADER
    # #if defined WIN32
    self.criticalSection: "CRITICAL_SECTION" = None
    # #else // defined WIN32
    self.criticalSection: "void" = None
    # #endif // defined WIN32
    # #endif // defined USE_THREADSAFE_RESENTRYHEADER
    #@} DDonSS

# This is what I keep in memory as part of the instance data setup
RxD3D9InstanceData = struct RxD3D9InstanceData
#
# \ingroup worldextensionsd3d9
# \struct RxD3D9InstanceData
# This structure contains D3D9 resource specific components.
@dataclass  # was a struct
class RxD3D9InstanceData:
    self.numIndex: "RwUInt32" = None
    /**< Number of indices. Needed for
    reinstancing, not for rendering */

    self.minVert: "RwUInt32" = None
    /**< The vertex index where the
    meshes vertices begin. Needed for
    reinstancing, not for rendering */

    self.material: "RpMaterial" = None
    /**< The material for self instanced data */

    self.vertexAlpha: "RwBool" = None
    /**< The prelight data contains alpha */

    self.vertexShader: "void" = None
    /**< Vertex shader */

    self.baseIndex: "RwUInt32" = None
    /**< Needed if we share the vertex buffer */

    self.numVertices: "RwUInt32" = None
    /**< Number of vertices in the vertex buffer */

    self.startIndex: "RwUInt32" = None
    /**< Location in the index array to start
    reading vertices. */

    self.numPrimitives: "RwUInt32" = None
    /**< Number of primitives to render */

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneInstanceCallBack callback function.
#
# \param object Pointer to the object.
# \param resEntryHeader Pointer to \ref RxD3D9ResEntryHeader.
# \param reinstance Boolean whether to reinstance.
#
# \return TRUE if successful, FALSE otherwise.
#
# \see RxD3D9AllInOneSetInstanceCallBack
# \see RxD3D9AllInOneGetInstanceCallBack
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# typedef RwBool (*RxD3D9AllInOneInstanceCallBack)(void *object, RxD3D9ResEntryHeader *resEntryHeader, RwBool reinstance)

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneReinstanceCallBack callback function.
#
# \param object Pointer to the object.
# \param resEntry Pointer to \ref RxD3D9ResEntryHeader.
# \param instanceCallback Pointer to \ref RxD3D9AllInOneInstanceCallBack.
#
# \return TRUE if successful, FALSE otherwise.
#
# \see RxD3D9AllInOneSetReinstanceCallBack
# \see RxD3D9AllInOneGetReinstanceCallBack
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# typedef RwBool (*RxD3D9AllInOneReinstanceCallBack)(void *object, RwResEntry *resEntry, RxD3D9AllInOneInstanceCallBack instanceCallback)

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneLightingCallBack callback function.
#
# \param object Void pointer to the object.
#
# \see RxD3D9AllInOneSetLightingCallBack
# \see RxD3D9AllInOneGetLightingCallBack
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# typedef void (*RxD3D9AllInOneLightingCallBack)(void *object)

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneRenderCallBack callback function.
#
# \param repEntry Pointer to a resource entry.
# \param object Pointer to a object that the resource entry belongs to.
# \param type rpATOMIC or rwSECTORATOMIC.
# \param flags \ref RpGeometryFlag's or \ref RpWorldFlag's.
#
# \see RxD3D9AllInOneSetRenderCallBack
# \see RxD3D9AllInOneGetRenderCallBack
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# typedef void (*RxD3D9AllInOneRenderCallBack)(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

# RWPUBLICEND

_rxD3D9InstanceNodeData = struct __rxD3D9InstanceNodeData
@dataclass  # was a struct
class __rxD3D9InstanceNodeData:
    self.instanceCallback: "RxD3D9AllInOneInstanceCallBack" = None
    /* Instance callback */
    self.reinstanceCallback: "RxD3D9AllInOneReinstanceCallBack" = None
    /* Instance callback */
    self.lightingCallback: "RxD3D9AllInOneLightingCallBack" = None
    /* Lighting callback */
    self.renderCallback: "RxD3D9AllInOneRenderCallBack" = None
    /* Render callback */

#
# Function prototypes

# RWPUBLIC
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # RWPUBLICEND

    extern RwResEntry *
    _rxD3D9Instance(void *object, void *owner, RwUInt8 type, RwResEntry **resEntryPointer, RpMeshHeader *meshHeader, RxD3D9AllInOneInstanceCallBack instanceCallback, RwBool allocateNative)

    void: "extern" = None
    _rxD3D9DefaultRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    void: "extern" = None
    _rwD3D9MeshGetNumVerticesMinIndex(const RxVertexIndex *indices, RwUInt32 numIndices, RwUInt32 *numVertices, RwUInt32 *min)

    void: "extern" = None
    _rwD3D9SortTriListIndices(RxVertexIndex *indices, RwUInt32 numIndices)

    RwUInt32: "extern" = None
    _rwD3D9ConvertToTriList(RxVertexIndex *indexDst, const RxVertexIndex *indexSrc, RwUInt32 numIndices, RwUInt32 minVert)


    void: "extern" = None
    _rwD3D9ResourceEntryInstanceDataDestroy(RwResEntry *repEntry)

    # internal driver functions
    extern RwBool _rwD3D9RenderStateVertexAlphaEnable(RwBool enable)
    extern RwBool _rwD3D9RenderStateIsVertexAlphaEnable(void)

    extern RwRaster *_rwD3D9RWGetRasterStage(RwUInt32 stage)

    extern RwBool _rwD3D9TextureHasAlpha(const RwTexture *texture)

    # RWPUBLIC
    void: "extern" = None
    RxD3D9AllInOneSetInstanceCallBack(RxPipelineNode *node, RxD3D9AllInOneInstanceCallBack callback)

    RxD3D9AllInOneInstanceCallBack: "extern" = None
    RxD3D9AllInOneGetInstanceCallBack(RxPipelineNode *node)

    void: "extern" = None
    RxD3D9AllInOneSetReinstanceCallBack(RxPipelineNode *node, RxD3D9AllInOneReinstanceCallBack callback)

    RxD3D9AllInOneReinstanceCallBack: "extern" = None
    RxD3D9AllInOneGetReinstanceCallBack(RxPipelineNode *node)

    void: "extern" = None
    RxD3D9AllInOneSetLightingCallBack(RxPipelineNode *node, RxD3D9AllInOneLightingCallBack callback)

    RxD3D9AllInOneLightingCallBack: "extern" = None
    RxD3D9AllInOneGetLightingCallBack(RxPipelineNode *node)

    void: "extern" = None
    RxD3D9AllInOneSetRenderCallBack(RxPipelineNode *node, RxD3D9AllInOneRenderCallBack callback)

    RxD3D9AllInOneRenderCallBack: "extern" = None
    RxD3D9AllInOneGetRenderCallBack(RxPipelineNode *node)


    # Usefull functions
    void
    _rwD3D9EnableClippingIfNeeded(void *object, RwUInt32 type)

    void: "extern" = None
    _rpD3D9AddDynamicGeometry(RpGeometry *geometry)

    void: "extern" = None
    _rpD3D9RemoveDynamicGeometry(RpGeometry *geometry)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* D3D9PIPE_H */
