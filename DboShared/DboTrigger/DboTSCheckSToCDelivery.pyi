# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckSToCDelivery.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckSToCDelivery.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKSTOCDELIVERY_H_  (preprocessor? i barely know her)
_DBO_TSCHECKSTOCDELIVERY_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check SToC delivery condition


class CDboTSCheckSToCDelivery(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum4438(IntEnum):
        MAX_CHECK_STOC_DELIVERTY_ITEM = 3

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiItemIdx = [None] * MAX_CHECK_STOC_DELIVERTY_ITEM  # was int[MAX_CHECK_STOC_DELIVERTY_ITEM]
    self.m_nItemCnt = [None] * MAX_CHECK_STOC_DELIVERTY_ITEM  # was int[MAX_CHECK_STOC_DELIVERTY_ITEM]

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_STOC_DELIVERTY

    def GetItemIdx(self, nIdx) -> "int": ...
    def SetItemIdx(self, nIdx, uiItemIdx) -> None: ...

    def GetItemCnt(self, nIdx) -> "int": ...
    def GetItemCntFromItemIdx(self, uiItemIdx) -> "int": ...
    def SetItemCnt(self, nIdx, nItemCnt) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetItemIdx(self, nIdx) -> "int":
    if nIdx < 0 or nIdx >= MAX_CHECK_STOC_DELIVERTY_ITEM:
        return 0xffffffff

    return m_uiItemIdx[nIdx]


def GetItemCnt(self, nIdx) -> "int":
    if nIdx < 0 or nIdx >= MAX_CHECK_STOC_DELIVERTY_ITEM:
        return 0xffffffff

    return m_nItemCnt[nIdx]


def GetItemCntFromItemIdx(self, uiItemIdx) -> "int":
    for i in range(0, MAX_CHECK_STOC_DELIVERTY_ITEM):
        if m_uiItemIdx[i] == uiItemIdx:
            return m_nItemCnt[i]

    return -1


# #endif
