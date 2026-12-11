# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_RecvSpsEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_RecvSpsEvent.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvSpsEvent import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_RECV_SPS_EVENT, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "target index") == 0:
        m_targetTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "event id") == 0:
        m_eventID = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeCondition_RecvSpsEvent: [%s] not exist \n", name)
    return False
