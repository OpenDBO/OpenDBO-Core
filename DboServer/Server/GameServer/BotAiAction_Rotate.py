# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Rotate.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Rotate.cpp` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Rotate import *  # noqa: F403 (it is fine)
from SPSNodeAction_Rotate import *  # noqa: F403 (it is fine)


def __init__(self, pBot, rRotateDir):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_ROTATE, "BOTCONTROL_ACTION_ROTATE")
    m_vRotateDir.operator=(rRotateDir)

def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_ROTATE, "BOTCONTROL_ACTION_ROTATE")
    m_vRotateDir.Reset()


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CSPSNodeAction_Rotate(pControlScriptNode)
    if pNode:
        m_vRotateDir.operator=(pNode.m_vRotateDir)
        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_Rotate", pControlScriptNode)

    return False

def OnEnter(self) -> None:
    GetBot().SetCurDir(m_vRotateDir)

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return COMPLETED
