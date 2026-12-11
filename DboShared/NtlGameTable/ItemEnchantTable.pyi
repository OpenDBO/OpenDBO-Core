# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemEnchantTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ItemEnchantTable.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 2.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)

CNtlBitFlagManager = object  # forward declaration (python: "what is a forward declaration")

DBO_MAX_LENGTH_ITEM_ENCHANT_NAME = 40

# #pragma pack(push, 4)
@dataclass  # was a struct
class sITEM_ENCHANT_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.wszName = [None] * DBO_MAX_LENGTH_ITEM_ENCHANT_NAME + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_ENCHANT_NAME + 1]
    self.seTblidx: "TBLIDX" = None
    self.bSeType: "bool" = None
    self.byRvType: "BYTE" = None
    self.byExclIdx: "BYTE" = None
    self.byMinLevel: "BYTE" = None
    self.byMaxLevel: "BYTE" = None
    self.byFrequency: "BYTE" = None
    self.wEnchant_Value: "WORD" = None
    self.byKind: "BYTE" = None
    self.dwEquip: "DWORD" = None
    self.byGroupNo: "BYTE" = None
    self.wMaxValue: "WORD" = None
    self.bIsSuperior: "bool" = None
    self.bIsExcellent: "bool" = None
    self.bIsRare: "bool" = None
    self.bIsLegendary: "bool" = None

    # protected:  (we are all consenting adults here)
    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CItemEnchantTable(CTable):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...

    def GetGroupNoForRandomOption(self, byItemType, pbyGroupNo) -> "bool": ...
    def FindOrVerifyRandomEnchantData(self, pItemTableData, byItemRank, nRandomOptionCount, nRandomOptionIndex, pFlag, pfRemainingItemWorth, sItemRandomOption) -> "bool": ...
    def ProcessRandomOption(self, itemtbl, byItemRank, bFirst, bLast, flagmgr, pfRemainingWorth, randomOption) -> "bool": ...
    def FindOrVerifyRandomSocketEnchantData(self, pItemTableData, byItemRank, nRandomOptionCount, nIndex, pFlag, pfRemainingItemWorth, sItemRandomOption, CostumeEquipPostion) -> "bool": ...
    def IsValidOption(self, byRank, nMaxRandomOptionCount, pItemTableData, rItemRandomOption) -> "bool": ...

    def GetVectorRandomOptionEnchantData(self, pItemTableData, byItemRank, pvecData) -> "bool": ...


    # protected:  (we are all consenting adults here)

    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CItemEnchantTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    def IsProperItemOption(self, pItemEnchantTableData, optionValue, dwItemCategoryFlag, byItemLevel, fRemainingItemWorth, pFlag) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

    ENCHANTGROUP = std.multimap<BYTE, BYTE>
    ENCHANTGROUP_IT = ENCHANTGROUP.iterator
    ENCHANTGROUP_VAL = ENCHANTGROUP.value_type
    self.m_mmapGroupNo: "ENCHANTGROUP" = None

    list m_vecByRank[ITEM_RANK_COUNT]
