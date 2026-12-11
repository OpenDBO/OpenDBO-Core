# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_SendEventToWps.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_SendEventToWps.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendEventToWps import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToWps import *  # noqa: F403 (it is fine)
from ObjectMsg import *  # noqa: F403 (it is fine)
from World import *  # noqa: F403 (it is fine)

def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_SendEventToWps(pControlScriptNode)
    if pAction:
        m_wpsTblidx = pAction.m_wpsTblidx
        m_eventId = pAction.m_eventId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_SendEventToWps", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_STATIC_WORLD or GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_DYNAMIC_WORLD or GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_OBJECTTRIGGER:
        pObj = GetOwner().GetWorld().GetScript(m_wpsTblidx)
        if pObj:
            pMsg: "CObjMsg_SendWpsEventToWps" = None
            pMsg.eventId = m_eventId
            pMsg.wpsTblidx = GetOwner().GetScriptID()
            pObj.OnObjectMsg(pMsg)

            m_status = COMPLETED
        else:
            #ERR_LOG(LOG_SCRIPT, "ERROR! Could not find WPS %u. Script %u", m_wpsTblidx, GetOwner()->GetScriptID());
            m_status = COMPLETED
    else:
        ERR_LOG(LOG_SCRIPT, "ERROR: GetExecuterType != WORLDPLAY_EXECUTER_STATIC_WORLD && != WORLDPLAY_EXECUTER_DYNAMIC_WORLD && != WORLDPLAY_EXECUTER_OBJECTTRIGGER. Script %u", m_wpsTblidx, GetOwner().GetScriptID())
        #	m_status = SYSTEMERROR;

    return m_status
