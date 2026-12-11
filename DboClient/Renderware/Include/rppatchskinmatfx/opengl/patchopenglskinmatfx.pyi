# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopenglskinmatfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopenglskinmatfx.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglskinmatfx.h
#
# Purpose:
#

# #if !defined( PATCHOPENGLSKINMATFX_H )  (preprocessor? i barely know her)
PATCHOPENGLSKINMATFX_H = True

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

    void: "extern" = None
    _rpMatFXOpenGLAllInOneRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( PATCHOPENGLSKINMATFX_H ) */
