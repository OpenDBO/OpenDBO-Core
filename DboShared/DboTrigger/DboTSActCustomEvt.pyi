# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActCustomEvt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActCustomEvt.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCUSTOMEVT_H_  (preprocessor? i barely know her)
_DBO_TSACTCUSTOMEVT_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Custom event action


class CDboTSActCustomEvt(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiCustomEvtID: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_CUSTOMEVT

    def GetCustomEvtID(self) -> "int": ...
    def SetCustomEvtID(self, uiCustomEvtID) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetCustomEvtID(self) -> "int":
    return m_uiCustomEvtID


# #endif
