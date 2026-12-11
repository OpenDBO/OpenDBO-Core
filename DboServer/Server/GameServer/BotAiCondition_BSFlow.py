# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_BSFlow.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_BSFlow.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_BSFlow import *  # noqa: F403 (it is fine)
from SPSNodeCondition_BSFlow import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_BS_FLOW, "BOTCONTROL_CONDITION_BS_FLOW")


def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CSPSNodeCondition_BSFlow(pControlScriptNode)
    if pCond:

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeCondition_BSFlow", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_status = COMPLETED
    return m_status
