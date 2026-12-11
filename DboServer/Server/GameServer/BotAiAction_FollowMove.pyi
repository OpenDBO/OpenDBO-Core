# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_FollowMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_FollowMove.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_FOLLOWMOVE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_FOLLOWMOVE_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

CNpc = object  # forward declaration (python: "what is a forward declaration")

class CBotAiAction_FollowMove(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, hTarget, vDestLoc, bIsFormationType): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    def MarineType(self, pLeader) -> "int": ...
    def FormationType(self, pLeader) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_hTarget: "HOBJECT" = None
    self.m_dwTime: "DWORD" = None
    self.m_vDestLoc: "CNtlVector" = None
    self.m_bIsFormationType: "bool" = None


# #endif
