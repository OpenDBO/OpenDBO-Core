# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_RangedAttack.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_RangedAttack.cpp` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_RangedAttack import *  # noqa: F403 (it is fine)
from BotAiAction_Look import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot, vDestLoc):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_RANGED_ATTACK_MOVE, "BOTCONTROL_RANGED_ATTACK_MOVE")
    m_dwTime = 0
    m_vDestLoc.operator=(vDestLoc)


def __del__(self):
    pass  # TODO(snake): port the rest of this



def OnEnter(self) -> None:
    RemoveAllSubControl()

    pLook = CBotAiAction_Look(GetBot(), GetBot().GetTargetHandle(), 0)
    if AddSubControlQueue(pLook, True):
        pNavMove = CBotAiAction_NavMove(GetBot(), m_vDestLoc, True, False, CNtlVector.INVALID_XZ, CNtlVector.ZERO, INVALID_FLOAT)
        if not AddSubControlQueue(pNavMove, True):
            m_status = FAILED
    else:
        m_status = FAILED

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if UpdateSubControlQueue(dwTickDiff, fMultiple) == COMPLETED:
        m_status = COMPLETED

    return m_status
