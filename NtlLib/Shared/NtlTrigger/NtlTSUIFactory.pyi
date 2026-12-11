# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSUIFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSUIFactory.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSUIFACTORY_H_  (preprocessor? i barely know her)
_NTL_TSUIFACTORY_H_ = True


CNtlTSUIObject = object  # forward declaration (python: "what is a forward declaration")
CNtlTSUIFactoryType_CNtlTSUIObject = object  # forward declaration (python: "what is a forward declaration")


#
# UI factory


class CNtlTSUIFactory:
    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_UITypeList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defUITypeList: "mapdef_UITypeList" = None  # 실시간 동적 생성을 지원하기 위한 타입 리스트

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self, strName) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...

    # Runtime 생성을 위한 UI type 등록
    def RegisterUIType(self) -> None:
        return
    def UnRegisterUIType(self) -> None: ...


# #endif
