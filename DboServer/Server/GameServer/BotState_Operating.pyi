# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Operating.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotState_Operating.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_STATE_OPERATING__  (preprocessor? i barely know her)
__SERVER_BOT_STATE_OPERATING__ = True

from CharState import *  # noqa: F403 (it is fine)

class CBotState_Operating(CCharState):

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

    # public:  (we are all consenting adults here)

    def GetTarget(self) -> "HOBJECT":
        return hTargetObject

    # private:  (we are all consenting adults here)

    self.hTargetObject: "HOBJECT" = None  # Handle of the target object
    self.dwOperateTime: "DWORD" = None  # Operating time
    self.directTblidx: "TBLIDX" = None  # production TBLIDX



# #endif
