# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/WorldZoneTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/WorldZoneTable.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	WorldZoneTable.h
#
#	Begin		:	2007-08-14
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_WORLD_ZONE_NAME = 40

# #pragma pack(push, 4)
@dataclass  # was a struct
class sWORLD_ZONE_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.wFunctionBitFlag: "WORD" = None
    self.worldTblidx: "TBLIDX" = None
    self.nameTblidx: "TBLIDX" = None
    self.wszName_Text = [None] * DBO_MAX_LENGTH_WORLD_ZONE_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_WORLD_ZONE_NAME + 1 ]
    self.bForbidden_Vehicle: "bool" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CWorldZoneTable(CTable):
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
        return &(CWorldZoneTable.m_pwszSheetList[0])

    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...

    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...

    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...

    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
