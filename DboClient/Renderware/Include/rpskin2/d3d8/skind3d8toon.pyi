# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d8/skind3d8toon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d8/skind3d8toon.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef SKIND3D8TOON_H  (preprocessor? i barely know her)
SKIND3D8TOON_H = True

extern RxPipeline *
_rpSkinD3D8CreateToonPipe()

RwBool: "extern" = None
_rwD3D8SkinToonNeedsAManagedVertexBuffer(const RpAtomic *atomic)

# #endif
