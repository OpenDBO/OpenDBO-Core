# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_SendEventToWps.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_SendEventToWps.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToWps import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_SEND_EVENT_TO_WPS, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_SendEventToWps.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "wps index") == 0:
        m_wpsTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "event id") == 0:
        m_eventId = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeAction_SendEventToWps: [%s] not exist \n", name)
    return False
