# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckBudokaiState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckBudokaiState.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKBUDOKAISTATE_H_  (preprocessor? i barely know her)
_DBO_TSCHECKBUDOKAISTATE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check Budokai state condition


class CDboTSCheckBudokaiState(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiState: "int" = None

    self.m_eMode: "eTS_BUDOKAI_MODE" = None
    self.m_eState: "eTS_BUDOKAI_STATE" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_BUDOKAI_STATE

    def GetMode(self) -> "eTS_BUDOKAI_MODE": ...
    def SetMode(self, eMode) -> None: ...

    def GetState(self) -> "eTS_BUDOKAI_STATE": ...
    def SetState(self, eState) -> None: ...

    def IsConditionYes(self, eBUDOKAI_STATE) -> "bool": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetMode(self) -> "eTS_BUDOKAI_MODE":
    return m_eMode


def GetState(self) -> "eTS_BUDOKAI_STATE":
    return m_eState


# #endif
