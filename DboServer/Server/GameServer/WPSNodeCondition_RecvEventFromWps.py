# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_RecvEventFromWps.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_RecvEventFromWps.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromWps import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_RECV_EVENT_FROM_WPS, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "wps index") == 0:
        m_wpsTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "event id") == 0:
        m_eventId = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeCondition_RecvEventFromWps: [%s] not exist \n", name)
    return False
