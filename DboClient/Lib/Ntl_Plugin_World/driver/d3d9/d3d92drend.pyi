# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d92drend.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d92drend.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D92drend.h                                                    *
# *
# Purpose : 2D primitive rendering functions.                             *
# *

# #ifndef D3D92DREND_H  (preprocessor? i barely know her)
D3D92DREND_H = True

def _rwD3D9Im2DRenderOpen() -> "RwBool": ...

def _rwD3D9Im2DRenderLine(verts, numVerts, vert1, vert2) -> "RwBool": ...
def _rwD3D9Im2DRenderTriangle(verts, numVerts, vert1, vert2, vert3) -> "RwBool": ...
def _rwD3D9Im2DRenderPrimitive(primType, verts, numVerts) -> "RwBool": ...
def _rwD3D9Im2DRenderIndexedPrimitive(primType, verts, numVerts, indices, numIndices) -> "RwBool": ...

def _rwD3D9Im2DRenderClose() -> None: ...

# #endif /* D3D92DREND_H */
