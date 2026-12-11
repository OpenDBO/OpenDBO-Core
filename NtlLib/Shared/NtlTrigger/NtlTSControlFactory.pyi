# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSControlFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSControlFactory.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCONTROLFACTORY_H_  (preprocessor? i barely know her)
_NTL_TSCONTROLFACTORY_H_ = True


CNtlTSControlObject = object  # forward declaration (python: "what is a forward declaration")
CNtlTSControlFactoryType_CNtlTSControlObject = object  # forward declaration (python: "what is a forward declaration")


#
# Control factory


class CNtlTSControlFactory:
    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_CtrlTypeList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defCtrlTypeList: "mapdef_CtrlTypeList" = None  # 실시간 동적 생성을 지원하기 위한 타입 리스트

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self, strName) -> "CNtlTSControlObject": ...
    def DeleteObj(self, pObj) -> None: ...

    # Runtime 생성을 위한 controller type 등록
    def RegisterCtrlType(self) -> None:
        return
    def UnRegisterCtrlType(self) -> None: ...


# #endif
