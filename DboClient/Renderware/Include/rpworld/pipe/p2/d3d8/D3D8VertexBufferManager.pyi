# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/D3D8VertexBufferManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/D3D8VertexBufferManager.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D8VertexBufferManager.h                                      *
# *
# Purpose : See D3D8VertexBufferManager.c                                  *
# *

# #ifndef D3D8VERTEXBUFFERMANAGER_H  (preprocessor? i barely know her)
D3D8VERTEXBUFFERMANAGER_H = True

#
# Includes

import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

#
# Global Defines

#
# Global Types

#
# Global Variables

_RwD3DDevice: "LPDIRECT3DDEVICE8" = None

#
# Function prototypes

# RWPUBLIC
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # RWPUBLICEND

    extern RwBool _rxD3D8VertexBufferManagerOpen(void)

    extern void _rxD3D8VertexBufferManagerClose(void)

    # RWPUBLIC

    extern void RwD3D8VertexBufferManagerChangeDefaultSize(RwUInt32 defaultSize)

    extern RwBool _rxD3D8VertexBufferManagerCreate(RwUInt32 fvf, RwUInt32 size, void **vertexBuffer, RwUInt32 *baseIndex)

    extern void _rxD3D8VertexBufferManagerDestroy(RwUInt32 fvf, RwUInt32 size, void *vertexBuffer, RwUInt32 baseIndex)

    extern RwBool _rxD3D8VertexBufferManagerCreateNoFVF(RwUInt32 stride, RwUInt32 size, void **vertexBuffer, RwUInt32 *baseIndex)

    extern void _rxD3D8VertexBufferManagerDestroyNoFVF(RwUInt32 stride, RwUInt32 size, void *vertexBuffer, RwUInt32 baseIndex)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* D3D8VERTEXBUFFERMANAGER_H */
