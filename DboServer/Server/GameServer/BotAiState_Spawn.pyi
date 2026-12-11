# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Spawn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Spawn.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTSTATESPAWN_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTSTATESPAWN_H__ = True

from BotAiState import *  # noqa: F403 (it is fine)

class CBotAiState_Spawn(CBotAiState):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None
    self.m_dwAniTime: "DWORD" = None


# #endif
