# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Flee.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Flee.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Flee import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot, vFleeLoc):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_FLEE, "BOTCONTROL_ACTION_FLEE")
    m_vFleeLoc.operator=(vFleeLoc)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    #CPacketSender::Send_SetCharSpeedUp(v7, pBot, 80.0, 80.0);
    if GetBot().GetCurLoc().operator!=(m_vFleeLoc):
        pNavMove = CBotAiAction_NavMove(GetBot(), m_vFleeLoc, True, False, CNtlVector.INVALID_XZ, CNtlVector.ZERO, INVALID_FLOAT)
        if not AddSubControlQueue(pNavMove, True):
            m_status = FAILED

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this
    #CPacketSender::Send_SetCharSpeedUp(v7, pBot, 100.0, 100.0);

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return CComplexState.UpdateSubControlQueue(dwTickDiff, fMultiple)
