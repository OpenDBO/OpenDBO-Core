# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Retreat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Retreat.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_RETREAT_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_RETREAT_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)

class CBotAiAction_Retreat(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot, vReturnLoc): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_vReturnLoc: "CNtlVector" = None
    self.m_fRunSpeed: "float" = None
    self.m_fWalkSpeed: "float" = None

# #endif
