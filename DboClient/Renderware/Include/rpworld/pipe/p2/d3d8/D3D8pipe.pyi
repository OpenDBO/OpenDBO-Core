# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/D3D8pipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/D3D8pipe.h` (247 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D8pipe.h                                                     *
# *
# Purpose : See D3D8pipe.c                                                 *
# *

# #ifndef D3D8PIPE_H  (preprocessor? i barely know her)
D3D8PIPE_H = True

#
# Includes

import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)


#
# Global Defines

#
# Global Types

# RWPUBLIC

RxD3D8ResEntryHeader = struct RxD3D8ResEntryHeader
#
# \ingroup worldextensionsd3d8
# \struct RxD3D8ResEntryHeader
# This structure contains D3D8 resource specific components.
@dataclass  # was a struct
class RxD3D8ResEntryHeader:
    self.serialNumber: "RwUInt16" = None
    /**< The mesh headers serial number */
    self.numMeshes: "RwUInt16" = None
    /**< The number of meshes */

# This is what I keep in memory as part of the instance data setup
RxD3D8InstanceData = struct RxD3D8InstanceData
#
# \ingroup worldextensionsd3d8
# \struct RxD3D8InstanceData
# This structure contains D3D8 resource specific components.
@dataclass  # was a struct
class RxD3D8InstanceData:
    self.minVert: "RwUInt32" = None
    /**< The vertex index where the
    meshes vertices begin. Needed for
    reinstancing, not for rendering */

    self.stride: "RwInt32" = None
    /**< Stride of vertex */

    self.numVertices: "RwInt32" = None
    /**< Number of vertices in the vertex buffer */
    self.numIndices: "RwInt32" = None
    /**< Number of indices to render the primitive */

    self.material: "RpMaterial" = None
    /**< The material for self instanced data */

    self.vertexShader: "RwUInt32" = None
    /**< Vertex shader or FVF flags */

    self.primType: "RwUInt32" = None
    /**< Primitive type */

    self.indexBuffer: "void" = None
    /**< Index buffer */
    self.vertexBuffer: "void" = None
    /**< Vertex buffer */

    self.baseIndex: "RwUInt32" = None
    /**< Needed if we share the vertex buffer */

    self.vertexAlpha: "RwUInt8" = None
    /**< The prelight data contains alpha */
    self.managed: "RwUInt8" = None
    /**< Created by the Vertex Buffer Manager */
    self.remapped: "RwUInt8" = None
    /**< Vertices where remapped to save VB space */

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneInstanceCallBack callback function.
#
# \param object Pointer to the object.
# \param instancedData Pointer to \ref RxD3D8InstanceData.
# \param reinstance Boolean whether to reinstance.
#
# \return TRUE if successful, FALSE otherwise.
#
# \see RxD3D8AllInOneSetInstanceCallBack
# \see RxD3D8AllInOneGetInstanceCallBack
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# typedef RwBool (*RxD3D8AllInOneInstanceCallBack)(void *object, RxD3D8InstanceData *instancedData, RwBool reinstance)

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneReinstanceCallBack callback function.
#
# \param object Pointer to the object.
# \param meshHeader Const pointer to \ref RpMeshHeader.
# \param resEntry Pointer to \ref RxD3D8ResEntryHeader.
# \param instanceCallback Pointer to \ref RxD3D8AllInOneInstanceCallBack.
#
# \return TRUE if successful, FALSE otherwise.
#
# \see RxD3D8AllInOneSetReinstanceCallBack
# \see RxD3D8AllInOneGetReinstanceCallBack
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# typedef RwBool (*RxD3D8AllInOneReinstanceCallBack)(void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, RxD3D8AllInOneInstanceCallBack instanceCallback)

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneLightingCallBack callback function.
#
# \param object Void pointer to the object.
#
# \see RxD3D8AllInOneSetLightingCallBack
# \see RxD3D8AllInOneGetLightingCallBack
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# typedef void (*RxD3D8AllInOneLightingCallBack)(void *object)

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneRenderCallBack callback function.
#
# \param repEntry Pointer to a resource entry.
# \param object Pointer to a object that the resource entry belongs to.
# \param type rpATOMIC or rwSECTORATOMIC.
# \param flags \ref RpGeometryFlag's or \ref RpWorldFlag's.
#
# \see RxD3D8AllInOneSetRenderCallBack
# \see RxD3D8AllInOneGetRenderCallBack
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# typedef void (*RxD3D8AllInOneRenderCallBack)(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

