# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSQAgency.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSQAgency.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSQAGENCY_H_  (preprocessor? i barely know her)
_DBO_TSQAGENCY_H_ = True


from DboTSTAgency import *  # noqa: F403 (it is fine)


CDboTSQCtrl = object  # forward declaration (python: "what is a forward declaration")


#
# Quest agency


class CDboTSQAgency(CDboTSTAgency):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pCompleteQInfo: "CDboTSCompleteQInfo" = None  # 퀘스트 완료 정보

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetCompletedQInfo(self) -> "CDboTSCompleteQInfo": ...

    def SaveCompletedQInfo(self, sInfo) -> None: ...
    def SaveProgressInfo(self, byCount, pQuestInfoList) -> None: ...
    def SaveProgressInfo(self, tId, sQuestInfoList) -> "bool": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def MakeTriggerController(self, pTrig) -> "CDboTSTCtrl": ...

    def LoadCompletedQInfo(self, sInfo) -> None: ...
    def LoadQuestProgressInfo_V0(self, pTrigger, stQInfo) -> None: ...


def GetCompletedQInfo(self) -> "CDboTSCompleteQInfo":
    return m_pCompleteQInfo


# #endif
