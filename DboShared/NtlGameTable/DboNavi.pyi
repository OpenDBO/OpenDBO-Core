# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DboNavi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DboNavi.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	CDboNavi.h
#
#	Begin		:	2007-07-27
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hong Ho Dong   ( battery@ntl-inc.com )
#
#	Desc		:	Path & Field(Zone) & Tile Attribute
#
#***********************************************************************************
# pragma once: Python only imports a module once, so this is now a feature

from WorldTable import *  # noqa: F403 (it is fine)
from DboWeInfoGroup import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

from NtlNavi.NtlNaviDefine import *  # noqa: F403 (it is fine)



class CDboNavi:
    # public:  (we are all consenting adults here)
    self.CREATE_INVALID: "DWORD" = None
    self.CREATE_TILE_INFO: "DWORD" = None  # Tile Info Create
    self.CREATE_FIELD_INFO: "DWORD" = None  # Field Info Create
    self.CREATE_PATH_ENGINE_INFO: "DWORD" = None  # Path Engine Info Create

    @dataclass  # was a struct
    class SCreateParam:
        self.pszWeTileInfoPath: "char" = None  # TileInfo File Path
        self.pszWeFieldInfoPath: "char" = None  # FieldInfo File Path
        self.pszPathEnginePath: "char" = None  # PathEngine File Path
        self.pWorldTable: "CWorldTable" = None  # Pointer WorldTable

        self.dwCreateInfoFlag: "DWORD" = None  # CreateFlag

        def __init__(self):
            pszWeFieldInfoPath(None),
        pszPathEnginePath(None),
        def pWorldTable(self, arg1):
            dwCreateInfoFlag = CREATE_INVALID

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_DboWeInfoGroup: "CDboWeInfoGroup" = None

    # public:  (we are all consenting adults here)
    def Create(self, pCreateParam) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def GetAttribute(self, uiWorldIndex, x, z) -> "DWORD": ...
    def IsBasicAttributeSet(self, eAttrBasic, uiWorldIndex, x, z) -> "bool": ...

    def GetTextAllIndex(self, worldTblidx, x, z) -> "TBLIDX": ...
    def GetZoneIndex(self, worldTblidx, x, z) -> "ZONEID": ...

    # 아직 구현 안 되었음
    def CanSee(self, uiWorldIndex, curX, curY, curZ, desX, desY, desZ) -> "bool": ...


    # protected:  (we are all consenting adults here)
    def RegisterTerrainAttributeGroup(self, eAttrGroup, eAttrBasic) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_adwBasicAttributeCheckFlag = [None] * DBO_WORLD_ATTR_BASIC_COUNT  # was DWORD[DBO_WORLD_ATTR_BASIC_COUNT]
