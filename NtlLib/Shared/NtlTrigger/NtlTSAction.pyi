# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSAction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSAction.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSACTION_H_  (preprocessor? i barely know her)
_NTL_TSACTION_H_ = True


from NtlTSEntity import *  # noqa: F403 (it is fine)


#
# Action entity


class CNtlTSAction(CNtlTSEntity):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_taId: "NTL_TS_TA_ID" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        return
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return NTL_TSENTITY_TYPE_ACT_BEGIN

    def GetActionId(self) -> "NTL_TS_TA_ID": ...
    def SetActionId(self, taId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetActionId(self) -> "NTL_TS_TA_ID":
    return m_taId


# #endif
