# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckSToCEvt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckSToCEvt.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKSTOCEVT_H  (preprocessor? i barely know her)
_DBO_TSCHECKSTOCEVT_H = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check server to client event condition
# 용도 : Client quest, client trigger, server quest, server trigger pc


class CDboTSCheckSToCEvt(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eSToCEvtDataType: "eSTOC_EVT_DATA_TYPE" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_STOCEVT

    def GetSToCEvtDataType(self) -> "eSTOC_EVT_DATA_TYPE": ...
    def SetSToCEvtDataType(self, eSToCEvtDataType) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetSToCEvtDataType(self) -> "eSTOC_EVT_DATA_TYPE":
    return m_eSToCEvtDataType


# #endif
