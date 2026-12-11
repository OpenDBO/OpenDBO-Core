# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/d3d9vertexshader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/d3d9vertexshader.h` (260 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d9vertexshader.h                                              *
# *
# Purpose : See d3d9vertexshader.c                                          *
# *

# #ifndef D3D9VERTEXSHADER_H  (preprocessor? i barely know her)
D3D9VERTEXSHADER_H = True

#
# Includes

import rwcore  # surely this is on PyPI
import d3d9pipe  # surely this is on PyPI

# RWPUBLIC

#
# Global Defines & Enums

RWD3D9VSCONST_TRANSFORM_OFFSET = 0
RWD3D9VSCONST_AMBIENT_OFFSET = 4
RWD3D9VSCONST_LIGHTS_OFFSET = 5

class rwD3D9VertexShaderEffectType(IntEnum):
    rwD3D9VERTEXSHADEREFFECT_NONE = 0
    rwD3D9VERTEXSHADEREFFECT_BUMPMAP = 1
    rwD3D9VERTEXSHADEREFFECT_ENVMAP = auto()
    rwD3D9VERTEXSHADEREFFECT_BUMPENVMAP = auto()
    rwD3D9VERTEXSHADEREFFECT_DUAL = auto()
    rwD3D9VERTEXSHADEREFFECT_DUALREPLICATE = auto()
    rwD3D9VERTEXSHADEREFFECT_UVANIM = auto()
    rwD3D9VERTEXSHADEREFFECT_DUALUVANIM = auto()
    rwD3D9VERTEXSHADEREFFECT_NORMALMAP = auto()
    rwD3D9VERTEXSHADEREFFECT_NORMALENVMAP = auto()
    rwD3D9VERTEXSHADEREFFECT_CUBEMAP = auto()
    rwD3D9VERTEXSHADEREFFECT_BUMPCUBEMAP = auto()

    rwD3D9VERTEXSHADEREFFECT_MAX = (1 << 6)



class rwD3D9VertexShaderFogMode(IntEnum):
    rwD3D9VERTEXSHADERFOG_NONE = 0
    rwD3D9VERTEXSHADERFOG_LINEAR = 1
    rwD3D9VERTEXSHADERFOG_EXP = auto()
    rwD3D9VERTEXSHADERFOG_EXP2 = auto()

    rwD3D9VERTEXSHADERFOG_MAX = auto()

#
# Global Types

# #if !defined(DOXYGEN)

# This struct is used to specify the required functionality of the vertex shader
@dataclass  # was a struct
class _rpD3D9VertexShaderDescriptor:
    RwUInt8 numDirectionalLights : 4
    RwUInt8 numPointLights : 4
    RwUInt8 numSpotLights : 4
    RwUInt8 numTexCoords : 4

    RwUInt8 morphing : 1
    RwUInt8 numWeights : 3
    RwUInt8 prelit : 1
    RwUInt8 normals : 1
    RwUInt8 normalizeNormals : 1
    RwUInt8 modulateMaterial : 1
    RwUInt8 fogMode : 2
    RwUInt8 effect : 6


#
# Offsets for the required vertex shader constants.
# The combined transposed matrix world-view-projection is always at offset 0.
# The ambient is always at offset 4.
# The first light is always at offset 5.
# 0xFF indicates that the specified constant is not used.
@dataclass  # was a struct
class _rpD3D9VertexShaderDispatchDescriptor:
    self.offsetMaterialColor: "RwUInt8" = None
    self.offsetFogRange: "RwUInt8" = None
    self.offsetEffect: "RwUInt8" = None
    self.offsetMorphingCoef: "RwUInt8" = None
    self.offsetBoneMatrices: "RwUInt8" = None
    self.pad = [None] * 3  # was RwUInt8[3]


# #endif /* !defined(DOXYGEN) */

#
# Vertex shader pipeline callbacks

RxD3D9ResEntryHeader = struct RxD3D9ResEntryHeader
RxD3D9InstanceData = struct RxD3D9InstanceData
RpMaterial = struct RpMaterial

# Initialize shared components of "desc" and to prepare internal render data

# typedef RwBool (*_rxD3D9VertexShaderInstanceCallBack)(void *object, RxD3D9ResEntryHeader *resEntryHeader, RwBool reinstance)

# typedef void (*_rxD3D9VertexShaderBeginCallBack)(void *object, RwUInt32 type, _rpD3D9VertexShaderDescriptor  *desc)

# _rwD3D9VSSetActiveWorldMatrix MUST be called before using this two callbacks

