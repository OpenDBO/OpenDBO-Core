# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Moving.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Moving.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Moving import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_MOVING, pParent)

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
    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateMoving.byMoveDirection = m_pParent.GetMoveDirection()
    pStateDetail.sCharStateMoving.byMoveFlag = m_pParent.GetMoveFlag()

    return len(sCHARSTATE_MOVING)

def CopyFrom(self, pStateDetail) -> None:
    m_pParent.SetMoveDirection(pStateDetail.sCharStateMoving.byMoveDirection)
    m_pParent.SetMoveFlag(pStateDetail.sCharStateMoving.byMoveFlag)
