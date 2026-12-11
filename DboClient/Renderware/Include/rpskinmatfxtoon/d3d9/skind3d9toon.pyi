# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/d3d9/skind3d9toon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/d3d9/skind3d9toon.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef SKIND3D9TOON_H  (preprocessor? i barely know her)
SKIND3D9TOON_H = True

extern RxPipeline *
_rpSkinD3D9CreateToonPipe()

RwBool: "extern" = None
_rwD3D9SkinToonNeedsAManagedVertexBuffer(const RpAtomic *atomic)

# #endif
