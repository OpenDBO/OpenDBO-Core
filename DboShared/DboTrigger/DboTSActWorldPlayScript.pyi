# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActWorldPlayScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActWorldPlayScript.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_WORLDPLAYSCRIPT_H_  (preprocessor? i barely know her)
_DBO_WORLDPLAYSCRIPT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActWorldPlayScript(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bStart: "bool" = None  # Startup / Shutdown
    self.m_bUserOutFailed: "bool" = None  # At the end of the game Failed user process
    self.m_uiScriptID: "int" = None  # World play script ID


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_WORLDPLAYSCRIPT

    def IsStart(self) -> "bool": ...
    def SetStart(self, bStart) -> None: ...

    def IsUserOutFailed(self) -> "bool": ...
    def SetUserOutFailed(self, bUserOutFailed) -> None: ...

    def GetScriptID(self) -> "int": ...
    def SetScriptID(self, uiScriptID) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def IsStart(self) -> "bool":
    return m_bStart

def IsUserOutFailed(self) -> "bool":
    return m_bUserOutFailed

def GetScriptID(self) -> "int":
    return m_uiScriptID


# #endif