# typedef RwV4d * (*_rxD3D9VertexShaderLightingCallBack)(void *object, RwUInt32 type, RwV4d    *shaderConstantPtr, _rpD3D9VertexShaderDescriptor  *desc)

# typedef void *(*_rxD3D9VertexShaderGetMaterialShaderCallBack)(const RpMaterial *material, _rpD3D9VertexShaderDescriptor *desc, _rpD3D9VertexShaderDispatchDescriptor *dispatch)


# typedef void (*_rxD3D9VertexShaderMeshRenderCallBack)(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedMesh, const _rpD3D9VertexShaderDescriptor  *desc, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

# typedef void (*_rxD3D9VertexShaderEndCallBack)(void *object, RwUInt32 type, _rpD3D9VertexShaderDescriptor  *desc)

# RWPUBLICEND

_rxD3D9VertexShaderInstanceNodeData = struct __rxD3D9VertexShaderInstanceNodeData
@dataclass  # was a struct
class __rxD3D9VertexShaderInstanceNodeData:
    self.instanceCallback: "_rxD3D9VertexShaderInstanceCallBack" = None
    self.beginCallback: "_rxD3D9VertexShaderBeginCallBack" = None
    self.lightingCallback: "_rxD3D9VertexShaderLightingCallBack" = None
    self.getmaterialshaderCallback: "_rxD3D9VertexShaderGetMaterialShaderCallBack" = None
    self.meshRenderCallback: "_rxD3D9VertexShaderMeshRenderCallBack" = None
    self.endCallback: "_rxD3D9VertexShaderEndCallBack" = None

#
# Global variables
_rxD3D9VertexShaderConstants = [None] * 0  # was RwV4d[]

_rwD3D9VertexShaderMaxConstants: "RwUInt32" = None

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # RWPUBLICEND

    void: "extern" = None
    _rpD3D9VertexShaderCacheOpen(void)

    # RWPUBLIC
    #
    # This function frees the vertex shaders cache.
    void: "extern" = None
    _rpD3D9VertexShaderCachePurge(void)

    #
    # This function returns the vertex shader that supports the "desc" operations
    # and fills the info on the "dispatch" variable.
    extern void *
    _rpD3D9GetVertexShader(const _rpD3D9VertexShaderDescriptor *desc, _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    RwUInt32: "extern" = None
    _rpD3D9GetNumConstantsUsed(const _rpD3D9VertexShaderDescriptor *desc)

    # Vertex shader pipeline functions
    void: "extern" = None
    _rxD3D9VertexShaderDefaultBeginCallBack(void *object, RwUInt32 type, _rpD3D9VertexShaderDescriptor *desc)

    extern RwV4d *
    _rxD3D9VertexShaderDefaultLightingCallBack(void *object, RwUInt32 type, RwV4d *shaderConstantPtr, _rpD3D9VertexShaderDescriptor *desc)

    extern void *
    _rxD3D9VertexShaderDefaultGetMaterialShaderCallBack(const RpMaterial *material, _rpD3D9VertexShaderDescriptor *desc, _rpD3D9VertexShaderDispatchDescriptor *dispatch)
    void: "extern" = None
    _rxD3D9VertexShaderDefaultMeshRenderCallBack(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedMesh, const _rpD3D9VertexShaderDescriptor *desc, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    void: "extern" = None
    _rxD3D9VertexShaderDefaultEndCallBack(void *object, RwUInt32 type, _rpD3D9VertexShaderDescriptor *desc)

    # Useful vertex shader functions
    void: "extern" = None
    _rpD3D9VertexShaderUpdateLightsColors(RwV4d *shaderConstantPtr, const _rpD3D9VertexShaderDescriptor *desc, RwReal ambientCoef, RwReal diffuseCoef)

    void: "extern" = None
    _rpD3D9VertexShaderUpdateMaterialColor(const RwRGBA *color, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    void: "extern" = None
    _rpD3D9VertexShaderUpdateFogData(const _rpD3D9VertexShaderDescriptor *desc, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)
    void: "extern" = None
    _rpD3D9VertexShaderUpdateMorphingCoef(RwReal morphingCoef, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    void: "extern" = None
    _rpD3DVertexShaderSetUVAnimMatrix(RwMatrix *matrix, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    void: "extern" = None
    _rpD3D9VertexShaderSetEnvMatrix(RwFrame *frame, const _rpD3D9VertexShaderDescriptor *desc, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    void: "extern" = None
    _rpD3D9VertexShaderSetBumpMatrix(RwFrame *frame, RwReal factor, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* D3D9VERTEXSHADER_H */
