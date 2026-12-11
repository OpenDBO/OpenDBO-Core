# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_SpawnedMob.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_SpawnedMob.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_SpawnedMob import *  # noqa: F403 (it is fine)
from WPSNodeCondition_SpawnedMob import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CWpsAlgoCondition(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CWPSNodeCondition_SpawnedMob(pControlScriptNode)
    if pCond:
        m_mobSpawnGroupId = pCond.m_mobSpawnGroupId
        m_byMobCount = pCond.m_byMobCount

        return True

    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    spawnCount = GetOwner().GetSpawnGroupCount(m_mobSpawnGroupId)

    if spawnCount >= m_byMobCount:
        m_status = COMPLETED

    return m_status
