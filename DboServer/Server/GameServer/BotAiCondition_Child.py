# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Child.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Child.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_Child import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_CHILD, "BOTCONTROL_CONDITION_CHILD")


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    nStatusList = CComplexState.UpdateSubControlList(dwTickDiff, fMultiple)
    nStatusQueue = CComplexState.UpdateSubControlQueue(dwTickDiff, fMultiple)
    if nStatusList != COMPLETED or nStatusQueue != COMPLETED:
        if nStatusList == FAILED or nStatusQueue == FAILED:
            m_status = FAILED
    else:
        m_status = COMPLETED
    return m_status
