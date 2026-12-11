# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfx/d3d9/skind3d9generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfx/d3d9/skind3d9generic.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKIND3D9GENERIC_H  (preprocessor? i barely know her)
_SKIND3D9GENERIC_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpskin import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
_rwD3D9MatrixTransposed = struct _rwD3D9MatrixTransposed
@dataclass  # was a struct
class _rwD3D9MatrixTransposed:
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

    # Skin blending functions
    void: "extern" = None
    _rpD3D9SkinGenericMatrixBlend(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    void: "extern" = None
    _rpD3D9SkinGenericMatrixBlend1Weight(RwInt32 numVertices, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    void: "extern" = None
    _rpD3D9SkinGenericMatrixBlend1Matrix(RwInt32 numVertices, const _rwD3D9MatrixTransposed *matrix, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    void: "extern" = None
    _rpD3D9SkinGenericMatrixBlend2Weights(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    # Transposed functions
    void: "extern" = None
    _rwD3D9MatrixMultiplyTranspose(_rwD3D9MatrixTransposed *dstMat, const RwMatrix *matA, const RwMatrix *matB)

    void: "extern" = None
    _rwD3D9MatrixCopyTranspose(_rwD3D9MatrixTransposed *dstMat, const RwMatrix *mat)

    extern _rwD3D9MatrixTransposed *
    _rwD3D9SkinPrepareMatrixTransposed(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)

    extern RwMatrix *
    _rwD3D9SkinPrepareMatrix(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _SKIND3D9GENERIC_H */
