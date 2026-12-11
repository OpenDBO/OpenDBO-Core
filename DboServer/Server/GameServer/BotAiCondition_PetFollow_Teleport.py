# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_PetFollow_Teleport.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_PetFollow_Teleport.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_PetFollow_Teleport import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_PET_FOLLOW_TELEPORT, "BOTCONTROL_CONDITION_PET_FOLLOW_TELEPORT")

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if not GetBot().IsMoveAble():
        return m_status

    if GetBot().GetObjType() != OBJTYPE_SUMMON_PET:
        m_status = FAILED
        return m_status

    pPet = CSummonPet(GetBot())
    if pPet == None:
        ERR_LOG(LOG_SYSTEM, "\"pPet\" is not CSummonPet type., GetBot() = %016x", GetBot())
        m_status = FAILED
        return m_status

    pOwner = pPet.GetOwner()
    if pOwner == None or pOwner.IsInitialized() == False:
        m_status = COMPLETED
        return m_status

    if pPet.IsInRange(pOwner, CSummonPet.TELEPORT_BEGIN_DISTANCE_IN_METERS):
        return m_status

    if GetBot().GetBotController().ChangeControlState_Teleporting(pOwner.GetWorldID(), pOwner.GetWorldTblidx(), pOwner.GetCurLoc(), pOwner.GetCurDir()):
        m_status = CHANGED
    else:
        m_status = FAILED

    return m_status
