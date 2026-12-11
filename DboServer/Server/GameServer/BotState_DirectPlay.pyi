# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_DirectPlay.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotState_DirectPlay.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_STATE_DIRECTPLAY__  (preprocessor? i barely know her)
__SERVER_BOT_STATE_DIRECTPLAY__ = True

from CharState import *  # noqa: F403 (it is fine)

class CBotState_DirectPlay(CCharState):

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

    def IsValidTarget(self) -> "bool":
        return False

    # private:  (we are all consenting adults here)

    self.m_byDirectPlayType: "BYTE" = None
    self.m_directTblidx: "TBLIDX" = None



# #endif
