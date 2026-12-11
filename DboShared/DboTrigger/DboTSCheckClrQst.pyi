# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckClrQst.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckClrQst.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKCLRQST_H_  (preprocessor? i barely know her)
_DBO_TSCHECKCLRQST_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check cleared quest condition
# Purpose : Client quest, client trigger, server quest, server trigger pc
# Description: Inspect prior to completion, the Quest


class CDboTSCheckClrQst(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # public:  (we are all consenting adults here)

    listdef_NextQidList = list


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_vecAndIdList: "list" = None
    self.m_vecOrIdList: "list" = None

    self.m_tFlink: "BOOL" = None  #NEW
    self.m_tNOT: "BOOL" = None  #NEW
    self.m_defNextQidLink: "listdef_NextQidList" = None
    self.m_itNextQidLink: "listdef_NextQidList.iterator" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_CLRQST

    #
    def GetAndIdList(self) -> "list": ...
    def SetAndIdList(self, strIDList) -> "bool": ...
    def ClearAndIdList(self) -> None: ...

    #
    def GetOrIdList(self) -> "list": ...
    def SetOrIdList(self, strIDList) -> "bool": ...
    def ClearOrIdList(self) -> None: ...


    #new unknown
    def GetFlink(self) -> "int": ...
    def SetFlink(self, tFlink) -> None: ...
    def GetNOT(self) -> "int": ...
    def SetNOT(self, tNOT) -> None: ...

    def GetNumOfNextQidLink(self) -> "int": ...
    def BeginNextQidLink(self) -> "NTL_TS_T_ID": ...
    def NextNextQidLink(self) -> "NTL_TS_T_ID": ...
    def AttachNextQidLink(self, tId) -> "bool": ...
    def DetachNextQidLink(self, tId) -> None: ...
    def ParsingNextQidLink(self, strContents) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetAndIdList(self) -> "list":
    return m_vecAndIdList

def GetOrIdList(self) -> "list":
    return m_vecOrIdList

def GetFlink(self) -> "int":
    return m_tFlink

def GetNOT(self) -> "int":
    return m_tNOT

def GetNumOfNextQidLink(self) -> "int":
    return m_defNextQidLink.size()


# #endif
