# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Enter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Enter.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTSTATEENTER_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTSTATEENTER_H__ = True

from BotAiState import *  # noqa: F403 (it is fine)

class CBotAiState_Enter(CBotAiState):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...


# #endif
