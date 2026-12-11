# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_SpawnedNpc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_SpawnedNpc.cpp` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_SpawnedNpc import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_SPAWNED_NPC, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "tblidx") == 0:
        m_npcTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)


    print("CWPSNodeCondition_SpawnedNpc: [%s] not exist \n", name)
    return False
