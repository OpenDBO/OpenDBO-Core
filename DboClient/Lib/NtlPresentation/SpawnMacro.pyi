# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnMacro.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnMacro.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class CSpawnMacro:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_CoolTime: "RwInt32" = None
    self.m_MoveType: "RwInt32" = None
    self.m_WanderRange: "RwReal" = None
    self.m_MoveRange: "RwReal" = None
    self.m_DelayTime: "RwReal" = None

    # public:  (we are all consenting adults here)
    inline void operator = (CSpawnMacro SM)
        m_CoolTime = SM.m_CoolTime
        m_MoveType = SM.m_MoveType
        m_WanderRange = SM.m_WanderRange
        m_MoveRange = SM.m_MoveRange
        m_DelayTime = SM.m_DelayTime

    # public:  (we are all consenting adults here)
    def SetProp(self, _CoolTime, _MoveType, _WanderRange, _MoveRange, _DelayTime) -> "VOID": ...
    def SetProp(self, _SpawnMacro) -> "VOID": ...

class CSpawnMacroIndicator(CSpawnMacro):
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_MacroIdx = 0
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    self.m_MacroIdx: "RwInt32" = None
