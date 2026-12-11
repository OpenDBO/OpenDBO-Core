# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSItemUse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSItemUse.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSITEMUSE_H_  (preprocessor? i barely know her)
_DBO_TSITEMUSE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSItemUse(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiItemIdx: "int" = None
    self.m_eItemTargetType: "eEVENT_ITEM_TARGET_TYPE" = None
    self.m_uiItemTargetIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_ITEM_USE

    def GetItemIdx(self) -> "int": ...
    def SetItemIdx(self, uiItemIdx) -> None: ...

    def GetItemTargetType(self) -> "eEVENT_ITEM_TARGET_TYPE": ...
    def SetItemTargetType(self, eItemTargetType) -> None: ...

    def GetItemTargetIdx(self) -> "int": ...
    def SetItemTargetIdx(self, uiItemTargetIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetItemIdx(self) -> "int":
    return m_uiItemIdx

def GetItemTargetType(self) -> "eEVENT_ITEM_TARGET_TYPE":
    return m_eItemTargetType

def GetItemTargetIdx(self) -> "int":
    return m_uiItemTargetIdx


# #endif
