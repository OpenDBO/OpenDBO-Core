# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_CheckMobGroup.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_CheckMobGroup.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_CheckMobGroup import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckMobGroup import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CWpsAlgoCondition(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CWPSNodeCondition_CheckMobGroup(pControlScriptNode)
    if pCond:
        m_spawnGroupId = pCond.m_spawnGroupId
        m_nCheckCount = pCond.m_nCheckCount

        return True

    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_nCheckCount == 0:  #if 0 then check if whole spawned mob group has been killed
        if GetOwner().GetSharedSpawnGroupCount(m_spawnGroupId) == 0:
            #	NTL_PRINT(PRINT_APP, "m_spawnGroupId %u dwCount %u m_nCheckCount %u nCount %u \n", m_spawnGroupId, dwCount, m_nCheckCount, nCount);
            m_status = COMPLETED
    else:
        if GetOwner().GetSharedRemovedSpawnGroupCount(m_spawnGroupId) >= m_nCheckCount:
            #	NTL_PRINT(PRINT_APP, "m_spawnGroupId %u dwCount %u m_nCheckCount %u nCount %u \n", m_spawnGroupId, dwCount, m_nCheckCount, nCount);
            m_status = COMPLETED

    return m_status
