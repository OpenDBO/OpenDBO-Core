# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSFactoryType.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSFFACTORYTYPE_H_  (preprocessor? i barely know her)
_DBO_TSFFACTORYTYPE_H_ = True


from DboTSCore import *  # noqa: F403 (it is fine)


#
# Control factory type


class CDboTSControlFactoryType_CDboTSCQCtrl(CDboTSControlFactoryType_CDboTSQCtrl):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSControlObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...

class CDboTSControlFactoryType_CDboTSCTCtrl(CDboTSControlFactoryType_CDboTSTCtrl):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSControlObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


#
# UI factory type


class CDboTSUIFactoryType_CDboTSCQRecv(CDboTSUIFactoryType_CDboTSQRecv):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSCQAgency(CDboTSUIFactoryType_CDboTSQAgency):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSCTRecv(CDboTSUIFactoryType_CDboTSTRecv):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSCTAgency(CDboTSUIFactoryType_CDboTSTAgency):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSCObjAgency(CDboTSUIFactoryType_CDboTSTAgency):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


class CDboTSUIFactoryType_CDboTSCMain(CDboTSUIFactoryType_CDboTSMain):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSUIObject": ...
    def DeleteObj(self, pObj) -> None: ...
    def GetKeyword(self) -> "char": ...


# #endif
