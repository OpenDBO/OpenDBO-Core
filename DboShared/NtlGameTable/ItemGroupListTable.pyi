# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemGroupListTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ItemGroupListTable.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 3.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlWorld import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
import deque  # surely this is on PyPI

DBO_MAX_LENGTH_ITEM_GROUP_LIST_NAME = 40
DBO_MAX_ITEM_GROUP_LIST = 20

# #pragma pack(push, 4)
@dataclass  # was a struct
class sITEM_GROUP_LIST_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.wszName = [None] * DBO_MAX_LENGTH_ITEM_GROUP_LIST_NAME + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_GROUP_LIST_NAME + 1]
    self.byLevel: "BYTE" = None
    self.byTry_Count: "BYTE" = None
    self.mob_Index: "TBLIDX" = None
    self.dwMob_Type: "DWORD" = None
    self.dwWorld_Rule_Type: "DWORD" = None
    self.dwInterval: "DWORD" = None
    self.dwSuperior: "DWORD" = None
    self.dwExcellent: "DWORD" = None
    self.dwRare: "DWORD" = None
    self.dwLegendary: "DWORD" = None
    self.dwNo_Drop: "DWORD" = None
    self.dwZenny: "DWORD" = None

    self.aItemBag = [None] * DBO_MAX_ITEM_GROUP_LIST  # was TBLIDX[DBO_MAX_ITEM_GROUP_LIST]
    self.adwProb = [None] * DBO_MAX_ITEM_GROUP_LIST  # was DWORD[DBO_MAX_ITEM_GROUP_LIST]

    self.dwItemBagCount: "DWORD" = None
    self.dwTotalProb: "DWORD" = None



    # protected:  (we are all consenting adults here)
    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CItemGroupListTable(CTable):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...

    def AccumulateItemGroupListByWorldRuleType(self, byMobLevel, byWorldRuleType, byMaxItemLevel, rdequeItemGroupList) -> None: ...
    def AccumulateItemGroupListByMobType(self, byMobLevel, byMobType, byMaxItemLevel, rdequeItemGroupList) -> None: ...
    def AccumulateItemGroupListByMobTblidx(self, byMobLevel, mobTblidx, rdequeItemGroupList) -> None: ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CItemGroupListTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    def AddItemGroupListByWorldRuleType(self, dwWorldRuleType, byMaxLevel, ItemGroupList) -> None: ...
    def AddItemGroupListByMobType(self, dwMobType, byMaxLevel, ItemGroupList) -> None: ...
    def AddItemGroupListByMobTblidx(self, mobTblidx, ItemGroupList) -> None: ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]


    itemWorldRuleGroup = std.multimap<BYTE, sITEM_GROUP_LIST_TBLDAT >
    itemMobTypeGroup = std.multimap<BYTE, sITEM_GROUP_LIST_TBLDAT >
    itemMobTblidxGroup = std.multimap<TBLIDX, sITEM_GROUP_LIST_TBLDAT >

    self.m_mmapItemGroupByWorldRuleType = [None] * GAMERULE_TYPE_COUNT  # was itemWorldRuleGroup[GAMERULE_TYPE_COUNT]
    self.m_mmapItemGroupByMobType = [None] * MOB_TYPE_COUNT  # was itemMobTypeGroup[MOB_TYPE_COUNT]
    self.m_mmapItemGroupByMobTblidx: "itemMobTblidxGroup" = None
