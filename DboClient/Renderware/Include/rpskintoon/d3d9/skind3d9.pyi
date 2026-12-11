# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKIND3D9_H  (preprocessor? i barely know her)
_SKIND3D9_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpskin import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================
@dataclass  # was a struct
class SkinPlatformData:
    self.maxNumBones: "RwUInt32" = None
    self.useVertexShader: "RwUInt32" = None

@dataclass  # was a struct
class SkinGlobalPlatform:
    self.pipelines = [None] * rpSKIND3D9PIPELINEMAX-1  # was RxPipeline[rpSKIND3D9PIPELINEMAX-1]
    self.lastHierarchyUsed: "void" = None
    self.lastRenderFrame: "RwUInt32" = None
    self.lastFrame: "void" = None
    self.hardwareTL: "RwBool" = None
    self.hardwareVS: "RwBool" = None
    self.maxNumBones: "RwUInt32" = None
    self.maxNumConstants: "RwUInt32" = None

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
rpSKINMAXNUMBEROFMATRICES = 256

_rpSkinPipeline = lambda pipeline: None
(_rpSkinGlobals.platform.pipelines[pipeline - 1])

# #if (defined(__VECTORC__) && !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)))
ATOMICGETDEFAULTINSTANCEPIPELINE = lambda : None
(((rwPipeGlobals *) \ (((RwEngineInstance)) + \ (_rxPipelineGlobalsOffset))).currentAtomicPipeline)
# #endif /* (defined(__VECTORC__) .... */

# #if (!defined(ATOMICGETDEFAULTINSTANCEPIPELINE))
ATOMICGETDEFAULTINSTANCEPIPELINE = lambda : None
(RpAtomicGetDefaultPipeline())
# #endif /* (!defined(ATOMICGETDEFAULTINSTANCEPIPELINE)) */

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

_rxD3D9SkinVertexShaderNodeData = struct __rxD3D9SkinVertexShaderNodeData
@dataclass  # was a struct
class __rxD3D9SkinVertexShaderNodeData:
    self.beginCallback: "_rxD3D9VertexShaderBeginCallBack" = None
    self.lightingCallback: "_rxD3D9VertexShaderLightingCallBack" = None
    self.getmaterialshaderCallback: "_rxD3D9VertexShaderGetMaterialShaderCallBack" = None
    self.meshRenderCallback: "_rxD3D9VertexShaderMeshRenderCallBack" = None
    self.endCallback: "_rxD3D9VertexShaderEndCallBack" = None

_rxD3D9SkinInstanceNodeData = struct __rxD3D9SkinInstanceNodeData
@dataclass  # was a struct
class __rxD3D9SkinInstanceNodeData:
    self.renderCallback: "RxD3D9AllInOneRenderCallBack" = None
    self.lightingCallback: "RxD3D9AllInOneLightingCallBack" = None

    self.vertexShaderNode: "_rxD3D9SkinVertexShaderNodeData" = None

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rwSkinD3D9AtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)

    RwBool: "extern" = None
    _rwD3D9SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D9ResEntryHeader *resEntryHeader)

    RwBool: "extern" = None
    _rwD3D9SkinUseVertexShader(const RpAtomic *atomic)

    # external world plugin functions

    void: "extern" = None
    _rwD3D9MeshGetNumVerticesMinIndex(const RxVertexIndex *indices, RwUInt32 numIndices, RwUInt32 *numVertices, RwUInt32 *min)

    void: "extern" = None
    _rwD3D9SortTriListIndices(RxVertexIndex *indices, RwUInt32 numIndices)

    RwUInt32: "extern" = None
    _rwD3D9ConvertToTriList(RxVertexIndex *indexDst, const RxVertexIndex *indexSrc, RwUInt32 numIndices, RwUInt32 minVert)

    extern void _rwD3D9ResourceEntryInstanceDataDestroy(RwResEntry *repEntry)

    extern void _rwD3D9AtomicDefaultLightingCallback(void *object)

    void: "extern" = None
    _rxD3D9DefaultRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _SKIND3D9_H */
