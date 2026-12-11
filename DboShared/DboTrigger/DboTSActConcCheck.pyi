# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActConcCheck.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActConcCheck.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONCCHECK_H_  (preprocessor? i barely know her)
_DBO_TSACTCONCCHECK_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActConcCheck(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)

    self.m_nConcurrencyCnt: "int" = None
    self.m_uiResetTime: "int" = None

    self.m_uiExcuteObjTblIdx: "int" = None  # 실행시킬 오브젝트 테이블 인덱스
    self.m_tExcuteTID: "NTL_TS_T_ID" = None  # 실행시킬 오브젝트 트리거 아이디

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_CONC_CHECK

    def GetConcurrencyCnt(self) -> "int": ...
    def SetConcurrencyCnt(self, nConcurrencyCnt) -> None: ...

    def GetResetTime(self) -> "int": ...
    def SetResetTime(self, uiResetTime) -> None: ...

    def GetExcuteObjTblIdx(self) -> "int": ...
    def SetExcuteObjTblIdx(self, uiExcuteObjTblIdx) -> None: ...

    def GetExcuteTID(self) -> "NTL_TS_T_ID": ...
    def SetExcuteTID(self, tExcuteTID) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetConcurrencyCnt(self) -> "int":
    return m_nConcurrencyCnt


def GetResetTime(self) -> "int":
    return m_uiResetTime


def GetExcuteObjTblIdx(self) -> "int":
    return m_uiExcuteObjTblIdx


def GetExcuteTID(self) -> "NTL_TS_T_ID":
    return m_tExcuteTID


# #endif
