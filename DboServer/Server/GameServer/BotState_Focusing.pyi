# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Focusing.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotState_Focusing.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_STATE_FOCUSING__  (preprocessor? i barely know her)
__SERVER_BOT_STATE_FOCUSING__ = True

from CharState import *  # noqa: F403 (it is fine)

class CBotState_Focusing(CCharState):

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

    self.m_dwTime: "DWORD" = None



# #endif
