# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckItem.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKITEM_H_  (preprocessor? i barely know her)
_DBO_TSCHECKITEM_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check item condition
# 용도 : Client quest, client trigger, server quest, server trigger pc
# 설명 : 아이템을 가지고 있는지 검사한다


class CDboTSCheckItem(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiItemIdx: "int" = None
    self.m_nItemCnt: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_ITEM

    def GetItemIdx(self) -> "int": ...
    def SetItemIdx(self, uiItemIdx) -> None: ...

    def GetItemCnt(self) -> "int": ...
    def SetItemCnt(self, nItemCnt) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetItemIdx(self) -> "int":
    return m_uiItemIdx

def GetItemCnt(self) -> "int":
    return m_nItemCnt


# #endif
