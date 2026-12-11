# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemRecipeTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ItemRecipeTable.h` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ItemRecipeTable.h
#
#	Begin		:	2006-03-09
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


# #pragma pack(push, 4)

@dataclass  # was a struct
class sRECIPE_CREATE_DATA:
    self.itemTblidx: "TBLIDX" = None  # 재료테이블 인덱스 INVALID_
    self.itemRate: "BYTE" = None
    self.byUnknown: "BYTE" = None


@dataclass  # was a struct
class sRECIPE_MATERIAL_DATA:
    self.materialTblidx: "TBLIDX" = None  # 재료테이블 인덱스 INVALID_
    self.byMaterialCount: "BYTE" = None

@dataclass  # was a struct
class sITEM_RECIPE_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)
    self.bValidityAble: "bool" = None
    self.dwName: "DWORD" = None
    self.byRecipeType: "BYTE" = None
    self.byNeedMixLevel: "BYTE" = None
    self.dwNeedMixZenny: "DWORD" = None

    self.asCreateItemTblidx = [None] * DBO_MAX_COUNT_RECIPE_CREATE_ITEM  # was sRECIPE_CREATE_DATA[DBO_MAX_COUNT_RECIPE_CREATE_ITEM]
    self.asMaterial = [None] * DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM  # was sRECIPE_MATERIAL_DATA[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CItemRecipeTable(CTable):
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
        return &(CItemRecipeTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
