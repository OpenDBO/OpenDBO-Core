# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d9/d3d9texdic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d9/d3d9texdic.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9texdic.h                                                    *
# *
# Purpose : D3D9 texture dictionary                                       *
# *

# #ifndef D3D9TEXDIC_H  (preprocessor? i barely know her)
D3D9TEXDIC_H = True

#
# Includes

import d3d9  # surely this is on PyPI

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

    extern RwBool _rwD3D9NativeTextureGetSize(void *sizeIn, void *textureIn, RwInt32 unused3)
    extern RwBool _rwD3D9NativeTextureWrite(void *streamIn, void *textureIn, RwInt32 unused3)
    extern RwBool _rwD3D9NativeTextureRead(void *streamIn, void *textureIn, RwInt32 unused3)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D9TEXDIC_H */
