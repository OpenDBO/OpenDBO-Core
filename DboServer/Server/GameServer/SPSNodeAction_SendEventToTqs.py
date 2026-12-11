# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_SendEventToTqs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_SendEventToTqs.cpp` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_SendEventToTqs import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_SEND_EVENT_TO_TQS, lpszName)
    m_eventId = INVALID_DWORD

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "event id") == 0:
        m_eventId = floor(pNode.GetValue())
        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_SendEventToTqs: [%s] not exist \n", name)
    return False
