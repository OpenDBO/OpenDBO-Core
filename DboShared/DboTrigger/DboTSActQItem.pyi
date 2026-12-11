# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActQItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActQItem.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTQITEM_H_  (preprocessor? i barely know her)
_DBO_TSACTQITEM_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Quest item action
# Purpose: Server quest, server trigger pc
# Description: Create and delete Quest item


@dataclass  # was a struct
class stTS_QITEM_INFO:
    self.uiQItemIdx: "int" = None  # The index of create and delete quest items
    self.nQItemCnt: "int" = None  # The number of create and delete quest items
    self.fProbability: "float" = None  # Generation probabilities


class CDboTSActQItem(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    class AnonymousEnum4242(IntEnum):
        eMAX_TS_QITEM_COUNT = 3

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eQItemType: "eQITEM_TYPE" = None
    self.m_stQItemInfo = [None] * eMAX_TS_QITEM_COUNT  # was stTS_QITEM_INFO[eMAX_TS_QITEM_COUNT]

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_QITEM

    def GetQItemType(self) -> "eQITEM_TYPE": ...
    def SetQItemType(self, eQItemType) -> None: ...

    def GetQItemInfo(self, nIdx) -> "stTS_QITEM_INFO": ...
    def SetQItemInfo(self, nIdx, stQItemInfo) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # A function for loading and input from the script data of a component object
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetQItemType(self) -> "eQITEM_TYPE":
    return m_eQItemType

def GetQItemInfo(self, nIdx) -> "stTS_QITEM_INFO":
    return m_stQItemInfo[nIdx]


# #endif
