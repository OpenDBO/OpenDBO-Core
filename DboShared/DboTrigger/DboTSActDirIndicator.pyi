# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActDirIndicator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActDirIndicator.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_DIRINDICATOR_H_  (preprocessor? i barely know her)
_DBO_DIRINDICATOR_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActDirIndicator(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Declarations
    # public:  (we are all consenting adults here)
    class uDirData:
        @dataclass  # was a struct
        class sTriggerObjectData:
            self.uiObjTblIdx: "int" = None

        @dataclass  # was a struct
        class sNPCData:
            self.uiNPCTblIdx: "int" = None

        @dataclass  # was a struct
        class sPointData:
            float fX, fY, fZ

        self.sTObj: "sTriggerObjectData" = None
        self.sNPC: "sNPCData" = None
        self.sPos: "sPointData" = None

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bSelfDirIndicator: "bool" = None  # 자신에게만 적용 되야 하는지에 대한 플래그
    self.m_bDirIndicatorStart: "bool" = None  # True 면 시작, False 면 종료
    self.m_byDirType: "char" = None
    self.m_uiData: "uDirData" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_DIRINDICATOR

    def IsSelfDirIndicator(self) -> "bool": ...
    def SetSelfDirIndicator(self, bSelfDirIndicator) -> None: ...

    def IsDirIndicatorStart(self) -> "bool": ...
    def SetDirIndicatorStart(self, bDirIndicatorStart) -> None: ...

    def GetDirectionIndicatorType(self) -> "char": ...
    def SetDirectionIndicatorType(self, byType) -> None: ...

    def GetDirectionIndicatorData(self) -> "uDirData": ...
    def SetDirectionIndicatorData(self, uData) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def IsSelfDirIndicator(self) -> "bool":
    return m_bSelfDirIndicator

def SetSelfDirIndicator(self, bSelfDirIndicator) -> None:
    m_bSelfDirIndicator = bSelfDirIndicator

def IsDirIndicatorStart(self) -> "bool":
    return m_bDirIndicatorStart

def SetDirIndicatorStart(self, bDirIndicatorStart) -> None:
    m_bDirIndicatorStart = bDirIndicatorStart

def GetDirectionIndicatorType(self) -> "char":
    return m_byDirType


def SetDirectionIndicatorType(self, byDirType) -> None:
    m_byDirType = byDirType


def GetDirectionIndicatorData(self) -> "CDboTSActDirIndicator.uDirData":
    return m_uiData


def SetDirectionIndicatorData(self, uData) -> None:
    m_uiData = uData


# #endif
