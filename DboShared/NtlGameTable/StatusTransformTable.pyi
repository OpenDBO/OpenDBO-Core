# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/StatusTransformTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/StatusTransformTable.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	StatusTransformTable.h
#
#	Begin		:	2006-12-26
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

# #pragma pack(push, 4)
@dataclass  # was a struct
class sSTATUS_TRANSFORM_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.fLP_Transform: "float" = None
    self.fEP_Transform: "float" = None
    self.fPhysical_Offence_Transform: "float" = None
    self.fEnergy_Offence_Transform: "float" = None
    self.fPhysical_Defence_Transform: "float" = None
    self.fEnergy_Defence_Transform: "float" = None
    self.fRun_Speed_Transform: "float" = None
    self.fAttack_Speed_Transform: "float" = None
    self.fAttack_Rate_Transform: "float" = None
    self.fDodge_Rate_Transform: "float" = None
    self.fBlock_Rate_Transform: "float" = None
    self.fCurse_Success_Transform: "float" = None
    self.fCurse_Tolerance_Transform: "float" = None
    self.fAttack_Range_Change: "float" = None

    self.fLP_Consume_Rate: "float" = None
    self.fEP_Consume_Rate: "float" = None
    self.dwDuration: "DWORD" = None
    self.dwDurationInMilliSecs: "DWORD" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CStatusTransformTable(CTable):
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
        return &(CStatusTransformTable.m_pwszSheetList[0])

    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...

    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...

    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...

    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
