# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Casting.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotState_Casting.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_STATE_CASTING__  (preprocessor? i barely know her)
__SERVER_BOT_STATE_CASTING__ = True

from CharState import *  # noqa: F403 (it is fine)

class CBotState_Casting(CCharState):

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

    # private:  (we are all consenting adults here)

    self.m_skillId: "TBLIDX" = None
    self.m_hTarget: "HOBJECT" = None
    self.m_dwCastingTime: "DWORD" = None
    self.m_dwCastingTimeRemaining: "DWORD" = None



# #endif
