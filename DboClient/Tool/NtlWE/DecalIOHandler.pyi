# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/DecalIOHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/DecalIOHandler.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class eDECAL_EDIT_MODE(IntEnum):
    eDEM_IDLE_MODE = 0
    eDEM_EDIT_MODE = auto()


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")


from NtlPLWorldDecal import *  # noqa: F403 (it is fine)


class CDecalIOHandler:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Update(self) -> "VOID": ...
    def Render(self) -> "VOID": ...

    # private:  (we are all consenting adults here)
    # drag info.
    self.m_pNtlPLEntity: "CNtlPLEntity" = None
    self.m_pRectInDetailBrush: "CNtlWorldBrush" = None
    self.m_pRectInDetailBrushSelecter: "CNtlWorldBrush" = None

    self.m_Mode: "eDECAL_EDIT_MODE" = None

    # private:  (we are all consenting adults here)
    def On_DEM_IDLE(self) -> "VOID": ...
    def On_DEM_EDIT(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def Delete(self) -> "VOID": ...
    def ApplyDecalPropParam(self, _DecalPropParam) -> "VOID": ...
    def RenderText(self, _pCharset, LenWindowWidth, LenWindowHeight) -> "VOID": ...
