# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/QuestNarrationTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/QuestNarrationTable.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

DBO_MAX_COUNT_OF_NARRATION = 20

# Object
# #pragma pack(push, 4)

@dataclass  # was a struct
class sQUEST_NARRATION_DATASET:
    self.byUIShowHideDirection: "BYTE" = None
    self.byOwnerType: "BYTE" = None
    self.dwOwner: "DWORD" = None
    self.byCondition: "BYTE" = None
    self.byDirection: "BYTE" = None
    self.dwDialog: "DWORD" = None
    self.byUiType: "BYTE" = None
    self.byUIDirection: "BYTE" = None

@dataclass  # was a struct
class sQUEST_NARRATION_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.bType: "bool" = None  # false : Narration, true : Mini narration
    self.byNumber: "BYTE" = None
    self.byTime: "BYTE" = None
    self.asData = [None] * DBO_MAX_COUNT_OF_NARRATION  # was sQUEST_NARRATION_DATASET[DBO_MAX_COUNT_OF_NARRATION]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CQuestNarrationTable(CTable):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    def FindData(self, tblidx) -> "sTBLDAT": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def GetSheetListInWChar(self) -> "WCHAR":
        return &m_pwszSheetList[0]
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...
