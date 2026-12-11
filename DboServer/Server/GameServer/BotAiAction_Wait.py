# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Wait.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Wait.cpp` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Wait import *  # noqa: F403 (it is fine)
from SPSNodeAction_Wait import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_WAIT, "BOTCONTROL_ACTION_WAIT")
    m_dwTime = 0
    m_dwWaitTime = INVALID_DWORD
    m_eEventType = INVALID_SPS_EVENT_TYPE
    m_eventID = INVALID_DWORD
    m_bSetCondCount = False
    m_bOperationAND = True
    m_nCondCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_Wait(pControlScriptNode)
    if pAction:
        m_dwWaitTime = pAction.m_dwWaitTime
        m_eventID = pAction.m_eventID
        m_eEventType = pAction.m_eEventType
        m_bOperationAND = pAction.m_bOperationAND
        m_bSetCondCount = False
        m_nCondCount = 0

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_Wait", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    if not m_bSetCondCount:
        m_nCondCount = m_subControlList.GetCount()
        m_bSetCondCount = True

        if m_eventID != INVALID_DWORD:
            GetBot().GetSpsEventMap().SetScriptEvent(m_eventID)

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickDiff)

    if m_nCondCount:
        CComplexState.UpdateSubControlList(dwTickDiff, fMultiple)
        if m_bOperationAND:
            if m_subControlList.GetCount() == 0:
                m_status = COMPLETED
        elif m_nCondCount != m_subControlList.GetCount():
            m_status = COMPLETED
    else:
        if GetBot().GetSpsEventMap().IsReceived(m_eventID):
            m_status = COMPLETED
        elif m_dwWaitTime != INVALID_DWORD and m_dwTime >= m_dwWaitTime:
            m_status = COMPLETED

    return m_status

def OnObjectMsg(self, pObjMsg) -> "int":
    if m_nCondCount:
        CComplexState.OnObjectMsg(pObjMsg)
    elif m_eventID != INVALID_DWORD:
        match m_eEventType:
            case SPS_EVENT_TYPE_TS:
                if pObjMsg.GetID() == OBJMSG_TRIGGER_EVENT:
                    pTrig = check_cast<CObjMsg_TriggerEvent *>(pObjMsg)
                    if pTrig:
                        if pTrig.teid == m_eventID:
                            m_status = COMPLETED
            break
            case SPS_EVENT_TYPE_TQS:
                if pObjMsg.GetID() == OBJMSG_TQS_EVENT:
                    pTqs = CObjMsg_TqsEvent(pObjMsg)
                    if pTqs:
                        if pTqs.eventID == m_eventID:
                            m_status = COMPLETED
            break
            case SPS_EVENT_TYPE_WPS:
                if pObjMsg.GetID() == OBJMSG_WPS_EVENT:
                    pWps = check_cast<CObjMsg_WpsEvent *>(pObjMsg)
                    if pWps:
                        if pWps.eventID == m_eventID:
                            m_status = COMPLETED
            break

            case _:
                ERR_LOG(LOG_SCRIPT, "m_eEventType not set %u", m_eEventType)
                break

    return m_status
