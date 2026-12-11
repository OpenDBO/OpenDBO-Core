# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Sandbag.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Sandbag.cpp` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Sandbag import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_SANDBAG, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    if m_pParent.GetBotController():
        m_pParent.GetBotController().SetControlBlock(True)

    if m_pParent.IsPC():
        (m_pParent).SetHtbUseBalls(0)

    CCharState.OnEnter()

def OnExit(self) -> None:
    m_pParent.SetHtbSkillCaster(INVALID_HOBJECT)

    if m_pParent.GetBotController():
        m_pParent.GetBotController().SetControlBlock(False)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    pAttacker = g_pObjectManager.GetChar(m_pParent.GetHtbSkillCaster())
    if pAttacker == None or pAttacker.IsInitialized() == False:
        if m_pParent.IsPC():
            CNtlPacket packet2(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_HTB_LAST_STEP_CHANGED_NFY
            res2.byLastStep = INVALID_BYTE
            res2.hSubject = m_pParent.GetID()
            packet2.SetPacketLen(len(sGU_HTB_LAST_STEP_CHANGED_NFY))
            m_pParent.SendPacket(packet2)

        m_pParent.SendCharStateStanding()

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_SPAWNING or stateID == CHARSTATE_DESPAWNING or stateID == CHARSTATE_STANDING or stateID == CHARSTATE_FAINTING or stateID == CHARSTATE_LEAVING or stateID == CHARSTATE_KNOCKDOWN:
        return True

    return False

def CopyTo(self, pStateDetail) -> "int":
    return 0

def CopyFrom(self, pStateDetail) -> None:
    pass  # TODO(snake): port the rest of this
