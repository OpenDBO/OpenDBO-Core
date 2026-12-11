# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/VehicleTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/VehicleTable.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_VEHICLE_MODEL_NAME = 32

# #pragma pack(push, 4)
@dataclass  # was a struct
class sVEHICLE_TBLDAT(sTBLDAT):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # public:  (we are all consenting adults here)
    self.szModelName = [None] * DBO_MAX_LENGTH_VEHICLE_MODEL_NAME + 1  # was char[ DBO_MAX_LENGTH_VEHICLE_MODEL_NAME + 1 ]
    self.bySRPType: "BYTE" = None
    self.bySpeed: "BYTE" = None
    self.byVehicleType: "BYTE" = None
    self.wRunHeight: "WORD" = None
    self.byPersonnel: "BYTE" = None

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CVehicleTable(CTable):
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
        return &(CVehicleTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)
    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...
    def SaveToBinary(self, serializer) -> "bool": ...

    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
