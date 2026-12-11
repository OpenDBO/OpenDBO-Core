# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ServerConfigTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ServerConfigTable.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 5.5.2015
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)


SERVERCONFIG_MAX_TBLDAT_VALUE_COUNT = 10
ENTER_BOSS_STATE_LOC_COUNT = 30
ITEM_UPGRADE_SPECIAL_SOURCE_COUNT = 4
MASCOT_LUMINOSITY_DROP_COUNT = 5

# #pragma pack(push, 4)

@dataclass  # was a struct
class sENTERLOCATION_BOSS_STAGE:
    self.sLoc: "sVECTOR3" = None
    self.sDir: "sVECTOR3" = None


@dataclass  # was a struct
class sSERVERCONFIG_BATTLEDUNGEON:
    self.battleDungeonWorld: "TBLIDX" = None
    self.directPlay_EnterWorld: "DWORD" = None
    self.directPlay_StageChange: "DWORD" = None
    self.fDirectPlay_StageChange_PlayTime: "float" = None
    self.stageTriggerObjectTblidx: "TBLIDX" = None
    self.mailSenderTblidx: "TBLIDX" = None
    self.mailTextTblidx: "TBLIDX" = None
    self.sEnterLoc_NormalStage: "sENTERLOCATION_BOSS_STAGE" = None
    self.aEnterLoc_BossStage = [None] * ENTER_BOSS_STATE_LOC_COUNT  # was sENTERLOCATION_BOSS_STAGE[ENTER_BOSS_STATE_LOC_COUNT]
    self.bLpRegen: "bool" = None
    self.bEpRegen: "bool" = None
    self.bItemDrop: "bool" = None
    self.bItemUse: "bool" = None
    self.bExpAdd: "bool" = None


@dataclass  # was a struct
class sSERVERCONFIG_DWC:
    self.dwEnterProposalWaitTime: "DWORD" = None
    self.enterCharDirectionTblidx: "TBLIDX" = None
    self.enterFailDirectionTblidx: "TBLIDX" = None
    self.dwEnterDirectionPlayTime: "DWORD" = None
    self.mailSenderTblidx: "TBLIDX" = None
    self.mailTextTblidx: "TBLIDX" = None
    self.failFlashTblidx: "TBLIDX" = None
    self.dwFailStateWaitTime: "DWORD" = None

@dataclass  # was a struct
class sSERVERCONFIG_DATA:
    self.byDragonballScrambleCoolTime: "BYTE" = None
    self.byDailyLimitInitialTime: "BYTE" = None
    self.byDailyLimitTMQ: "BYTE" = None
    self.byDailyLimitDWC: "BYTE" = None
    self.byDailyLimitSKDungeon: "BYTE" = None
    self.byItemUpgradeSpecialSource = [None] * ITEM_UPGRADE_SPECIAL_SOURCE_COUNT  # was BYTE[ITEM_UPGRADE_SPECIAL_SOURCE_COUNT]
    self.sBattleDungeonData: "sSERVERCONFIG_BATTLEDUNGEON" = None
    self.sDWCData: "sSERVERCONFIG_DWC" = None

@dataclass  # was a struct
class sMASCOT_LUMINOSITY_DROP_DATA:
    self.byCount: "BYTE" = None
    self.dwRate: "DWORD" = None

@dataclass  # was a struct
class sSERVERCONFIG_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.wstrName: "NtlWString" = None
    self.wstrValue = [None] * SERVERCONFIG_MAX_TBLDAT_VALUE_COUNT  # was NtlWString[SERVERCONFIG_MAX_TBLDAT_VALUE_COUNT]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CServerConfigTable(CTable):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...
    def GetServerConfigData(self) -> "sSERVERCONFIG_DATA":
        return &m_sServerConfigData
    def GetMascotLumDrop(self, b) -> "sMASCOT_LUMINOSITY_DROP_DATA":
        if (b >= MASCOT_LUMINOSITY_DROP_COUNT) return None
        else return m_aMascotLuminosityDropData[b]

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CServerConfigTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    def ReadByte(self, rDest, wstrValue, byMaxValue) -> "bool": ...

    def ReadDWORD(self, rDest, wstrValue, dwMaxValue) -> "bool": ...

    def ReadTBLIDX(self, rDest, wstrValue, dwMaxTblidx) -> "bool": ...

    def ReadFLOAT(self, rDest, wstrValue, fMaxValue) -> "bool": ...

    def ReadSTR(self, pDest, dwDestLength, wstrSrc) -> "bool": ...

    def ReadBOOL(self, rDest, wstrValue) -> "bool": ...

    def GetBinaryText(self, wstrValue, serializer) -> "bool": ...
    def PutBinaryText(self, wstrValue, serializer) -> None: ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...



    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

    self.m_sServerConfigData: "sSERVERCONFIG_DATA" = None
    self.m_aMascotLuminosityDropData = [None] * MASCOT_LUMINOSITY_DROP_COUNT  # was sMASCOT_LUMINOSITY_DROP_DATA[MASCOT_LUMINOSITY_DROP_COUNT]
