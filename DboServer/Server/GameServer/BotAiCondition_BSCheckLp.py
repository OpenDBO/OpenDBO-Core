# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_BSCheckLp.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_BSCheckLp.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_BSCheckLp import *  # noqa: F403 (it is fine)
from SPSNodeCondition_BSCheckLp import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_BS_CHECK_LP, "BOTCONTROL_CONDITION_BS_CHECK_LP")
    m_byMaxPercent = 100
    m_byMinPercent = 0
    m_bIsInRange = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CSPSNodeCondition_BSCheckLp(pControlScriptNode)
    if pCond:
        m_byMaxPercent = pCond.m_byMaxPercent
        m_byMinPercent = pCond.m_byMinPercent
        m_bIsInRange = pCond.m_bIsInRange

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeCondition_BSCheckLp", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetBot().GetMaxLP() > 0:
        byLpInPercent = floor(GetBot().GetCurLpInPercent())
        if m_bIsInRange:
            if m_byMinPercent <= byLpInPercent and m_byMaxPercent >= byLpInPercent:
                return 9
        elif m_byMinPercent >= byLpInPercent or m_byMaxPercent <= byLpInPercent:
            return 9

        return 10

    ERR_LOG(LOG_BOTAI, "0 >= GetBot()->GetMaxLP()")

    return 6
