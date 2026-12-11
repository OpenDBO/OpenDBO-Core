# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamopengl.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamopengl.h
#
# Purpose:
#

# #if !defined( TEAMOPENGL_H )  (preprocessor? i barely know her)
TEAMOPENGL_H = True

# =====================================================================
# Includes
# =====================================================================
from teamskinopengl import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================
TEAMSHADOWALLINONE = /* Render shadows as all in one. */
TEAMSHADOWSPRIVATELOOPx = /* Render shadows all together. */


# =====================================================================
# Module specific type definitions
# =====================================================================
class _rpTeamOpenGLPipeId(IntEnum):
    TEAMOPENGLPIPEID_NAPIPE = 0
    TEAMOPENGLPIPEID_STATIC = auto()
    TEAMOPENGLPIPEID_SKINNED = auto()
    TEAMOPENGLPIPEID_STATIC_MATFX = auto()
    TEAMOPENGLPIPEID_SKINNED_MATFX = auto()
    TEAMOPENGLPIPEID_STATIC_SHADOW = auto()
    TEAMOPENGLPIPEID_SKINNED_SHADOW = auto()

    TEAMOPENGLPIPEID_MAX = auto()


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
    _rpTeamOpenGLSetRenderPipeline( RxPipeline *pipe, _rpTeamOpenGLPipeId pipeId )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( TEAMOPENGL_H ) */
