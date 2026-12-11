# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/ItemTable.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#updated 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

# Hard Coding
HOIPOISTONE_ITEM_INDEX = 19954


# #pragma pack(push, 4)
@dataclass  # was a struct
class sITEM_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)
    self.bValidity_Able: "bool" = None
    self.Name: "TBLIDX" = None
    self.wszNameText = [None] * DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1 - 32  # was WCHAR[ DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1 - 32]  # -32 because in table we only store 32 + 1
    self.szIcon_Name = [None] * DBO_MAX_LENGTH_ITEM_ICON_NAME + 1  # was char[ DBO_MAX_LENGTH_ITEM_ICON_NAME + 1 ]
    self.byModel_Type: "BYTE" = None
    self.szModel = [None] * DBO_MAX_LENGTH_ITEM_MODEL_NAME + 1  # was char[ DBO_MAX_LENGTH_ITEM_MODEL_NAME + 1 ]
    self.szSub_Weapon_Act_Model = [None] * DBO_MAX_LENGTH_ITEM_SUBWEAPON_ACT_MODEL_NAME + 1  # was char[ DBO_MAX_LENGTH_ITEM_SUBWEAPON_ACT_MODEL_NAME + 1 ]
    self.byItem_Type: "BYTE" = None
    self.byEquip_Type: "BYTE" = None
    self.dwEquip_Slot_Type_Bit_Flag: "DWORD" = None
    self.wFunction_Bit_Flag: "WORD" = None  #eITEM_FUNC_BIT_FLAG
    self.byMax_Stack: "BYTE" = None
    self.byRank: "BYTE" = None
    self.dwWeight: "DWORD" = None  #new
    self.dwCost: "DWORD" = None
    self.dwSell_Price: "DWORD" = None  #new
    self.byDurability: "BYTE" = None
    self.byDurability_Count: "BYTE" = None
    self.byBattle_Attribute: "BYTE" = None

    self.wPhysical_Offence: "WORD" = None
    self.wEnergy_Offence: "WORD" = None
    self.wPhysical_Defence: "WORD" = None
    self.wEnergy_Defence: "WORD" = None

    self.fAttack_Range_Bonus: "float" = None
    self.wAttack_Speed_Rate: "WORD" = None

    self.byNeed_Min_Level: "BYTE" = None  #new
    self.byNeed_Max_Level: "BYTE" = None  #new

    self.dwNeed_Class_Bit_Flag: "DWORD" = None

    self.dwNeed_Gender_Bit_Flag: "DWORD" = None  #new

    self.byClass_Special: "BYTE" = None
    self.byRace_Special: "BYTE" = None
    self.wNeed_Str: "WORD" = None
    self.wNeed_Con: "WORD" = None
    self.wNeed_Foc: "WORD" = None
    self.wNeed_Dex: "WORD" = None
    self.wNeed_Sol: "WORD" = None
    self.wNeed_Eng: "WORD" = None
    self.set_Item_Tblidx: "TBLIDX" = None
    self.Note: "TBLIDX" = None
    self.byBag_Size: "BYTE" = None
    self.wScouter_Watt: "WORD" = None
    self.dwScouter_MaxPower: "DWORD" = None
    self.byScouter_Parts_Type1: "BYTE" = None
    self.byScouter_Parts_Type2: "BYTE" = None
    self.byScouter_Parts_Type3: "BYTE" = None
    self.byScouter_Parts_Type4: "BYTE" = None


    self.Use_Item_Tblidx: "TBLIDX" = None
    self.bIsCanHaveOption: "bool" = None  #new
    self.Item_Option_Tblidx: "TBLIDX" = None

    self.byItemGroup: "BYTE" = None
    self.Charm_Tblidx: "TBLIDX" = None
    self.wCostumeHideBitFlag: "WORD" = None
    self.NeedItemTblidx: "TBLIDX" = None
    self.CommonPoint: "DWORD" = None
    self.byCommonPointType: "BYTE" = None
    self.byNeedFunction: "BYTE" = None
    self.dwUseDurationMax: "DWORD" = None
    self.byDurationType: "BYTE" = None  #eDURATIONTYPE
    self.contentsTblidx: "TBLIDX" = None
    self.dwDurationGroup: "DWORD" = None
    self.byDropLevel: "BYTE" = None

    self.enchantRateTblidx: "TBLIDX" = None
    self.excellentTblidx: "TBLIDX" = None
    self.rareTblidx: "TBLIDX" = None
    self.legendaryTblidx: "TBLIDX" = None

    self.bCreateSuperiorAble: "bool" = None
    self.bCreateExcellentAble: "bool" = None
    self.bCreateRareAble: "bool" = None
    self.bCreateLegendaryAble: "bool" = None
    self.byRestrictType: "BYTE" = None  #eITEM_RESTRICT_TYPE

    self.fAttack_Physical_Revision: "float" = None
    self.fAttack_Energy_Revision: "float" = None
    self.fDefence_Physical_Revision: "float" = None
    self.fDefence_Energy_Revision: "float" = None

    self.byTmpTabType: "BYTE" = None
    self.bIsCanRenewal: "bool" = None
    self.wDisassemble_Bit_Flag: "WORD" = None

    self.byDisassembleNormalMin: "BYTE" = None
    self.byDisassembleNormalMax: "BYTE" = None
    self.byDisassembleUpperMin: "BYTE" = None
    self.byDisassembleUpperMax: "BYTE" = None
    self.byDropVisual: "BYTE" = None

    self.byUseDisassemble: "BYTE" = None



    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CItemTable(CTable):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...

    def GetRandomTblidx(self, minItemTblidx, maxItemTblidx, byMinLevel, byMaxLevel) -> "TBLIDX": ...
    def FindDisassembleData(self, nMaterialType, byRank, byStep) -> "TBLIDX": ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CItemTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)
    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...
    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
