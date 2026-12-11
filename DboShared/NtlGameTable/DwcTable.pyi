# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DwcTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DwcTable.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 2.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

from NtlDWC import *  # noqa: F403 (it is fine)

# #pragma pack(push, 4)
@dataclass  # was a struct
class sDWC_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.tblNameIndex: "TBLIDX" = None
    self.byLevel_Min: "BYTE" = None
    self.byLevel_Max: "BYTE" = None
    self.wAdmission_Bit_Flag: "WORD" = None
    self.byAdmission_Num_Min: "BYTE" = None
    self.byAdmission_Num_Max: "BYTE" = None
    self.aConditionTblidx = [None] * MAX_DWC_ADMISSION_CONDITION_COUNT  # was TBLIDX[MAX_DWC_ADMISSION_CONDITION_COUNT]
    self.aMissionTblidx = [None] * MAX_DWC_MISSION_COUNT_PER_SCENARIO  # was TBLIDX[MAX_DWC_MISSION_COUNT_PER_SCENARIO]
    self.prologueCinematicTblidx: "TBLIDX" = None
    self.prologueTblidx: "TBLIDX" = None
    self.worldTblidx: "TBLIDX" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CDwcTable(CTable):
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
        return &(CDwcTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
