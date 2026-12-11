# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_RegisterBattleScene.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_RegisterBattleScene.cpp` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_RegisterBattleScene import *  # noqa: F403 (it is fine)
from SPSNodeCondition_RegisterBattleScene import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_REGISTER_BATTLE_SCENE, "BOTCONTROL_CONDITION_REGISTER_BATTLE_SCENE")
    m_ePlayType = SPS_BS_PLAY_UNLIMIT

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CSPSNodeCondition_RegisterBattleScene(pControlScriptNode)
    if pCond:
        m_ePlayType = pCond.m_ePlayType

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeCondition_RegisterBattleScene", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_status = COMPLETED
    return m_status
