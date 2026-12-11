# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_RemoveNpc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_RemoveNpc.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_RemoveNpc import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_REMOVE_NPC, lpszName)
    m_eSpawnRemoveType = SPAWN_REMOVE_TYPE_DESPAWN

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_RemoveNpc.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "index") == 0:
        m_npcTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeAction_RemoveNpc: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "type") == 0:
        if _stricmp(pNode.GetValue(), "clear") == 0:
            m_eSpawnRemoveType = SPAWN_REMOVE_TYPE_CLEAR
            return CControlScriptNode.AddParam(pNode)
        if _stricmp(pNode.GetValue(), "faint") == 0:
            m_eSpawnRemoveType = SPAWN_REMOVE_TYPE_FAINT
            return CControlScriptNode.AddParam(pNode)
        if _stricmp(pNode.GetValue(), "despawn") == 0:
            m_eSpawnRemoveType = SPAWN_REMOVE_TYPE_DESPAWN
            return CControlScriptNode.AddParam(pNode)
        print("value '%s' dont exist \n", pNode.GetValue())

    print("CWPSNodeAction_RemoveNpc: [%s] not exist \n", name)
    return False
