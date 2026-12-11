# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/PathPoint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/PathPoint.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


dMAX_PATH_POINT = (255)


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")


class CPathPoint:
    # public:  (we are all consenting adults here)
    def __init__(self, _Pos): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_Pos: "RwV3d" = None
    self.m_PrevDist: "RwReal" = None
    self.m_Range: "RwReal" = None
    self.m_Visibility: "RwBool" = None

    self.m_pDispEntity: "CNtlPLEntity" = None

    # public:  (we are all consenting adults here)
    def SetVisibility(self, _Visibility) -> "VOID": ...
    def SetPosition(self, _Pos) -> "VOID": ...
    def GetVisibility(self) -> "RwBool":
        return m_Visibility
    def GetPosition(self) -> "RwV3d":
        return m_Pos
    def SetColor(self, _RGBA) -> "VOID": ...

    def Save(self, _pFile, _PrevDist) -> "VOID": ...
    def Load(self, _pFile) -> "VOID": ...

    def Updata(self) -> "VOID": ...
    def Render(self) -> "VOID": ...
