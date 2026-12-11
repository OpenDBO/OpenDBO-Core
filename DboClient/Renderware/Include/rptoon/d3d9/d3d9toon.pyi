# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/d3d9/d3d9toon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/d3d9/d3d9toon.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef D3D9TOON_H  (preprocessor? i barely know her)
D3D9TOON_H = True

void: "extern" = None
_rpToonD3D9RenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

def _rpToonD3D9BackfaceExtrudeInit() -> None: ...

def _rpToonD3D9BackfaceExtrudeDestroy() -> None: ...

_rpToonD3D9BackfaceExtrudeRender: "void" = None
( RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags, RpToonGeo *toonGeo )

# Internal driver functions
def _rwD3D9RenderStateVertexAlphaEnable(enable) -> "RwBool": ...
def _rwD3D9RenderStateSrcBlend(srcBlend) -> "RwBool": ...
def _rwD3D9RenderStateDestBlend(dstBlend) -> "RwBool": ...


# #endif
