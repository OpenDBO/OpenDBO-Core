# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTSState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActTSState.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTTSSTATE_H_  (preprocessor? i barely know her)
_DBO_TSACTTSSTATE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# TS state update action
# TS 의 상태를 변경한다


class CDboTSActTSState(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    # TS 적용 타입
    self.m_eStateType: "eTSSTATE_TYPE" = None

    # TS 상태를 업데이트 시킨다
    self.m_wTSState: "short" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_TSSTATE

    def GetType(self) -> "eTSSTATE_TYPE": ...
    def SetType(self, eType) -> None: ...

    def GetTSState(self) -> "short": ...
    def SetTSState(self, wTSState) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetType(self) -> "eTSSTATE_TYPE":
    return m_eStateType

def GetTSState(self) -> "short":
    return m_wTSState


# #endif
