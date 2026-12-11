# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSUIFactoryType.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSUIFactoryType.cpp` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSUIFactoryType import *  # noqa: F403 (it is fine)
from DboTSTRecv import *  # noqa: F403 (it is fine)
from DboTSQRecv import *  # noqa: F403 (it is fine)
from DboTSTAgency import *  # noqa: F403 (it is fine)
from DboTSQAgency import *  # noqa: F403 (it is fine)
from DboTSMain import *  # noqa: F403 (it is fine)


#
# UI 객체를 Runtime 시에 생성하기 위한 ui type class 들


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return CDboTSTRecv

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

def GetKeyword(self) -> "char":
    return CDboTSTRecv.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return CDboTSQRecv

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

def GetKeyword(self) -> "char":
    return CDboTSQRecv.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return CDboTSTAgency

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

def GetKeyword(self) -> "char":
    return CDboTSTAgency.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return CDboTSQAgency

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

def GetKeyword(self) -> "char":
    return CDboTSQAgency.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSUIObject":
    return CDboTSMain

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

def GetKeyword(self) -> "char":
    return CDboTSMain.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////
