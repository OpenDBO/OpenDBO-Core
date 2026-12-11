# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/QuestDropTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/QuestDropTable.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

QUEST_ITEM_DROP_MAX_COUNT = 5

# #pragma pack(push, 4)
@dataclass  # was a struct
class sQUEST_DROP_TBLDAT(sTBLDAT):
    def __init__(self):
        memset( aQuestItemTblidx, 0xFF, len(TBLIDX) * QUEST_ITEM_DROP_MAX_COUNT )
        memset( aDropRate, 0xFF, len(float) * QUEST_ITEM_DROP_MAX_COUNT)

    # public:  (we are all consenting adults here)
    self.aQuestItemTblidx = [None] * QUEST_ITEM_DROP_MAX_COUNT  # was TBLIDX[QUEST_ITEM_DROP_MAX_COUNT]
    self.aDropRate = [None] * QUEST_ITEM_DROP_MAX_COUNT  # was float[QUEST_ITEM_DROP_MAX_COUNT]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CQuestDropTable(CTable):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    #
    # public:
    #
    # BOOL				Check() { return TRUE; }

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CQuestDropTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
