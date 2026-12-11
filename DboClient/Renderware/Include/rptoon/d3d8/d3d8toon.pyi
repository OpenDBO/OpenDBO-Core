# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/d3d8/d3d8toon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/d3d8/d3d8toon.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef D3D8TOON_H  (preprocessor? i barely know her)
D3D8TOON_H = True

void: "extern" = None
_rpToonD3D8RenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

def _rpToonD3D8BackfaceExtrudeInit() -> None: ...

def _rpToonD3D8BackfaceExtrudeDestroy() -> None: ...

_rpToonD3D8BackfaceExtrudeRender: "void" = None
( RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags, RpToonGeo *toonGeo )

# Internal driver functions
def _rwD3D8RenderStateVertexAlphaEnable(enable) -> "RwBool": ...
def _rwD3D8RenderStateSrcBlend(srcBlend) -> "RwBool": ...
def _rwD3D8RenderStateDestBlend(dstBlend) -> "RwBool": ...

# #endif
