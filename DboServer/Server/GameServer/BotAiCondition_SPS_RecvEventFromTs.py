# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_SPS_RecvEventFromTs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_SPS_RecvEventFromTs.cpp` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_SPS_RecvEventFromTs import *  # noqa: F403 (it is fine)
from SPSNodeCondition_RecvEventFromTs import *  # noqa: F403 (it is fine)



def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_SPS_RECV_EVENT_FROM_TS, "BOTCONTROL_CONDITION_SPS_RECV_EVENT_FROM_TS")
    m_bCreated = False
    m_byTriggerType = INVALID_BYTE
    m_teId = -1

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CSPSNodeCondition_RecvEventFromTs(pControlScriptNode)
    if pCond:
        m_byTriggerType = pCond.m_byTriggerType
        m_teId = pCond.m_teId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeCondition_RecvEventFromTs", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    if not m_bCreated:
        if m_teId != -1:
            GetBot().GetSpsEventMap().SetScriptEvent(m_teId)

        m_bCreated = True

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetBot().GetSpsEventMap().IsReceived(m_teId):
        m_status = COMPLETED

    return m_status

def OnObjectMsg(self, pObjMsg) -> "int":
    if pObjMsg.GetID() == OBJMSG_TRIGGER_EVENT:
        pEvt = CObjMsg_TriggerEvent(pObjMsg)
        if pEvt:
            if pEvt.byTriggerType == m_byTriggerType and pEvt.teid == m_teId:
                m_status = COMPLETED

    return m_status
