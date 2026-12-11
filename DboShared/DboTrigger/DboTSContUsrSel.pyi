# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContUsrSel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContUsrSel.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONTUSRSEL_H_  (preprocessor? i barely know her)
_DBO_TSACTCONTUSRSEL_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# User selection container


class CDboTSContUsrSel(CNtlTSCont):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum9056(IntEnum):
        MAX_NEXT_LINK_COUNT = 10
    mapdef_NEXT_LINK = dict
    mapdef_NEXT_LINK_CIT = dict.const_iterator

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eUSType: "eUSER_SEL_TYPE" = None
    self.m_eUSProgState: "eUSER_SEL_PROGRESS_STATE" = None  # eUSER_SEL_TYPE_NARRATION 인 경우만 유효함
    self.m_eTargetType: "eUSER_SEL_TARGET_TYPE" = None  # eUSER_SEL_TYPE_GENERAL 인 경우만 유효함
    self.m_uiTargetTblIdx: "int" = None  # eUSER_SEL_TYPE_GENERAL 인 경우만 유효함
    self.m_uiDesc: "int" = None  # eUSER_SEL_TYPE_NARRATION / eUSER_SEL_TYPE_GENERAL 인 경우 유효함
    self.m_defNextLink: "mapdef_NEXT_LINK" = None
    self.m_tcCancelLink: "NTL_TS_TC_ID" = None
    self.m_tcLogInLink: "NTL_TS_TC_ID" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_CONT_TYPE_ID_CONT_USERSEL

    def GetUserSelType(self) -> "eUSER_SEL_TYPE": ...
    def SetUserSelType(self, eUSType) -> None: ...

    def GetUserSelProgState(self) -> "eUSER_SEL_PROGRESS_STATE": ...
    def SetUserSelProgState(self, eUSProgState) -> None: ...

    def GetTargetType(self) -> "eUSER_SEL_TARGET_TYPE": ...
    def SetTargetType(self, eTargetType) -> None: ...

    def GetTargetTblIdx(self) -> "int": ...
    def SetTargetTblIdx(self, uiTblIdx) -> None: ...

    def GetDesc(self) -> "int": ...
    def SetDesc(self, uiDesc) -> None: ...

    def IsNextLink(self, tcId) -> "bool": ...

    def GetNextLink(self, tcId) -> "int": ...

    def GetNextLinkBegin(self) -> "mapdef_NEXT_LINK_CIT": ...
    def GetNextLinkEnd(self) -> "mapdef_NEXT_LINK_CIT": ...

    def AttachNextLink(self, tcId, uiName) -> "bool": ...
    def DetachNextLink(self, tcId) -> None: ...

    def GetCancelLink(self) -> "NTL_TS_TC_ID": ...
    def SetCancelLink(self, tcId) -> None: ...

    def GetLogInLink(self) -> "NTL_TS_TC_ID": ...
    def SetLogInLink(self, tcId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetUserSelType(self) -> "eUSER_SEL_TYPE":
    return m_eUSType

def GetUserSelProgState(self) -> "eUSER_SEL_PROGRESS_STATE":
    return m_eUSProgState

def GetTargetType(self) -> "eUSER_SEL_TARGET_TYPE":
    return m_eTargetType

def GetTargetTblIdx(self) -> "int":
    return m_uiTargetTblIdx

def GetDesc(self) -> "int":
    return m_uiDesc

def GetCancelLink(self) -> "NTL_TS_TC_ID":
    return m_tcCancelLink

def GetLogInLink(self) -> "NTL_TS_TC_ID":
    return m_tcLogInLink


# #endif
