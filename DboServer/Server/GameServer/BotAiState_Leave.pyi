# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Leave.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Leave.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOT_STATE_LEAVE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOT_STATE_LEAVE_H__ = True

from BotAiState import *  # noqa: F403 (it is fine)

class CBotAiState_Leave(CBotAiState):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
