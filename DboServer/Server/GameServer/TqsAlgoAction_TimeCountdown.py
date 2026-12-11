# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_TimeCountdown.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_TimeCountdown.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_TimeCountdown import *  # noqa: F403 (it is fine)
from TQSNodeAction_TimeCountdown import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CTQSNodeAction_TimeCountdown(pControlScriptNode)
    if pAction:
        m_bCountdown = pAction.m_bCountdown

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CTQSNodeAction_TimeCountdown", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_bCountdown:
        GetOwner().GetTimeQuest().SetCountdownStart(time(None))
    else:
        GetOwner().GetTimeQuest().SetCountdownEnd(time(None))

    m_status = COMPLETED
    return m_status
