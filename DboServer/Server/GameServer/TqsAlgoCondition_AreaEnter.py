# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoCondition_AreaEnter.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoCondition_AreaEnter.cpp` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoCondition_AreaEnter import *  # noqa: F403 (it is fine)
from TQSNodeCondition_AreaEnter import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoCondition_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CTQSNodeCondition_AreaEnter(pControlScriptNode)
    if pCond:
        m_vStart = pCond.m_vStart
        m_vEnd = pCond.m_vEnd
        m_vOrigin = pCond.m_vOrigin
        m_fRadius = pCond.m_fRadius
        m_bAllMember = pCond.m_bAllMember
        m_dwTimeLimit = pCond.m_dwTimeLimit
        m_bTmqFail = pCond.m_bTmqFail

        return True

    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_bAllMember:  #check all member
        bFlag = True

        pPlayer = GetOwner().GetPlayersFirst()
        while pPlayer:
            if pPlayer.GetWorldID() != GetOwner().GetWorld().GetID() or not pPlayer.IsInRange(m_vOrigin, m_fRadius):  #check if player not in world or not in range
                bFlag = False
                break

            pPlayer = GetOwner().GetPlayersNext()

        if bFlag:
            m_status = COMPLETED
    else:  #check if at least one person is inside
        pPlayer = GetOwner().GetPlayersFirst()
        while pPlayer:
            if pPlayer.GetWorldID() == GetOwner().GetWorld().GetID() and pPlayer.IsInRange(m_vOrigin, m_fRadius):  #check if player in world && in range
                m_status = COMPLETED
                break

            pPlayer = GetOwner().GetPlayersNext()

    if m_status == COMPLETED and m_bTmqFail:
        GetOwner().GetTimeQuest().UpdateTmqFail()

    return m_status
