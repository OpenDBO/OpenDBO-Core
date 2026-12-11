# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Casting.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Casting.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Casting import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_CASTING, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    if m_dwCastingTimeRemaining > 0:
        m_pParent.GetSkillManager().CancelCasting()

        CNtlPacket packet(len(sGU_SKILL_CASTING_CANCELED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_SKILL_CASTING_CANCELED_NFY
        res.handle = m_pParent.GetID()
        res.wResultCode = 500  #GAME_SUCCESS
        packet.SetPacketLen(len(sGU_SKILL_CASTING_CANCELED_NFY))
        m_pParent.Broadcast(packet)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    if m_dwCastingTimeRemaining > 0:
        m_dwCastingTimeRemaining = UnsignedSafeDecrease<DWORD>(m_dwCastingTimeRemaining, dwTickDiff)

        if m_dwCastingTimeRemaining == 0:
            m_pParent.GetSkillManager().FinishCasting()

    return None

def OnObjectMsg(self, pObjectMsg) -> "int":
    return None

def CanTransition(self, stateID) -> "bool":
    if stateID == CHARSTATE_GUARD or stateID == CHARSTATE_RIDEON or stateID == CHARSTATE_AIR_JUMP:
        return False

    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateCasting.skillId = m_skillId
    pStateDetail.sCharStateCasting.hTarget = m_hTarget
    pStateDetail.sCharStateCasting.dwCastingTime = m_dwCastingTime
    pStateDetail.sCharStateCasting.dwCastingTimeRemaining = m_dwCastingTimeRemaining

    return len(sCHARSTATE_CASTING)

def CopyFrom(self, pStateDetail) -> None:
    m_skillId = pStateDetail.sCharStateCasting.skillId
    m_hTarget = pStateDetail.sCharStateCasting.hTarget
    m_dwCastingTime = pStateDetail.sCharStateCasting.dwCastingTime
    m_dwCastingTimeRemaining = pStateDetail.sCharStateCasting.dwCastingTimeRemaining
