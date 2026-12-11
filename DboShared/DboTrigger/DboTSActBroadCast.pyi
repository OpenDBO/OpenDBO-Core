# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActBroadCast.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActBroadCast.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_BROADCAST_H_  (preprocessor? i barely know her)
_DBO_BROADCAST_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActBroadCast(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiNPCTblIdx: "int" = None
    self.m_byMessageType: "char" = None
    self.m_uiSpeechTblIdx: "int" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_BROADCAST

    def GetNPCTableIndex(self) -> "int": ...
    def SetNPCTableIndex(self, uiNPCTblIdx) -> None: ...

    def GetMessageType(self) -> "char": ...
    def SetMessageType(self, byMessageType) -> None: ...

    def GetSpeechTableIndex(self) -> "int": ...
    def SetSpeechTableIndex(self, uiSpeechTblIdx) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetNPCTableIndex(self) -> "int":
    return m_uiNPCTblIdx


def SetNPCTableIndex(self, uiNPCTblIdx) -> None:
    m_uiNPCTblIdx = uiNPCTblIdx


def GetMessageType(self) -> "char":
    return m_byMessageType


def SetMessageType(self, byMessageType) -> None:
    m_byMessageType = byMessageType


def GetSpeechTableIndex(self) -> "int":
    return m_uiSpeechTblIdx


def SetSpeechTableIndex(self, uiSpeechTblIdx) -> None:
    m_uiSpeechTblIdx = uiSpeechTblIdx


# #endif
