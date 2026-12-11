# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/timer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/timer.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TIMER_H__  (preprocessor? i barely know her)
__TIMER_H__ = True

from gui_signals import *  # noqa: F403 (it is fine)

#: Timer signal emitter.
#- Use this class to emit a signal as a timer event.
class CTimer:
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Constructs and registers the timer as a keep_alive listener.
    #: Note that it is disabled by default, so you need to enable() it.
    #- interval - Interval in millisecs between each signal emit.
    def __init__(self, interval=1000): ...

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Returns the current time interval.
    #- Returns - The current time interval.
    def GetInterval(self, arg1) -> "long": ...

    #: Returns true if the timer is enabled, false otherwise.
    def IsEnabled(self, arg1) -> "bool": ...

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Sets a new interval for the timer.
    #- interval - Interval in millisecs between each signal emit.
    def SetInterval(self, lInterval) -> "VOID": ...

    #: Call this function to enable the timer.
    def Enable(self, arg1) -> "VOID": ...

    #: Call this function to disable the timer.
    def Disable(self, arg1) -> "VOID": ...

    #! Signals:
    # public:  (we are all consenting adults here)
    #: Signal emitted everytime the interval has elapsed.
    self.m_SigTimer: "gui.CSignal_v0" = None

    def SigTimer(self, arg1) -> "gui.CSignal_v0":
        return m_SigTimer

    #! Implementation:
    # private:  (we are all consenting adults here)

    def KeepAlive(self) -> "VOID": ...

    def GetTime(self, arg1) -> "long": ...

    self.m_lInterval: "long" = None
    self.m_lLastTime: "long" = None
    self.m_bEnabled: "bool" = None

# #endif
