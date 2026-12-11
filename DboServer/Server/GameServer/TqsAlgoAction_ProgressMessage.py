# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_ProgressMessage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_ProgressMessage.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_ProgressMessage import *  # noqa: F403 (it is fine)
from TQSNodeAction_ProgressMessage import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CTQSNodeAction_ProgressMessage(pControlScriptNode)
    if pNode:
        m_eProgressType = pNode.m_eProgressType
        m_eMessageType = pNode.m_eMessageType
        m_byMessageValue = pNode.m_byMessageValue

        return True
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    GetOwner().GetTimeQuest().SetStage(m_byMessageValue)

    if m_eProgressType == PROGRESS_MESSAGE_TYPE_TMQ:
        if m_eMessageType == TIMEQUEST_PROGRESS_MESSAGE_TYPE_START:
            GetOwner().GetTimeQuest().SetState(TIMEQUEST_GAME_STATE_STAGE_READY)
    else:
        if m_eMessageType == TIMEQUEST_PROGRESS_MESSAGE_TYPE_START:
            GetOwner().GetTimeQuest().SetState(TIMEQUEST_GAME_STATE_STAGE_START)
        elif m_eMessageType == TIMEQUEST_PROGRESS_MESSAGE_TYPE_CLEAR:
            GetOwner().GetTimeQuest().SetState(TIMEQUEST_GAME_STATE_STAGE_FINISH)

    CNtlPacket packet(len(sGU_PROGRESS_MESSAGE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PROGRESS_MESSAGE_NFY
    res.byMessageType = m_eMessageType
    res.byMessageValue = m_byMessageValue
    res.byProgressType = m_eProgressType
    GetOwner().Broadcast(packet)

    m_status = COMPLETED
    return m_status
