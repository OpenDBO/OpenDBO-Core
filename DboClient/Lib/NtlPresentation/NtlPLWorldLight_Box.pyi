# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldLight_Box.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldLight_Box.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLWorldLight_Base import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class SPLWorldLightCreateParam_Box(SPLWorldLightCreateParam):
    self.vScale: "RwV3d" = None
    self.vRotate: "RwV3d" = None

class CNtlPLWorldLight_Box(CNtlPLWorldLight_Base):
    # protected:  (we are all consenting adults here)
    self.m_Plane = [None] * 6  # was CNtlPlane[6]  # 0:Front 1:Back 2:Left 3:Right 4:Up 5:Down
    self.m_vScale: "RwV3d" = None
    self.m_vRotate: "RwV3d" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SetRadius(self, fRadius) -> None:
        return

    def GetWorldLightType(self) -> "EPLWorldLightType":
        return EPLWORLDLIGHT_BOX
    def GetWorldLightColorf(self, pvPos, pclrfOut, pUserData) -> "RwBool": ...

    def SetRotate(self, pvRot) -> None: ...
    def GetRotate(self) -> "RwV3d": ...

    def SetScaleVector(self, pvScale) -> None: ...
    def GetScaleVector(self) -> "RwV3d": ...

    def SetPosition(self, pvPos) -> None: ...

    def IsIn(self, pvPos, pfOutDistance=None) -> "RwBool": ...

    def SetVision(self, _Flag) -> None: ...

    # protected:  (we are all consenting adults here)
    def CalcWorldLightBoxData(self) -> None: ...
