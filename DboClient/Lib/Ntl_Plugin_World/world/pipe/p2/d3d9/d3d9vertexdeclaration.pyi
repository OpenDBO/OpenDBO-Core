# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9vertexdeclaration.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9vertexdeclaration.h` (150 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d9vertexdeclaration.h                                         *
# *
# Purpose : See d3d9vertexdeclaration.c                                     *
# *

# #ifndef D3D9VERTEXDECLARATION_H  (preprocessor? i barely know her)
D3D9VERTEXDECLARATION_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from baworld import *  # noqa: F403 (it is fine)

from d3d9pipe import *  # noqa: F403 (it is fine)

#
# Global Defines

#
# Global Types

# RWPUBLIC

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationGetSize(RwUInt32 type)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationGetStride(const void *vertexDeclaration)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstV3d(RwUInt32 type, RwUInt8 *mem, const RwV3d *src, RwInt32 numVerts, RwUInt32 stride)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstV3dComp(RwUInt32 type, RwUInt8 *mem, const RpVertexNormal *src, RwInt32 numVerts, RwUInt32 stride)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstV3dMorph(RwUInt32 type, RwUInt8 *mem, const RwV3d *src1, const RwV3d *src2, RwReal scale, RwInt32 numVerts, RwUInt32 stride)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstV2d(RwUInt32 type, RwUInt8 *mem, const RwV2d *src, RwInt32 numVerts, RwUInt32 stride)

    RwBool: "extern" = None
    _rpD3D9VertexDeclarationInstColor(RwUInt8 *mem, const RwRGBA *color, RwInt32 numVerts, RwUInt32 stride)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstIndices(RwUInt32 type, RwUInt8 *mem, const RwUInt32 *indices, RwInt32 numVerts, RwUInt32 stride)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstIndicesRemap(RwUInt32 type, RwUInt8 *mem, const RwUInt32 *indices, const RwUInt8 *remap, RwInt32 numVerts, RwUInt32 stride)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstWeights(RwUInt32 type, RwUInt8 *mem, const RwV4d *src, RwInt32 numVerts, RwUInt32 stride)

    RwUInt32: "extern" = None
    _rpD3D9VertexDeclarationInstTangent(RwUInt32 type, RwUInt8 *mem, const RwV3d *pos, const RwV3d *normal, const RpVertexNormal *packedNormal, const RwTexCoords *texCoord, RxD3D9ResEntryHeader *meshHeader, RwUInt32 stride)

    void: "extern" = None
    _rpD3D9VertexDeclarationUnInstV3d(RwUInt32 type, RwV3d *dst, const RwUInt8 *src)

    void: "extern" = None
    _rpD3D9VertexDeclarationUnInstV2d(RwUInt32 type, RwV2d *dst, const RwUInt8 *src)

    void: "extern" = None
    _rpD3D9GetMinMaxValuesV3d(const RwV3d *src, RwInt32 numElements, RwV3d *min, RwV3d *max)

    void: "extern" = None
    _rpD3D9GetMinMaxValuesV2d(const RwV2d *src, RwInt32 numElements, RwV2d *min, RwV2d *max)

    RwUInt32: "extern" = None
    _rpD3D9FindFormatV3d(const RwV3d *src, RwInt32 numElements)

    RwUInt32: "extern" = None
    _rpD3D9FindFormatV2d(const RwV2d *src, RwInt32 numElements)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* D3D9VERTEXDECLARATION_H */
