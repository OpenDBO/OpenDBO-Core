# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCondFactoryType.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCondFactoryType.cpp` (611 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCondFactoryType import *  # noqa: F403 (it is fine)


#
# Condition 관련 객체를 Runtime 시에 생성하기 위한 condition entity type class 들


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["minlvl"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["maxlvl"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckLvl

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["clsflg"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckPCCls

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["raceflg"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckPCRace

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ct"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckQItem

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["and"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["or"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

    m_defPropertyList["flink"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["not"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["flinknextqid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckClrQst

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["iidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckItem

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["itype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckSToCEvt

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["op"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ssmid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["var"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckSSM

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["iidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckWItem

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["tid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckObjItem

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rad"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckInNPC

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["mstate"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["osh"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckObjState

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckInWorld

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckOPObject

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckHasCoupon

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["idxlist"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckNPCDead

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["dist"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["idxlist"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckDistWithNPC

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["iidx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckSToCDelivery

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["objidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckAttachObj

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["not"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["qid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckProgQuest

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["minrt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["maxrt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckReputation

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["md"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["st"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckBudokaiState

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["qid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckCustomEvent

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckAvatarDead

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["fx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["fz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["fr"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSCheckOutRGN

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////
