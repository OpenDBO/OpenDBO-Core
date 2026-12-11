# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_SPS_RecvEventFromWps.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_SPS_RecvEventFromWps.cpp` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_SPS_RecvEventFromWps import *  # noqa: F403 (it is fine)
from SPSNodeCondition_RecvEventFromWps import *  # noqa: F403 (it is fine)



def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_SPS_RECV_EVENT_FROM_WPS, "BOTCONTROL_CONDITION_SPS_RECV_EVENT_FROM_WPS")
    m_bCreated = False
    m_wpsTblidx = INVALID_TBLIDX
    m_eventId = INVALID_DWORD

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CSPSNodeCondition_RecvEventFromWps(pControlScriptNode)
    if pCond:
        m_wpsTblidx = pCond.m_wpsTblidx
        m_eventId = pCond.m_eventId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeCondition_RecvEventFromWps", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    if not m_bCreated:
        if m_eventId != -1:
            GetBot().GetSpsEventMap().SetScriptEvent(m_eventId)

        m_bCreated = True

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetBot().GetSpsEventMap().IsReceived(m_eventId):
        #if(m_eventId == 897)
        #	printf("CBotAiCondition_SPS_RecvEventFromWps: received event %u \n", m_eventId);

        m_status = COMPLETED

    return m_status

def OnObjectMsg(self, pObjMsg) -> "int":
    if pObjMsg.GetID() != OBJMSG_SEND_WPS_EVENT_TO_SPS:
        return m_status

    pMsg = CObjMsg_SendWpsEventToSps(pObjMsg)
    if pMsg:
        if pMsg.eventID == m_eventId:
            #	printf("CBotAiCondition_SPS_RecvEventFromWps OnObjectMsg: received event %u \n", m_eventId);
            m_status = COMPLETED

    return m_status
