# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_Escort.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_Escort.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_Escort import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_ESCORT, lpszName)
    m_eEscortType = INVALID_ESCORT_TYPE
    m_vDestLoc.Reset()
    m_fRadius = 0.0
    m_bRunMode = True
    m_eventID = INVALID_DWORD

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "dest x") == 0:
        m_vDestLoc.x = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "dest y") == 0:
        m_vDestLoc.y = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "dest z") == 0:
        m_vDestLoc.z = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "radius") == 0:
        m_fRadius = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "run mode") == 0:
        m_bRunMode = pNode.GetValue() != 0.0
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "event id") == 0:
        m_eventID = floor(pNode.GetValue())
        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_Escort: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "type") == 0:
        sub = pNode.GetValue()

        if _stricmp(sub, "under escort") == 0:
            m_eEscortType = ESCORT_TYPE_UNDER_ESCORT
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(sub, "target follow") == 0:
            m_eEscortType = ESCORT_TYPE_TARGET_FOLLOW
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_Calculate: sub [%s] not exist \n", sub)
        return False

    print("CSPSNodeAction_Calculate: [%s] not exist \n", name)
    return False
