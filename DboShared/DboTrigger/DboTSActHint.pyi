# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActHint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActHint.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTHINT_H_  (preprocessor? i barely know her)
_DBO_TSACTHINT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActHint(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiHintType: "int" = None
    self.m_uiTableIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_HINT

    def GetHintType(self) -> "int": ...
    def SetHintType(self, uiHintType) -> None: ...

    def GetTableIndex(self) -> "int": ...
    def SetTableIndex(self, uiTblIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetHintType(self) -> "int":
    return m_uiHintType

def GetTableIndex(self) -> "int":
    return m_uiTableIdx


# #endif
