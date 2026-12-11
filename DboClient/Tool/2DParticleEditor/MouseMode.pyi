# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/MouseMode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/MouseMode.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CMouseMode:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetMode(self, byMode) -> None: ...
    def GetMode(self) -> "RwUInt8": ...

    def GetInstance(self) -> "CMouseMode":
        instance: "CMouseMode" = None
        return &instance

    # protected:  (we are all consenting adults here)
    self.m_byMode: "RwUInt8" = None

def GetMouseMode() -> "CMouseMode":
    return CMouseMode.GetInstance()
