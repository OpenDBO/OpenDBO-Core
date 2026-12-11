# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/WorldTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/WorldTable.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 30.11.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)


DBO_MAX_LENGTH_WORLD_NAME = 32
DBO_MAX_LENGTH_WORLD_NAME_IN_UNICODE = 32
DBO_MAX_LENGTH_WORLD_MOB_SPAWN_TABLE_NAME = 64
DBO_MAX_LENGTH_WORLD_NPC_SPAWN_TABLE_NAME = 64
DBO_MAX_LENGTH_WORLD_OBJ_SPAWN_TABLE_NAME = 64
DBO_MAX_LENGTH_WORLD_RESOURCE_FOLDER_NAME = 64
DBO_MAX_LENGTH_WORLD_RESOURCE_FLASH_NAME = 32

class eWORLD_PROPHITED(IntEnum):
    eWORLD_PROPHITED_AIR = auto()

class eWORLD_PROPHITED_FLAG(IntEnum):
    eWORLD_PROPHITED_AIR_FLAG = 0x01 << eWORLD_PROPHITED_AIR

# #pragma pack(push, 4)
@dataclass  # was a struct
class sWORLD_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    self.szName = [None] * DBO_MAX_LENGTH_WORLD_NAME + 1  # was char[ DBO_MAX_LENGTH_WORLD_NAME + 1]
    self.wszName = [None] * DBO_MAX_LENGTH_WORLD_NAME_IN_UNICODE + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_NAME_IN_UNICODE + 1 ]

    self.bDynamic: "bool" = None
    self.nCreateCount: "int" = None

    self.dwDynamicCreateCountShareGroup: "DWORD" = None

    self.byDoorType: "BYTE" = None

    self.dwDestroyTimeInMilliSec: "DWORD" = None

    self.wszMobSpawn_Table_Name = [None] * DBO_MAX_LENGTH_WORLD_MOB_SPAWN_TABLE_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_MOB_SPAWN_TABLE_NAME + 1 ]
    self.wszNpcSpawn_Table_Name = [None] * DBO_MAX_LENGTH_WORLD_NPC_SPAWN_TABLE_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_NPC_SPAWN_TABLE_NAME + 1 ]
    self.wszObjSpawn_Table_Name = [None] * DBO_MAX_LENGTH_WORLD_OBJ_SPAWN_TABLE_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_OBJ_SPAWN_TABLE_NAME + 1 ]

    self.vStart: "CNtlVector" = None  #3
    self.vEnd: "CNtlVector" = None  #6

    self.vStandardLoc: "CNtlVector" = None  #9

    self.vBattleStartLoc: "CNtlVector" = None  #12
    self.vBattleEndLoc: "CNtlVector" = None  #15

    self.vBattleStart2Loc: "CNtlVector" = None  #18
    self.vBattleEnd2Loc: "CNtlVector" = None  #21

    self.vOutSideBattleStartLoc: "CNtlVector" = None  #24
    self.vOutSideBattleEndLoc: "CNtlVector" = None  #27
    self.vSpectatorStartLoc: "CNtlVector" = None  #30
    self.vSpectatorEndLoc: "CNtlVector" = None  #33

    self.vDefaultLoc: "CNtlVector" = None  #36
    self.vDefaultDir: "CNtlVector" = None  #39

    self.vStart1Loc: "CNtlVector" = None  #42
    self.vStart1Dir: "CNtlVector" = None  #45
    self.vStart2Loc: "CNtlVector" = None  #48
    self.vStart2Dir: "CNtlVector" = None  #51

    self.vWaitingPoint1Loc: "CNtlVector" = None  #54
    self.vWaitingPoint1Dir: "CNtlVector" = None  #57

    self.vWaitingPoint2Loc: "CNtlVector" = None  #60
    self.vWaitingPoint2Dir: "CNtlVector" = None  #63

    self.fSplitSize: "float" = None  #should be "50.0"
    self.bNight_Able: "bool" = None
    self.byStatic_Time: "BYTE" = None
    self.wFuncFlag: "WORD" = None

    self.byWorldRuleType: "BYTE" = None  # eGAMERULE_TYPE
    self.worldRuleTbldx: "TBLIDX" = None  # 해당하는 룰 테이블 인덱스 ( 룰마다 테이블 틀림 : 랭크배틀/타임퀘스트/ 등등... )

    self.outWorldTblidx: "TBLIDX" = None
    self.outWorldLoc: "CNtlVector" = None
    self.outWorldDir: "CNtlVector" = None

    self.wszResourceFolder = [None] * DBO_MAX_LENGTH_WORLD_RESOURCE_FOLDER_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_RESOURCE_FOLDER_NAME + 1]
    self.fBGMRestTime: "float" = None
    self.dwWorldResourceID: "DWORD" = None
    self.fFreeCamera_Height: "float" = None

    self.wszEnterResourceFlash = [None] * DBO_MAX_LENGTH_WORLD_RESOURCE_FLASH_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_RESOURCE_FLASH_NAME + 1]
    self.wszLeaveResourceFlash = [None] * DBO_MAX_LENGTH_WORLD_RESOURCE_FLASH_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_RESOURCE_FLASH_NAME + 1]

    self.wpsLinkIndex: "TBLIDX" = None

    #new
    self.byStartPointRange: "BYTE" = None
    self.abyDragonBallHaveRate = [None] * DBO_MAX_WORLD_DRAGONBALLDROP  # was BYTE[DBO_MAX_WORLD_DRAGONBALLDROP]
    self.abyDragonBallDropRate = [None] * DBO_MAX_WORLD_DRAGONBALLDROP  # was BYTE[DBO_MAX_WORLD_DRAGONBALLDROP]
    #bool			bCanFly;

    self.dwProhibition_Bit_Flag: "DWORD" = None


    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CWorldTable(CTable):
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
        return &(CWorldTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
