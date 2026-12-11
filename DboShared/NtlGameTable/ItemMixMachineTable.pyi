# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemMixMachineTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ItemMixMachineTable.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ItemMixMachineTable.h
#
#	Begin		:	2009-04-24
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Chung Doo sup   ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

DBO_MAX_COUNT_BUILT_IN_RECIPE = 3


# #pragma pack(push, 4)


@dataclass  # was a struct
class sITEM_MIX_MACHINE_TBLDAT(sTBLDAT):
    def __init__(self):
        bValidityAble = True
    # public:  (we are all consenting adults here)
    self.bValidityAble: "bool" = None
    self.name: "TBLIDX" = None
    self.byMachineType: "BYTE" = None
    self.wFunctionBitFlag: "WORD" = None
    self.byMixZennyDiscountRate: "BYTE" = None
    self.dynamicObjectTblidx: "TBLIDX" = None
    self.aBuiltInRecipeTblidx = [None] * DBO_MAX_COUNT_BUILT_IN_RECIPE  # was TBLIDX[DBO_MAX_COUNT_BUILT_IN_RECIPE]

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CItemMixMachineTable(CTable):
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
        return &(CItemMixMachineTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
