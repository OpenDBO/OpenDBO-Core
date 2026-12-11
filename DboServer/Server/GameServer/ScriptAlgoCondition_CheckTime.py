# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_CheckTime.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_CheckTime.cpp` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_CheckTime import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckTime import *  # noqa: F403 (it is fine)



def __init__(self, pObject):
    def CWpsAlgoCondition(pObject, arg1, arg2):
        m_dwWaitTime = INVALID_DWORD


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CWPSNodeCondition_CheckTime(pControlScriptNode)
    if pNode:
        m_dwWaitTime = pNode.m_dwWaitTime
        return True

    return False


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwWaitTime = UnsignedSafeDecrease<DWORD>(m_dwWaitTime, dwTickDiff)

    if m_dwWaitTime == 0:
        m_status = COMPLETED

    return m_status
