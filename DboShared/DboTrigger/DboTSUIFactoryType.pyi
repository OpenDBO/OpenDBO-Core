# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSUIFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSUIFactoryType.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSUIFFACTORYTYPE_H_  (preprocessor? i barely know her)
_DBO_TSUIFFACTORYTYPE_H_ = True


#
# UI 객체를 Runtime 시에 생성하기 위한 ui type class 들


class CDboTSUIFactoryType_CDboTSTRecv(CNtlTSUIFactoryType_CNtlTSRecv):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSQRecv(CDboTSUIFactoryType_CDboTSTRecv):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSTAgency(CNtlTSUIFactoryType_CNtlTSAgency):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSQAgency(CDboTSUIFactoryType_CDboTSTAgency):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSMain(CNtlTSUIFactoryType_CNtlTSMain):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


# #endif
