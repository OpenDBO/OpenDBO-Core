# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_AirDashAccel.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_AirDashAccel.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_AirDashAccel import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_AIR_DASH_ACCEL, pParent)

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
    return 0

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_SITTING or stateID == CHARSTATE_GUARD or stateID == CHARSTATE_DASH_PASSIVE or stateID == CHARSTATE_AIR_JUMP:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateAirAccel.byMoveFlag = m_pParent.GetMoveFlag()
    pStateDetail.sCharStateAirAccel.byMoveDirection = m_pParent.GetMoveDirection()
    return len(sCHARSTATE_AIRACCEL)

def CopyFrom(self, pStateDetail) -> None:
    m_pParent.SetMoveDirection(pStateDetail.sCharStateAirAccel.byMoveDirection)
    m_pParent.SetMoveFlag(pStateDetail.sCharStateAirAccel.byMoveFlag)
