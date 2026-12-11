# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviFieldProp_WE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviFieldProp_WE.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_FIELD_PROP_WE_H_  (preprocessor? i barely know her)
_NTL_NAVI_FIELD_PROP_WE_H_ = True


from NtlNaviEntity import *  # noqa: F403 (it is fine)


CNtlNaviWorldProp_WE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviFieldProp_WE(CNtlNaviEntity_WE):
    # Declarations
    # public:  (we are all consenting adults here)


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviWorldProp_WE" = None

    self.m_uiFieldID: "int" = None

    self.m_uiFieldProp: "int" = None

    self.m_fTileSize: "float" = None

    self.m_uiTileCnt: "int" = None

    # ( unsigned int * m_uiTileCnt )
    # - unsigned int ( upper 2 byte : 일반 맵 속성, lower 2 byte : 특수 맵 속성 )
    self.m_pTilePropChunk: "int" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetParent(self) -> "CNtlNaviWorldProp_WE": ...
    def SetParent(self, pParent) -> None: ...

    def GetFieldID(self) -> "int": ...
    def SetFieldID(self, uiFieldID) -> None: ...

    def GetFieldProperty(self) -> "int": ...
    def SetFieldProperty(self, uiFieldProp) -> None: ...

    def GetTileSize(self) -> "float": ...
    def SetTileSize(self, fTileSize) -> None: ...

    def GetTileCount(self) -> "int": ...
    def SetTileCount(self, uiTileCnt) -> None: ...

    def GetTilePropChunk(self) -> "int": ...
    def SetTilePropChunk_PointerForward(self, pTilePropChunk) -> None: ...

    def ImportWorldData(self, pPath) -> "bool": ...
    def ExportPathData(self, pPath) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...


# #endif
