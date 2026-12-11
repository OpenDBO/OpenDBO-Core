# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/LandMarkTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/LandMarkTable.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_LAND_MARK_NAME = 40
DBO_MAX_LENGTH_LAND_MARK_ICON_NAME = 32

# #pragma pack(push, 4)
@dataclass  # was a struct
class sLAND_MARK_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    self.wszNameText = [None] * DBO_MAX_LENGTH_LAND_MARK_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_LAND_MARK_NAME + 1 ]
    self.LandmarkName: "TBLIDX" = None
    self.byLandmarkType: "BYTE" = None
    self.bValidityAble: "bool" = None
    self.byLandmarkBitflag: "BYTE" = None
    self.byLandmarkDisplayBitFlag: "BYTE" = None
    self.LandmarkLoc: "CNtlVector" = None
    self.LinkMapIdx: "TBLIDX" = None
    self.ZoneMapIdx: "TBLIDX" = None  #new
    self.wLinkWarfogIdx: "WORD" = None
    self.wszIconName = [None] * DBO_MAX_LENGTH_LAND_MARK_ICON_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_LAND_MARK_ICON_NAME + 1 ]
    self.byIconSize: "BYTE" = None
    self.Note: "TBLIDX" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CLandMarkTable(CTable):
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
        return &(CLandMarkTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
