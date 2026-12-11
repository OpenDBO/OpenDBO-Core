# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSTAgency.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSTAgency.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSTAGENCY_H_  (preprocessor? i barely know her)
_DBO_TSTAGENCY_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


CDboTSCompleteQInfo = object  # forward declaration (python: "what is a forward declaration")
CDboTSTRecv = object  # forward declaration (python: "what is a forward declaration")
CDboTSTCtrl = object  # forward declaration (python: "what is a forward declaration")
CDboTSMain = object  # forward declaration (python: "what is a forward declaration")


#
# Trigger agency


class CDboTSTAgency(CNtlTSAgency):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_TRIGGER_LIST = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CDboTSMain" = None
    self.m_pRecv: "CDboTSTRecv" = None

    self.m_defCurTList: "mapdef_TRIGGER_LIST" = None  # 현재 진행 중인 트리거 정보

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    # 트리거 에이젼시 갱신
    def Update(self) -> None: ...

    # 주 트리거 시스템
    def GetParent(self) -> "CDboTSMain": ...
    def SetParent(self, pParent) -> None: ...

    # 트리거 리시버
    def GetRecv(self) -> "CDboTSTRecv": ...
    def SetRecv(self, pRecv) -> None: ...

    # 현재 진행 중인 트리거 리스트
    def GetCurTList(self) -> "mapdef_TRIGGER_LIST":
        return &m_defCurTList

    # 진행중 트리거
    def FindProgressTrigger(self, tId) -> "CDboTSTCtrl": ...
    def AttachProgressTrigger(self, tId, pCtrl) -> None: ...
    def DetachProgressTrigger(self, tId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def MakeTriggerController(self, pTrig) -> "CDboTSTCtrl": ...


def GetParent(self) -> "CDboTSMain":
    return m_pParent

def GetRecv(self) -> "CDboTSTRecv":
    return m_pRecv


# #endif
