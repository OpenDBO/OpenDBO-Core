# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/SpawnTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/SpawnTable.h` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#***********************************************************************************
#
#	File		:	SpawnTable.h
#
#	Begin		:	2006-03-27
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo Sup, Chung   ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

# #pragma pack(push, 4)
@dataclass  # was a struct
class sSPAWN_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: spawnGroupId ( INVALID_SPAWNGROUPID )
        def byWander_Range(self, arg1) -> ",":
            pass  # TODO(snake): port the rest of this

    self.mob_Tblidx: "TBLIDX" = None

    self.vSpawn_Loc: "CNtlVector" = None
    self.vSpawn_Dir: "CNtlVector" = None

    self.bySpawn_Loc_Range: "BYTE" = None
    self.bySpawn_Quantity: "BYTE" = None
    self.wSpawn_Cool_Time: "WORD" = None
    self.bySpawn_Move_Type: "BYTE" = None

    self.byWander_Range: "BYTE" = None
    self.byMove_Range: "BYTE" = None

    self.actionPatternTblidx: "BYTE" = None

    self.path_Table_Index: "TBLIDX" = None
    self.vFollowDistance: "CNtlVector" = None

    self.playScript: "TBLIDX" = None
    self.playScriptScene: "TBLIDX" = None

    self.aiScript: "TBLIDX" = None
    self.aiScriptScene: "TBLIDX" = None

    self.dwParty_Index: "DWORD" = None
    self.bParty_Leader: "bool" = None

    self.spawnGroupId: "SPAWNGROUPID" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CSpawnTable(CTable):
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
        return &(CSpawnTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # public:  (we are all consenting adults here)

    def GetSpawnGroupFirst(self, spawnGroupId) -> "sSPAWN_TBLDAT": ...

    def GetSpawnGroupNext(self, spawnGroupId) -> "sSPAWN_TBLDAT": ...

    def GetSpawnGroupCount(self, spawnGroupId) -> "DWORD":
        return m_spawnGroup.count( spawnGroupId)


    # private:  (we are all consenting adults here)

    self.m_pwszSheetList = [None] * 0  # was WCHAR[]


    # private:  (we are all consenting adults here)

    SPAWNGROUP = std.multimap<SPAWNGROUPID, sSPAWN_TBLDAT>
    SPAWNGROUP_IT = SPAWNGROUP.iterator
    SPAWNGROUP_VAL = SPAWNGROUP.value_type

    self.m_spawnGroup: "SPAWNGROUP" = None

    self.m_spawnGroupItBeg: "SPAWNGROUP_IT" = None

    self.m_spawnGroupItEnd: "SPAWNGROUP_IT" = None
