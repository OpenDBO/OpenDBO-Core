# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfx/d3d8/skind3d8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfx/d3d8/skind3d8.h` (147 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKIND3D8_H  (preprocessor? i barely know her)
_SKIND3D8_H = True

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
    self.reserved: "RwUInt32" = None

@dataclass  # was a struct
class SkinGlobalPlatform:
    self.pipelines = [None] * rpSKIND3D8PIPELINEMAX-1  # was RxPipeline[rpSKIND3D8PIPELINEMAX-1]
    self.lastHierarchyUsed: "void" = None
    self.lastRenderFrame: "RwUInt32" = None
    self.lastFrame: "void" = None
    self.hardwareTL: "RwBool" = None
    self.hardwareVS: "RwBool" = None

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
_rxD3D8SkinInstanceNodeData = struct __rxD3D8SkinInstanceNodeData
@dataclass  # was a struct
class __rxD3D8SkinInstanceNodeData:
    self.renderCallback: "RxD3D8AllInOneRenderCallBack" = None
    /* Render callback */
    self.lightingCallback: "RxD3D8AllInOneLightingCallBack" = None
    /* Lighting callback */

_rwD3D8MatrixTransposed = struct _rwD3D8MatrixTransposed
@dataclass  # was a struct
class _rwD3D8MatrixTransposed:
    RwReal right_x, up_x, at_x, pos_x
    RwReal right_y, up_y, at_y, pos_y
    RwReal right_z, up_z, at_z, pos_z
    RwUInt32 pad1, pad2, pad3, pad4

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rwSkinD3D8AtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)

    extern RwMatrix *
    _rwD3D8SkinPrepareMatrix(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)

    RwBool: "extern" = None
    _rwD3D8SkinNeedsAManagedVertexBuffer(const RpAtomic *atomic, const RxD3D8ResEntryHeader *resEntryHeader)

    # Transposed functions

    void: "extern" = None
    _rwD3D8MatrixMultiplyTranspose(_rwD3D8MatrixTransposed *dstMat, const RwMatrix *matA, const RwMatrix *matB)

    void: "extern" = None
    _rwD3D8MatrixCopyTranspose(_rwD3D8MatrixTransposed *dstMat, const RwMatrix *mat)

    extern _rwD3D8MatrixTransposed *
    _rwD3D8SkinPrepareMatrixTransposed(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)

    # external world plugin functions

    void: "extern" = None
    _rwD3D8MeshGetNumVerticesMinIndex(RxVertexIndex *indices, RwUInt32 numIndices, RwInt32 *numVertices, RwUInt32 *min)

    extern void _rwD3D8ResourceEntryInstanceDataDestroy(RwResEntry *repEntry)

    extern void _rwD3D8AtomicDefaultLightingCallback(void *object)

    void: "extern" = None
    _rxD3D8DefaultRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    extern RwBool _rxD3D8VertexBufferManagerCreate(RwUInt32 fvf, RwUInt32 size, void **vertexBuffer, RwUInt32 *baseIndex)
    extern void _rxD3D8VertexBufferManagerDestroy(RwUInt32 fvf, RwUInt32 size, void *vertexBuffer, RwUInt32 baseIndex)

    extern RwBool _rxD3D8VertexBufferManagerCreateNoFVF(RwUInt32 stride, RwUInt32 size, void **vertexBuffer, RwUInt32 *baseIndex)

    extern void _rxD3D8VertexBufferManagerDestroyNoFVF(RwUInt32 stride, RwUInt32 size, void *vertexBuffer, RwUInt32 baseIndex)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _SKIND3D8_H */
