# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckQItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckQItem.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKQITEM_H_  (preprocessor? i barely know her)
_DBO_TSCHECKQITEM_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check quest item condition
# 용도 : Client quest, client trigger, server quest, server trigger pc


class CDboTSCheckQItem(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eCheckType: "eQUEST_ITEM_CHECK_TYPE" = None
    self.m_uiItemIdx: "int" = None
    self.m_nItemCnt: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_QITEM

    def GetCheckType(self) -> "eQUEST_ITEM_CHECK_TYPE": ...
    def SetCheckType(self, eCheckType) -> None: ...

    def GetItemIdx(self) -> "int": ...
    def SetItemIdx(self, uiItemIdx) -> None: ...

    def GetItemCnt(self) -> "int": ...
    def SetItemCnt(self, nItemCnt) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetCheckType(self) -> "eQUEST_ITEM_CHECK_TYPE":
    return m_eCheckType

def GetItemIdx(self) -> "int":
    return m_uiItemIdx

def GetItemCnt(self) -> "int":
    return m_nItemCnt


# #endif
