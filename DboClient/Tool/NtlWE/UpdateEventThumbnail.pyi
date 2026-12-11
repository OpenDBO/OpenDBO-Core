# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventThumbnail.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventThumbnail.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CUpdateEventThumbnail:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def CreateThumbnail(self) -> None: ...
    def RenderThumbnail(self) -> None: ...
    def RestoreThumbnail(self) -> None: ...

    def LoadThumbnailTex(self, pName) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_pThumbnailTex: "RwTexture" = None
    self.m_ThumbnailVert = [None] * 4  # was RwIm2DVertex[4]
