# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/Timer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/Timer.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON_TIMER_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_TIMER_INCLUDED = True

from platform_common.ToAndFromByteBuffer import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI
import sys.timeb  # surely this is on PyPI
import time  # surely this is on PyPI
import intrin  # surely this is on PyPI

class cTimerValue:
    self._value: "LARGE_INTEGER" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    void
    def read(self):
        QueryPerformanceCounter(_value)
    void
    operator-=(const cTimerValue& rhs)
        _value.QuadPart -= rhs._value.QuadPart
    double
    def asSeconds(self):
        frequency: "LARGE_INTEGER" = None
        QueryPerformanceFrequency(frequency)
        return double(_value.QuadPart) / double(frequency.QuadPart)

TIMESTAMP_BYTE_SIZE = 6
def GetTimeStamp(buffer) -> None:
    struct __timeb64 tb
    _ftime64(tb)
    # seconds since midnight (00:00:00), January 1, 1970, coordinated universal time (UTC)
    milliseconds = float(tb.millitm)
    afterPoint = tUnsigned32(milliseconds * 65.536)
    UnsignedToByteBuffer(afterPoint, 2, buffer)
    seconds = tUnsigned32(tb.time)
    UnsignedToByteBuffer(seconds, 4, buffer + 2)

#..... TODO can this be made volatile in the same way as on gcc?
def DoRDTSC(high, low) -> None:
    asI64 = __rdtsc()
    low = tUnsigned32(asI64)
    asI64 >>= 32
    high = tUnsigned32(asI64)

# GCC 486
#inline void DoRDTSC(tUnsigned32 &high, tUnsigned32 &low)
#{
#    __asm__ volatile (".byte 0x0f, 0x31" : "=a" (low), "=d" (high));
#}

# not actually platform specific, but timer related
double: "inline" = None
def ClocksAsDouble(high, low):
    TIMER_HIGH_MULTIPLIER = 4294967296.0
    result = high
    result *= TIMER_HIGH_MULTIPLIER
    result += low
    return result

# #endif
