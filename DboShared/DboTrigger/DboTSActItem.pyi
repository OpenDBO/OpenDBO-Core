# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActItem.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTITEM_H_  (preprocessor? i barely know her)
_DBO_TSACTITEM_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Item action
# 용도 : Server quest, server trigger pc
# 설명 : 일반 아이템을 생성 및 삭제 한다


@dataclass  # was a struct
class stTS_ITEM_INFO:
    self.eItemSlotType: "eTSITEM_SLOT_TYPE" = None  # 아이템이 들어갈 위치
    self.uiItemIdx: "int" = None  # 생성 및 삭제할 아이템의 인덱스


class CDboTSActItem(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum4891(IntEnum):
        eMAX_TS_ITEM_COUNT = 3

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eItemType: "eTSITEM_TYPE" = None
    self.m_stItemInfo = [None] * eMAX_TS_ITEM_COUNT  # was stTS_ITEM_INFO[eMAX_TS_ITEM_COUNT]

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_ITEM

    def GetItemType(self) -> "eTSITEM_TYPE": ...
    def SetItemType(self, eItemType) -> None: ...

    def GetItemInfo(self, nIdx) -> "stTS_ITEM_INFO": ...
    def SetItemInfo(self, nIdx, stItemInfo) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetItemType(self) -> "eTSITEM_TYPE":
    return m_eItemType

def GetItemInfo(self, nIdx) -> "stTS_ITEM_INFO":
    return m_stItemInfo[nIdx]


# #endif
