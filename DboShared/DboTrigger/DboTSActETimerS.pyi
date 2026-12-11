# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActETimerS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActETimerS.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTETIMERS_H_  (preprocessor? i barely know her)
_DBO_TSACTETIMERS_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Except timer action start
# Description: The server is present for periodic checks on the exception
# Exceptions timer


class CDboTSActETimerS(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eExceptTimerSort: "eEXCEPT_TIMER_SORT" = None

    # 대기 시간
    self.m_uiTime: "int" = None

    # 실행할 Except group id
    self.m_tgId: "NTL_TS_TG_ID" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_EXCEPT_TIMER_S

    def GetTimerSort(self) -> "eEXCEPT_TIMER_SORT": ...
    def SetTimerSort(self, eExceptTimerSort) -> None: ...

    def GetTimerId(self) -> "char": ...
    def SetTimerId(self, byTimerId) -> None: ...

    def GetTime(self) -> "int": ...
    def SetTime(self, uiTime) -> None: ...

    def GetTGId(self) -> "NTL_TS_TG_ID": ...
    def SetTGId(self, tgId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetTimerSort(self) -> "eEXCEPT_TIMER_SORT":
    return m_eExceptTimerSort

def GetTime(self) -> "int":
    return m_uiTime

def GetTGId(self) -> "NTL_TS_TG_ID":
    return m_tgId


# #endif
