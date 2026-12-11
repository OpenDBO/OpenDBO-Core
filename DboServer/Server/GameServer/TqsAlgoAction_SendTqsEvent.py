# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_SendTqsEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_SendTqsEvent.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_SendTqsEvent import *  # noqa: F403 (it is fine)
from TQSNodeAction_SendTqsEvent import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CTQSNodeAction_SendTqsEvent(pControlScriptNode)
    if pNode:
        m_eObjType = pNode.m_eObjType
        m_targetTblidx = pNode.m_targetTblidx
        m_eventID = pNode.m_eventID

        return True
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    match m_eObjType:
        case OBJTYPE_NPC:
            pNpc = GetOwner().FindNpc(m_targetTblidx)
            if pNpc and pNpc.IsInitialized():
                pMsg: "CObjMsg_TqsEvent" = None
                pMsg.eventID = m_eventID
                pNpc.OnObjectMsg(pMsg)

                m_status = COMPLETED
            else:
                ERR_LOG(LOG_SCRIPT, "cant find npc %u", m_targetTblidx)
        break

        case _:
            ERR_LOG(LOG_SCRIPT, "m_eObjType '%u' not set", m_eObjType)
            break

    return m_status
