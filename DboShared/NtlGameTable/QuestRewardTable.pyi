# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/QuestRewardTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/QuestRewardTable.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)


# #pragma pack(push, 4)
@dataclass  # was a struct
class sQUEST_REWARD_TBLDAT(sTBLDAT):
    def __init__(self):
        memset( arsDefRwd, 0xff, len( arsDefRwd ) )
        memset( arsSelRwd, 0xff, len( arsSelRwd ) )

    # public:  (we are all consenting adults here)
    self.dwDef_Reward_EXP: "DWORD" = None
    self.dwDef_Reward_Zeny: "DWORD" = None
    self.arsDefRwd = [None] * QUEST_REWARD_DEF_MAX_CNT  # was sQUEST_REWARD_DATASET[QUEST_REWARD_DEF_MAX_CNT]
    self.arsSelRwd = [None] * QUEST_REWARD_SEL_MAX_CNT  # was sQUEST_REWARD_DATASET[QUEST_REWARD_SEL_MAX_CNT]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)



class CQuestRewardTable(CTable):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...


    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CQuestRewardTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)
    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...
    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
