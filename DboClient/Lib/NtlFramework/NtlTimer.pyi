# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlTimer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlTimer.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlTimer
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: NTL Timer
#
# Desc         :
#
# #ifndef __NTL_TIMER__  (preprocessor? i barely know her)
__NTL_TIMER__ = True


GETTIMESTAMP = GetTickCount

#
# \ingroup Util
# Time을 계산 하는 함수 이다.
#
#
class CNtlTimer:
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

    def AdjustBestFpsToSec(self) -> "float __stdcall": ...

# #endif
