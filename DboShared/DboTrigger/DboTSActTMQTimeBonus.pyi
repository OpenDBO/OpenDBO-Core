# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTMQTimeBonus.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActTMQTimeBonus.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TMQTIMEBONUS_H_  (preprocessor? i barely know her)
_DBO_TMQTIMEBONUS_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActTMQTimeBonus(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_nBonusTime: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_TMQ_TIMEBONUS

    def GetBonusTime(self) -> "int": ...
    def SetBonusTime(self, nBonusTime) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetBonusTime(self) -> "int":
    return m_nBonusTime


def SetBonusTime(self, nBonusTime) -> None:
    m_nBonusTime = nBonusTime


# #endif
