# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_Despawn.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_Despawn.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiState_Despawn import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiState(pBot, BOTCONTROL_DESPAWN, "BOTCONTROL_DESPAWN")
    m_dwTime = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickDiff)
    if m_dwTime >= 5000:
        GetBot().GetBotController().ChangeControlState_Leave()
        m_status = COMPLETED

    return m_status
