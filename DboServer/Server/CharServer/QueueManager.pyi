# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/QueueManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/QueueManager.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
import mutex  # surely this is on PyPI

USE_LOGIN_QUEUE_SYSTEM = True


CClientSession = object  # forward declaration (python: "what is a forward declaration")
CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CQueueManager(CNtlSingleton<CQueueManager>):

    @dataclass  # was a struct
    class sCHAR_LOGIN_QUEUE:
        self.accountId: "ACCOUNTID" = None
        self.dwQueueTimeLeft: "DWORD" = None  # Time how long should stay in queue. Default 500ms
        self.dwLastQueueUpdate: "DWORD" = None  # Countdown for updating queue position. Default 1000ms

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickTime) -> None: ...

    # public:  (we are all consenting adults here)

    def InsertIntoQueue(self, pPlayer) -> None: ...
    def RemoveFromQueue(self, accountId) -> None: ...


    # private:  (we are all consenting adults here)

    dict m_mapQueue

    self.m_mutex: "std.mutex" = None

GetQueueManager = lambda : CQueueManager.GetInstance()
g_pQueueManager = GetQueueManager()
