# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_Information.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_Information.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_Information import *  # noqa: F403 (it is fine)
from TQSNodeAction_Information import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CTQSNodeAction_Information(pControlScriptNode)
    if pNode:
        m_eInfoType = pNode.m_eInfoType
        return True
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CNtlPacket packet(len(sGU_TIMEQUEST_INFORMATION_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_TIMEQUEST_INFORMATION_NFY
    res.byInfoType = m_eInfoType

    GetOwner().Broadcast(packet)

    m_status = COMPLETED
    return m_status
