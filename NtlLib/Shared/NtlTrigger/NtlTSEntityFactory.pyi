# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEntityFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEntityFactory.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSENTITYFACTORY_H_  (preprocessor? i barely know her)
_NTL_TSENTITYFACTORY_H_ = True


from NtlTSScrFactory import *  # noqa: F403 (it is fine)


CNtlTSEntityFactoryType = object  # forward declaration (python: "what is a forward declaration")


#
# Entity factory


class CNtlTSEntityFactory(CNtlTSScrFactory):
    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_EntityTypeList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defEntityTypeList: "mapdef_EntityTypeList" = None  # 실시간 동적 생성을 지원하기 위한 타입 리스트

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetFactoryType(self, strClassName) -> "CNtlTSScrFactoryType": ...

    def CreateObj(self, strName) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

    # Runtime 생성을 위한 Entity type 등록
    def RegisterEntityType(self) -> None: ...
    def UnRegisterEntityType(self) -> None: ...


# #endif
