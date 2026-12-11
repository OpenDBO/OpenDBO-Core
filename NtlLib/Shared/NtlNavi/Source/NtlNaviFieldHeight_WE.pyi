# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviFieldHeight_WE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviFieldHeight_WE.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_FIELD_HEIGHT_WE_H_  (preprocessor? i barely know her)
_NTL_NAVI_FIELD_HEIGHT_WE_H_ = True


from NtlNaviMath import *  # noqa: F403 (it is fine)
from NtlNaviEntity import *  # noqa: F403 (it is fine)


class CNtlNaviFieldHeight_WE(CNtlNaviEntity_WE):
    # Declarations
    # public:  (we are all consenting adults here)


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviEntity" = None

    self.m_strPath: "str" = None

    self.m_uiFieldID: "int" = None

    self.m_clFieldRgn: "CNaviAABB" = None

    self.m_fTileSize: "float" = None

    self.m_fInvalidHeightVal: "float" = None

    self.m_uiFieldHeightCnt: "int" = None

    self.m_pFieldHeightList: "float" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetParent(self) -> "CNtlNaviEntity": ...
    def SetParent(self, pParent) -> None: ...

    def GetFieldID(self) -> "int": ...
    def SetFieldID(self, uiFieldID) -> None: ...

    def GetFieldRgn(self) -> "CNaviAABB": ...
    def SetFieldRgn(self, clFieldMinPos, clFieldMaxPos) -> None: ...

    def GetTileSize(self) -> "float": ...
    def SetTileSize(self, fTileSize) -> None: ...

    def GetInvalidHeightValue(self) -> "float": ...
    def SetInvalidHeightValue(self, fInvalidHeightValue) -> None: ...

    def GetFieldHeightCnt(self) -> "int": ...
    def SetFieldHeightCnt(self, uiFieldHeightCnt) -> None: ...

    def ImportWorldData(self, pPath) -> "bool": ...
    def ExportPathData(self, pPath) -> "bool": ...

    def Load(self) -> "bool": ...
    def Unload(self) -> None: ...

    def IsValid(self, fX, fZ) -> "bool": ...
    def GetHeight(self, fX, fZ) -> "float": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def PreLoad(self, pFileName) -> "bool": ...

    def Destroy(self) -> None: ...


# #endif
