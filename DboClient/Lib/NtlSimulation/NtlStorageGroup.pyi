# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlStorageGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlStorageGroup.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlStorageGroup.h
# Author		: HaeSung, Cho
# Copyright	: (주)NTL
# Date			: 2009. 2. 5
# Abstract		: Ntl Storage Group base
#
# Desc          : Unit들을 Group으로 가지는 StorageGroup의 Base class
# 만약 NtlStorageGroup을 상속 받는 클래스의 특수한 작동의 Load/Save 를 사용하려고
# 한다면 Load와 Save를 짝을 맞춰서 작성해줘야 한다.
#
# [Category]
# Key = Value;
#
# 형식의 데이터를 사용하려고 한다면 Base의 Load/Save 함수를 그대로 사용해도 상관없다.

# #if !defined(_CNTLSTORAGEGROUP_H)  (preprocessor? i barely know her)
_CNTLSTORAGEGROUP_H = True

from NtlStorageDefine import *  # noqa: F403 (it is fine)
from NtlStorageUnit import *  # noqa: F403 (it is fine)
from NtlStorageSerializer import *  # noqa: F403 (it is fine)

import map  # surely this is on PyPI
import sstream  # surely this is on PyPI

class CNtlStorageGroup:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def Load(self, pS) -> "bool": ...
    def Save(self, pS) -> "bool": ...
    def Reset(self) -> "bool": ...

    # Set
    def SetData(self, uiKey, nData) -> "bool": ...
    def SetData(self, uiKey, fData) -> "bool": ...
    def SetData(self, uiKey, strData) -> "bool": ...
    def SetData(self, uiKey, acData) -> "bool": ...
    def SetData(self, uiKey, bData) -> "bool": ...

    # Get
    def GetIntData(self, uiKey, nData) -> "bool": ...
    def GetStringData(self, uiKey, strData) -> "bool": ...
    def GetBoolData(self, uiKey, bData) -> "bool": ...
    def GetFloatData(self, uiKey, fData) -> "bool": ...

    def GetIntData(self, uiKey) -> "int": ...
    def GetStringData(self, uiKey) -> "str": ...
    def GetBoolData(self, uiKey) -> "bool": ...
    def GetFloatData(self, uiKey) -> "float": ...

    def UnitCheck(self) -> None: ...

    def SetStorageGroupType(self, eType) -> None: ...
    def GetStorageGroupType(self) -> "eNTL_STORAGE_GROUP_TYPE": ...

    def IsHave(self, eType) -> "bool": ...
    def GetStorageUnit(self, eType) -> "CNtlStorageUnit": ...

    def SetUnitApplyFunc(self, func) -> "bool": ...

    # protected:  (we are all consenting adults here)
    self.m_eGroupType: "eNTL_STORAGE_GROUP_TYPE" = None

    UNITMAP = dict
    self.m_mapStorageUnit: "UNITMAP" = None

# #endif  //_CNTLSTORAGEGROUP_H
