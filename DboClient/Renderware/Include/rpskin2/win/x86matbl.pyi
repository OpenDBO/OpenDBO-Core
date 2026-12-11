# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/win/x86matbl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/win/x86matbl.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   x86matbl.h                                                  *
# *
# Purpose :   Intel x86 matrix-blending functions                         *
# *

# #ifndef X86MATBL_H  (preprocessor? i barely know her)
X86MATBL_H = True

#
# Includes

#
# Defines

#
# Global Types


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    extern RwMatrix *
    _rpSkinPrepareAtomicMatrix(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)

    extern RwMatrix *
    _rpSkinPrepareAtomicMatrixWorldSpace(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)


    # #if !defined( NOASM )

    # #if defined( RWDEBUG )

    extern void _rpSkinIntelx86ConfirmConstants(void)

    # #endif /* defined( RWDEBUG ) */


    extern void _rpSkinIntelx86MatrixBlend( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwV3d *vertices, const RwV3d *originalVertices, RwV3d *normals, const RwV3d *originalNormals, RwUInt32 stride)

    # #else /* !defined( NOASM ) */

    extern void _rpSkinGenericMatrixBlend(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    # #endif /* !defined( NOASM ) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* X86MATBL_H */
