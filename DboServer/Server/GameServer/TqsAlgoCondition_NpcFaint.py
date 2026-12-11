# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoCondition_NpcFaint.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoCondition_NpcFaint.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoCondition_NpcFaint import *  # noqa: F403 (it is fine)
from TQSNodeCondition_NpcFaint import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoCondition_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CTQSNodeCondition_NpcFaint(pControlScriptNode)
    if pNode:
        m_npcTblidx = pNode.m_npcTblidx
        m_bTmqFail = pNode.m_bTmqFail
        return True

    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #
    # This function is COMPLETED when 1. NPC is not inside world 2. NPC is fainting.

    pNpc = GetOwner().FindNpc(m_npcTblidx)

    if pNpc == None:
        return m_status


    if pNpc.GetCurWorld() == None or pNpc.IsFainting() or not pNpc.IsInitialized():
        if m_bTmqFail:
            m_status = CHANGED

            GetOwner().GetTimeQuest().UpdateTmqFail()
        else:
            m_status = COMPLETED

    return m_status
