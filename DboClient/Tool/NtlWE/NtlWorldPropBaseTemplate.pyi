# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropBaseTemplate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropBaseTemplate.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class eIMAGE_TYPE(IntEnum):
    eIT_NMAP_PROP = 0
    eIT_SMAP_PROP = auto()
    eIT_BGM_PROP = auto()


class CNtlWorldPropBaseTemplate:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def SetARGB(self, _pImg, x, y, RGBA) -> "VOID": ...
    def SetPropImage(self, _pImg, _IdxData, _eIT) -> "VOID": ...
    def SetPropImageDat(self, _PosCur, _RGBA, _eIT, _Idx, pFile) -> "VOID": ...
    def GetARGB(self, _pImg, x, y, RGBA) -> "VOID": ...
    def GetPropImageDat(self, _PosCur, _RGBA, _eIT, _Idx, pFile) -> "VOID": ...

    @abstractmethod
    def AppendPropDat(self, PosTile, _PropDat) -> "VOID": ...
    @abstractmethod
    def DeletePropDat(self, PosTile, _PropDat) -> "VOID": ...
    @abstractmethod
    def LoadPropImage(self, pTexName, IdxProp) -> "VOID": ...
    @abstractmethod
    def SavePropImage(self, Width, Height, Depth, IdxProp, pIdxName) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def GetPropImage(self, _eIT) -> "VOID": ...
    def GetProp(self, IdxField, _eIT) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def GetHexCode(self, _Idx) -> "DWORD": ...
