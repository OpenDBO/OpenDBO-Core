# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Follow_Teleport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Follow_Teleport.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_FOLLOWTELEPORT_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_FOLLOWTELEPORT_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)

CNpcParty = object  # forward declaration (python: "what is a forward declaration")

class CBotAiCondition_Follow_Teleport(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, pParty): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_pParty: "CNpcParty" = None


# #endif
