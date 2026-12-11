# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldLight_Base.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldLight_Base.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlDebug import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)

# #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

# #endif

class EPLWorldLightType(IntEnum):
    EPLWORLDLIGHT_BASE = auto()  # CNtlPLWorldLight_Base // 사용하지 않는다.
    EPLWORLDLIGHT_SPHERE = auto()  # CNtlPLWorldLight_Sphere
    EPLWORLDLIGHT_BOX = auto()  # CNtlPLWorldLight_Box

@dataclass  # was a struct
class SPLWorldLightCreateParam(SPLEntityCreateParam):
    self.uiRed: "RwUInt8" = None
    self.uiGreen: "RwUInt8" = None
    self.uiBlue: "RwUInt8" = None

class CNtlPLWorldLight_Base(CNtlPLEntity):
    # protected:  (we are all consenting adults here)
    # #ifdef dNTL_WORLD_TOOL_MODE
    self.m_pNtlPLObj: "CNtlPLObject" = None
    # #endif

    self.m_Sphere: "RwSphere" = None
    self.m_clrfLight: "RwRGBAReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    @abstractmethod
    def Create(self, pParam=None) -> "RwBool": ...
    @abstractmethod
    def Destroy(self) -> None: ...

    def SetProperty(self, pData) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "RwBool": ...

    def SetPosition(self, pvPos) -> None: ...
    def GetPosition(self) -> "RwV3d": ...

    # Radius 기준으로 Light를 검색한다.
    def SetRadius(self, fRadius) -> None: ...
    def GetRadius(self) -> "RwReal": ...

    def SetColor(self, uiRed, uiGreen, uiBlue) -> None: ...
    def GetColor(self) -> "RwRGBA": ...
    def SetColorf(self, fRed, fGreen, fBlue) -> None: ...
    def GetColorf(self) -> "RwRGBAReal": ...

    @abstractmethod
    def GetWorldLightType(self) -> "EPLWorldLightType": ...
    @abstractmethod
    def GetWorldLightColorf(self, pvPos, pclrfOut, pUserData) -> "RwBool": ...

    @abstractmethod
    def SetVision(self, _Flag) -> None: ...

    # protected:  (we are all consenting adults here)
    #
    # IsIn :	기본적인 검색 방법은 Shpere를 사용하자.
    # 그러므로 m_Sphere의 Radius 값이 필요하다. Create시 값을 입력하자.
    # 만약 사용하지 않는다면 IsIn 함수를 Overriding 한다.
    def IsIn(self, pvPos, pfOutDistance=None) -> "RwBool": ...
    def IsInSphere(self, pvPos, pfOutDistance=None) -> "RwBool": ...
