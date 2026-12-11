# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/opengl/im3dpipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/opengl/im3dpipe.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  im3dpipe.h
#
# Purpose: OpenGL immediate mode pipelines
#

# #if !defined( IM3DPIPE_H )  (preprocessor? i barely know her)
IM3DPIPE_H = True

# =====================================================================
# Includes
# =====================================================================
from batypes import *  # noqa: F403 (it is fine)
from p2core import *  # noqa: F403 (it is fine)
from baim3d import *  # noqa: F403 (it is fine)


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

    RwBool: "extern" = None
    _rwIm3DCreatePlatformTransformPipeline( RxPipeline **globalPipe )

    RwBool: "extern" = None
    _rwIm3DCreatePlatformRenderPipelines( rwIm3DRenderPipelines *globalPipes )

    void: "extern" = None
    _rwIm3DDestroyPlatformTransformPipeline( RxPipeline **globalPipe )

    void: "extern" = None
    _rwIm3DDestroyPlatformRenderPipelines( rwIm3DRenderPipelines *globalPipes )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( IM3DPIPE_H ) */
