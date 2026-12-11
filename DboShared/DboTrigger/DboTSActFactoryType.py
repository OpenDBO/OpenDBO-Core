# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActFactoryType.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActFactoryType.cpp` (1349 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActFactoryType import *  # noqa: F403 (it is fine)


#
# Action 관련 객체를 Runtime 시에 생성하기 위한 action entity type class 들


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["iidx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iprob0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

    m_defPropertyList["iidx1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iprob1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

    m_defPropertyList["iidx2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iprob2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActQItem

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["stype0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["stype1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["stype2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActItem

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["sort"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["time"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tgid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActETimerS

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["tceid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["taeid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActETimerE

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["etype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["apptype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["eitype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["idx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cnt0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cnt1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cnt2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["nidx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rate0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["qtidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["otype0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["widx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tidx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["it0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dt0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["otype1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["widx1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tidx1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["it1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dt1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["otype2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["widx2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tidx2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["it2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dt2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["iidx2"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["ectype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["cd0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cd1"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["esctype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["scd0"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActSToCEvt

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ctype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["conv"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActNPCConv

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["title"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["area"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["goal"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["grade"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["gtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["stype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["sort"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["cont"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rwd"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["m0widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m0fx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m0fy"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m0fz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m0ttip"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["m1widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m1fx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m1fy"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m1fz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m1ttip"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["m2widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m2fx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m2fy"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m2fz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m2ttip"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    #new
    m_defPropertyList["m3widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m3fx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m3fy"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m3fz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m3ttip"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m4widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m4fx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m4fy"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m4fz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["m4ttip"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["m0pat"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m1pat"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m2pat"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m3pat"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["m4pat"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["scitem"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActRegQInfo

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["rng"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActDir

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["fname"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActOPCam

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["time"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTWaitTS

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ssmid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["val"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActInSSM

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["state"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTSState

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["px"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["py"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["pz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["dx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["dy"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["dz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActPortal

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
    m_defPropertyList["osh_sh"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["osh_uc"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActObjState

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ccnt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["rtime"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["eobjidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["etsid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActConcCheck

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ctype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["conv"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActObjConv

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActHint

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ttype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["id"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tblidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["stype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["stradius"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActSendSvrEvt

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["stage"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTMQStage

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["show"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["wtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tblidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActOpenWindow

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["bt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTMQTimeBonus

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["npcidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["msgtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["speechidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dsptime"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTelecast

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["self"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["stype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tblidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["x"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["y"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["z"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActDirIndicator

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["apply"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["time"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tblidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActOPObject

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ptype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tblidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActDrop

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActRmvCoupon

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["start"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["etype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tsshare"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["tblidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActEscort

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["itype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTMQInfoShow

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["start"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["uof"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["sid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActWorldPlayScript

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["prob"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_STRING
    m_defPropertyList["sbi"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["fbi"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActSWProbSF

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["tblidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActPCConv

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["ceid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActCustomEvt

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTelMudosa

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    pass  # TODO(snake): port the rest of this

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTelMinorMatch

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["nidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["hidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ridx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActPIDgn

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTLQ

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActDoSkill

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["flgs"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActTObjFriendly

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["et"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["uidt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["uisht"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["uibst"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["uisdt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oc"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ot"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["oqtidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["dt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActBroadMsg

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["tidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActMiniNarration

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["rtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["flags"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["0_midx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["1_nidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["2_widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["2_oidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["3_widx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["3_minx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["3_minz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["3_maxx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["3_maxz"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["4_qidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

    m_defPropertyList["etype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["ntidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActRegCTiming

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["rtype"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["gid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActExcCGroup

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["stid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["stcid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActSkipCont

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["sid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActObjWPS

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActDojo

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["taid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActOutMsg

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["sid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["taid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActWPSFD

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["dtidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["itidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["stidx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["icnt"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["taid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["zenny"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActMail

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["start"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["taid"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActAvatarDead

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0

#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_defPropertyList["type"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER
    m_defPropertyList["idx"].eType = CNtlTSScrFactoryType.sPROPERTY_TYPE.eDATA_TYPE_NUMBER

def CreateObj(self) -> "CNtlTSScrObject":
    return CDboTSActSkyDgn

def DeleteObj(self, pObj) -> None:
    if pObj:
        del pObj
        pObj = 0


#////////////////////////////////////////////////////////////////////////
