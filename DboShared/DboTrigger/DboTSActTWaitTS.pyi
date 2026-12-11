# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTWaitTS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActTWaitTS.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTTWAITTS_H_  (preprocessor? i barely know her)
_DBO_TSACTTWAITTS_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Time wait TS action
# Purpose: All
# Description: stop the progression of a given time TSP (Trigger system pointer)


class CDboTSActTWaitTS(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWTime: "int" = None  # 초단위 대기 시간

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_TWAITTS

    def GetWaitTime(self) -> "int": ...
    def SetWaitTime(self, uiWTime) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetWaitTime(self) -> "int":
    return m_uiWTime


# #endif
