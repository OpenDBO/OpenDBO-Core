# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SPSEnd.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SPSEnd.cpp` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_SPSEnd import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_SPSEND, "BOTCONTROL_ACTION_SPSEND")


def __del__(self):
    pass  # TODO(snake): port the rest of this



def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    GetBot().SetPlayScriptEnd(True)
    #printf("CBotAiAction_SPSEnd: %u \n", GetBot()->GetPlayScript());
    m_status = COMPLETED
    return m_status
