# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_CheckMobGroup.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_CheckMobGroup.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckMobGroup import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_CHECK_MOB_GROUP, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "group") == 0:
        m_spawnGroupId = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "count") == 0:
        m_nCheckCount = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeCondition_CheckMobGroup: [%s] not exist \n", name)
    return False
