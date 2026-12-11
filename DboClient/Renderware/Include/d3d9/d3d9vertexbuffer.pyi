# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d9/d3d9vertexbuffer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d9/d3d9vertexbuffer.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d9vertexbuffer.h                                             *
# *
# Purpose : See d3d9vertexbuffer.c                                         *
# *

# #ifndef D3D9VERTEXBUFFER_H  (preprocessor? i barely know her)
D3D9VERTEXBUFFER_H = True

#
# Includes

#
# Global Defines
LPVERTEXBUFFER = LPDIRECT3DVERTEXBUFFER9

#
# Global Types

#
# Global Variables

#
# Function prototypes

# RWPUBLIC
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # RWPUBLICEND

    RwBool: "extern" = None
    _rwD3D9VertexBufferManagerOpen(void)

    void: "extern" = None
    _rwD3D9VertexBufferManagerClose(void)

    void: "extern" = None
    _rwD3D9DynamicVertexBufferRelease(void)

    RwBool: "extern" = None
    _rwD3D9DynamicVertexBufferRestore(void)

    void: "extern" = None
    _rwD3D9DynamicVertexBufferManagerForceDiscard(void)

    # RWPUBLIC

    void: "extern" = None
    RwD3D9VertexBufferManagerChangeDefaultSize(RwUInt32 defaultSize)

    #
    # To get a pointer to a static vertex buffer
    # Use both functions, Create and Destroy, not only Create
    RwBool: "extern" = None
    RwD3D9CreateVertexBuffer(RwUInt32 stride, RwUInt32 size, void **vertexBuffer, RwUInt32 *offset)

    void: "extern" = None
    RwD3D9DestroyVertexBuffer(RwUInt32 stride, RwUInt32 size, void *vertexBuffer, RwUInt32 offset)

    #
    # To get a pointer to a Dynamic vertex buffer
    # Use both functions, Create and Destroy, not only Create
    extern RwBool RwD3D9DynamicVertexBufferCreate(RwUInt32 size, void **vertexBuffer)

    extern void RwD3D9DynamicVertexBufferDestroy(void *vertexBuffer)

    #
    # To get a temporary pointer to a Dynamic vertex buffer memory
    # Don't use with the previous functions because
    # it mantains an internal list of dinamic vertex buffers
    extern RwBool RwD3D9DynamicVertexBufferLock(RwUInt32 vertexSize, RwUInt32 numVertex, void **vertexBufferOut, void **vertexDataOut, RwUInt32 *baseIndexOut)

    extern RwBool RwD3D9DynamicVertexBufferUnlock(void *vertexBuffer)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* D3D9VERTEXBUFFER_H */
