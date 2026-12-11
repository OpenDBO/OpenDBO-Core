# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_ClearEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_ClearEvent.cpp` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_ClearEvent import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_CLEAR_EVENT, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "event id") == 0:
        m_eventId = floor(pNode.GetValue())
        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_ClearEvent: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "clear all") == 0:
        sub = pNode.GetValue()

        if _stricmp(sub, "true") == 0:
            m_bClearAll = True
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(sub, "false") == 0:
            m_bClearAll = False
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_ClearEvent: sub [%s] not exist \n", name)
        return False

    print("CSPSNodeAction_ClearEvent: [%s] not exist \n", name)

    return False
