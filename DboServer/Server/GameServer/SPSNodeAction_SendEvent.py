# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_SendEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_SendEvent.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_SendEvent import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_SEND_EVENT, lpszName)
    m_eEventType = INVALID_EVENTTYPE

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "event type") == 0:
        sub = pNode.GetValue()

        if _stricmp(sub, "unlock by quest item") == 0:
            m_eEventType = EVENT_TYPE_UNLOCK_NPC

        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_SendEvent: [%s] not exist \n", name)
    return False
