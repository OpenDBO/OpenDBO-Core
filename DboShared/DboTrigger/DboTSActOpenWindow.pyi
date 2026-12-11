# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActOpenWindow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActOpenWindow.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTOPENWINDOW_H_  (preprocessor? i barely know her)
_DBO_TSACTOPENWINDOW_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActOpenWindow(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bShow: "bool" = None
    self.m_eWindowType: "eWINDOW_TYPE" = None
    self.m_uiTblIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_OPEN_WINDOW

    def IsShow(self) -> "bool": ...
    def SetShow(self, bShow) -> None: ...

    def GetWindowType(self) -> "eWINDOW_TYPE": ...
    def SetWindowType(self, eWindowType) -> None: ...

    def GetTableIdx(self) -> "int": ...
    def SetTableIdx(self, uiTblIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def IsShow(self) -> "bool":
    return m_bShow


def GetWindowType(self) -> "eWINDOW_TYPE":
    return m_eWindowType


def GetTableIdx(self) -> "int":
    return m_uiTblIdx


# #endif
