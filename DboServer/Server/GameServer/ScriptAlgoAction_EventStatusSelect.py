# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_EventStatusSelect.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_EventStatusSelect.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_EventStatusSelect import *  # noqa: F403 (it is fine)
from WPSNodeAction_EventStatusSelect import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_EventStatusSelect(pControlScriptNode)
    if pAction:
        m_byGroup = pAction.m_byGroup
        m_byIndex = pAction.m_byIndex

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_EventStatusSelect", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    GetOwner().UnregisterEventStatus(m_byGroup, m_byIndex)

    CNtlPacket packet(len(sGU_SERVERSCRIPT_EVENTSTATUS_SELECT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_SERVERSCRIPT_EVENTSTATUS_SELECT_NFY
    res.byGroup = m_byGroup
    res.byIndex = m_byIndex
    packet.SetPacketLen(len(sGU_SERVERSCRIPT_EVENTSTATUS_SELECT_NFY))
    GetOwner().SendToPlayers(packet)

    m_status = COMPLETED
    return m_status
