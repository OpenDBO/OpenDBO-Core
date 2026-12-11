# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8texdic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8texdic.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D8texdic.h                                                    *
# *
# Purpose : D3D8 texture dictionary                                       *
# *

# #ifndef D3D8TEXDIC_H  (preprocessor? i barely know her)
D3D8TEXDIC_H = True

#
# Includes

import d3d8  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# Global variables (across program)

#
# Function prototypes
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwBool _rwD3D8NativeTextureGetSize(void *sizeIn, void *textureIn, RwInt32 unused3)
    extern RwBool _rwD3D8NativeTextureWrite(void *streamIn, void *textureIn, RwInt32 unused3)
    extern RwBool _rwD3D8NativeTextureRead(void *streamIn, void *textureIn, RwInt32 unused3)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D8TEXDIC_H */
