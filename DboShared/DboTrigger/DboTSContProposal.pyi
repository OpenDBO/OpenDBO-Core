# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContProposal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContProposal.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONTPROPOSAL_H_  (preprocessor? i barely know her)
_DBO_TSACTCONTPROPOSAL_H_ = True


from DboTSContGAct import *  # noqa: F403 (it is fine)


#
# Proposal container


class CDboTSContProposal(CNtlTSCont):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bDspSummary: "bool" = None

    self.m_uiTitle: "int" = None
    self.m_uiArea: "int" = None
    self.m_uiGoal: "int" = None
    self.m_uiGrade: "int" = None
    self.m_eGradeType: "eGRADE_TYPE" = None
    self.m_uiSort: "int" = None
    self.m_uiContents: "int" = None
    self.m_tcReward: "NTL_TS_TC_ID" = None

    self.m_tcOk: "NTL_TS_TC_ID" = None
    self.m_tcCancel: "NTL_TS_TC_ID" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_CONT_TYPE_ID_CONT_PROPOSAL

    def GetDisplaySummary(self) -> "bool": ...
    def SetDisplaySummary(self, bShow) -> None: ...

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

    def GetSort(self) -> "int": ...
    def SetSort(self, uiSort) -> None: ...

    def GetContents(self) -> "int": ...
    def SetContents(self, uiContents) -> None: ...

    def GetReward(self) -> "NTL_TS_TC_ID": ...
    def SetReward(self, tcId) -> None: ...

    def GetOkLink(self) -> "NTL_TS_TC_ID": ...
    def SetOkLink(self, tcId) -> None: ...

    def GetCancelLink(self) -> "NTL_TS_TC_ID": ...
    def SetCancelLink(self, tcId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetDisplaySummary(self) -> "bool":
    return m_bDspSummary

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

def GetSort(self) -> "int":
    return m_uiSort

def GetContents(self) -> "int":
    return m_uiContents

def GetReward(self) -> "NTL_TS_TC_ID":
    return m_tcReward

def GetOkLink(self) -> "NTL_TS_TC_ID":
    return m_tcOk

def GetCancelLink(self) -> "NTL_TS_TC_ID":
    return m_tcCancel


# #endif
