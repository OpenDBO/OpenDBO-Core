# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSSkillUse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSSkillUse.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSSKILLUSE_H_  (preprocessor? i barely know her)
_DBO_TSSKILLUSE_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSSkillUse(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eSkillType: "eEVENT_SKILL_TYPE" = None
    self.m_uiSkillIdx: "int" = None
    self.m_eSkillTargetType: "eEVENT_SKILL_TARGET_TYPE" = None
    self.m_uiSkillTargetIdx: "int" = None
    self.m_uiSkillRPFlags: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_SKILL_USE

    def GetSkillType(self) -> "eEVENT_SKILL_TYPE": ...
    def SetSkillType(self, eSkillType) -> None: ...

    def GetSkillIdx(self) -> "int": ...
    def SetSkillIdx(self, uiSkillIdx) -> None: ...

    def GetSkillTargetType(self) -> "eEVENT_SKILL_TARGET_TYPE": ...
    def SetSkillTargetType(self, eSkillTargetType) -> None: ...

    def GetSkillTargetIdx(self) -> "int": ...
    def SetSkillTargetIdx(self, uiSkillTargetIdx) -> None: ...

    def GetSkillRPFlags(self) -> "int": ...
    def SetSkillRPFlags(self, uiSkillRPFlags) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetSkillType(self) -> "eEVENT_SKILL_TYPE":
    return m_eSkillType

def GetSkillIdx(self) -> "int":
    return m_uiSkillIdx

def GetSkillTargetType(self) -> "eEVENT_SKILL_TARGET_TYPE":
    return m_eSkillTargetType

def GetSkillTargetIdx(self) -> "int":
    return m_uiSkillTargetIdx

def GetSkillRPFlags(self) -> "int":
    return m_uiSkillRPFlags


# #endif
