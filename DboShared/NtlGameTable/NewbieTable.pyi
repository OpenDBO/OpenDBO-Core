# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/NewbieTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/NewbieTable.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from NtlCharacter import *  # noqa: F403 (it is fine)

# #pragma pack(push, 4)
@dataclass  # was a struct
class sNEWBIE_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    self.byRace: "BYTE" = None
    self.byClass: "BYTE" = None
    self.world_Id: "WORLDID" = None
    self.tutorialWorld: "TBLIDX" = None
    self.vSpawn_Loc: "CNtlVector" = None
    self.vSpawn_Dir: "CNtlVector" = None
    self.vBind_Loc: "CNtlVector" = None
    self.vBind_Dir: "CNtlVector" = None
    self.aitem_Tblidx = [None] * NTL_MAX_NEWBIE_ITEM  # was TBLIDX[NTL_MAX_NEWBIE_ITEM]
    self.abyPos = [None] * NTL_MAX_NEWBIE_ITEM  # was BYTE[NTL_MAX_NEWBIE_ITEM]
    self.abyStack_Quantity = [None] * NTL_MAX_NEWBIE_ITEM  # was BYTE[NTL_MAX_NEWBIE_ITEM]
    self.mapNameTblidx: "TBLIDX" = None
    self.aSkillTblidx = [None] * NTL_MAX_NEWBIE_SKILL  # was TBLIDX[NTL_MAX_NEWBIE_SKILL]
    self.asQuickData = [None] * NTL_MAX_NEWBIE_QUICKSLOT_COUNT  # was sNEWBIE_QUICKSLOT_DATA[NTL_MAX_NEWBIE_QUICKSLOT_COUNT]
    self.defaultPortalId = [None] * 3  # was PORTALID[3]
    self.qItemTblidx1: "TBLIDX" = None
    self.byQPosition1: "BYTE" = None
    self.byQStackQuantity1: "BYTE" = None

    self.wMixLevelData: "WORD" = None  #Always 1

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CNewbieTable:
    public CTable
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...

    def GetNewbieTbldat(self, byRace, byClass) -> "sTBLDAT": ...

    def SetNewbieTbldat(self, byRace, byClass, pTbldat) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CNewbieTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # protected:  (we are all consenting adults here)

    sTBLDAT * m_aNewbieTbldat[RACE_COUNT][PC_CLASS_COUNT]

    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
