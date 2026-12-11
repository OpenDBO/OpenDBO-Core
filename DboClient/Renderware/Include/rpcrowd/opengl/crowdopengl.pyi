# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcrowd/opengl/crowdopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpcrowd/opengl/crowdopengl.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  crowdopengl.h
#
# Purpose: RpCrowd for OpenGL
#

# #if !defined( CROWDOPENGL_H )  (preprocessor? i barely know her)
CROWDOPENGL_H = True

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
    _rwOpenGLExt: "RwOpenGLExtensions" = None


    # =====================================================================
    # Extern function prototypes
    # =====================================================================

    RwBool: "extern" = None
    _rwOpenGLSetRenderState( RwRenderState state, void *param )

    RwBool: "extern" = None
    _rwOpenGLGetRenderState( RwRenderState state, void *param )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( CROWDOPENGL_H ) */
