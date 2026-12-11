# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Confusion.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Confusion.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_Confusion import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_CONFUSION, "BOTCONTROL_CONDITION_CONFUSION")


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetBot().IsActionStatusFlag(BOT_ACTIONSTATUS_CONFUSED) or not GetBot().GetStateManager().IsCharCondition(CHARCOND_CONFUSED):
        if GetBot().IsActionStatusFlag(BOT_ACTIONSTATUS_CONFUSED):
            if not GetBot().GetStateManager().IsCharCondition(CHARCOND_CONFUSED):
                GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_CONFUSED, False)
                #	GetBot()->ChangeTarget(INVALID_HOBJECT); //when enable this, then mob stops attacking
    else:
        GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_CONFUSED, True)

    return m_status
