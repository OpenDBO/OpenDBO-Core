# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_KeepingEffect.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_KeepingEffect.cpp` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_KeepingEffect import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_KEEPING_EFFECT, pParent)
    m_skillId = INVALID_TBLIDX

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    m_skillId = INVALID_TBLIDX

    if m_pParent.IsPC() == False:  #only apply on PC. Otherwise if pc is in this state and use skill which has casting, then he stays forever in casting
        m_pParent.GetSkillManager().CancelCasting()  #if this not here then mobs wont use any skills anymore after using a skill which set them into keeping effect

    # in case we go into keeping-effect state while already in keeping-effect state.
    if GetNextStateID() == CHARSTATE_KEEPING_EFFECT:
        m_pParent.RemoveKeepEffectTargets()

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_GUARD or stateID == CHARSTATE_RIDEON:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateKeepingEffect.skillId = m_skillId

    return len(sCHARSTATE_KEEPING_EFFECT)

def CopyFrom(self, pStateDetail) -> None:
    m_skillId = pStateDetail.sCharStateKeepingEffect.skillId
