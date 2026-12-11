# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DragonBallTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DragonBallTable.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)

# #pragma pack(push, 4)
@dataclass  # was a struct
class sDRAGONBALL_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.dwAltarGroup: "DWORD" = None
    self.byBallType: "BYTE" = None
    self.aBallTblidx = [None] * NTL_ITEM_MAX_DRAGONBALL  # was TBLIDX[NTL_ITEM_MAX_DRAGONBALL]
    self.ballDropTblidx: "TBLIDX" = None
    self.ballJunkTblidx: "TBLIDX" = None
    self.startDialog: "TBLIDX" = None
    self.endDialog: "TBLIDX" = None
    self.timeoverEndDialog: "TBLIDX" = None  #new
    self.hurryDialog: "TBLIDX" = None
    self.timeoverDialog: "TBLIDX" = None
    self.noRepeatDialog: "TBLIDX" = None
    self.inventoryFullDialog: "TBLIDX" = None
    self.skillOverlapDialog: "TBLIDX" = None  #new
    self.skillShortageOfLVDialog: "TBLIDX" = None  #new
    self.dragonNPCTblidx: "TBLIDX" = None
    self.defaultSummonChat: "TBLIDX" = None
    self.fDir: "sVECTOR2" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CDragonBallTable(CTable):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...

    def GetDBTbldatByGroupAndType(self, dwGroupID, byType) -> "sDRAGONBALL_TBLDAT": ...

    def GetDBTbldatByGroup(self, dwGroupID) -> "sTBLDAT": ...
    def SetDBTbldatByGroup(self, dwGroupID, tblidx) -> "bool": ...

    def GetDBTbldat(self, byType) -> "sTBLDAT": ...
    def SetDBTbldat(self, byType, pTbldat) -> "bool": ...
    def GetType(self, uiSerial, byType, byNumber) -> "bool": ...  #/< Dragon Ball returns whether any type.
    def GetDropItemType(self, dropTblidx) -> "eDRAGON_BALL_TYPE": ...  #/< Drop what type of return the items.


    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CDragonBallTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...

    # protected:  (we are all consenting adults here)

    self.m_aDBTbldat = [None] * DRAGON_BALL_TYPE_COUNT  # was sTBLDAT[DRAGON_BALL_TYPE_COUNT]

    # private:  (we are all consenting adults here)

    DRAGONBALLGROUP = std.multimap<DWORD, TBLIDX>
    DRAGONBALLGROUP_IT = DRAGONBALLGROUP.iterator
    DRAGONBALLGROUP_VAL = DRAGONBALLGROUP.value_type
    self.m_dragonGroup: "DRAGONBALLGROUP" = None
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
