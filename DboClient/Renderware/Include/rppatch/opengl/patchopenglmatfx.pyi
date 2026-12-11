# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/opengl/patchopenglmatfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch/opengl/patchopenglmatfx.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglmatfx.h
#
# Purpose:
#

# #if !defined( PATCHOPENGLMATFX_H )  (preprocessor? i barely know her)
PATCHOPENGLMATFX_H = True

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

    extern RxPipeline *
    _rpMatFXOpenGLAtomicPipelineCreate( void )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( PATCHOPENGLMATFX_H ) */
