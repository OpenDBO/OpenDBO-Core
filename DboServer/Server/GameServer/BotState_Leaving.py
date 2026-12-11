# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Leaving.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Leaving.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Leaving import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_LEAVING, pParent)
    byLeavingType = INVALID_BYTE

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
    return None

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_AIR_JUMP:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateLeaving.byLeavingType = byLeavingType

    return len(sCHARSTATE_LEAVING)

def CopyFrom(self, pStateDetail) -> None:
    byLeavingType = pStateDetail.sCharStateLeaving.byLeavingType
