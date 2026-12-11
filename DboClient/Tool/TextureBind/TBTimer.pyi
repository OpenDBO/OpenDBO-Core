# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/TBTimer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBind/TBTimer.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TB_TIMER_H__  (preprocessor? i barely know her)
__TB_TIMER_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

GETTIMESTAMP = GetTickCount

#
# \ingroup Util
# Time을 계산 하는 함수 이다.
#
#
class CTBTimer:
    # public:  (we are all consenting adults here)

    self.m_fAppTime: "float" = None
    self.m_fElapsedTime: "float" = None
    self.m_fFps: "float" = None

    class TIMER_COMMAND(IntEnum):
        TIMER_RESET = auto()
        TIMER_START = auto()
        TIMER_STOP = auto()
        TIMER_ADVANCE = auto()
        TIMER_GETABSOLUTETIME = auto()
        TIMER_GETAPPTIME = auto()
        TIMER_GETELAPSEDTIME = auto()

    #  절대 건들지 말것(형석) 건들 필요가 있는 사람은 의논할 것...
    # private:  (we are all consenting adults here)

    def DXUtil_Timer(self, command) -> "float __stdcall": ...
    def UpdateFrame(self, fps) -> "void __stdcall": ...
    def InterpolationElapsedTime(self, fOldElapsedTime) -> "void __stdcall": ...

    # public:  (we are all consenting adults here)

    def StartTimer(self) -> "void __stdcall": ...
    def UpdateTimer(self) -> "void __stdcall": ...

    def GetAppTime(self) -> "float __stdcall": ...
    def GetElapsedTime(self) -> "float __stdcall": ...
    def GetFps(self) -> "float __stdcall": ...

    def ActiveInterpolation(self, bActive) -> "void __stdcall": ...

# #endif//__TB_TIMER_H__
