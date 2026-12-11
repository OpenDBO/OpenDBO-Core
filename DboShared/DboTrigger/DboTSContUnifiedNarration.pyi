# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContUnifiedNarration.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContUnifiedNarration.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONTUNIFIEDNARRATION_H_  (preprocessor? i barely know her)
_DBO_TSACTCONTUNIFIEDNARRATION_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Unified narration container


class CDboTSContUnifiedNarration(CNtlTSCont):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiNarrationTblIdx: "int" = None

    self.m_tcOkLink: "NTL_TS_TC_ID" = None
    self.m_tcCancelLink: "NTL_TS_TC_ID" = None
    self.m_tcLogInLink: "NTL_TS_TC_ID" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION

    def GetNarrationTblIdx(self) -> "int": ...
    def SetNarrationTblIdx(self, uiNarrationTblIdx) -> None: ...

    def GetOkLink(self) -> "NTL_TS_TC_ID": ...
    def SetOkLink(self, tcId) -> None: ...

    def GetCancelLink(self) -> "NTL_TS_TC_ID": ...
    def SetCancelLink(self, tcId) -> None: ...

    def GetLogInLink(self) -> "NTL_TS_TC_ID": ...
    def SetLogInLink(self, tcId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetNarrationTblIdx(self) -> "int":
    return m_uiNarrationTblIdx

def GetOkLink(self) -> "NTL_TS_TC_ID":
    return m_tcOkLink

def GetCancelLink(self) -> "NTL_TS_TC_ID":
    return m_tcCancelLink

def GetLogInLink(self) -> "NTL_TS_TC_ID":
    return m_tcLogInLink


# #endif
