# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActSkipCont.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActSkipCont.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_SKIP_CONT_H_  (preprocessor? i barely know her)
_DBO_SKIP_CONT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActSkipCont(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tSkipQuestID: "NTL_TS_T_ID" = None
    self.m_tcSkipContID: "NTL_TS_TC_ID" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_SKIP_CONT

    def GetSkipQuestID(self) -> "NTL_TS_T_ID": ...
    def SetSkipQuestID(self, tQuestID) -> None: ...

    def GetSkipContID(self) -> "NTL_TS_TC_ID": ...
    def SetSkipContID(self, tcContID) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetSkipQuestID(self) -> "NTL_TS_T_ID":
    return m_tSkipQuestID


def GetSkipContID(self) -> "NTL_TS_TC_ID":
    return m_tcSkipContID


# #endif
