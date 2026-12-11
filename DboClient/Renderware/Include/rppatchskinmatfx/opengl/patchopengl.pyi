# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopengl.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopengl.h
#
# Purpose:
#

# #if !defined( PATCHOPENGL_H )  (preprocessor? i barely know her)
PATCHOPENGL_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================
_rpPatchOpenGLPipeline = lambda _idx: None
(_rpPatchGlobals.platform.pipelines[(_idx) - 1])


# =====================================================================
# Module specific type definitions
# =====================================================================
@dataclass  # was a struct
class PatchPlatform:
    self.pipelines = [None] * rpPATCHOPENGLPIPELINEMAX - 1  # was RxPipeline[rpPATCHOPENGLPIPELINEMAX - 1]
PatchPlatform = struct PatchPlatform


# =====================================================================
# Extern variables
# =====================================================================
openglPatchSkinInterleavedArrays: "RwUInt8" = None


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    extern RpAtomic*
    _rpPatchOpenGLAtomicRenderCB( RpAtomic *atomic )

    extern RxPipeline *
    _rpPatchOpenGLCreateGenericPipe( void )

    RwUInt32: "extern" = None
    _rpPatchOpenGLGetNumVerticesFromResEntry( const RwResEntry *resEntry )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( PATCHOPENGL_H ) */
