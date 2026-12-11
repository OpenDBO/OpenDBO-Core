# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Camping.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Camping.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Camping import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_CAMPING, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0


def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_GUARD or stateID == CHARSTATE_AIR_JUMP:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    return 0

def CopyFrom(self, pStateDetail) -> None:
    pass  # TODO(snake): port the rest of this
