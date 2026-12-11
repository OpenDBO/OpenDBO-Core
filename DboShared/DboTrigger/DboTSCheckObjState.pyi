# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckObjState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckObjState.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKOBJSTATE_H_  (preprocessor? i barely know her)
_DBO_TSCHECKOBJSTATE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check object state


class CDboTSCheckObjState(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    class eMAIN_STATE(IntEnum):
        eMAIN_STATE_0 = 0
        eMAIN_STATE_1 = 1
        eMAIN_STATE_2 = 2
        eMAIN_STATE_3 = 3
        eMAIN_STATE_4 = 4
        eMAIN_STATE_5 = 5
        eMAIN_STATE_6 = 6
        eMAIN_STATE_7 = 7
        eMAIN_STATE_8 = 8
        eMAIN_STATE_9 = 9
        eMAIN_STATE_IGNORE = 255

    class eSUB_STATE_OBJECT(IntEnum):
        SUB_STATE_OBJECT_HIDE = 0
        SUB_STATE_OBJECT_SHOW = 1
        SUB_STATE_OBJECT_IGNORE = 255

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldIdx: "int" = None
    self.m_uiObjIdx: "int" = None
    self.m_eObjMainState: "eMAIN_STATE" = None
    self.m_eObjectShowHide: "eSUB_STATE_OBJECT" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_OBJ_STATE

    def GetWorldIdx(self) -> "int": ...
    def SetWorldIdx(self, uiWorldIdx) -> None: ...

    def GetObjectIdx(self) -> "int": ...
    def SetObjectIdx(self, uiObjectIdx) -> None: ...

    def GetObjectMainState(self) -> "eMAIN_STATE": ...
    def SetObjectMainState(self, eObjectMainState) -> None: ...

    def GetObjectShowHide(self) -> "eSUB_STATE_OBJECT": ...
    def SetObjectShowHide(self, eObjectShowHide) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetWorldIdx(self) -> "int":
    return m_uiWorldIdx


def GetObjectIdx(self) -> "int":
    return m_uiObjIdx


def GetObjectMainState(self) -> "CDboTSCheckObjState.eMAIN_STATE":
    return m_eObjMainState


def GetObjectShowHide(self) -> "CDboTSCheckObjState.eSUB_STATE_OBJECT":
    return m_eObjectShowHide


# #endif
