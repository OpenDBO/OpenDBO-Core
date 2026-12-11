# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_WanderMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_WanderMove.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_WANDERMOVE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_WANDERMOVE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)


class CBotAiAction_WanderMove(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, actionPatternIndex, rDestLoc, rDestDir): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_actionPatternIndex: "BYTE" = None
    self.m_vDestLoc: "CNtlVector" = None
    self.m_vDestDir: "CNtlVector" = None
    self.m_bWanderFailed: "bool" = None


# #endif
