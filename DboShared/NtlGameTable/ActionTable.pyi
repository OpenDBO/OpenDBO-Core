# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ActionTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ActionTable.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ActionTable.h
#
#	Begin		:	2006-08-31
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo Sup, Chung   ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_ACTION_ICON_NAME = 32

# #pragma pack(push, 4)
@dataclass  # was a struct
class sACTION_TBLDAT(sTBLDAT):
    def __init__(self):
        bValidity_Able = True

    # public:  (we are all consenting adults here)
    self.bValidity_Able: "bool" = None
    self.byAction_Type: "BYTE" = None
    self.Action_Name: "TBLIDX" = None
    self.szIcon_Name = [None] * DBO_MAX_LENGTH_ACTION_ICON_NAME + 1  # was char[ DBO_MAX_LENGTH_ACTION_ICON_NAME + 1 ]
    self.Note: "TBLIDX" = None
    self.chat_Command_Index: "TBLIDX" = None
    self.byETC_Action_Type: "BYTE" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class eACTION_TYPE(IntEnum):
    ACTION_TYPE_NORMAL_ACTION = 1
    ACTION_TYPE_SOCIAL_ACTION = auto()

    ACTION_TYPE_COUNT = auto()

    ACTION_TYPE_UNKNOWN = 0xFF

    ACTION_TYPE_FIRST = ACTION_TYPE_NORMAL_ACTION
    ACTION_TYPE_LAST = ACTION_TYPE_SOCIAL_ACTION
#-----------------------------------------------------------------------------------
# ACTION FUNC BIT FLAG
#-----------------------------------------------------------------------------------
class eACTION_FUNC_TYPE(IntEnum):
    ACTION_FUNC_TYPE_SCOUTER_USE = 0
    ACTION_FUNC_TYPE_PC_SHOP_OPEN = auto()
    ACTION_FUNC_TYPE_NORMAL_DICE_OPEN = auto()
    ACTION_FUNC_TYPE_BASIC_ATTACK = auto()
    ACTION_FUNC_TYPE_ASSIST = auto()
    ACTION_FUNC_TYPE_GET_ITEM = auto()
    ACTION_FUNC_TYPE_RELAX_ACTION = auto()

class eACTION_FUNC_TYPE_BIT_FLAG(IntEnum):
    ACTION_FUNC_TYPE_BIT_FLAG_SCOUTER_USE = 0x01 << ACTION_FUNC_TYPE_SCOUTER_USE
    ACTION_FUNC_TYPE_BIT_FLAG_PC_SHOP_OPEN = 0x01 << ACTION_FUNC_TYPE_PC_SHOP_OPEN
    ACTION_FUNC_TYPE_BIT_FLAG_NORMAL_DICE_OPEN = 0x01 << ACTION_FUNC_TYPE_NORMAL_DICE_OPEN
    ACTION_FUNC_TYPE_BIT_FLAG_BASIC_ATTACK = 0x01 << ACTION_FUNC_TYPE_BASIC_ATTACK
    ACTION_FUNC_TYPE_BIT_FLAG_ASSIST = 0x01 << ACTION_FUNC_TYPE_ASSIST
    ACTION_FUNC_TYPE_BIT_FLAG_GET_ITEM = 0x01 << ACTION_FUNC_TYPE_GET_ITEM
    ACTION_FUNC_TYPE_BIT_FLAG_RELAX_ACTION = 0x01 << ACTION_FUNC_TYPE_RELAX_ACTION

class CActionTable(CTable):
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
        return &(CActionTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
