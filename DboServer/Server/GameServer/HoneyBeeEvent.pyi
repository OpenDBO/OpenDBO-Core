# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HoneyBeeEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/HoneyBeeEvent.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __HONEY_BEE_EVENT_SYSTEM__  (preprocessor? i barely know her)
__HONEY_BEE_EVENT_SYSTEM__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)


CMonster = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CHoneyBeeEvent(CNtlSingleton<CHoneyBeeEvent>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def StartEvent(self, byHours=3) -> None: ...

    def EndEvent(self) -> None: ...

    def LoadEvent(self, hSession) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTick) -> None: ...

    def Update(self, pMob, pPlayer) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_bOn: "bool" = None

    self.m_timeStart: "DBOTIME" = None

    self.m_timeEnd: "DBOTIME" = None

    self.m_dwNextUpdateTick: "DWORD" = None

    self.m_nMonsterSummoned: "int" = None


GetHoneyBeeEvent = lambda : CHoneyBeeEvent.GetInstance()
g_pHoneyBeeEvent = GetHoneyBeeEvent()

# #endif
