# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_AIS_RecvEventFromWps.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_AIS_RecvEventFromWps.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_AIS_RecvEventFromWps import *  # noqa: F403 (it is fine)
from AISNodeCondition_RecvEventFromWPS import *  # noqa: F403 (it is fine)



def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_AIS_RECV_EVENT_FROM_WPS, "BOTCONTROL_CONDITION_AIS_RECV_EVENT_FROM_WPS")
    m_wpsTblidx = INVALID_TBLIDX
    m_eventId = INVALID_DWORD
    m_scriptnodeID = INVALID_DWORD

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CAISNodeCondition_RecvEventFromWPS(pControlScriptNode)
    if pCond:
        m_wpsTblidx = pCond.m_wpsTblidx
        m_eventId = pCond.m_eventId
        m_scriptnodeID = pControlScriptNode.GetNodeIndex()

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CAISNodeCondition_RecvEventFromWPS", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    ERR_LOG(LOG_BOTAI, "ERROR TO DO")
    return m_status

def OnObjectMsg(self, pObjMsg) -> "int":
    ERR_LOG(LOG_BOTAI, "ERROR TO DO")
    return m_status
