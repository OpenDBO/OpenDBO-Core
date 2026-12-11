# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/AirCostumeTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/AirCostumeTable.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 11.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)


# #pragma pack(push, 4)
@dataclass  # was a struct
class sAIR_COSTUME_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.wUnknown: "WORD" = None  #always 91

    self.byUnknown2: "BYTE" = None  #always 57
    self.byUnknown3: "BYTE" = None  #always 101
    self.byUnknown4: "BYTE" = None  #always 93

    self.wUnknown5: "WORD" = None
    self.wUnknown6: "WORD" = None
    self.wUnknown7: "WORD" = None

    self.wszUnknown8 = [None] * 24 + 1  # was WCHAR[ 24 + 1 ]

    self.byUnknown9: "BYTE" = None

    self.wszUnknown10 = [None] * 30 + 1  # was WCHAR[ 30 + 1 ]
    self.wszUnknown11 = [None] * 30 + 1  # was WCHAR[ 30 + 1 ]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CAirCostumeTable(CTable):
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
        return &(CAirCostumeTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...



    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
