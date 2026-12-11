# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/baim2dgl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/opengl/baim2dgl.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baim2dgl.h                                                    *
# *
# Purpose : 2D immediate mode functionality                               *
# *

# #ifndef BAIM2DGL_H  (preprocessor? i barely know her)
BAIM2DGL_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    void: "extern" = None
    _rwOpenGLIm2DOpen( RwDevice *device )

    void: "extern" = None
    _rwOpenGLIm2DClose( void )

    void: "extern" = None
    _rwOpenGLIm2DSetSubmitFuncs( RwBool gouraudOn, RwBool textureOn )

    void: "extern" = None
    _rwOpenGLIm2DSetVertexFuncs( RwBool zTestOn, RwBool zWriteOn, RwBool alphaVertexOn, RwBool fogOn )

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* BAIM2DGL_H */
