# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckOutRgn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckOutRgn.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKOUTRGN_H_  (preprocessor? i barely know her)
_DBO_TSCHECKOUTRGN_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSCheckOutRGN(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldIdx: "int" = None
    self.m_fX: "float" = None
    self.m_fZ: "float" = None
    self.m_fRadius: "float" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_OUTRGN

    def GetWorldTblIdx(self) -> "int": ...
    def SetWorldTblIdx(self, uiWorldTblIdx) -> None: ...

    def GetPosX(self) -> "float": ...
    def SetPosX(self, fX) -> None: ...

    def GetPosZ(self) -> "float": ...
    def SetPosZ(self, fZ) -> None: ...

    def GetRadius(self) -> "float": ...
    def SetRadius(self, fRadius) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetWorldTblIdx(self) -> "int":
    return m_uiWorldIdx

def GetPosX(self) -> "float":
    return m_fX

def GetPosZ(self) -> "float":
    return m_fZ

def GetRadius(self) -> "float":
    return m_fRadius


# #endif
