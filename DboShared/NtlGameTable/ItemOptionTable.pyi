# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemOptionTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ItemOptionTable.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_ITEM_OPTION_NAME = 30
DBO_MAX_LENGTH_ITEM_OPTION_NOTE = 128
INVALID_SYSTEMEFFECTVALUE_DB = 3

# #pragma pack(push, 4)
@dataclass  # was a struct
class sITEM_OPTION_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)
    self.wszOption_Name = [None] * DBO_MAX_LENGTH_ITEM_OPTION_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_ITEM_OPTION_NAME + 1 ]
    self.bValidity_Able: "bool" = None
    self.byOption_Rank: "BYTE" = None
    self.byItem_Group: "BYTE" = None
    self.byMaxQuality: "BYTE" = None
    self.byQuality: "BYTE" = None
    self.byQualityIndex: "BYTE" = None
    self.dwCost: "DWORD" = None
    self.byLevel: "BYTE" = None
    self.system_Effect = [None] * NTL_MAX_SYSTEM_EFFECT_COUNT  # was TBLIDX[NTL_MAX_SYSTEM_EFFECT_COUNT]
    self.bAppliedInPercent = [None] * NTL_MAX_SYSTEM_EFFECT_COUNT  # was bool[NTL_MAX_SYSTEM_EFFECT_COUNT]
    self.nValue = [None] * NTL_MAX_SYSTEM_EFFECT_COUNT  # was int[NTL_MAX_SYSTEM_EFFECT_COUNT]

    self.activeEffect: "TBLIDX" = None
    self.fActiveRate: "float" = None
    self.szNote = [None] * DBO_MAX_LENGTH_ITEM_OPTION_NOTE + 1  # was char[ DBO_MAX_LENGTH_ITEM_OPTION_NOTE + 1 ]
    self.byScouterInfo = [None] * NTL_MAX_SYSTEM_EFFECT_COUNT  # was BYTE[NTL_MAX_SYSTEM_EFFECT_COUNT]  # cf) Defined by eSCOUTER_INFO of NtlItem.h

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CItemOptionTable(CTable):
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
        return &(CItemOptionTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
