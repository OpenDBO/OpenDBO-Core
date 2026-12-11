# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActDoSkill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActDoSkill.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTDOSKILL_H_  (preprocessor? i barely know her)
_DBO_TSACTDOSKILL_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Do skill action


class CDboTSActDoSkill(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiSkillIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_DO_SKILL

    def GetSkillIdx(self) -> "int": ...
    def SetSkillIdx(self, uiSkillIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetSkillIdx(self) -> "int":
    return m_uiSkillIdx


# #endif
