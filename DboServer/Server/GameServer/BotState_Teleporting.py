# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Teleporting.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Teleporting.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Teleporting import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_TELEPORTING, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    m_pParent.Reset(CCharacterObject.NONE)

    CCharState.OnEnter()

def OnExit(self) -> None:
    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return None

def CanTransition(self, stateID) -> "bool":
    if m_pParent.IsPC() == False:
        return True

    if stateID == CHARSTATE_SPAWNING or stateID == CHARSTATE_STANDING or stateID == CHARSTATE_LEAVING:
        return True

    return False

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateTeleporting.byTeleportType = m_pParent.GetTeleportType()

    return len(sCHARSTATE_TELEPORTING)

def CopyFrom(self, pStateDetail) -> None:
    pass  # TODO(snake): port the rest of this
