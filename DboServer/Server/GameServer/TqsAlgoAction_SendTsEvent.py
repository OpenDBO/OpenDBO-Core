# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_SendTsEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_SendTsEvent.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_SendTsEvent import *  # noqa: F403 (it is fine)
from TQSNodeAction_SendTsEvent import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CTQSNodeAction_SendTsEvent(pControlScriptNode)
    if pNode:
        m_eSendType = pNode.m_eSendType
        m_byTriggerType = pNode.m_byTriggerType
        m_teid = pNode.m_teid
        m_vOrigin = pNode.m_vOrigin
        m_fEffectRadius = pNode.m_fEffectRadius

        return True
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    pPlayer = GetOwner().GetPlayersFirst()
    while pPlayer:
        if pPlayer.GetWorldID() == GetOwner().GetWorld().GetID():  #check if player not in world or not in range
            pPlayer.GetQuests().GetEventMap().OnEventReceived(m_teid)

        pPlayer = GetOwner().GetPlayersNext()

    CNtlPacket packet(len(sGU_TS_UPDATE_EVENT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_TS_UPDATE_EVENT_NFY
    res.byTsType = m_byTriggerType
    res.teid = m_teid

    GetOwner().Broadcast(packet)

    m_status = COMPLETED
    return m_status
