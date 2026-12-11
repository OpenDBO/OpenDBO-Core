# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActObjState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActObjState.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTOBJSTATE_H_  (preprocessor? i barely know her)
_DBO_TSACTOBJSTATE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Object state


class CDboTSActObjState(CNtlTSAction):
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

    class eSUB_STATE_OBJECT_SH(IntEnum):
        SUB_STATE_OBJECT_SH_HIDE = 0
        SUB_STATE_OBJECT_SH_SHOW = 1
        SUB_STATE_OBJECT_SH_IGNORE = 255

    class eSUB_STATE_OBJECT_UC(IntEnum):
        eSUB_STATE_OBJECT_UC_CHECK = 0
        eSUB_STATE_OBJECT_UC_UNCHECK = 1
        eSUB_STATE_OBJECT_UC_IGNORE = 255


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldIdx: "int" = None
    self.m_uiObjIdx: "int" = None
    self.m_eObjMainState: "eMAIN_STATE" = None
    self.m_eObjectShowHide: "eSUB_STATE_OBJECT_SH" = None
    self.m_eObjectCheckUncheck: "eSUB_STATE_OBJECT_UC" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_OBJSTATE

    def GetWorldIdx(self) -> "int": ...
    def SetWorldIdx(self, uiWorldIdx) -> None: ...

    def GetObjectIdx(self) -> "int": ...
    def SetObjectIdx(self, uiObjectIdx) -> None: ...

    def GetObjectMainState(self) -> "eMAIN_STATE": ...
    def SetObjectMainState(self, eObjectMainState) -> None: ...

    def GetObjectShowHide(self) -> "eSUB_STATE_OBJECT_SH": ...
    def SetObjectShowHide(self, eObjectShowHide) -> None: ...

    def GetObjectCheckUncheck(self) -> "eSUB_STATE_OBJECT_UC": ...
    def SetObjectCheckUncheck(self, eObjectCheckUncheck) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetWorldIdx(self) -> "int":
    return m_uiWorldIdx


def GetObjectIdx(self) -> "int":
    return m_uiObjIdx


def GetObjectMainState(self) -> "CDboTSActObjState.eMAIN_STATE":
    return m_eObjMainState


def GetObjectShowHide(self) -> "CDboTSActObjState.eSUB_STATE_OBJECT_SH":
    return m_eObjectShowHide


def GetObjectCheckUncheck(self) -> "CDboTSActObjState.eSUB_STATE_OBJECT_UC":
    return m_eObjectCheckUncheck


# #endif
