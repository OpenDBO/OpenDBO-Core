# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSControlFactoryType.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSControlFactoryType.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSControlFactoryType import *  # noqa: F403 (it is fine)
from NtlTSController import *  # noqa: F403 (it is fine)
from NtlTSEvtMapper import *  # noqa: F403 (it is fine)


#
# Control 객체를 Runtime 시에 생성하기 위한 control type class 들


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSControlObject":
    return CNtlTSController

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

def GetKeyword(self) -> "char":
    return CNtlTSController.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSControlObject":
    return CNtlTSEvtMapper

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

def GetKeyword(self) -> "char":
    return CNtlTSEvtMapper.RTTI.GetClassName()


#////////////////////////////////////////////////////////////////////////
