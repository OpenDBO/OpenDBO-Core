# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_AIS_SendEventToWps.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_AIS_SendEventToWps.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_AIS_SendEventToWps import *  # noqa: F403 (it is fine)
from AISNodeAction_SendEventToWPS import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_AIS_SEND_EVENT_TO_WPS, "BOTCONTROL_ACTION_AIS_SEND_EVENT_TO_WPS")
    m_wpsTblidx = INVALID_TBLIDX
    m_eventId = INVALID_DWORD


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CAISNodeAction_SendEventToWPS(pControlScriptNode)
    if pAction:
        m_wpsTblidx = pAction.m_wpsTblidx
        m_eventId = pAction.m_eventId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CAISNodeAction_SendEventToWPS", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    ERR_LOG(LOG_BOTAI, "IMPORTANT-ERROR: ERROR TO DO")
    m_status = COMPLETED
    return m_status
