# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DragonBallRewardTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DragonBallRewardTable.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 02.03.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

# #pragma pack(push, 4)
@dataclass  # was a struct
class sDRAGONBALL_REWARD_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.byBallType: "BYTE" = None
    self.byRewardCategoryDepth: "BYTE" = None
    self.rewardCategoryName: "TBLIDX" = None
    self.rewardCategoryDialog: "TBLIDX" = None
    self.byRewardType: "BYTE" = None
    self.rewardName: "TBLIDX" = None
    self.rewardLinkTblidx: "TBLIDX" = None
    self.dwRewardZenny: "DWORD" = None
    self.rewardDialog1: "TBLIDX" = None
    self.rewardDialog2: "TBLIDX" = None
    self.dwClassBit: "DWORD" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CDragonBallRewardTable(CTable):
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
        return &(CDragonBallRewardTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
