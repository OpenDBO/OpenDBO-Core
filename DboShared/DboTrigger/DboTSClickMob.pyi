# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSClickMob.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSClickMob.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCLICKMOB_H_  (preprocessor? i barely know her)
_DBO_TSCLICKMOB_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Click Mob event


class CDboTSClickMob(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiMobGroupIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_CLICK_MOB

    def GetMobGroupIdx(self) -> "int": ...
    def SetMobGroupIdx(self, uiMobGroupIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetMobGroupIdx(self) -> "int":
    return m_uiMobGroupIdx


# #endif
