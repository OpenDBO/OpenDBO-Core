# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActBroadMsg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActBroadMsg.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTBROADMSG_H_  (preprocessor? i barely know her)
_DBO_TSACTBROADMSG_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Broad msg action


class CDboTSActBroadMsg(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eExcuteType: "eBROAD_MSG_EXCUTION_TYPE" = None
    self.m_eUIDirType: "eBROAD_MSG_UI_DIR_TYPE" = None
    self.m_eUIShowHideDirType: "eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE" = None
    self.m_eUIBalloonShapeType: "eBROAD_MSG_UI_BALLOON_SHAPE_TYPE" = None
    self.m_eUISpeechDirType: "eBROAD_MSG_UI_SPEECH_DIR_TYPE" = None
    self.m_eOwnerCondition: "eBROAD_MSG_OWNER_CONDITION" = None
    self.m_eOwnerType: "eBROAD_MSG_OWNER_TYPE" = None
    self.m_uiOwnerTblIdx: "int" = None
    self.m_uiQTextTblIdx: "int" = None
    self.m_uiDisplayTime: "int" = None  # 초

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_BROAD_MSG

    def GetExcutionType(self) -> "eBROAD_MSG_EXCUTION_TYPE": ...
    def GetUIDirType(self) -> "eBROAD_MSG_UI_DIR_TYPE": ...
    def GetUIShowHideDirType(self) -> "eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE": ...
    def GetUIBalloonShapeType(self) -> "eBROAD_MSG_UI_BALLOON_SHAPE_TYPE": ...
    def GetUISpeechDirType(self) -> "eBROAD_MSG_UI_SPEECH_DIR_TYPE": ...
    def GetOwnerCondition(self) -> "eBROAD_MSG_OWNER_CONDITION": ...
    def GetOwnerType(self) -> "eBROAD_MSG_OWNER_TYPE": ...
    def GetOwnerTableIndex(self) -> "int": ...
    def GetQuestTextTableIndex(self) -> "int": ...
    def GetDisplayTime(self) -> "int": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetExcutionType(self) -> "eBROAD_MSG_EXCUTION_TYPE":
    return m_eExcuteType

def GetUIDirType(self) -> "eBROAD_MSG_UI_DIR_TYPE":
    return m_eUIDirType

def GetUIShowHideDirType(self) -> "eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE":
    return m_eUIShowHideDirType

def GetUIBalloonShapeType(self) -> "eBROAD_MSG_UI_BALLOON_SHAPE_TYPE":
    return m_eUIBalloonShapeType

def GetUISpeechDirType(self) -> "eBROAD_MSG_UI_SPEECH_DIR_TYPE":
    return m_eUISpeechDirType

def GetOwnerCondition(self) -> "eBROAD_MSG_OWNER_CONDITION":
    return m_eOwnerCondition

def GetOwnerType(self) -> "eBROAD_MSG_OWNER_TYPE":
    return m_eOwnerType

def GetOwnerTableIndex(self) -> "int":
    return m_uiOwnerTblIdx

def GetQuestTextTableIndex(self) -> "int":
    return m_uiQTextTblIdx

def GetDisplayTime(self) -> "int":
    return m_uiDisplayTime


# #endif
