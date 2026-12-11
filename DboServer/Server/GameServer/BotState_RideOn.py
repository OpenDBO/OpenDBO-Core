# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_RideOn.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_RideOn.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_RideOn import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_RIDEON, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    m_hTarget = INVALID_HOBJECT

    pPlayer = m_pParent
    if pPlayer:
        pPlayer.SetBusID(INVALID_HOBJECT)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    pTarget = g_pObjectManager.GetChar(m_hTarget)
    if pTarget:
        m_pParent.SetCurLoc(pTarget.GetCurLoc(), m_pParent.GetCurWorld())

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_STANDING:
        return True

    return False

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateRideOn.hTarget = m_hTarget

    return 4

def CopyFrom(self, pStateDetail) -> None:
    m_hTarget = pStateDetail.sCharStateRideOn.hTarget
