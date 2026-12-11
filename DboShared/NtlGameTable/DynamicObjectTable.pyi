# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DynamicObjectTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DynamicObjectTable.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)

from NtlSharedDef import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)

# Object
# #pragma pack(push, 4)
@dataclass  # was a struct
class sDYNAMIC_OBJECT_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    def __init__(self):
        byStateType = eDBO_DYNAMIC_OBJECT_TYPE_NONE
        bValidityAble = True

    # public:  (we are all consenting adults here)
    self.bValidityAble: "bool" = None
    self.byType: "BYTE" = None
    self.szModelName = [None] * NTL_MAX_LENGTH_MODEL_NAME + 1  # was char[ NTL_MAX_LENGTH_MODEL_NAME + 1 ]

    self.byStateType: "BYTE" = None
    self.spawnAnimation: "TBLIDX" = None
    self.idleAnimation: "TBLIDX" = None
    self.despawnAnimation: "TBLIDX" = None
    self.state1Animation: "TBLIDX" = None
    self.state2Animation: "TBLIDX" = None
    self.byBoundaryDistance: "BYTE" = None
    self.byDespawnDistance: "BYTE" = None
    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CDynamicObjectTable(CTable):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    def FindData(self, tblidx) -> "sTBLDAT": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def GetSheetListInWChar(self) -> "WCHAR":
        return &m_pwszSheetList[0]
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_dwObjectSequence: "DWORD" = None
