# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEntityFactoryType.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEntityFactoryType.cpp` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSEntityFactoryType import *  # noqa: F403 (it is fine)


#
# Entity 를 Runtime 시에 생성하기 위한 entity type class 들


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CNtlTSEntity

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CNtlTSEvent

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CNtlTSCond

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["taid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CNtlTSAction

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["cid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["prelnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CNtlTSCont

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["gid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CNtlTSGroup

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["tid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rq"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["sq"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["sm"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["title"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["qc"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER  #new

def CreateObj(self) -> "CNtlTSScrObject":
    return CNtlTSTrigger

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////
