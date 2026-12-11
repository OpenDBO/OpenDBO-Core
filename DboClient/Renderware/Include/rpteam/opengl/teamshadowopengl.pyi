# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamshadowopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamshadowopengl.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamshadowopengl.h
#
# Purpose:
#

# #if !defined( TEAMSHADOWOPENGL_H )  (preprocessor? i barely know her)
TEAMSHADOWOPENGL_H = True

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

    void: "extern" = None
    _rpTeamOpenGLSkinShadowRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( TEAMSHADOWOPENGL_H ) */
