# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_Teleport.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_Teleport.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_Teleport import *  # noqa: F403 (it is fine)
from TQSNodeAction_Teleport import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CTQSNodeAction_Teleport(pControlScriptNode)
    if pNode:
        m_vLoc = pNode.m_vLoc
        m_vDir = pNode.m_vDir

        return True
    return False

def OnEnter(self) -> None:
    pPlayer = GetOwner().GetPlayersFirst()
    while pPlayer:
        if pPlayer.GetWorldID() == GetOwner().GetWorld().GetID():  #check if player not in world or not in range
            pPlayer.StartTeleport(m_vLoc, m_vDir, GetOwner().GetWorld().GetID(), TELEPORT_TYPE_TMQ_PORTAL)

        pPlayer = GetOwner().GetPlayersNext()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #Complete when everyone finish with teleporting

    pPlayer = GetOwner().GetPlayersFirst()
    while pPlayer:
        if pPlayer.GetWorldID() == GetOwner().GetWorld().GetID():  #check if player not in world or not in range
            if pPlayer.GetCharStateID() == CHARSTATE_DESPAWNING or pPlayer.GetCharStateID() == CHARSTATE_TELEPORTING or pPlayer.GetTeleportWorldID() != INVALID_WORLDID:  #check if pPlayer is still teleporting
                return m_status
        else:
            return m_status

        pPlayer = GetOwner().GetPlayersNext()

    m_status = COMPLETED
    return m_status
