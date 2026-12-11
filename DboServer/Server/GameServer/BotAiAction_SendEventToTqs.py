# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SendEventToTqs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SendEventToTqs.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_SendEventToTqs import *  # noqa: F403 (it is fine)
from SPSNodeAction_SendEventToTqs import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_SEND_EVENT_TO_TQS, "BOTCONTROL_ACTION_SEND_EVENT_TO_TQS")
    m_eventId = INVALID_DWORD


def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_SendEventToTqs(pControlScriptNode)
    if pAction:
        m_eventId = pAction.m_eventId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_SendEventToTqs", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    ERR_LOG(LOG_BOTAI, "IMPORTANT-ERROR TO DO")
    m_status = COMPLETED
    return m_status
