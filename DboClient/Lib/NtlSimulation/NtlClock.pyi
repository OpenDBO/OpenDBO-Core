# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlClock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlClock.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_CLOCK_H_  (preprocessor? i barely know her)
_NTL_CLOCK_H_ = True


class CNtlClock:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bAvatarTimePause: "bool" = None
    self.m_uiAvatarTime_Start: "RwUInt32" = None
    self.m_uiAvatarTime_End: "RwUInt32" = None
    self.m_uiAvatarTime_Accumulate: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    # Avatar time
    def IsPause_AvatarTime(self) -> "bool": ...
    def SetPause_AvatarTime(self, bPause, uiCurTime) -> None: ...
    def GetTime_AvatarTime(self) -> "RwUInt32": ...
    def Reset_AvatarTime(self) -> None: ...

    # Clock update
    def Update(self, uiCurTime) -> None: ...


def IsPause_AvatarTime(self) -> "bool":
    return m_bAvatarTimePause

def GetTime_AvatarTime(self) -> "RwUInt32":
    return m_uiAvatarTime_Accumulate + (m_uiAvatarTime_End - m_uiAvatarTime_Start)


# #endif
