# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_PE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_PE.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_WORLD_PROP_PE_H_  (preprocessor? i barely know her)
_NTL_NAVI_WORLD_PROP_PE_H_ = True


from NtlNaviEntity import *  # noqa: F403 (it is fine)


CNtlNaviWorld_PE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviWorldProp_PE(CNtlNaviEntity_PE):
    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sFIELD_PROPERTY:
        self.uiFieldID: "int" = None

        self.uiFieldProp: "int" = None

        self.fTileSize: "float" = None
        self.uiTileCnt: "int" = None
        self.pTilePropChunk: "int" = None


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviWorld_PE" = None

    self.m_uiFieldPropCnt: "int" = None

    self.m_ppFieldPropList: "sFIELD_PROPERTY" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetParent(self) -> "CNtlNaviWorld_PE": ...
    def SetParent(self, pParent) -> None: ...

    def ImportPathData(self, pPath, byLoadFlags) -> "bool": ...

    def GetAttribute(self, x, z) -> "int": ...
    def GetTextAllIndex(self, x, z) -> "int": ...
    def GetZoneIndex(self, x, z) -> "int": ...

    def Destroy(self) -> None: ...


# #endif
