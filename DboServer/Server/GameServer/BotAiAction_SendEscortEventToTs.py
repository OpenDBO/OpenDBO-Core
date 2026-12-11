# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SendEscortEventToTs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SendEscortEventToTs.cpp` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_SendEscortEventToTs import *  # noqa: F403 (it is fine)
from SPSNodeAction_SendEscortEventToTs import *  # noqa: F403 (it is fine)



def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_SEND_ESCORT_EVENT_TO_TS, "BOTCONTROL_ACTION_SEND_ESCORT_EVENT_TO_TS")
    m_teId = -1


def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_SendEscortEventToTs(pControlScriptNode)
    if pAction:
        m_teId = pAction.m_teId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_SendEscortEventToTs", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    ERR_LOG(LOG_BOTAI, "IMPORTANT-ERROR TO DO")
    m_status = COMPLETED
    return m_status
