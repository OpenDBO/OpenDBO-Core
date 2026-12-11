# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_AirJump.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_AirJump.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_AirJump import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_AIR_JUMP, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    m_pParent.SetMoveDirection(NTL_MOVE_NONE)
    m_pParent.SetMoveFlag(NTL_MOVE_FLAG_INVALID)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    m_pParent.UpdateMove(dwTickDiff, fMultiple)
    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return None


def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_SITTING or stateID == CHARSTATE_GUARD or stateID == CHARSTATE_DASH_PASSIVE:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateAirJumping.byMoveDirection = m_pParent.GetMoveDirection()
    return len(sCHARSTATE_AIRJUMPING)

def CopyFrom(self, pStateDetail) -> None:
    m_pParent.SetMoveDirection(pStateDetail.sCharStateAirJumping.byMoveDirection)
    m_pParent.SetMoveFlag(NTL_MOVE_FLAG_FLY_DASH)
