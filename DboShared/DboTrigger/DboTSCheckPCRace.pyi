# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckPCRace.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckPCRace.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKPCRACE_H  (preprocessor? i barely know her)
_DBO_TSCHECKPCRACE_H = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check pc race condition
# 용도 : Client quest, client trigger, server quest, server trigger pc


class CDboTSCheckPCRace(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiRaceFlags: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_PCRACE

    def GetRaceFlags(self) -> "int": ...
    def SetRaceFlags(self, uiRaceFlags) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetRaceFlags(self) -> "int":
    return m_uiRaceFlags


# #endif
