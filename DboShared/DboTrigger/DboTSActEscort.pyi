# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActEscort.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActEscort.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTESCORT_H_  (preprocessor? i barely know her)
_DBO_TSACTESCORT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActEscort(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bStart: "bool" = None
    self.m_eEscortType: "eESCORT_TYPE" = None
    self.m_bTSShare: "bool" = None
    self.m_uiNPCTblIdx: "int" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_ESCORT

    def IsEscortStart(self) -> "bool": ...
    def SetEscortStart(self, bStart) -> None: ...

    def GetEscortType(self) -> "eESCORT_TYPE": ...
    def SetEscortType(self, eEscortType) -> None: ...

    def IsTSShare(self) -> "bool": ...
    def SetTSShare(self, bTSShare) -> None: ...

    def GetNPCTableIndex(self) -> "int": ...
    def SetNPCTableIndex(self, uiNPCTblIdx) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def IsEscortStart(self) -> "bool":
    return m_bStart


def SetEscortStart(self, bStart) -> None:
    m_bStart = bStart


def GetEscortType(self) -> "eESCORT_TYPE":
    return m_eEscortType


def SetEscortType(self, eEscortType) -> None:
    m_eEscortType = eEscortType


def IsTSShare(self) -> "bool":
    return m_bTSShare


def SetTSShare(self, bTSShare) -> None:
    m_bTSShare = bTSShare


def GetNPCTableIndex(self) -> "int":
    return m_uiNPCTblIdx


def SetNPCTableIndex(self, uiNPCTblIdx) -> None:
    m_uiNPCTblIdx = uiNPCTblIdx


# #endif
