# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/d3d8/noded3d8patchskinatomicinstance.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/d3d8/noded3d8patchskinatomicinstance.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NODED3D8PATCHSKINATOMICINSTANCE_H  (preprocessor? i barely know her)
_NODED3D8PATCHSKINATOMICINSTANCE_H = True
# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

import d3d8  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

from patchexpander import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rwD3D8PatchSkinAtomicAllInOneNodeNode( RxPipelineNodeInstance *self, const RxPipelineNodeParam *params )

    # external skin plugin functions
    extern RwMatrix *
    _rwD3D8SkinPrepareMatrix(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)

    # #if defined( NOASM )
    extern void _rpSkinGenericMatrixBlend(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    # #else
    extern void _rpSkinIntelx86MatrixBlend( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwV3d *vertices, const RwV3d *originalVertices, RwV3d *normals, const RwV3d *originalNormals, RwUInt32 stride)

    # #if !defined(NOSSEASM)
    extern void _rpSkinIntelSSEMatrixBlend( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    # #endif

    # #endif

    # external world functions
    void: "extern" = None
    _rwD3D8AtomicDefaultLightingCallback(void *object)

    RwBool: "extern" = None
    _rxD3D8VertexBufferManagerCreate(RwUInt32 fvf, RwUInt32 size, void **vertexBuffer, RwUInt32 *baseIndex)

    void: "extern" = None
    _rxD3D8VertexBufferManagerDestroy(RwUInt32 fvf, RwUInt32 size, void *vertexBuffer, RwUInt32 baseIndex)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _NODED3D8PATCHSKINATOMICINSTANCE_H */