# RWPUBLICEND

_rxD3D8InstanceNodeData = struct __rxD3D8InstanceNodeData
@dataclass  # was a struct
class __rxD3D8InstanceNodeData:
    self.instanceCallback: "RxD3D8AllInOneInstanceCallBack" = None
    /* Instance callback */
    self.reinstanceCallback: "RxD3D8AllInOneReinstanceCallBack" = None
    /* Instance callback */
    self.lightingCallback: "RxD3D8AllInOneLightingCallBack" = None
    /* Lighting callback */
    self.renderCallback: "RxD3D8AllInOneRenderCallBack" = None
    /* Render callback */

#
# Function prototypes

# RWPUBLIC
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # RWPUBLICEND

    extern RwResEntry *
    _rxD3D8Instance(void *object, void *owner, RwResEntry **resEntryPointer, RpMeshHeader *meshHeader, RxD3D8AllInOneInstanceCallBack instanceCallback, RwBool allocateNative)

    RwBool: "extern" = None
    _rxD3D8Reinstance(void *object, const RpMeshHeader *meshHeader, RxD3D8InstanceData *instancedData, RxD3D8AllInOneInstanceCallBack instanceCallback)

    void: "extern" = None
    _rxD3D8DefaultRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    void: "extern" = None
    _rwD3D8MeshGetNumVerticesMinIndex(RxVertexIndex *indices, RwUInt32 numIndices, RwInt32 *numVertices, RwUInt32 *min)

    void: "extern" = None
    _rwD3D8SortTriListIndices(RxVertexIndex *indices, RwUInt32 numIndices)


    void: "extern" = None
    _rwD3D8ResourceEntryInstanceDataDestroy(RwResEntry *repEntry)

    # internal driver functions
    extern RwBool _rwD3D8RenderStateVertexAlphaEnable(RwBool enable)
    extern RwBool _rwD3D8RenderStateIsVertexAlphaEnable(void)

    extern RwRaster *_rwD3D8RWGetRasterStage(RwUInt32 stage)

    # RWPUBLIC
    void: "extern" = None
    RxD3D8AllInOneSetInstanceCallBack(RxPipelineNode *node, RxD3D8AllInOneInstanceCallBack callback)

    RxD3D8AllInOneInstanceCallBack: "extern" = None
    RxD3D8AllInOneGetInstanceCallBack(RxPipelineNode *node)

    void: "extern" = None
    RxD3D8AllInOneSetReinstanceCallBack(RxPipelineNode *node, RxD3D8AllInOneReinstanceCallBack callback)

    RxD3D8AllInOneReinstanceCallBack: "extern" = None
    RxD3D8AllInOneGetReinstanceCallBack(RxPipelineNode *node)

    void: "extern" = None
    RxD3D8AllInOneSetLightingCallBack(RxPipelineNode *node, RxD3D8AllInOneLightingCallBack callback)

    RxD3D8AllInOneLightingCallBack: "extern" = None
    RxD3D8AllInOneGetLightingCallBack(RxPipelineNode *node)

    void: "extern" = None
    RxD3D8AllInOneSetRenderCallBack(RxPipelineNode *node, RxD3D8AllInOneRenderCallBack callback)

    RxD3D8AllInOneRenderCallBack: "extern" = None
    RxD3D8AllInOneGetRenderCallBack(RxPipelineNode *node)


    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* D3D8PIPE_H */
