# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DragonballHunt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/DragonballHunt.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DRAGONBALL_HUNT_EVENT_SYSTEM__  (preprocessor? i barely know her)
__DRAGONBALL_HUNT_EVENT_SYSTEM__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)


CGameObject = object  # forward declaration (python: "what is a forward declaration")

class CDragonballHunt(CNtlSingleton<CDragonballHunt>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Create(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTick) -> None: ...

    def StartEvent(self, bStartByCommand=True) -> None: ...

    def EndEvent(self) -> None: ...

    def IncDragonballDrop(self) -> None:
        m_dwDragonballDropCount += 1

    def InsertMob(self, hId) -> None:
        m_setMonsters.insert(hId)
    def EraseMob(self, hId) -> None:
        m_setMonsters.erase(hId)

    # public:  (we are all consenting adults here)

    def IsOn(self) -> "bool":
        return m_bOnOff

    def LoadEvent(self, pChar) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_bOnOff: "bool" = None

    self.m_timeStart: "DBOTIME" = None

    self.m_timeEnd: "DBOTIME" = None

    self.m_dwNextUpdateTick: "DWORD" = None

    self.m_dwDragonballDropCount: "DWORD" = None

    self.m_setMonsters: "set" = None

GetDragonballHuntEvent = lambda : CDragonballHunt.GetInstance()
g_pDragonballHuntEvent = GetDragonballHuntEvent()

# #endif
