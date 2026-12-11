# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/PortalTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/PortalTable.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_POINT_NAME = 40
DBO_MAX_POINT_PORTAL = 70

# #pragma pack(push, 4)
@dataclass  # was a struct
class sPORTAL_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.dwPointName: "DWORD" = None
    self.szPointNameText = [None] * DBO_MAX_LENGTH_POINT_NAME + 1  # was char[ DBO_MAX_LENGTH_POINT_NAME + 1]
    self.dwUnknown: "DWORD" = None  #Could be content id.

    self.worldId: "WORLDID" = None

    self.byGrade: "BYTE" = None  #1 = camp, 2 = town
    self.vLoc: "CNtlVector" = None
    self.vDir: "CNtlVector" = None
    self.vMap: "CNtlVector" = None
    self.aPoint = [None] * DBO_MAX_POINT_PORTAL  # was PORTALID[DBO_MAX_POINT_PORTAL]
    self.adwPointZenny = [None] * DBO_MAX_POINT_PORTAL  # was DWORD[DBO_MAX_POINT_PORTAL]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CPortalTable(CTable):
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
        return &(CPortalTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
