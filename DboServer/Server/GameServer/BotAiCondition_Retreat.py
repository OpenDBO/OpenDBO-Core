# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Retreat.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Retreat.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_Retreat import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from BotAiState import *  # noqa: F403 (it is fine)
from BotAiAction_Retreat import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_RETREAT, "BOTCONTROL_CONDITION_RETREAT")
    m_dwTime = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickDiff)

    if m_dwTime < 1000:
        return m_status

    m_dwTime = 0

    if not GetBot().IsMoveAble():  #not sure vfptr[7].GetName
        return m_status

    if not GetBot().ConsiderLPLow(30.0):
        return m_status

    if not Dbo_CheckProbability(60):
        return m_status

    vRetreatLoc: "CNtlVector" = None
    bResultCode = False

    if GetBot().IsInRange(GetBot().GetEnterLoc(), 4.0):
        bResultCode = GetBot().ConsiderRetreatFleeLoc(vRetreatLoc, 20.0, 40.0)
    else:
        bResultCode = GetBot().ConsiderRetreatLoc(vRetreatLoc, 20.0, 40.0)

    if bResultCode:
        pCurState = GetBot().GetBotController().GetCurrentState()
        if pCurState:
            pRetreat = CBotAiAction_Retreat(GetBot(), vRetreatLoc)
            if not pCurState.AddSubControlQueue(pRetreat, True):
                m_status = FAILED

        m_status = COMPLETED

    return m_status
