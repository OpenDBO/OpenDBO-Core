# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/WorldMapTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/WorldMapTable.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_WORLD_MAP_NAME = 32
DBO_WORLD_MAP_TABLE_COUNT_WORLD_WARFOG = 8

# #pragma pack(push, 4)
@dataclass  # was a struct
class sWORLD_MAP_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    self.World_Tblidx: "TBLIDX" = None
    self.Zone_Tblidx: "TBLIDX" = None
    self.Worldmap_Name: "TBLIDX" = None
    self.wszNameText = [None] * DBO_MAX_LENGTH_WORLD_MAP_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_MAP_NAME + 1 ]
    self.bValidityAble: "bool" = None
    self.byMapType: "BYTE" = None
    self.vStandardLoc: "CNtlVector" = None
    self.fWorldmapScale: "float" = None

    self.dwLinkMapIdx: "DWORD" = None  #new
    self.dwComboBoxType: "DWORD" = None  #new

    self.wWarfog = [None] * DBO_WORLD_MAP_TABLE_COUNT_WORLD_WARFOG  # was WORD[DBO_WORLD_MAP_TABLE_COUNT_WORLD_WARFOG]

    self.byRecomm_Min_Level: "BYTE" = None  #new
    self.byRecomm_Max_Level: "BYTE" = None  #new

    self.vUiModify: "CNtlVector" = None  #new

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CWorldMapTable(CTable):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CWorldMapTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
