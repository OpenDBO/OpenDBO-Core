# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Sitting.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Sitting.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Sitting import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_SITTING, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    if m_pParent.IsPC():
        m_pParent.GetBuffManager().EndSubBuff(ACTIVE_HEAL_OVER_TIME, INVALID_SYSTEM_EFFECT_CODE)
        m_pParent.GetBuffManager().EndSubBuff(ACTIVE_EP_OVER_TIME, INVALID_SYSTEM_EFFECT_CODE)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    #((void(__fastcall *)(CBot *, _QWORD))v7->m_pParent->vfptr[4].__vecDelDtor)(v7->m_pParent, dwTickTime);
    #((void(__fastcall *)(CBot *, _QWORD))v7->m_pParent->vfptr[3].SendPacket)(v7->m_pParent, v8);

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_GUARD or stateID == CHARSTATE_RIDEON or stateID == CHARSTATE_AIR_JUMP:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    return 0

def CopyFrom(self, pStateDetail) -> None:
    pass  # TODO(snake): port the rest of this
