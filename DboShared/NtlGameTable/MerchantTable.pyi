# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/MerchantTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/MerchantTable.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_MERCHANT_NAME_TEXT = 16

# #pragma pack(push, 4)
@dataclass  # was a struct
class sMERCHANT_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.wszNameText = [None] * DBO_MAX_LENGTH_MERCHANT_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_MERCHANT_NAME_TEXT + 1]
    self.bySell_Type: "BYTE" = None
    self.Tab_Name: "TBLIDX" = None
    self.dwNeedMileage: "DWORD" = None
    self.aitem_Tblidx = [None] * NTL_MAX_MERCHANT_COUNT  # was TBLIDX[NTL_MAX_MERCHANT_COUNT]

    self.aNeedItemTblidx = [None] * NTL_MAX_MERCHANT_COUNT  # was TBLIDX[NTL_MAX_MERCHANT_COUNT]  #new
    self.abyNeedItemStack = [None] * NTL_MAX_MERCHANT_COUNT  # was BYTE[NTL_MAX_MERCHANT_COUNT]  #new
    self.adwNeedZenny = [None] * NTL_MAX_MERCHANT_COUNT  # was DWORD[NTL_MAX_MERCHANT_COUNT]  #new

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CMerchantTable(CTable):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...
    def FindMerchantItem(self, psTbldat, byIndex) -> "TBLIDX": ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CMerchantTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
