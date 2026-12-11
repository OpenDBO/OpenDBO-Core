# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/MascotTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/MascotTable.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 3.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

from NtlMascot import *  # noqa: F403 (it is fine)


# #pragma pack(push, 4)
@dataclass  # was a struct
class sMASCOT_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.Name: "DWORD" = None
    self.wszNameText = [None] * DBO_MAX_LENGTH_MASCOT_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_MASCOT_NAME_TEXT + 1]
    self.bValidity_Able: "bool" = None
    self.byModel_Type: "BYTE" = None
    self.szModel = [None] * NTL_MAX_LENGTH_MODEL_NAME + 1  # was char[NTL_MAX_LENGTH_MODEL_NAME + 1]
    self.byRank: "BYTE" = None
    self.bySlot_Num: "BYTE" = None
    self.wSP_Decrease_Rate: "WORD" = None
    self.wMax_SP: "WORD" = None



    # protected:  (we are all consenting adults here)
    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CMascotTable(CTable):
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
        return &(CMascotTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
