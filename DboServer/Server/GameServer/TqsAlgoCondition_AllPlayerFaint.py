# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoCondition_AllPlayerFaint.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoCondition_AllPlayerFaint.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)
from TQSNodeCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoCondition_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CTQSNodeCondition_AllPlayerFaint(pControlScriptNode)
    if pCond:
        m_bTmqFail = pCond.m_bTmqFail

        return True

    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    pPlayer = GetOwner().GetPlayersFirst()
    while pPlayer:
        if not pPlayer.IsFainting():
            return m_status

        pPlayer = GetOwner().GetPlayersNext()

    if m_bTmqFail:
        m_status = CHANGED

        GetOwner().GetTimeQuest().UpdateTmqFail()
    else:
        m_status = COMPLETED


    return m_status
