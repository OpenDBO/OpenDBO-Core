# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldLight_Sphere.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldLight_Sphere.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLWorldLight_Base import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class SPLWorldLightCreateParam_Sphere(SPLWorldLightCreateParam):
    self.fRadius: "RwReal" = None

class CNtlPLWorldLight_Sphere(CNtlPLWorldLight_Base):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SetRadius(self, fRadius) -> None: ...

    def GetWorldLightType(self) -> "EPLWorldLightType":
        return EPLWORLDLIGHT_SPHERE
    def GetWorldLightColorf(self, pvPos, pclrfOut, pUserData) -> "RwBool": ...

    def SetVision(self, _Flag) -> None: ...
