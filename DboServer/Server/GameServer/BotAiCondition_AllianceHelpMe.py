# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_AllianceHelpMe.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_AllianceHelpMe.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_AllianceHelpMe import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_ALLIANCE_HELPME, "BOTCONTROL_CONDITION_ALLIANCE_HELPME")

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetBot().GetTargetListManager().IsCalledByHelp():
        m_status = COMPLETED
    else:
        if GetBot().ConsiderLPLow(30.0):
            if Dbo_CheckProbability(30):
                GetBot().HelpAlliance()
            m_status = COMPLETED

    return m_status
