# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActDrop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActDrop.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_DROP_H_  (preprocessor? i barely know her)
_DBO_DROP_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActDrop(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_ePermissionType: "eQUEST_DROP_PERMISSION_TYPE" = None  # Permission type
    self.m_uiProbDropTblIdx: "int" = None  # Probability Drop table index

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_DROP

    def GetPermissionType(self) -> "eQUEST_DROP_PERMISSION_TYPE": ...
    def SetPermissionType(self, eType) -> None: ...

    def GetTableIndex(self) -> "int": ...
    def SetTableIndex(self, uiProbDropTblIdx) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetTableIndex(self) -> "int":
    return m_uiProbDropTblIdx

def GetPermissionType(self) -> "eQUEST_DROP_PERMISSION_TYPE":
    return m_ePermissionType


# #endif
