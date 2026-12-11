# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_KeepingEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotState_KeepingEffect.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_STATE_KEEPINGEFFECT__  (preprocessor? i barely know her)
__SERVER_BOT_STATE_KEEPINGEFFECT__ = True

from CharState import *  # noqa: F403 (it is fine)

class CBotState_KeepingEffect(CCharState):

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


# #endif
