# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ContentsOnOffTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ContentsOnOffTable.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 08.02.2015
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)


# #pragma pack(push, 4)


@dataclass  # was a struct
class sCONTENTSONOFF_DATA:
    self.bWestCityPortal: "bool" = None
    self.bZone2130: "bool" = None
    self.bZone3150: "bool" = None
    self.bZone5155: "bool" = None
    self.bZone5660: "bool" = None
    self.bZone6170: "bool" = None
    self.tblUDTrigger = [None] * 10  # was int[10]
    self.tblTMQNpc = [None] * 7  # was int[7]
    self.bTMPUse: "bool" = None
    self.bFreeBattleUse: "bool" = None
    self.bRankBattleUse: "bool" = None
    self.bDojoUse: "bool" = None
    self.bMascotUse: "bool" = None
    self.bHoipoiMixUse: "bool" = None
    self.tblDungeon001World: "int" = None
    self.tblDungeon001Trigger: "int" = None
    self.tblDungeon002Npc: "int" = None
    self.tblDungeon003Trigger: "int" = None
    self.tblDungeon004World: "int" = None
    self.tblDungeon004Trigger: "int" = None
    self.tblDungeon006Trigger: "int" = None
    self.tblDungeon007Trigger: "int" = None
    self.tblWZone1Npc: "int" = None
    self.tblBDungeon001Trigger: "int" = None
    self.tblMainWorld02Npc: "int" = None
    self.bDWCUse: "bool" = None
    self.bDBScrambleUse: "bool" = None
    self.dwCCBDUse: "DWORD" = None
    self.dwQuestTypeBitFlag: "DWORD" = None
    self.bContentsConditionUse: "bool" = None
    self.bCharDataHistoryUse: "bool" = None
    self.dwUDHelp = [None] * 10  # was DWORD[10]
    self.dwTMQHelp = [None] * 10  # was DWORD[10]
    self.dwTMPHelp = [None] * 10  # was DWORD[10]
    self.dwFreeBattleHelp = [None] * 10  # was DWORD[10]
    self.dwRankBattleHelp = [None] * 10  # was DWORD[10]
    self.dwDojoHelp = [None] * 10  # was DWORD[10]
    self.dwMascotHelp = [None] * 10  # was DWORD[10]
    self.dwDWCHelp = [None] * 10  # was DWORD[10]
    self.dwDBScrambleHelp = [None] * 10  # was DWORD[10]
    self.dwAchievementHelp = [None] * 10  # was DWORD[10]
    self.dwCCBDHelp = [None] * 10  # was DWORD[10]
    self.bDFCUse: "bool" = None
    self.tblUDNPC = [None] * 10  # was int[10]
    self.tblBDungeon001NPC: "int" = None

    self.tblSkdNPC: "int" = None
    self.tblSkd1Trigger: "int" = None
    self.tblBDungeon003NPC: "int" = None
    self.tblBDungeon003Trigger: "int" = None
    self.tblBDungeon002NPC: "int" = None
    self.tblBDungeon002Trigger: "int" = None
    self.bUseItemUpgrade: "bool" = None
    self.tblBDungeon004NPC: "int" = None
    self.tblBDungeon004Trigger: "int" = None

    self.tblUseScouter: "int" = None
    self.bUseItemDisassemble: "bool" = None



@dataclass  # was a struct
class sCONTENTSONOFF_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.wszNameText = [None] * 32 + 1  # was WCHAR[32 + 1]
    self.adwDataValue = [None] * 10  # was DWORD[10]


    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CContentsOnOffTable(CTable):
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
        return &(CContentsOnOffTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...



    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

    self.m_sContentsOnOffData: "sCONTENTSONOFF_DATA" = None
