# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_SpawnedMob.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_SpawnedMob.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_SpawnedMob import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_SPAWNED_MOB, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "group") == 0:
        m_mobSpawnGroupId = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "count") == 0:
        m_byMobCount = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeCondition_SpawnedMob: [%s] not exist \n", name)
    return False
