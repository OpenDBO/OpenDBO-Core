# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActOPObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActOPObject.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTOPOBJECT_H_  (preprocessor? i barely know her)
_DBO_TSACTOPOBJECT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActOPObject(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bApply: "bool" = None  # True 적용, False 해제
    self.m_uiOperateTime: "int" = None  # 밀리 세컨드
    self.m_uiDirectionTblIdx: "int" = None  # 디렉션 테이블 인덱스

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_OPERATEOBJECT

    def IsApply(self) -> "bool": ...
    def SetApply(self, bApply) -> None: ...

    def GetOperateTime(self) -> "int": ...
    def SetOperateTime(self, uiOperateTime) -> None: ...

    def GetDirectionTableIndex(self) -> "int": ...
    def SetDirectionTableIndex(self, uiDirTblIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def IsApply(self) -> "bool":
    return m_bApply

def GetOperateTime(self) -> "int":
    return m_uiOperateTime

def GetDirectionTableIndex(self) -> "int":
    return m_uiDirectionTblIdx


# #endif
