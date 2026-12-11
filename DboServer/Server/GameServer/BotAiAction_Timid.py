# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Timid.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Timid.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Timid import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot, vDestLoc):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_TIMID, "BOTCONTROL_ACTION_TIMID")
    m_vDestLoc.operator=(vDestLoc)

def __del__(self):
    pass  # TODO(snake): port the rest of this



def OnEnter(self) -> None:
    pNavMove = CBotAiAction_NavMove(GetBot(), m_vDestLoc, True, False, CNtlVector.INVALID_XZ, CNtlVector.ZERO, INVALID_FLOAT)
    if not AddSubControlQueue(pNavMove, True):
        m_status = FAILED

def OnExit(self) -> None:
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_TIMID_MOVE, False)


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if UpdateSubControlList(dwTickDiff, fMultiple) == CHANGED:
        m_status = INACTIVATED
    elif UpdateSubControlQueue(dwTickDiff, fMultiple) == COMPLETED:
        m_status = COMPLETED

    return m_status
