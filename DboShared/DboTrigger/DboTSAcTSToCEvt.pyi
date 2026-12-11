# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSAcTSToCEvt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSAcTSToCEvt.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTSTOCEVT_H_  (preprocessor? i barely know her)
_DBO_TSACTSTOCEVT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Server to client event action
# Purpose: Client quest, server quest
# Description: the server periodically and they bring a message for the eSTOC_EVT_TYPE
# Client is prepared to output the information to the display


class CDboTSActSToCEvt(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eEvtType: "eSTOC_EVT_TYPE" = None
    self.m_bApplyTypeWorld: "bool" = None
    self.m_eEvtDataType: "eSTOC_EVT_DATA_TYPE" = None
    self.m_uEvtData: "uSTOC_EVT_DATA" = None
    self.m_eEvtCondDataType: "eSTOC_EVT_COND_DATA_TYPE" = None
    self.m_uEvtCondData: "uSTOC_EVT_COND_DATA" = None
    self.m_uiEvtSubCondDataType: "int" = None
    self.m_sEvtSubCondData: "sSTOC_EVT_SUB_COND_DATA" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_STOCEVT

    def GetEvtType(self) -> "eSTOC_EVT_TYPE": ...
    def SetEvtType(self, eEvtType) -> None: ...

    def IsApplyTypeWorld(self) -> "bool": ...
    def SetApplyTypeWorld(self, bApplyTypeWorld) -> None: ...

    def GetEvtDataType(self) -> "eSTOC_EVT_DATA_TYPE": ...
    def SetEvtDataType(self, eEvtDataType) -> None: ...

    def GetEvtData(self) -> "uSTOC_EVT_DATA": ...
    def SetEvtData(self, uEvtData) -> None: ...

    def GetEvtCondDataType(self) -> "eSTOC_EVT_COND_DATA_TYPE": ...
    def SetEvtCondDataType(self, eEvtCondDataType) -> None: ...

    def GetEvtCondData(self) -> "uSTOC_EVT_COND_DATA": ...
    def SetEvtCondData(self, uEvtCondData) -> None: ...

    def GetEvtSubCondDataType(self) -> "int": ...
    def SetEvtSubCondDataType(self, uiEvtSubCondDataType) -> None: ...

    def GetEvtSubCondData(self) -> "sSTOC_EVT_SUB_COND_DATA": ...
    def SetEvtSubCondData(self, sEvtSubCondData) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetEvtType(self) -> "eSTOC_EVT_TYPE":
    return m_eEvtType

def IsApplyTypeWorld(self) -> "bool":
    return m_bApplyTypeWorld

def GetEvtDataType(self) -> "eSTOC_EVT_DATA_TYPE":
    return m_eEvtDataType

def GetEvtData(self) -> "uSTOC_EVT_DATA":
    return m_uEvtData

def GetEvtCondDataType(self) -> "eSTOC_EVT_COND_DATA_TYPE":
    return m_eEvtCondDataType

def GetEvtCondData(self) -> "uSTOC_EVT_COND_DATA":
    return m_uEvtCondData

def GetEvtSubCondDataType(self) -> "int":
    return m_uiEvtSubCondDataType

def GetEvtSubCondData(self) -> "sSTOC_EVT_SUB_COND_DATA":
    return m_sEvtSubCondData


# #endif
