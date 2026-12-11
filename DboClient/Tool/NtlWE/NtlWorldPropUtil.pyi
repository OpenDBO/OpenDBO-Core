# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropUtil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropUtil.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CNtlWorldPropToolData:
    # protected:  (we are all consenting adults here)
    self.m_strPropName = [None] * 16  # was str[16]
    self.m_rgbaPropColor = [None] * 16  # was RwRGBA[16]
    self.m_rgbaPropColorIntersection: "RwRGBA" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def LoadIni(self, strFilePath) -> None: ...

    def GetPropName(self, iIdx) -> "char":
        return m_strPropName[iIdx].c_str()
    def GetPropColor(self, iIdx) -> "RwRGBA":
        return &m_rgbaPropColor[iIdx]
    def GetPropColorIntersection(self) -> "RwRGBA":
        return &m_rgbaPropColorIntersection
