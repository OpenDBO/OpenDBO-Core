# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContGCond.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContGCond.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONTGCOND_H_  (preprocessor? i barely know her)
_DBO_TSACTCONTGCOND_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# General condition container
# 이벤트 및 조건들을 담는 컨테이너


class CDboTSContGCond(CNtlTSCont):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tcYesId: "NTL_TS_TC_ID" = None
    self.m_tcNoId: "NTL_TS_TC_ID" = None

    self.m_bRewardMark: "bool" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_CONT_TYPE_ID_CONT_GCOND

    def GetYesLinkID(self) -> "NTL_TS_TC_ID": ...
    def AttachYesLinkID(self, tcId) -> "bool": ...
    def DetachYesLinkID(self) -> None: ...

    def GetNoLinkID(self) -> "NTL_TS_TC_ID": ...
    def AttachNoLinkID(self, tcId) -> "bool": ...
    def DetachNoLinkID(self) -> None: ...

    def IsRewardMark(self) -> "bool": ...
    def SetRewardMark(self, bClear) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetYesLinkID(self) -> "NTL_TS_TC_ID":
    return m_tcYesId

def GetNoLinkID(self) -> "NTL_TS_TC_ID":
    return m_tcNoId

def IsRewardMark(self) -> "bool":
    return m_bRewardMark


# #endif
