# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ExpTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ExpTable.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 30.11.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)


# #pragma pack(push, 4)

@dataclass  # was a struct
class sRANKBATTLE_POINT_TBLDAT:
    self.wStageWin: "WORD" = None
    self.wStageDraw: "WORD" = None
    self.wStageLose: "WORD" = None
    self.wWin: "WORD" = None
    self.wPerfectWin: "WORD" = None

@dataclass  # was a struct
class sEXP_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)
    self.dwExp: "DWORD" = None
    self.dwNeed_Exp: "DWORD" = None

    self.sIndividualRankPoint: "sRANKBATTLE_POINT_TBLDAT" = None
    self.sTeamRankPoint: "sRANKBATTLE_POINT_TBLDAT" = None

    self.wNormal_Race: "WORD" = None  # Normal_Race
    self.wSuperRace: "WORD" = None  # Super_Race
    self.dwMobExp: "DWORD" = None  # Mob_Exp
    self.dwPhyDefenceRef: "DWORD" = None  # Phy_Defence_Ref
    self.dwEngDefenceRef: "DWORD" = None  # Eng_Defence_Ref
    self.dwMobZenny: "DWORD" = None  # Mob_Zenny


    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CExpTable(CTable):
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
        return &(CExpTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
