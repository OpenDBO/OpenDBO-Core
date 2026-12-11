# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSScoutUse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSScoutUse.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSSCOUTUSE_H_  (preprocessor? i barely know her)
_DBO_TSSCOUTUSE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSScoutUse(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiItemIdx: "int" = None
    self.m_eTargetType: "eEVENT_SCOUTER_TARGET_TYPE" = None
    self.m_uiTargetIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_SCOUT_USE

    def GetItemIdx(self) -> "int": ...
    def SetItemIdx(self, uiItemIdx) -> None: ...

    def GetTargetType(self) -> "eEVENT_SCOUTER_TARGET_TYPE": ...
    def SetTargetType(self, eTargetType) -> None: ...

    def GetTargetIdx(self) -> "int": ...
    def SetTargetIdx(self, uiTargetIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetItemIdx(self) -> "int":
    return m_uiItemIdx


def GetTargetType(self) -> "eEVENT_SCOUTER_TARGET_TYPE":
    return m_eTargetType

def GetTargetIdx(self) -> "int":
    return m_uiTargetIdx


# #endif
