# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActNPCConv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActNPCConv.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTNPCCONV_H_  (preprocessor? i barely know her)
_DBO_TSACTNPCCONV_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# NPC conversation action
# 용도 : Client quest, client trigger
# 설명 : 클라이언트 전용으로 사용되는 NPC 대화


class CDboTSActNPCConv(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiNPCIdx: "int" = None
    self.m_eNPCConvType: "eNPCCONV_TYPE" = None
    self.m_uiNPCConv: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_NPCCONV

    def GetNPCIdx(self) -> "int": ...
    def SetNPCIdx(self, uiNPCIdx) -> None: ...

    def GetNPCConvType(self) -> "eNPCCONV_TYPE": ...
    def SetNPCConvType(self, eNPCConvType) -> None: ...

    def GetNPCConv(self) -> "int": ...
    def SetNPCConv(self, uiNPCConv) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetNPCIdx(self) -> "int":
    return m_uiNPCIdx

def GetNPCConvType(self) -> "eNPCCONV_TYPE":
    return m_eNPCConvType

def GetNPCConv(self) -> "int":
    return m_uiNPCConv


# #endif
