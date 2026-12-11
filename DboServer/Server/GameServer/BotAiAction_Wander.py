# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Wander.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Wander.cpp` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Wander import *  # noqa: F403 (it is fine)
from Utils import *  # noqa: F403 (it is fine)
from BotAiAction_WanderMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_WANDER, "BOTCONTROL_ACTION_WANDER")
    m_dwTime = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    m_dwTime = 0
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_WANDER, True)

def OnContinue(self) -> None:
    m_dwTime = 0

def OnPause(self) -> None:
    RemoveAllSubControlQueue()

def OnExit(self) -> None:
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_WANDER, False)

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_subControlQueue.GetCount() > 0:
        UpdateSubControlQueue(dwTickDiff, fMultiple)
    else:
        Wander(dwTickDiff)

    return m_status


def Wander(self, dwTickTime) -> None:
    pBot = GetBot()
    pActionPattern = pBot.GetActionPattern()

    if pBot.HasNearbyPlayer(False):
        if pActionPattern.GetWaitTime():
            pActionPattern.SendUnitIdx()
            m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickTime)

            if pActionPattern.GetWaitTime() > m_dwTime:
                return

            m_dwTime = 0
        else:
            if pActionPattern.IsActionMove():
                if pBot.IsMoveAble():  # NOT SURE vfptr[7].GetName
                    CNtlVector rDestLoc(pBot.GetCurLoc())

                    if pBot.ConsiderWanderLoc(rDestLoc):
                        if pBot.GetCurLoc() != rDestLoc:
                            pWanderMove = CBotAiAction_WanderMove(pBot, pActionPattern.GetActionPatternIndex(), rDestLoc, CNtlVector.ZERO)
                            if not AddSubControlQueue(pWanderMove, True):
                                self.m_status = FAILED
                                return
        pActionPattern.ForwardActionPatternIndex()
