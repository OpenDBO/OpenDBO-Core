# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/opengl/patchopenglskinmatfx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/opengl/patchopenglskinmatfx.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
