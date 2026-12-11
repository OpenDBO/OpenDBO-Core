# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropBaseTemplateEx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropBaseTemplateEx.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#////////////////////////////////////////////////////////////////////////
# CNtlWorldPropBaseTemplateEx
#////////////////////////////////////////////////////////////////////////

class CNtlWorldPropBaseTemplateEx:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def UpdatePropertyPosInWorld(self, vPos) -> None: ...

    # protected:  (we are all consenting adults here)
    @abstractmethod
    def UpdatePropertyPosInLoadedWorld(self, vPos) -> None: ...
    @abstractmethod
    def UpdatePropertyPosInUnloadedWorld(self, vPos) -> None: ...

    @abstractmethod
    def GetIndexPosInWorld(self, vPos) -> "RwInt32": ...
    @abstractmethod
    def IsLoaded(self, iIndex) -> "RwBool": ...

    def SetARGB(self, _pImg, x, y, RGBA) -> None: ...
    def GetARGB(self, _pImg, x, y, RGBA) -> None: ...

#////////////////////////////////////////////////////////////////////////
# CNtlWorldPropBaseTemplateExSector : Sector 단위로 실행
#////////////////////////////////////////////////////////////////////////

class CNtlWorldPropBaseTemplateExSector(CNtlWorldPropBaseTemplateEx):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetIndexPosInWorld(self, vPos) -> "RwInt32": ...
    def IsLoaded(self, iIndex) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
# CNtlWorldPropBaseTemplateExField : Field 단위로 실행
#////////////////////////////////////////////////////////////////////////

class CNtlWorldPropBaseTemplateExField(CNtlWorldPropBaseTemplateEx):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetIndexPosInWorld(self, vPos) -> "RwInt32": ...
    def IsLoaded(self, iIndex) -> "RwBool": ...
