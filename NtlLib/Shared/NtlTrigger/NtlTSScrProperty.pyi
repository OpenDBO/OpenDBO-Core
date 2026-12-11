# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrProperty.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSSCRPROPERTY_H_  (preprocessor? i barely know her)
_NTL_TSSCRPROPERTY_H_ = True


from NtlTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlTSLog import *  # noqa: F403 (it is fine)


#
# Script property


class CNtlTSScrProperty:
    # Declarations
    # public:  (we are all consenting adults here)
    hashdef_PROPERTY = dict
    PROP_IT = hashdef_PROPERTY.iterator
    PROP_CIT = hashdef_PROPERTY.const_iterator

    # Member variables
    # public:  (we are all consenting adults here)
    self.m_defProperty: "hashdef_PROPERTY" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def Begin(self) -> "PROP_IT": ...
    def End(self) -> "PROP_IT": ...

    def Begin(self) -> "PROP_CIT": ...
    def End(self) -> "PROP_CIT": ...

    # 해당 Property 가 존재하는 지를 검사한다.
    def IsExist(self, strPropertyName) -> "bool": ...

    # 저장된 Property 의 개수를 리턴한다
    def GetCount(self, strPropertyName) -> "int": ...

    # 해당 Property Name 을 통해서 Property Value를 얻는다
    def GetValue(self, strPropertyName, nOffset=0) -> "str": ...

    # int 로 해당 Property 를 얻는다
    def GetValueAsInt(self, strPropertyName, nOffset=0) -> "int": ...

    # bool로 해당 Property 를 얻는다
    def GetValueAsBool(self, strPropertyName, nOffset=0) -> "bool": ...

    # Property를 추가 한다
    def AddProperty(self, strPropertyName, strPropertyValue) -> None: ...

    # 해당 Property를 제거 한다
    def RemoveProperty(self, strPropertyName) -> None: ...

    # 모든 Property를 삭제한다
    def Clear(self) -> None: ...

    # Operator
    # public:  (we are all consenting adults here)
    def __operator__5b_5d__(self, strPropertyName) -> "str": ...


from NtlTSScrProperty import *  # noqa: F403 (it is fine)


# #endif
