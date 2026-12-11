# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/HLSItemTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/HLSItemTable.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 20.08.2015
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

from NtlHlsItem import *  # noqa: F403 (it is fine)


# #pragma pack(push, 4)
@dataclass  # was a struct
class sHLS_ITEM_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.itemTblidx: "TBLIDX" = None
    self.byCategory: "BYTE" = None
    self.bOnSale: "bool" = None
    self.dwCash: "DWORD" = None
    self.byStackCount: "BYTE" = None
    self.wDisplayBitFlag: "WORD" = None


    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CHLSItemTable(CTable):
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
        return &(CHLSItemTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)
    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...
    def SaveToBinary(self, serializer) -> "bool": ...

    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
