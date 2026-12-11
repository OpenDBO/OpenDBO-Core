# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SitDown.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SitDown.cpp` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_SitDown import *  # noqa: F403 (it is fine)
from SPSNodeAction_SitDown import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_SITDOWN, "BOTCONTROL_ACTION_SITDOWN")
    m_bSitDown = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_SitDown(pControlScriptNode)
    if pAction:
        m_bSitDown = pAction.m_bSitDown
        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_SitDown", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_bSitDown:
        GetBot().GetStateManager().ChangeCharState(CHARSTATE_SITTING, None, True)
    else:
        GetBot().GetStateManager().ChangeCharState(CHARSTATE_STANDING, None, True)

    m_status = COMPLETED
    return m_status
