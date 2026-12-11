# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/QuestProbabilityTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/QuestProbabilityTable.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

NTL_QUEST_PROBABILITY_MAX_NAME_LENGTH = 64
NTL_QUEST_PROBABILITY_MAX_NOTE_LENGTH = 255
NTL_QUEST_PROBABILITY_MAX_COUNT = 50


# #pragma pack(push, 4)
class ePROBABILITY_USE_TYPE(IntEnum):
    PROBABILITY_USE_TYPE_TS = 0
    PROBABILITY_USE_TYPE_TS_DROP = auto()
    PROBABILITY_USE_TYPE_TMQ_DAYRECORD = auto()
    PROBABILITY_USE_TYPE_GAMBLE_SHOP = auto()
    PROBABILITY_USE_TYPE_GAMBLE_ITEM = auto()
    PROBABILITY_USE_TYPE_SUB_REWARD = auto()

    PROBABILITY_USE_TYPE_COUNT = auto()
    INVALID_PROBABILITY_USE_TYPE = 0xFF
@dataclass  # was a struct
class sQUEST_PROBABILITY_DATA:
    self.byType: "BYTE" = None  # eREWARD_TYPE
    self.tblidx: "TBLIDX" = None  # 테이블 인덱스 INVALID_
    self.dwMinValue: "DWORD" = None  # 최소 값
    self.dwMaxValue: "DWORD" = None  # 최대 값
    self.dwRate: "DWORD" = None
# #pragma pack(pop)

# #pragma pack(push, 4)
@dataclass  # was a struct
class sQUEST_PROBABILITY_TBLDAT(sTBLDAT):
    def __init__(self):
        memset( asProbabilityData, 0xFF, len(sQUEST_PROBABILITY_DATA) * NTL_QUEST_PROBABILITY_MAX_COUNT )

    # public:  (we are all consenting adults here)
    self.wszName = [None] * NTL_QUEST_PROBABILITY_MAX_NAME_LENGTH + 1  # was WCHAR[NTL_QUEST_PROBABILITY_MAX_NAME_LENGTH + 1]
    self.wszNote = [None] * NTL_QUEST_PROBABILITY_MAX_NOTE_LENGTH + 1  # was WCHAR[NTL_QUEST_PROBABILITY_MAX_NOTE_LENGTH + 1]

    self.eUseType: "ePROBABILITY_USE_TYPE" = None  #new
    self.byProbabilityType: "BYTE" = None  # ePROBABILITY_TYPE

    self.bAllowBlank: "bool" = None  #new
    self.byCount: "BYTE" = None  #new

    self.asProbabilityData = [None] * NTL_QUEST_PROBABILITY_MAX_COUNT  # was sQUEST_PROBABILITY_DATA[NTL_QUEST_PROBABILITY_MAX_COUNT]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CQuestProbabilityTable:
    public CTable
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
        return &(CQuestProbabilityTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
