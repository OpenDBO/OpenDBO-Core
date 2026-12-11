# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActRegQInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActRegQInfo.h` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTREGQINFO_H_  (preprocessor? i barely know her)
_DBO_TSACTREGQINFO_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Register quest information action
# 용도 : Client quest
# 설명 : 퀘스트 정보를 출력하기 위한 로직을 구현해야 됨


class CDboTSActRegQInfo(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)

    @dataclass  # was a struct
    class SQUEST_MARK_INFO:
        self.uiWorldTblIdx: "int" = None
        float fX, fY, fZ
        self.uiTooltipIdx: "int" = None

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiTitle: "int" = None
    self.m_uiArea: "int" = None
    self.m_uiGoal: "int" = None
    self.m_uiGrade: "int" = None
    self.m_eGradeType: "eGRADE_TYPE" = None
    self.m_eSort: "eQUEST_SORT_TYPE" = None
    self.m_uiSort: "int" = None
    self.m_uiContents: "int" = None
    self.m_tcReward: "NTL_TS_TC_ID" = None

    self.m_sQuestMarkInfo = [None] * 5  # was SQUEST_MARK_INFO[5]

    #new
    self.m_uim0pat: "int" = None
    self.m_uim1pat: "int" = None
    self.m_uim2pat: "int" = None
    self.m_uim3pat: "int" = None
    self.m_uim4pat: "int" = None
    self.m_uiscitem: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_REGQINFO

    def GetTitle(self) -> "int": ...
    def SetTitle(self, uiTitle) -> None: ...

    def GetArea(self) -> "int": ...
    def SetArea(self, uiArea) -> None: ...

    def GetGoal(self) -> "int": ...
    def SetGoal(self, uiGoal) -> None: ...

    def GetGrade(self) -> "int": ...
    def SetGrade(self, uiGrade) -> None: ...

    def GetGradeType(self) -> "eGRADE_TYPE": ...
    def SetGradeType(self, eGradeType) -> None: ...

    def GetSortType(self) -> "eQUEST_SORT_TYPE": ...
    def SetSortType(self, eQuestType) -> None: ...

    def GetSort(self) -> "int": ...
    def SetSort(self, uiSort) -> None: ...

    def GetContents(self) -> "int": ...
    def SetContents(self, uiContents) -> None: ...

    def GetReward(self) -> "NTL_TS_TC_ID": ...
    def SetReward(self, tcId) -> None: ...

    def GetMaxNumOfQuestMarkInfo(self) -> "int": ...
    def GetQuestMarkInfo(self, nIdx) -> "SQUEST_MARK_INFO": ...
    def SetQuestMarkInfo(self, nIdx, sQuestMarkInfo) -> None: ...

    def GetM0Pat(self) -> "int": ...
    def SetM0Pat(self, m_uim0pat) -> None: ...
    def GetM1Pat(self) -> "int": ...
    def SetM1Pat(self, m_uim1pat) -> None: ...
    def GetM2Pat(self) -> "int": ...
    def SetM2Pat(self, m_uim2pat) -> None: ...
    def GetM3Pat(self) -> "int": ...
    def SetM3Pat(self, m_uim3pat) -> None: ...
    def GetM4Pat(self) -> "int": ...
    def SetM4Pat(self, m_uim4pat) -> None: ...
    def GetScItem(self) -> "int": ...
    def SetScItem(self, m_uiscitem) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetTitle(self) -> "int":
    return m_uiTitle

def GetArea(self) -> "int":
    return m_uiArea

def GetGoal(self) -> "int":
    return m_uiGoal

def GetGrade(self) -> "int":
    return m_uiGrade

def GetGradeType(self) -> "eGRADE_TYPE":
    return m_eGradeType

def GetSortType(self) -> "eQUEST_SORT_TYPE":
    return m_eSort

def GetSort(self) -> "int":
    return m_uiSort

def GetContents(self) -> "int":
    return m_uiContents

def GetReward(self) -> "NTL_TS_TC_ID":
    return m_tcReward

def GetMaxNumOfQuestMarkInfo(self) -> "int":
    return 3

def GetQuestMarkInfo(self, nIdx) -> "CDboTSActRegQInfo.SQUEST_MARK_INFO":
    return m_sQuestMarkInfo[nIdx]


def GetM0Pat(self) -> "int":
    return m_uim0pat
def GetM1Pat(self) -> "int":
    return m_uim1pat
def GetM2Pat(self) -> "int":
    return m_uim2pat
def GetM3Pat(self) -> "int":
    return m_uim3pat
def GetM4Pat(self) -> "int":
    return m_uim4pat
def GetScItem(self) -> "int":
    return m_uiscitem

# #endif
