# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/opengl/skinopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/opengl/skinopengl.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  skinopengl.h
#
# Purpose:
#

# #if !defined( SKINOPENGL_H )  (preprocessor? i barely know her)
SKINOPENGL_H = True

# =====================================================================
# Includes
# =====================================================================
from rpskin import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================
rpSKINMAXNUMBEROFMATRICES = 256

_rpSkinOpenGLPipeline = lambda _idx: None
(_rpSkinGlobals.platform.pipelines[(_idx) - 1])


# =====================================================================
# Module specific type definitions
# =====================================================================
@dataclass  # was a struct
class SkinPlatformData:
    self.maxWeights: "RwUInt32" = None


@dataclass  # was a struct
class SkinGlobalPlatform:
    self.pipelines = [None] * rpSKINOPENGLPIPELINEMAX - 1  # was RxPipeline[rpSKINOPENGLPIPELINEMAX - 1]

    self.lastHierarchyUsed: "void" = None

    self.lastRenderFrame: "RwUInt32" = None

    self.lastFrame: "void" = None


# =====================================================================
# Extern variables
# =====================================================================
# #if !defined(TEAMOPENGL_H)
_rwOpenGLExt: "RwOpenGLExtensions" = None
# #endif /* !defined(TEAMOPENGL_H) */


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    void: "extern" = None
    _rxOpenGLAllInOneAtomicInstanceVertexArray( RxOpenGLMeshInstanceData *instanceData, RpAtomic *atomic, const RpGeometry *geometry, RpGeometryFlag geomFlags, RwInt32 numTexCoords, const RwBool reinstance, RxVertexIndex *remapTable, RwUInt8 *baseVertexMem )

    # #if !defined(TEAMOPENGL_H)
    extern RxPipeline *
    _rpSkinOpenGLPipelineCreate( const RpSkinType type, RxOpenGLAllInOneRenderCallBack renderCB )
    # #endif /* !defined(TEAMOPENGL_H) */

    extern RwMatrix *
    _rpSkinOpenGLPrepareAtomicMatrix( RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy )

    RwUInt32: "extern" = None
    _rpSkinOpenGLSkinPlatformGetMaxWeights( const RpSkin *skin )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( SKINOPENGL_H ) */
