# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SendSpsEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SendSpsEvent.cpp` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_SendSpsEvent import *  # noqa: F403 (it is fine)
from SPSNodeAction_SendSpsEvent import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_SEND_SPS_EVENT, "BOTCONTROL_ACTION_SEND_SPS_EVENT")
    m_eEventType = INVALID_SPS_EVENT_TYPE
    m_byTriggerType = INVALID_BYTE
    m_eventID = INVALID_DWORD


def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_SendSpsEvent(pControlScriptNode)
    if pAction:
        m_eEventType = pAction.m_eEventType
        m_byTriggerType = pAction.m_byTriggerType
        m_eventID = pAction.m_eventID

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_SendSpsEvent", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    match m_eEventType:
        case SPS_EVENT_TYPE_TQS:
            pScript = GetBot().GetCurWorld().GetFirstScript(SSD_SCRIPT_TYPE_TQS)  #Get from world
            if pScript:
                cMsg: "CObjMsg_TqsEvent" = None
                cMsg.eventID = m_eventID
                pScript.OnObjectMsg(cMsg)
            else:
                ERR_LOG(LOG_BOTAI, "IMPORTANT-ERROR: Bot OBJTYPE %u, Tblidx %u dont have TQS script. Cant send event-id %u", GetBot().GetObjType(), GetBot().GetTblidx(), m_eventID)
        break

        case SPS_EVENT_TYPE_WPS:
            pScript = GetBot().GetFirstScript(SSD_SCRIPT_TYPE_WPS)
            if pScript:
                cMsg: "CObjMsg_SendSpsEventToWps" = None
                cMsg.eventId = m_eventID
                pScript.OnObjectMsg(cMsg)
            else:
                ERR_LOG(LOG_BOTAI, "IMPORTANT-ERROR: Bot OBJTYPE %u, Tblidx %u dont have WPS script. Cant send event-id %u", GetBot().GetObjType(), GetBot().GetTblidx(), m_eventID)
        break

        case _:
            ERR_LOG(LOG_BOTAI, "IMPORTANT-ERROR: m_eEventType '%u' not set", m_eEventType)
            break

    m_status = COMPLETED
    return m_status
