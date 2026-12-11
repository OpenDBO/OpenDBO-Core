# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGameProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGameProperty.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLEntity import *  # noqa: F403 (it is fine)

class ENTL_PL_GAME_PROPERTY_SHAPE(IntEnum):
    ENTL_PL_GAME_PROPERTY_SHAPE_NONE = 0
    ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE = auto()
    ENTL_PL_GAME_PROPERTY_SHAPE_PLANE = auto()

    ENTL_PL_GAME_PROPERTY_SHAPE_NUM = auto()

@dataclass  # was a struct
class SPLGamePropertyCreateParam(SPLEntityCreateParam):
    self.eShapeType: "RwUInt32" = None
    self.vSize: "RwV3d" = None
    self.uiProperty: "RwUInt32" = None

class CNtlPLGameProperty(CNtlPLEntity):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetProperty(self, pData) -> "RwBool": ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetShapeType(self, eShapeType) -> None:
        m_eShapeType = eShapeType
    def SetPosition(self, pPos) -> None:
        m_vPos = *pPos
    def SetSize(self, pSize) -> None:
        m_vSize = *pSize
    def SetGameProperty(self, uiProperty) -> None:
        m_uiProperty = uiProperty

    def GetShapeType(self) -> "RwUInt32":
        return m_eShapeType
    def GetPosition(self) -> "RwV3d":
        return m_vPos
    def GetSize(self) -> "RwV3d":
        return m_vSize
    def GetGameProperty(self) -> "RwUInt32":
        return m_uiProperty

    # protected:  (we are all consenting adults here)
    self.m_eShapeType: "RwUInt32" = None
    self.m_vPos: "RwV3d" = None
    self.m_vSize: "RwV3d" = None  # CIRCLE로 사용 시 m_vSize.x가 Radius를 뜻한다.
    self.m_uiProperty: "RwUInt32" = None

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    self.m_pAtomicCtlPt: "RpAtomic" = None
    # #endif

    # #ifdef dNTL_WORLD_TOOL_MODE
    self.s_pPLGamePropertySelected: "CNtlPLGameProperty" = None
    # #endif

    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    def SetSelectGameProperty(self, pPLGameProperty) -> None:
        s_pPLGamePropertySelected = pPLGameProperty
    def GetSelectGameProperty(self) -> "CNtlPLGameProperty":
        return s_pPLGamePropertySelected

    def Pick(self, fDist) -> "RwBool": ...
    # #endif
