# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Teleporting.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Teleporting.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOT_STATE_TELEPORTING_H__  (preprocessor? i barely know her)
__AI_DBOG_BOT_STATE_TELEPORTING_H__ = True

from BotAiState import *  # noqa: F403 (it is fine)

class CBotAiState_Teleporting(CBotAiState):

    # public:  (we are all consenting adults here)

    class eTELEPORTPROCESS(IntEnum):
        DESPAWN = 0x0
        TELEPORT = 0x1
        WORLD_ENTER_COMPLETE = 0x2
        SPAWN = 0x3
        TELEPORT_END = 0x4

    def __init__(self, pBot, worldId, worldTblidx, vTeleportLoc, vTeleportDir): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_worldId: "WORLDID" = None
    self.m_worldTblidx: "TBLIDX" = None
    self.m_vTeleportLoc: "CNtlVector" = None
    self.m_vTeleportDir: "CNtlVector" = None
    self.m_eTeleportProcess: "CBotAiState_Teleporting.eTELEPORTPROCESS" = None
    self.m_dwCharConditionFlag: "DWORD" = None
    self.m_dwTime: "DWORD" = None


# #endif
