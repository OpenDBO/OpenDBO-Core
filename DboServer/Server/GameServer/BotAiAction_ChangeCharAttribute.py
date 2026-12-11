# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_ChangeCharAttribute.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_ChangeCharAttribute.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_ChangeCharAttribute import *  # noqa: F403 (it is fine)
from SPSNodeAction_ChangeCharAttribute import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_CHANGE_CHAR_ATTRIBUTE, "BOTCONTROL_ACTION_CHANGE_CHAR_ATTRIBUTE")
    m_bUseNickname = False
    m_nicknameTblidx = INVALID_TBLIDX
    m_bySizeRate = 0
    m_byImmortalMode = 0


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return m_status

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_ChangeCharAttribute(pControlScriptNode)
    if pAction:
        m_bUseNickname = pAction.m_bUseNickname
        m_nicknameTblidx = pAction.m_nicknameTblidx
        m_bySizeRate = pAction.m_bySizeRate
        m_byImmortalMode = pAction.m_byImmortalMode

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_ChangeCharAttribute", pControlScriptNode)
    return False
