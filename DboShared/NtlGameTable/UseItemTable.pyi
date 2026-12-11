# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/UseItemTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/UseItemTable.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_USE_ITEM_CASTING_EFFECT_NAME = 32
DBO_MAX_LENGTH_USE_ITEM_ACTION_EFFECT_NAME = 32

class eUSE_ITEM_FUNCTION(IntEnum):
    USE_ITEM_FUNCTION_NON_CONSUMABLE = 0
    USE_ITEM_FUNCTION_SUB_BUFF_SYSTEM = auto()
    USE_ITEM_FUNCTION_IRREMOVABLE_BUFF = auto()
    USE_ITEM_FUNCTION_INFINITE_DURATION = auto()
    USE_ITEM_FUNCTION_INVISIBLE_ICON = auto()
    USE_ITEM_FUNCTION_ALWAYS_SUCCESS = auto()
    USE_ITEM_FUNCTION_LOCK_NPC_USING_QUESTITEM = auto()
    USE_ITEM_FUNCTION_COUNT = auto()

    USE_ITEM_FUNCTION_FIRST = USE_ITEM_FUNCTION_NON_CONSUMABLE
    USE_ITEM_FUNCTION_LAST = USE_ITEM_FUNCTION_LOCK_NPC_USING_QUESTITEM

# #pragma pack(push, 4)
@dataclass  # was a struct
class sUSE_ITEM_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    self.byUse_Item_Active_Type: "BYTE" = None
    self.byBuff_Group: "BYTE" = None
    self.byBuffKeepType: "BYTE" = None  #new
    self.dwCool_Time_Bit_Flag: "DWORD" = None
    self.wFunction_Bit_Flag: "WORD" = None
    self.dwUse_Restriction_Rule_Bit_Flag: "DWORD" = None  #new
    self.dwUse_Allow_Rule_Bit_Flag: "DWORD" = None  #new
    self.byAppoint_Target: "BYTE" = None
    self.byApply_Target: "BYTE" = None
    self.dwApply_Target_Index: "DWORD" = None  #new
    self.byApply_Target_Max: "BYTE" = None
    self.byApply_Range: "BYTE" = None
    self.byApply_Area_Size_1: "BYTE" = None  #new
    self.byApply_Area_Size_2: "BYTE" = None  #new
    self.wNeed_State_Bit_Flag: "WORD" = None
    self.aSystem_Effect = [None] * NTL_MAX_EFFECT_IN_ITEM  # was TBLIDX[NTL_MAX_EFFECT_IN_ITEM]
    self.abySystem_Effect_Type = [None] * NTL_MAX_EFFECT_IN_ITEM  # was BYTE[NTL_MAX_EFFECT_IN_ITEM]
    self.aSystem_Effect_Value = [None] * NTL_MAX_EFFECT_IN_ITEM  # was double[NTL_MAX_EFFECT_IN_ITEM]
    self.dwRequire_LP: "DWORD" = None
    self.wRequire_EP: "WORD" = None
    self.byRequire_RP_Ball: "BYTE" = None
    self.fCasting_Time: "float" = None
    self.dwCastingTimeInMilliSecs: "DWORD" = None
    self.dwCool_Time: "DWORD" = None
    self.dwCoolTimeInMilliSecs: "DWORD" = None
    self.dwKeep_Time: "DWORD" = None
    self.dwKeepTimeInMilliSecs: "DWORD" = None
    self.bKeep_Effect: "bool" = None
    self.byUse_Range_Min: "BYTE" = None
    self.fUse_Range_Min: "float" = None
    self.byUse_Range_Max: "BYTE" = None
    self.fUse_Range_Max: "float" = None
    self.Use_Info_Text: "TBLIDX" = None
    self.szCasting_Effect = [None] * DBO_MAX_LENGTH_USE_ITEM_CASTING_EFFECT_NAME + 1  # was char[ DBO_MAX_LENGTH_USE_ITEM_CASTING_EFFECT_NAME + 1 ]
    self.szAction_Effect = [None] * DBO_MAX_LENGTH_USE_ITEM_ACTION_EFFECT_NAME + 1  # was char[ DBO_MAX_LENGTH_USE_ITEM_ACTION_EFFECT_NAME + 1 ]

    self.wCasting_Animation_Start: "ANIMATIONID" = None
    self.wCasting_Animation_Loop: "ANIMATIONID" = None
    self.wAction_Animation_Index: "ANIMATIONID" = None
    self.wAction_Loop_Animation_Index: "ANIMATIONID" = None
    self.wAction_End_Animation_Index: "ANIMATIONID" = None

    self.byCastingEffectPosition: "BYTE" = None
    self.byActionEffectPosition: "BYTE" = None

    self.useWorldTblidx: "TBLIDX" = None  #new

    self.fUseLoc_X: "float" = None
    self.fUseLoc_Z: "float" = None
    self.fUseLoc_Radius: "float" = None
    self.RequiredQuestID: "QUESTID" = None

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)


class CUseItemTable(CTable):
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
        return &(CUseItemTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
