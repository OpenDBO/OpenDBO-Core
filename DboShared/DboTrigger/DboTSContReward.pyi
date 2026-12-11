# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContReward.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContReward.h` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONTREWARD_H_  (preprocessor? i barely know her)
_DBO_TSACTCONTREWARD_H_ = True


from DboTSContGAct import *  # noqa: F403 (it is fine)


CTableContainer = object  # forward declaration (python: "what is a forward declaration")

#
# Reward container


@dataclass  # was a struct
class sREWARD_INFO:
    self.m_eType: "eREWARD_TYPE" = None
    self.m_uiIdx: "int" = None
    self.m_nValue: "int" = None


class CDboTSContReward(CNtlTSCont):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tcNextLinkId: "NTL_TS_TC_ID" = None
    self.m_tcCancelLinkId: "NTL_TS_TC_ID" = None

    self.m_eRwdContType: "eREWARD_CONTAINER_TYPE" = None
    self.m_uiLimitTime: "int" = None

    self.m_uiDesc: "int" = None

    self.m_bUseTable: "bool" = None
    self.m_bLoadTable: "bool" = None

    self.m_uiRewardTblIdx: "int" = None

    self.m_asDefReward = [None] * MAX_DEFAULT_REWARD  # was sREWARD_INFO[MAX_DEFAULT_REWARD]  # 기본 보상
    self.m_asSelReward = [None] * MAX_SELECTION_REWARD  # was sREWARD_INFO[MAX_SELECTION_REWARD]  # 선택 보상

    #new
    self.m_uiRewardZenny: "int" = None
    self.m_uiRewardExp: "int" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_CONT_TYPE_ID_CONT_REWARD

    # Next link container
    def GetNextLinkID(self) -> "NTL_TS_TC_ID": ...
    def AttachNextLink(self, tcId) -> "bool": ...
    def DetachNextLink(self) -> None: ...

    # Cancel link container
    def GetCancelLinkID(self) -> "NTL_TS_TC_ID": ...
    def AttachCancelLink(self, tcId) -> "bool": ...
    def DetachCancelLink(self) -> None: ...

    def GetRewardContType(self) -> "eREWARD_CONTAINER_TYPE": ...
    def SetRewardContType(self, eRwdContType) -> None: ...

    def GetLimitTime(self) -> "int": ...
    def SetLimitTime(self, uiLimitTime) -> None: ...

    def GetDesc(self) -> "int": ...
    def SetDesc(self, uiDesc) -> None: ...

    def IsUseTable(self) -> "bool": ...

    def GetRewardTableIndex(self) -> "int": ...

    def GetContRewardFinal(self, pTableContainer, byAvatarClass) -> None: ...

    def GetDefRewardInfo(self, nIdx) -> "sREWARD_INFO": ...
    def GetSelRewardInfo(self, nIdx) -> "sREWARD_INFO": ...

    def GetDefRewardInfo(self) -> "sREWARD_INFO": ...
    def GetSelRewardInfo(self) -> "sREWARD_INFO": ...


    def GetRewardZeny(self) -> "int": ...
    def SetRewardZeny(self, uiRewardZenny) -> None: ...
    def GetRewardExp(self) -> "int": ...
    def SetRewardExp(self, uiRewardExp) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    def LoadTable(self, pTableContainer) -> None: ...
    def LoadRwdSelTable(self, bDefineReward, i, tblidx, pTableContainer, byAvatarClass) -> None: ...

def GetNextLinkID(self) -> "NTL_TS_TC_ID":
    return m_tcNextLinkId

def GetCancelLinkID(self) -> "NTL_TS_TC_ID":
    return m_tcCancelLinkId

def GetRewardContType(self) -> "eREWARD_CONTAINER_TYPE":
    return m_eRwdContType

def GetLimitTime(self) -> "int":
    return m_uiLimitTime

def GetDesc(self) -> "int":
    return m_uiDesc

def IsUseTable(self) -> "bool":
    return m_bUseTable

def GetRewardTableIndex(self) -> "int":
    return m_uiRewardTblIdx

def GetRewardZeny(self) -> "int":
    return m_uiRewardZenny
def GetRewardExp(self) -> "int":
    return m_uiRewardExp

# #endif
