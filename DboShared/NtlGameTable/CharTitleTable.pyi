# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/CharTitleTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/CharTitleTable.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

from NtlCharTitle import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_TITLE_BONE_NAME = 0x200
DBO_MAX_LENGTH_TITLE_EFFECT_NAME = 0x200
DBO_MAX_LENGTH_TITLE_SOUND_NAME = 0x200

# #pragma pack(push, 4)
@dataclass  # was a struct
class sCHARTITLE_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.tblNameIndex: "TBLIDX" = None
    self.byContentsType: "BYTE" = None
    self.byRepresentationType: "BYTE" = None

    self.wszBoneName = [None] * DBO_MAX_LENGTH_TITLE_BONE_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_TITLE_BONE_NAME + 1 ]
    self.wszEffectName = [None] * DBO_MAX_LENGTH_TITLE_EFFECT_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_TITLE_EFFECT_NAME + 1 ]
    self.wszEffectSound = [None] * DBO_MAX_LENGTH_TITLE_SOUND_NAME + 1  # was WCHAR[ DBO_MAX_LENGTH_TITLE_SOUND_NAME + 1 ]

    self.atblSystem_Effect_Index = [None] * NTL_MAX_CHAR_TITLE_EFFECT  # was TBLIDX[NTL_MAX_CHAR_TITLE_EFFECT]
    self.abySystem_Effect_Type = [None] * NTL_MAX_CHAR_TITLE_EFFECT  # was BYTE[NTL_MAX_CHAR_TITLE_EFFECT]
    self.abySystem_Effect_Value = [None] * NTL_MAX_CHAR_TITLE_EFFECT  # was double[NTL_MAX_CHAR_TITLE_EFFECT]


    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CCharTitleTable(CTable):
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
        return &(CCharTitleTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
