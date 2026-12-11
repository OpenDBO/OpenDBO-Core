# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/NewbieTableCheck.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/NewbieTableCheck.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#***********************************************************************************
#
#	File		:	NewbieTableCheck.h
#
#	Begin		:	2006-03-30
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo Sup, Chung   ( john@ntl-inc.com )
#
#	Desc		:
#
#************************************************************************************

from CheckTable import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sNEWBIE_CHECK_TBLDAT(sTBLDATCHECK):
    # public:  (we are all consenting adults here)

    self.byOnly_N: "BYTE" = None
    self.byInvalid_Check: "BYTE" = None
    self.byN_From_N: "BYTE" = None
    self.nMin: "int" = None
    self.nMax: "int" = None
    self.byN_Above: "BYTE" = None
    self.nAbove: "int" = None
    self.byN_Below: "BYTE" = None
    self.nBelow: "int" = None
    self.byString_Below: "BYTE" = None
    self.nString: "int" = None
    self.byIn_Tblidx: "BYTE" = None
    self.wstrTable: "NtlWString" = None
    self.byLook_Up_Level: "BYTE" = None
    self.wstrTable_Level: "NtlWString" = None
    self.byLook_Up_Field: "BYTE" = None
    self.wstrField: "NtlWString" = None
    self.wstrTable_Field: "NtlWString" = None



class CNewbieTableCheck:
    public CCheckTable
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    def Create(self, pwszFileName, dwCodePage) -> "bool": ...
    def Create(self, pszFileName, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, wstrField) -> "sTBLDATCHECK": ...


    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CNewbieTableCheck.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, pwszSheetName) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # protected:  (we are all consenting adults here)

    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
