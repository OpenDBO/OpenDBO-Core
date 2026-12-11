# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSControlFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSControlFactoryType.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCONTROLFACTORYTYPE_H_  (preprocessor? i barely know her)
_NTL_TSCONTROLFACTORYTYPE_H_ = True


CNtlTSControlObject = object  # forward declaration (python: "what is a forward declaration")


#
# Control 객체를 Runtime 시에 생성하기 위한 control type class 들


class CNtlTSControlFactoryType_CNtlTSControlObject:
    # Methods
    # public:  (we are all consenting adults here)
    @abstractmethod
    def CreateObj(self) -> "CNtlTSControlObject": ...
    @abstractmethod
    def DeleteObj(self, pObj) -> None: ...
    @abstractmethod
    def GetKeyword(self) -> "char": ...


class CNtlTSControlFactoryType_CNtlTSController(CNtlTSControlFactoryType_CNtlTSControlObject):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSControlObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CNtlTSControlFactoryType_CNtlTSEvtMapper(CNtlTSControlFactoryType_CNtlTSControlObject):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSControlObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


# #endif
