# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d8/d3d82drend.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d8/d3d82drend.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D82drend.h                                                    *
# *
# Purpose : 2D primitive rendering functions.                             *
# *

# #ifndef D3D82DREND_H  (preprocessor? i barely know her)
D3D82DREND_H = True

def _rwD3D8Im2DRenderOpen() -> "RwBool": ...

def _rwD3D8Im2DRenderLine(verts, numVerts, vert1, vert2) -> "RwBool": ...
def _rwD3D8Im2DRenderTriangle(verts, numVerts, vert1, vert2, vert3) -> "RwBool": ...
def _rwD3D8Im2DRenderPrimitive(primType, verts, numVerts) -> "RwBool": ...
def _rwD3D8Im2DRenderIndexedPrimitive(primType, verts, numVerts, indices, numIndices) -> "RwBool": ...

def _rwD3D8Im2DRenderClose() -> None: ...

# #endif /* D3D82DREND_H */
