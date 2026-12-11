# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/FormulaTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/FormulaTable.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

DBO_MAX_FORMULA_RATE_COUNT = 4
DBO_MAX_FORMULA_IDX = 11000

# #pragma pack(push, 4)
@dataclass  # was a struct
class sFORMULA_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.bValidity_Able: "bool" = None
    self.afRate = [None] * DBO_MAX_FORMULA_RATE_COUNT  # was float[DBO_MAX_FORMULA_RATE_COUNT]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CFormulaTable(CTable):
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
        return &(CFormulaTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # public:  (we are all consenting adults here)

    # WARNING :
    # The value of 'm' in the variable 'afRate[m][n]' means tblidx.
    # For example, if you want to get data whose tblidx is 6, you must use 'm_afRate[6]' instead of 'm_afRate[5]'.
    # The value of 'n' in the variable 'afRate[m][n]' means an index.
    # For example, if you want to get value of 'fRate2', you must use 'm_afRate[m][2]' instead of 'm_afRate[m][1]'.
    # m_afRate[m][n]에서의 m은 tblidx를 뜻합니다.
    # 예를 들어, tblidx가 6인 공식 데이타를 얻을 때에는 m_afRate[5]가 아닌 m_afRate[6]을 사용해야 합니다.
    # m_afRate[m][n]에서의 n은 인덱스를 뜻합니다.
    # 예를 들어, fRate2의 값을 얻을 때에는 m_afRate[m][1]이 아닌 m_afRate[m][2]를 사용해야 합니다.
    # by YOSHIKI(2009-07-13)
    static float m_afRate[DBO_MAX_FORMULA_IDX + 1][DBO_MAX_FORMULA_RATE_COUNT + 1]

    class eITEM_DURABILITY_FORMULA_TYPE(IntEnum):
        ITEM_DURABILITY_FORMULA_TYPE_HAND = 0x1A90
        ITEM_DURABILITY_FORMULA_TYPE_SUB_WEAPON = 0x1AF4
        ITEM_DURABILITY_FORMULA_TYPE_JACKET = 0x1B58
        ITEM_DURABILITY_FORMULA_TYPE_PANTS = 0x1BBC
        ITEM_DURABILITY_FORMULA_TYPE_BOOTS = 0x1C20
        ITEM_DURABILITY_FORMULA_TYPE_SCOUTER = 0x1C84

    class eDEFINE(IntEnum):


        AGGRO_NORMAL_DAMAGE = 0x1F41
        AGGRO_DIRECT_DAMAGE = 0x1F42
        AGGRO_DIRECT_LP_HEAL = 0x1F43
        AGGRO_DIRECT_EP_HEAL = 0x1F44
        AGGRO_DAMAGE_OVER_TIME = 0x1F45
        AGGRO_LP_HEAL_OVER_TIME = 0x1F46
        AGGRO_EP_HEAL_OVER_TIME = 0x1F47
        AGGRO_SCAN_POINT_RATE = 0x1F48
        TARGET_CHANGE_FOR_MIN_TIME = 0x1F55
        ATTACK_TIME_FOR_CHEATING_PLAYER = 0x1F56


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
