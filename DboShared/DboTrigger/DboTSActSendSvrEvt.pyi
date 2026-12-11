# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActSendSvrEvt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActSendSvrEvt.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTSENDSVREVT_H_  (preprocessor? i barely know her)
_DBO_TSACTSENDSVREVT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActSendSvrEvt(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiType: "int" = None  # eTRIGGER_SERVER_EVENT_TYPE
    self.m_byTriggerType: "char" = None  # TS_TYPE_QUEST_CS, TS_TYPE_PC_TRIGGER_CS, TS_TYPE_OBJECT_TRIGGER_S, TS_TYPE_INVALID
    self.m_uiEvtID: "int" = None
    self.m_uiTblIdx: "int" = None  # eTRIGGER_SERVER_EVENT_TYPE의 종류에 따른 인덱스
    self.m_uiEvtSendType: "int" = None  # eTS_EVENT_SEND_TYPE
    self.m_fEvtSendType_Radius: "float" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_SEND_SVR_EVT

    def GetSvrEvtType(self) -> "int": ...
    def SetSvrEvtType(self, uiType) -> None: ...

    def GetSvrEvtTriggerType(self) -> "char": ...
    def SetSvrEvtTriggerType(self, byTriggerType) -> None: ...

    def GetSvrEvtID(self) -> "int": ...
    def SetSvrEvtID(self, uiEvtID) -> None: ...

    def GetTblIdx(self) -> "int": ...
    def SetTblIdx(self, uiTblIdx) -> None: ...

    def GetEvtSendType(self) -> "int": ...
    def SetEvtSendType(self, uiEvtSendType) -> None: ...

    def GetEvtSendType_Radius(self) -> "float": ...
    def SetEvtSendType_Radius(self, fRadius) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetSvrEvtType(self) -> "int":
    return m_uiType

def GetSvrEvtTriggerType(self) -> "char":
    return m_byTriggerType


def GetSvrEvtID(self) -> "int":
    return m_uiEvtID


def GetTblIdx(self) -> "int":
    return m_uiTblIdx

def GetEvtSendType(self) -> "int":
    return m_uiEvtSendType

def GetEvtSendType_Radius(self) -> "float":
    return m_fEvtSendType_Radius


# #endif
