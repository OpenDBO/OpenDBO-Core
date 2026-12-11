# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpptank/opengl/ptankopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpptank/opengl/ptankopengl.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  ptankopengl.h
#
# Purpose: RpPTank for OpenGL
#

# #if !defined( PTANKOPENGL_H )  (preprocessor? i barely know her)
PTANKOPENGL_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    # =====================================================================
    # Extern variables
    # =====================================================================
    defaultCB: "RpPTankCallBacks" = None

    _rwOpenGLExt: "RwOpenGLExtensions" = None


    # =====================================================================
    # Extern function prototypes
    # =====================================================================

    RwBool: "extern" = None
    _rwOpenGLSetRenderState( RwRenderState state, void *param )

    RwBool: "extern" = None
    _rwOpenGLGetRenderState( RwRenderState state, void *param )

    void: "extern" = None
    _rxOpenGLDefaultAllInOneAtomicLightingCB( void *object )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( PTANKOPENGL_H ) */
