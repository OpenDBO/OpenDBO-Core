# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSUIFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSUIFactoryType.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSUIFACTORYTYPE_H_  (preprocessor? i barely know her)
_NTL_TSUIFACTORYTYPE_H_ = True


CNtlTSUIObject = object  # forward declaration (python: "what is a forward declaration")


#
# UI 객체를 Runtime 시에 생성하기 위한 UI type class 들


class CNtlTSUIFactoryType_CNtlTSUIObject:
    # Methods
    # public:  (we are all consenting adults here)
    @abstractmethod
    def CreateObj(self) -> "CNtlTSUIObject": ...
    @abstractmethod
    def DeleteObj(self, pObj) -> None: ...
    @abstractmethod
    def GetKeyword(self) -> "char": ...


class CNtlTSUIFactoryType_CNtlTSRecv(CNtlTSUIFactoryType_CNtlTSUIObject):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CNtlTSUIFactoryType_CNtlTSAgency(CNtlTSUIFactoryType_CNtlTSUIObject):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CNtlTSUIFactoryType_CNtlTSMain(CNtlTSUIFactoryType_CNtlTSUIObject):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


# #endif
