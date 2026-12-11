# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActInSSM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActInSSM.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTINSSM_H_  (preprocessor? i barely know her)
_DBO_TSACTINSSM_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Input SSM action
# SSM에 주어진 값을 입력한다
# 용도 : 모두
# 설명 : Slot storage memory에 해당 값을 입력할 때 사용


class CDboTSActInSSM(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eSSMId: "eSSM_ID" = None
    self.m_uiValue: "int" = None  # SSM 에 입력할 값

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_INSSM

    def GetSSMId(self) -> "eSSM_ID": ...
    def SetSSMId(self, eSSMId) -> None: ...

    def GetValue(self) -> "int": ...
    def SetValue(self, uiValue) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetSSMId(self) -> "eSSM_ID":
    return m_eSSMId

def GetValue(self) -> "int":
    return m_uiValue


# #endif
