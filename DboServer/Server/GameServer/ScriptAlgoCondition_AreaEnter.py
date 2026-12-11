# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_AreaEnter.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_AreaEnter.cpp` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_AreaEnter import *  # noqa: F403 (it is fine)
from WPSNodeCondition_AreaEnter import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CWpsAlgoCondition(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CWPSNodeCondition_AreaEnter(pControlScriptNode)
    if pCond:
        m_vStart = pCond.m_vStart
        m_vEnd = pCond.m_vEnd
        m_vOrigin = pCond.m_vOrigin
        m_fRadius = pCond.m_fRadius
        m_bAllMember = pCond.m_bAllMember

        return True

    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    # IN CASE THIS IS CALLED BY "LOOP COND" DO NOT SET m_status. RETURN STATUS DIRECTLY TO AVOID BUG.

    if m_bAllMember:  #check all member
        bFlag = True

        pPlayer = GetOwner().GetPlayersFirst()
        while pPlayer:
            if pPlayer.GetWorldID() != GetOwner().GetWorld().GetID() or not pPlayer.IsInRange(m_vOrigin, m_fRadius):  #check if player not in world or not in range
                bFlag = False
                break

            pPlayer = GetOwner().GetPlayersNext()

        if bFlag:
            return COMPLETED
    else:  #check if at least one person is inside
        pPlayer = GetOwner().GetPlayersFirst()
        while pPlayer:
            if pPlayer.GetWorldID() == GetOwner().GetWorld().GetID() and pPlayer.IsInRange(m_vOrigin, m_fRadius):  #check if player in world && in range
                return COMPLETED

            pPlayer = GetOwner().GetPlayersNext()

    return m_status
