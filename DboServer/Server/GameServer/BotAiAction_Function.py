# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Function.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Function.cpp` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Function import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_FUNCTION, "BOTCONTROL_ACTION_FUNCTION")


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CComplexState.UpdateSubControlList(dwTickDiff, fMultiple)

    nRes = CComplexState.UpdateSubControlQueue(dwTickDiff, fMultiple)
    if nRes == COMPLETED or nRes == FAILED:
        m_status = nRes

    return m_status
