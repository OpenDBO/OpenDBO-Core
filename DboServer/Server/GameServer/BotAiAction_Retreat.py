# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Retreat.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Retreat.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Retreat import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)


def __init__(self, pBot, vReturnLoc):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_RETREAT, "BOTCONTROL_ACTION_RETREAT")
    m_vReturnLoc.operator=(vReturnLoc)
    m_fRunSpeed = 80.0  #this will change run speed down to 80% I think
    m_fWalkSpeed = 80.0  #this will change walk speed down to 80% I think


def __del__(self):
    pass  # TODO(snake): port the rest of this



def OnEnter(self) -> None:
    #CPacketSender::Send_SetCharSpeedUp(v7, pBot, v20->m_fRunSpeed, v20->m_fWalkSpeed);

    pNavMove = CBotAiAction_NavMove(GetBot(), m_vReturnLoc, True, False, CNtlVector.INVALID_XZ, CNtlVector.ZERO, INVALID_FLOAT)
    if not AddSubControlQueue(pNavMove, True):
        m_status = FAILED

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this
    #CPacketSender::Send_SetCharSpeedUp(v7, pBot, 100.0, 100.0); //change move speed back to 100% !?


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    nStatus = UpdateSubControlQueue(dwTickDiff, fMultiple)

    if nStatus == COMPLETED:
        if Dbo_CheckProbability(30):
            GetBot().HelpAlliance()

        GetBot().SetRetreat(True)
        m_status = COMPLETED

    return m_status
