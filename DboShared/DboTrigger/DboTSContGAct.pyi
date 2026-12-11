# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContGAct.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContGAct.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONTGACT_H_  (preprocessor? i barely know her)
_DBO_TSACTCONTGACT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# General action container


class CDboTSContGAct(CNtlTSCont):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tcNextLinkId: "NTL_TS_TC_ID" = None
    self.m_tcErrorLinkId: "NTL_TS_TC_ID" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_CONT_TYPE_ID_CONT_GACT

    # Next link container
    def GetNextLinkID(self) -> "NTL_TS_TC_ID": ...
    def AttachNextLink(self, tcId) -> "bool": ...
    def DetachNextLink(self) -> None: ...

    # Error link container
    def GetErrorLinkID(self) -> "NTL_TS_TC_ID": ...
    def AttachErrorLink(self, tcId) -> "bool": ...
    def DetachErrorLink(self) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetNextLinkID(self) -> "NTL_TS_TC_ID":
    return m_tcNextLinkId

def GetErrorLinkID(self) -> "NTL_TS_TC_ID":
    return m_tcErrorLinkId


# #endif
