# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContNarration.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContNarration.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTCONTNARRATION_H_  (preprocessor? i barely know her)
_DBO_TSACTCONTNARRATION_H_ = True


from DboTSContGAct import *  # noqa: F403 (it is fine)


#
# Narration container


class CDboTSContNarration(CNtlTSCont):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eProgState: "eNARRATION_PROGRESS_STATE" = None  # Narration 진행 상태

    self.m_eOwnerType: "eNARRATION_OWNER_TYPE" = None  # Owner의 종류
    self.m_uiOwnerIdx: "int" = None  # Owner의 테이블 인덱스

    self.m_eOwnerState: "eNARRATION_OWNER_STATE" = None  # Owner의 상태

    self.m_eDialogDirType: "eNARRATION_DIALOG_DIR_TYPE" = None  # 대화 연출 종류
    self.m_uiDialog: "int" = None  # 대화 내용

    self.m_eGUIType: "eNARRATION_GUI_TYPE" = None  # GUI 종류

    self.m_uiMaxLifeTime: "int" = None  # 이 시간 이상 나레이션 창이 유지 되는 경우 자동으로 Next로 넘어가야 한다.

    self.m_tcOkLink: "NTL_TS_TC_ID" = None
    self.m_tcCancelLink: "NTL_TS_TC_ID" = None
    self.m_tcLogInLink: "NTL_TS_TC_ID" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_CONT_TYPE_ID_CONT_NARRATION

    def GetProgressState(self) -> "eNARRATION_PROGRESS_STATE": ...
    def SetProgressState(self, eState) -> None: ...

    def GetOwnerType(self) -> "eNARRATION_OWNER_TYPE": ...
    def SetOwnerType(self, eType) -> None: ...

    def GetOwnerIdx(self) -> "int": ...
    def SetOwnerIdx(self, uiIdx) -> None: ...

    def GetOwnerState(self) -> "eNARRATION_OWNER_STATE": ...
    def SetOwnerState(self, eState) -> None: ...

    def GetDialogDirType(self) -> "eNARRATION_DIALOG_DIR_TYPE": ...
    def SetDialogDirType(self, eType) -> None: ...

    def GetDialog(self) -> "int": ...
    def SetDialog(self, uiDialog) -> None: ...

    def GetGUIType(self) -> "eNARRATION_GUI_TYPE": ...
    def SetGUIType(self, eType) -> None: ...

    def GetMaxLifeTime(self) -> "int": ...
    def SetMaxLifeTime(self, uiMaxLifeTime) -> None: ...

    def GetOkLink(self) -> "NTL_TS_TC_ID": ...
    def SetOkLink(self, tcId) -> None: ...

    def GetCancelLink(self) -> "NTL_TS_TC_ID": ...
    def SetCancelLink(self, tcId) -> None: ...

    def GetLogInLink(self) -> "NTL_TS_TC_ID": ...
    def SetLogInLink(self, tcId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

def GetProgressState(self) -> "eNARRATION_PROGRESS_STATE":
    return m_eProgState

def GetOwnerType(self) -> "eNARRATION_OWNER_TYPE":
    return m_eOwnerType

def GetOwnerIdx(self) -> "int":
    return m_uiOwnerIdx

def GetOwnerState(self) -> "eNARRATION_OWNER_STATE":
    return m_eOwnerState

def GetDialogDirType(self) -> "eNARRATION_DIALOG_DIR_TYPE":
    return m_eDialogDirType

def GetDialog(self) -> "int":
    return m_uiDialog

def GetGUIType(self) -> "eNARRATION_GUI_TYPE":
    return m_eGUIType

def GetMaxLifeTime(self) -> "int":
    return m_uiMaxLifeTime

def GetOkLink(self) -> "NTL_TS_TC_ID":
    return m_tcOkLink

def GetCancelLink(self) -> "NTL_TS_TC_ID":
    return m_tcCancelLink

def GetLogInLink(self) -> "NTL_TS_TC_ID":
    return m_tcLogInLink


# #endif
