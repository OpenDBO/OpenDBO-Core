# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Spawning.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotState_Spawning.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_STATE_SPAWNING__  (preprocessor? i barely know her)
__SERVER_BOT_STATE_SPAWNING__ = True

from CharState import *  # noqa: F403 (it is fine)

class CBotState_Spawning(CCharState):

    # public:  (we are all consenting adults here)
    def __init__(self, pParent): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...
    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...
    def OnObjectMsg(self, pObjectMsg) -> "int": ...
    def CanTransition(self, stateID) -> "bool": ...
    def CopyTo(self, pStateDetail) -> "int": ...
    def CopyFrom(self, pStateDetail) -> None: ...

    def IsValidTarget(self) -> "bool":
        return False


    # private:  (we are all consenting adults here)

    self.m_byTeleportType: "BYTE" = None
    self.m_bSpawnDirection: "bool" = None
    self.m_bIsFaint: "bool" = None  #if true, then client thinks the player is dead while spawn



# #endif
