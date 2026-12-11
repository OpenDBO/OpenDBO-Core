# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ExpEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ExpEvent.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __EXP_EVENT_SYSTEM__  (preprocessor? i barely know her)
__EXP_EVENT_SYSTEM__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

CGameObject = object  # forward declaration (python: "what is a forward declaration")

class CExpEvent(CNtlSingleton<CExpEvent>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Create(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def StartEvent(self, bStartByCommand=True) -> None: ...

    def EndEvent(self) -> None: ...

    # public:  (we are all consenting adults here)

    def IsOn(self) -> "bool":
        return m_bOnOff

    def LoadEvent(self, pChar) -> None: ...

    def GetExpBonus(self) -> "float": ...

    # private:  (we are all consenting adults here)

    self.EXP_BONUS = 50

    self.m_bOnOff: "bool" = None

    self.m_dwWaitTickCount: "DWORD" = None

GetExpEvent = lambda : CExpEvent.GetInstance()
g_pExpEvent = GetExpEvent()

# #endif
