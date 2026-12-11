# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorldDataLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorldDataLoader.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_WORLD_DATA_LAODER_H_  (preprocessor? i barely know her)
_NTL_NAVI_WORLD_DATA_LAODER_H_ = True


from NtlNaviMath import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI

CNtlNaviWorld_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldProp_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviField_WE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviWorldDataLoader:
    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sWORLD_INFO:
        self.strWorldPath: "str" = None
        self.uiWorldID: "int" = None
        self.clWorldRgn: "CNaviAABB" = None
        self.fTileSize: "float" = None
        self.nGroupSize: "int" = None
        self.fGroupOverlap: "float" = None
        self.vecAgentList: "list" = None

    listdef_NaviWorldList = list


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defNaviWorldList: "listdef_NaviWorldList" = None
    self.m_itNaviWorldList: "listdef_NaviWorldList.iterator" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def Begin(self) -> "CNtlNaviWorld_WE": ...
    def Next(self) -> "CNtlNaviWorld_WE": ...

    def Load(self, pRootFolder) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...

    def LoadWorldInfo(self, strWorldFolder, sWorldInfo) -> "bool": ...

    def LoadWorld(self, sWorldInfo) -> "CNtlNaviWorld_WE": ...


# #endif
