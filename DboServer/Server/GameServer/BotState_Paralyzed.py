# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Paralyzed.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Paralyzed.cpp` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Paralyzed import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_PARALYZED, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    if m_pParent.GetBotController():
        m_pParent.GetBotController().SetControlBlock(True)

    CCharState.OnEnter()

def OnExit(self) -> None:
    if m_pParent.GetBotController():
        m_pParent.GetBotController().SetControlBlock(False)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    #
    # - Can not get knocked down when paralyzed

    if stateID == CHARSTATE_KNOCKDOWN:
        return False

    if m_pParent.IsPC():
        if stateID == CHARSTATE_DESPAWNING or stateID == CHARSTATE_STANDING or stateID == CHARSTATE_FAINTING or stateID == CHARSTATE_LEAVING or stateID == CHARSTATE_TELEPORTING or stateID == CHARSTATE_FOCUSING or stateID == CHARSTATE_CASTING or stateID == CHARSTATE_SKILL_AFFECTING or stateID == CHARSTATE_STUNNED or stateID == CHARSTATE_SLEEPING or stateID == CHARSTATE_SANDBAG or stateID == CHARSTATE_DIRECT_PLAY:
            return True
    else:
        return True

    return False

def CopyTo(self, pStateDetail) -> "int":
    return 0

def CopyFrom(self, pStateDetail) -> None:
    pass  # TODO(snake): port the rest of this
