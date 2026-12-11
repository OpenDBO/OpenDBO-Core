# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Operating.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Operating.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Operating import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_OPERATING, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    return None

def OnObjectMsg(self, pObjectMsg) -> "int":
    return None

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_SITTING or stateID == CHARSTATE_GUARD or stateID == CHARSTATE_RIDEON or stateID == CHARSTATE_AIR_JUMP:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateOperating.hTargetObject = hTargetObject
    pStateDetail.sCharStateOperating.dwOperateTime = dwOperateTime
    pStateDetail.sCharStateOperating.directTblidx = directTblidx
    return len(sCHARSTATE_OPERATING)

def CopyFrom(self, pStateDetail) -> None:
    hTargetObject = pStateDetail.sCharStateOperating.hTargetObject
    dwOperateTime = pStateDetail.sCharStateOperating.dwOperateTime
    directTblidx = pStateDetail.sCharStateOperating.directTblidx
