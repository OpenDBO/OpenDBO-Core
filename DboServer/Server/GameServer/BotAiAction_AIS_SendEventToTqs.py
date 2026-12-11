# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_AIS_SendEventToTqs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_AIS_SendEventToTqs.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_AIS_SendEventToTqs import *  # noqa: F403 (it is fine)
from AISNodeAction_SendEventToTQS import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_AIS_SEND_EVENT_TO_TQS, "BOTCONTROL_ACTION_AIS_SEND_EVENT_TO_TQS")
    m_eventId = INVALID_DWORD


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CAISNodeAction_SendEventToTQS(pControlScriptNode)
    if pAction:
        m_eventId = pAction.m_eventId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CAISNodeAction_SendEventToTQS", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    ERR_LOG(LOG_BOTAI, "IMPORTANT-ERROR TO DO")
    m_status = COMPLETED
    return m_status
