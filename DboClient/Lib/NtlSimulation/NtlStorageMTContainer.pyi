# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageMTContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageMTContainer.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageMTContainer.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 2. 5
# Abstract		: NtlStorage의 Key와 관련 정보들을 저장하는 매핑 테이블
#
# Desc			:
#
# 만약 MappingTable을 수정하기 위해서는 NtlStorageDefine.h 에 있는 Define값을 수정하고
# 현재 클래스에 있는 매핑테이블 데이터를 채워준다. Table 배열의 끝에 삽입은 할 수 있으나 수정/삭제는 절대로
# 하지 않는다. 만약 폐기해야할 KEY가 있다면 정의된 KEY는 그대로 놔두고 그냥 사용하지 않는다.
#
# Mapping Table은 static 배열로 구성되며 절대로 중간 삽입/삭제는 해서는 안된다.
# ( Mapping table is composed of static array, and you should not insert/delete it from the midterm )

# #ifndef __NTL_STORAGE_MT_CONTAINER_H__  (preprocessor? i barely know her)
__NTL_STORAGE_MT_CONTAINER_H__ = True

from NtlStorageDefine import *  # noqa: F403 (it is fine)

import map  # surely this is on PyPI
import string  # surely this is on PyPI

# pragma once: Python only imports a module once, so this is now a feature

class CNtlStorageMTContainer:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetMappingTable(self, uiKey) -> "SNtlStorageMappingTableData": ...

    def SortTable(self) -> "bool": ...
    def SetUnitCheckFunc(self, uiKey, funcApply) -> "bool": ...
    def GetUnitCheckFunc(self, uiKey) -> "NtlStorageUnitCheckFunc": ...

    def GetCount(self) -> "int": ...
    def GetVariableType(self, uiKey) -> "eNTL_STORAGE_VARIABLE_TYPE": ...
    def GetStorageType(self, uiKey) -> "eNTL_STORAGE_TYPE": ...
    def GetString(self, uiKey) -> "char": ...
    def GetDefaultString(self, uiKey) -> "char": ...
    def GetDefaultBool(self, uiKey) -> "bool": ...
    def GetDefaultInt(self, uiKey) -> "int": ...
    def GetDefaultFloat(self, uiKey) -> "float": ...
    def GetKeyFromString(self, strKeyName, uiKey) -> "bool": ...

    def GetInstance(self) -> "CNtlStorageMTContainer":
        instance: "CNtlStorageMTContainer" = None
        return &instance

    # protected:  (we are all consenting adults here)
    self.m_StorageMappingTable = [None] * 0  # was SNtlStorageMappingTableData[]

    # Type 별로 멀티맵에 포인터를 보관하고 있는다.
    SORTMMAP = std.multimap <unsigned char, SNtlStorageMappingTableData>
    self.m_mmapCategory: "SORTMMAP" = None

    # KEY ID 순서대로 MAP에 보관하고 있는다.
    TABLEMAP = dict <unsigned int, SNtlStorageMappingTableData >
    self.m_mapTable: "TABLEMAP" = None

    STRINGMAP = dict <str, SNtlStorageMappingTableData >
    self.m_mapString: "STRINGMAP" = None


    self.m_bSorted: "bool" = None  #/< 테이블을 정렬해서 가지고 있는지 확인
    self.m_uiCount: "int" = None  #/< 테이블 원소 갯수

def GetNtlStorageMTContainer() -> "CNtlStorageMTContainer":
    return CNtlStorageMTContainer.GetInstance()

# #endif
