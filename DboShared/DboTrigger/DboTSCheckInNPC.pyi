# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckInNPC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckInNPC.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKINNPC_H_  (preprocessor? i barely know her)
_DBO_TSCHECKINNPC_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check in NPC


class CDboTSCheckInNPC(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiNPCIdx: "int" = None
    self.m_nRadius: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_IN_NPC

    def GetNPCIndex(self) -> "int": ...
    def SetNPCIndex(self, uiNPCIdx) -> None: ...

    def GetRadius(self) -> "int": ...
    def SetRadius(self, nRadius) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetNPCIndex(self) -> "int":
    return m_uiNPCIdx

def GetRadius(self) -> "int":
    return m_nRadius


# #endif
