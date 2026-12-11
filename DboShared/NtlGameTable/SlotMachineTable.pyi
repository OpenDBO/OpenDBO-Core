# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/SlotMachineTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/SlotMachineTable.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 24.01.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlHlsMachine import *  # noqa: F403 (it is fine)


# #pragma pack(push, 4)
@dataclass  # was a struct
class sHLS_SLOT_MACHINE_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.dwName: "DWORD" = None
    self.wszNameText = [None] * 44 + 1  # was WCHAR[44 + 1]
    self.szFile_Name = [None] * 41 + 1  # was char[41 + 1]
    self.byCoin: "WORD" = None
    self.bOnOff: "bool" = None
    self.byType: "BYTE" = None

    self.wfirstWinCoin: "WORD" = None
    self.aItemTblidx = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was TBLIDX[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
    self.byStack = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was BYTE[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]
    self.wQuantity = [None] * DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS  # was WORD[DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS]



    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CSlotMachineTable(CTable):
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
        return &(CSlotMachineTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...



    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
