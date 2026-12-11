# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/MobTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/MobTable.h` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#updated 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)


# MOB
# #pragma pack(push, 4)
@dataclass  # was a struct
class sMOB_TBLDAT(sBOT_TBLDAT):
    # public:  (we are all consenting adults here)
    self.dwMobGroup: "DWORD" = None
    self.wMob_Kind: "WORD" = None
    self.dwDrop_Zenny: "DWORD" = None
    self.fDrop_Zenny_Rate: "float" = None
    self.dwExp: "DWORD" = None
    self.byMob_Type: "BYTE" = None
    self.drop_Item_Tblidx: "TBLIDX" = None  # this is wrong.. 7x CD

    self.bSize: "bool" = None
    self.wTMQPoint: "WORD" = None

    self.dropQuestTblidx: "TBLIDX" = None

    self.idxBigBag1: "TBLIDX" = None
    self.byDropRate1: "BYTE" = None
    self.byTryCount1: "BYTE" = None
    self.idxBigBag2: "TBLIDX" = None
    self.byDropRate2: "BYTE" = None
    self.byTryCount2: "BYTE" = None
    self.idxBigBag3: "TBLIDX" = None
    self.byDropRate3: "BYTE" = None
    self.byTryCount3: "BYTE" = None


    self.scanRangeConfigTblidx: "TBLIDX" = None  # common config row MOB_SCAN_RANGE_SHOW_EFFECT / _DECAL (tw 0x525BDA)
    self.byUnknown: "BYTE" = None
    self.byUnknown2: "BYTE" = None
    self.bShow_Name: "bool" = None
    #
    # bool			bShow_Name;
    #
    # DWORD			dwUnknown;
    # BYTE			byProperty;
    #
    # BYTE			byKnockDownBlockRate;
    # BYTE			byHtbBlockRate;

    self.wSightAngle: "WORD" = None

    self.dwImmunity_Bit_Flag: "DWORD" = None

    self.bIsDragonBallDrop: "bool" = None

    self.wMonsterClass: "WORD" = None
    self.wUseRace: "WORD" = None

    self.fRewardExpRate: "float" = None
    self.fRewardZennyRate: "float" = None

    self.dwFormulaOffset: "DWORD" = None

    self.fSettingRate_LP: "float" = None
    self.fSettingRate_LPRegen: "float" = None
    self.fSettingRate_PhyOffence: "float" = None
    self.fSettingRate_EngOffence: "float" = None
    self.fSettingRate_PhyDefence: "float" = None
    self.fSettingRate_EngDefence: "float" = None
    self.fSettingRate_AttackRate: "float" = None
    self.fSettingRate_DodgeRate: "float" = None
    self.fSettingPhyOffenceRate: "float" = None
    self.fSettingEngOffenceRate: "float" = None
    self.fSettingRate_Defence_Role: "float" = None

    # public:  (we are all consenting adults here)
    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CMobTable(CTable):

    # public:  (we are all consenting adults here)

    MOB_TABLE = dict
    MOB_TABLEIT = MOB_TABLE.iterator
    MOB_TABLEVAL = MOB_TABLE.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def MobBegin(self) -> "MOB_TABLEIT":
        return m_mapMobTableList.begin()
    def MobEnd(self) -> "MOB_TABLEIT":
        return m_mapMobTableList.end()

    def FindData(self, tblidx) -> "sTBLDAT": ...
    def FindTblidxByGroup(self, dwMobGroup) -> "TBLIDX": ...

    # protected:  (we are all consenting adults here)

    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CMobTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
    self.m_mapMobTableList: "MOB_TABLE" = None
