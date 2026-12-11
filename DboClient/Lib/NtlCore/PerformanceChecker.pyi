# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/PerformanceChecker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/PerformanceChecker.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CPerformanceChecker:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Run(self) -> None: ...
    def Stop(self) -> None: ...
    def Print(self, msg=None) -> None: ...

    def GetTime(self) -> "double": ...
    def GetLastTime(self) -> "double":
        return m_fLastTime
    def GetAverageTime(self) -> "double":
        return m_fAverageTime
    def GetMaxTime(self) -> "double":
        return m_fMaxTime
    def GetCallCount(self) -> "int":
        return m_iCallCount

    # protected:  (we are all consenting adults here)
    self.m_bQuery: "BOOL" = None
    self.m_liFreq: "LARGE_INTEGER" = None
    self.m_liCount: "LARGE_INTEGER" = None

    self.m_fStartTime: "double" = None
    self.m_fEndTime: "double" = None
    self.m_fAverageTime: "double" = None
    self.m_fMaxTime: "double" = None
    self.m_fLastTime: "double" = None
    self.m_iCallCount: "int" = None
