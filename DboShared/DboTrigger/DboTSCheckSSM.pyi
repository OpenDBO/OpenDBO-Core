# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckSSM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckSSM.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKSSM_H_  (preprocessor? i barely know her)
_DBO_TSCHECKSSM_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check storage slot memory condition
# 용도 : 모두


class CDboTSCheckSSM(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eOPType: "eSSM_OP_TYPE" = None
    self.m_eSSMId: "eSSM_ID" = None
    self.m_uiVariable: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_SSM

    def GetOPType(self) -> "eSSM_OP_TYPE": ...
    def SetOPType(self, eOPType) -> None: ...

    def GetSSMId(self) -> "eSSM_ID": ...
    def SetSSMId(self, eSSMId) -> None: ...

    def GetVariable(self) -> "int": ...
    def SetVariable(self, uiVariable) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetOPType(self) -> "eSSM_OP_TYPE":
    return m_eOPType

def GetSSMId(self) -> "eSSM_ID":
    return m_eSSMId

def GetVariable(self) -> "int":
    return m_uiVariable


# #endif
