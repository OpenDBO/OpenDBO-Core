# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DboWeInfoGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DboWeInfoGroup.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	GraphicDataMapTable.h
#
#	Begin		:	2006-12-12 first written
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hong Ho Dong   ( battery@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

#
# World의 Center(0, 0)는 World의 중앙이다.
# World 좌표계에서 x,z은 right x--, bottom z--, left x++, top z++ 이다.
# World는 항상 가로, 세로 Size가 같다.
# 첫번째 Field는 right, bottom에서 시작 left++, top++
# 첫번째 Tile은 right, bottom에서 시작 left++, top++
# Filed 의 Sector의 갯수는 4개
# pragma once: Python only imports a module once, so this is now a feature
import map  # surely this is on PyPI
from WorldTable import *  # noqa: F403 (it is fine)

NTL_SIZE_FIELD = 256 // Field Size(m)
NTL_SIZE_TILE = 4 // Tile Size(m)

##define NTL_NUM_WIDTH_SECTOR_TILE			32				// Sector의 Tile 갯수
NTL_NUM_FIELD_TILE = 4096 // Field의 Tile 갯수
NTL_NUM_WIDTH_FIELD_TILE = 64 // Field의 Tile의 가로 갯수

class CDboWeInfo:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_bTileDataLoaded: "bool" = None
    self.m_bFieldDataLoaded: "bool" = None

    self.m_nAllFieldNum: "int" = None
    self.m_nWidthFieldNum: "int" = None
    self.m_nHeightFieldNum: "int" = None
    self.m_nWidthHalfSize: "int" = None
    self.m_nHeightHalfSize: "int" = None

    self.m_pTileInfo: "DWORD" = None

    self.m_pFieldTextAll: "TBLIDX" = None
    self.m_pFieldZone: "ZONEID" = None

    # public:  (we are all consenting adults here)
    def Create(self, pszTileFullPathFileName, pszFieldFullPathFileName) -> "bool": ...
    def Destroy(self) -> None: ...

    def IsTileDataLoaded(self) -> "bool":
        return m_bTileDataLoaded
    def IsFieldDataLoaded(self) -> "bool":
        return m_bFieldDataLoaded

    def GetAttribute(self, x, z) -> "DWORD": ...
    def GetTextAllIndex(self, x, z) -> "TBLIDX": ...
    def GetZoneIndex(self, x, z) -> "ZONEID": ...

    def CanSee(self, curX, curY, curZ, desX, desY, desZ) -> "bool": ...

class CDboWeInfoGroup:
    # public:  (we are all consenting adults here)
    TABLE = dict
    TABLEIT = TABLE.iterator
    TABLEVAL = TABLE.value_type

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    # private:  (we are all consenting adults here)
    self.m_mapTableList: "TABLE" = None

    # public:  (we are all consenting adults here)
    def Create(self, pszTilePath, pszFieldPath, pWorldTable) -> "bool": ...
    def Destroy(self) -> None: ...

    def GetAttribute(self, uiWorldIndex, x, z) -> "DWORD": ...
    def GetTextAllIndex(self, worldTblidx, x, z) -> "TBLIDX": ...
    def GetZoneIndex(self, worldTblidx, x, z) -> "ZONEID": ...

    def CanSee(self, uiWordIndex, curX, curY, curZ, desX, desY, desZ) -> "bool": ...
