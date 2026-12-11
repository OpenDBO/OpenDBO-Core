# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/CheckTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/CheckTable.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	CheckTable.h
#
#	Begin		:	2006-08-02
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Desc		:	Chung Doo sup  ( john@ntl-inc.com )
#
#************************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import comutil  # surely this is on PyPI
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI
import map  # surely this is on PyPI
from NtlSharedType import *  # noqa: F403 (it is fine)
from Table import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sTBLDATCHECK:
    def __init__(self):
        wstrField_Name = NTL_W("")
    def __del__(self):
        pass
    self.wstrField_Name: "NtlWString" = None

class CCheckTable:
    # public:  (we are all consenting adults here)

    CHTABLE = dict
    CHTABLEIT = CHTABLE.iterator
    CHTABLEVAL = CHTABLE.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pwszFileName, dwCodePage) -> "bool": ...
    def Create(self, pszFileName, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Begin(self) -> "CHTABLEIT":
        return m_mapTableList.begin()
    def End(self) -> "CHTABLEIT":
        return m_mapTableList.end()
    def FindData(self, wstrField) -> "sTBLDATCHECK":
        wstrField
        return None
    def GetNumberOfTables(self) -> "size_t":
        return m_mapTableList.size()

    # protected:  (we are all consenting adults here)

    @abstractmethod
    def GetSheetListInWChar(self) -> "WCHAR": ...
    @abstractmethod
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    @abstractmethod
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    @abstractmethod
    def AddTable(self, pvTable, pwszSheetName) -> "bool": ...
    @abstractmethod
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    def HexToDec(self, pwszHexString) -> "DWORD": ...

    # protected:  (we are all consenting adults here)
    self.m_mapTableList: "CHTABLE" = None

    # protected:  (we are all consenting adults here)
    self.m_dwCodePage: "DWORD" = None

    # This is only for displaying a message, so it can't be used for the other purposes.
    # 메시지를 출력하기 위해 선언된 멤버 변수이므로, 정해진 용도 이외에는 사용하면 안 된다.
    # by YOSHIKI(2007-08-07)
    self.m_wszXmlFileName = [None] * CTable.TABLE_XML_FILE_NAME_MAX_LENGTH + 1  # was WCHAR[CTable::TABLE_XML_FILE_NAME_MAX_LENGTH + 1]
