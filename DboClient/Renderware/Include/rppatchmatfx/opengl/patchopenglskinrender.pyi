# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/opengl/patchopenglskinrender.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/opengl/patchopenglskinrender.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglskinrender.h
#
# Purpose:
#

# #if !defined( PATCHOPENGLSKINRENDER_H )  (preprocessor? i barely know her)
PATCHOPENGLSKINRENDER_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Extern variables
# =====================================================================


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    extern RwMatrix *
    _rpSkinOpenGLPrepareAtomicMatrix( RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy )

    RwUInt32: "extern" = None
    _rpSkinOpenGLSkinPlatformGetMaxWeights( const RpSkin *skin )

    # #if !defined( NOASM )

    void: "extern" = None
    _rpSkinIntelx86MatrixBlend( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwV3d *vertices, const RwV3d *originalVertices, RwV3d *normals, const RwV3d *originalNormals, RwUInt32 stride )

    # #if !defined( NOSSEASM )

    void: "extern" = None
    _rpSkinIntelSSEMatrixBlend( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride )

    void: "extern" = None
    _rpSkinIntelSSEMatrixBlend2Weights( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride )

    void: "extern" = None
    _rpSkinIntelSSEMatrixBlend1Weight( RwInt32 numVertices, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride )

    # #endif /* !defined( NOSSEASM ) */

    # #else /* !defined( NOASM ) */

    void: "extern" = None
    _rpSkinGenericMatrixBlend( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride )

    # #endif /* !defined( NOASM ) */

    extern RpAtomic*
    _rpPatchOpenGLSkinAtomicRenderCB( RpAtomic *atomic )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( PATCHOPENGLSKINRENDER_H ) */
