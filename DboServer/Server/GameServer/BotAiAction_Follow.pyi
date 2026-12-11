# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Follow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Follow.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_FOLLOW_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_FOLLOW_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

CNpcParty = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")

class CBotAiAction_Follow(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, pParty): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    def MarineType(self, pLeader) -> "int": ...
    def FormationType(self, pLeader) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_pParty: "CNpcParty" = None
    self.m_bIsAddConditionWander: "bool" = None


# #endif
