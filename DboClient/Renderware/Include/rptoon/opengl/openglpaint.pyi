# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/opengl/openglpaint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/opengl/openglpaint.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  openglpaint.h
#
# Purpose: OpenGL Toon Implementation
#

# #if !defined( OPENGLPAINT_H )  (preprocessor? i barely know her)
OPENGLPAINT_H = True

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
_rwOpenGLExt: "RwOpenGLExtensions" = None


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    void: "extern" = None
    _rpToonOpenGLAllInOneRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )

    RwBool: "extern" = None
    _rwOpenGLSetRenderState( RwRenderState state, void *param )

    RwBool: "extern" = None
    _rwOpenGLGetRenderState( RwRenderState state, void *param )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( OPENGLPAINT_H ) */
