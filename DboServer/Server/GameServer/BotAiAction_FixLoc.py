# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_FixLoc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_FixLoc.cpp` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_FixLoc import *  # noqa: F403 (it is fine)
from Utils import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)

def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_FIXLOC, "BOTCONTROL_ACTION_FIXLOC")
    m_dwTime = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    #printf("CBotAiAction_FixLoc::OnEnter() \n");
    m_dwTime = 0
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_FIXLOC, True)

def OnContinue(self) -> None:
    #printf("CBotAiAction_FixLoc::OnContinue() \n");
    m_dwTime = 0

def OnPause(self) -> None:
    #	printf("CBotAiAction_FixLoc::OnPause() \n");
    RemoveAllSubControlQueue()

def OnExit(self) -> None:
    #	printf("CBotAiAction_FixLoc::OnExit() \n");
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_FIXLOC, False)

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #	printf("CBotAiAction_FixLoc::OnUpdate() \n");
    if m_subControlQueue.GetCount():
        UpdateSubControlQueue(dwTickDiff, fMultiple)
    else:
        FixLoc(dwTickDiff)

    return m_status


def FixLoc(self, dwTickTime) -> None:
    #printf("CBotAiAction_FixLoc::FixLoc() \n");
    m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickTime)

    pBot = GetBot()
    pActionPattern = pBot.GetActionPattern()

    if pActionPattern.GetWaitTime() < m_dwTime:
        m_dwTime = 0

        if GetBot().IsMoveAble():  #not sure
            if pBot.GetCurLoc().x != pBot.GetEnterLoc().x or pBot.GetCurLoc().z != pBot.GetEnterLoc().z:
                pNavMove = CBotAiAction_NavMove(pBot, pBot.GetEnterLoc(), True, False, CNtlVector.INVALID_XZ, pBot.GetEnterDir(), INVALID_FLOAT)
                if not AddSubControlQueue(pNavMove, True):
                    ERR_LOG(LOG_BOTAI, "false == AddSubControlQueue( new CBotAiAction_NavMove() )")
                    m_status = 6
