# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActETimerE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActETimerE.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTETIMERE_H_  (preprocessor? i barely know her)
_DBO_TSACTETIMERE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Except timer action end
# Description: The server is present for periodic checks on the exception
# Exceptions timer


class CDboTSActETimerE(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tcId: "NTL_TS_TC_ID" = None
    self.m_taId: "NTL_TS_TA_ID" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_EXCEPT_TIMER_E

    def GetTCId(self) -> "NTL_TS_TC_ID": ...
    def SetTCId(self, tcId) -> None: ...

    def GetTAId(self) -> "NTL_TS_TA_ID": ...
    def SetTAId(self, taId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetTCId(self) -> "NTL_TS_TC_ID":
    return m_tcId

def GetTAId(self) -> "NTL_TS_TA_ID":
    return m_taId


# #endif
