# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptEventMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptEventMap.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_EVENTMAP__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_EVENTMAP__ = True

from NtlSharedType import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

class CControlScriptEventMap:
    @dataclass  # was a struct
    class sEVENT_DATA:
        def __init__(self, _eventId, _wCount):
            eventId = _eventId
            wCount = _wCount
            keyEventStatus = INVALID_DWORD

        self.eventId: "DWORD" = None
        self.wCount: "WORD" = None
        self.keyEventStatus: "DWORD" = None

    SCRIPTEVENT_MAP = dict
    SCRIPTEVENT_VAL = SCRIPTEVENT_MAP.value_type

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def SetScriptEvent(self, eventId) -> None: ...
    def IsReceived(self, eventId) -> "bool": ...
    def IsReceived(self, eventId, wCount) -> "bool": ...
    def Clear(self) -> None: ...
    def ClearScriptEvent(self, eventId) -> None: ...
    def OnEventReceived(self, eventId) -> None: ...


    # protected:  (we are all consenting adults here)

    def OnUpdateEventStatus(self, keyEventStatus, wStatus) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_mapScriptEvent: "SCRIPTEVENT_MAP" = None



# #endif
