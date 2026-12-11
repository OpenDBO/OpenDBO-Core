# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContFactoryType.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContFactoryType.cpp` (344 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContFactoryType import *  # noqa: F403 (it is fine)


#
# Container 관련 객체를 Runtime 시에 생성하기 위한 container type class 들


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["yeslnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["nolnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rm"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContGCond

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["stdiag"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContStart

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["nextlnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["elnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContGAct

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["nextlnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["canclnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["elnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["rwdtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ltime"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["desc"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["usetbl"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rwdtbl"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    #new
    m_defPropertyList["rwdzeny"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rwdexp"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    i = 0

    # 기본 보상
    for i in range(0, 4):
        sprintf_s( g_NtlTSString, "dtype%d", i )
        m_defPropertyList[g_NtlTSString].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

        sprintf_s( g_NtlTSString, "didx%d", i )
        m_defPropertyList[g_NtlTSString].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

        sprintf_s( g_NtlTSString, "dval%d", i )
        m_defPropertyList[g_NtlTSString].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    # 선택 보상
    for i in range(0, 4):
        sprintf_s( g_NtlTSString, "stype%d", i )
        m_defPropertyList[g_NtlTSString].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

        sprintf_s( g_NtlTSString, "sidx%d", i )
        m_defPropertyList[g_NtlTSString].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

        sprintf_s( g_NtlTSString, "sval%d", i )
        m_defPropertyList[g_NtlTSString].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContReward

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContEnd

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ust"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["uspt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["desc"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    strId = "nid"
    strDesc = "ndesc"

    str strConcId, strConcDesc

    for i in range(0, CDboTSContUsrSel.MAX_NEXT_LINK_COUNT):
        sprintf_s( g_NtlTSString, "%d", i )

        strConcId = strId + g_NtlTSString
        strConcDesc = strDesc + g_NtlTSString

        m_defPropertyList[strConcId].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
        m_defPropertyList[strConcDesc].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["cancellnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["lilnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContUsrSel

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["pt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ot"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oi"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["os"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dg"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["gt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["mlt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oklnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cancellnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["lilnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContNarration

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ds"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["title"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["area"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["goal"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["grade"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["gtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["sort"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cont"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rwd"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oklnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cancellnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContProposal

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    strContID = "cid"
    strBranchID = "bid"

    str strCId, strBId

    for i in range(0, CDboTSContSwitch.MAX_NEXT_LINK_COUNT):
        sprintf_s( g_NtlTSString, "%d", i )

        strCId = strContID + g_NtlTSString
        strBId = strBranchID + g_NtlTSString

        m_defPropertyList[strCId].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
        m_defPropertyList[strBId].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContSwitch

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oklnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cancellnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["lilnk"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSContUnifiedNarration

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////
