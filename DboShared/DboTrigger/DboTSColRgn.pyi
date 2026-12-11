# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSColRgn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSColRgn.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCOLRGN_H_  (preprocessor? i barely know her)
_DBO_TSCOLRGN_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Collision region event


class CDboTSColRgn(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sRadiusData:
        float x, z
        self.r: "float" = None

    @dataclass  # was a struct
    class sRectangleData:
        float x[4], z[4]

    class uColRgnData:
        self.sRadius: "sRadiusData" = None
        self.sRectangle: "sRectangleData" = None

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldTblIdx: "int" = None
    self.m_uiColCheckType: "int" = None

    self.m_eColRgnType: "eEVENT_COL_RGN_TYPE" = None
    self.m_uColRngData: "uColRgnData" = None

    self.m_bAABBMaked: "bool" = None
    float m_fAABBBeginX, m_fAABBBeginZ
    float m_fAABBEndX, m_fAABBEndZ

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_COL_RGN

    def GetWorldIdx(self) -> "int": ...

    def SetWorldIdx(self, uiWorldIdx) -> None: ...

    def GetColCheckType(self) -> "int": ...

    def SetColCheckType(self, uiColCheckType) -> None: ...

    def SetRadiusData(self, fX, fZ, fRadius) -> None: ...

    def SetRectangleData(self, fX0, fZ0, fX1, fZ1, fX2, fZ2, fX3, fZ3) -> None: ...

    def ColCheck(self, fBeginX, fBeginZ, fEndX, fEndZ) -> "bool": ...

    def InCheck(self, fPosX, fPosZ) -> "bool": ...

    def IsInAABB(self, fPosX, fPosZ, fPlusOffset=0.) -> "bool": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    def IsInvalid(self) -> "bool": ...

    def ColCheck_Radius(self, fBeginX, fBeginZ, fEndX, fEndZ) -> "eCOL_RESULT_TYPE": ...
    def ColCheck_Retangle(self, fBeginX, fBeginZ, fEndX, fEndZ) -> "eCOL_RESULT_TYPE": ...
    def IsInRadius(self, fX, fZ, sRadData) -> "bool": ...
    def IsInRectangle(self, fX, fZ, sRectData) -> "bool": ...
    def IsIntersectLine(self, fAx, fAz, fBx, fBz, fCx, fCz, fDx, fDz) -> "bool": ...


def GetWorldIdx(self) -> "int":
    return m_uiWorldTblIdx

def GetColCheckType(self) -> "int":
    return m_uiColCheckType


# #endif
