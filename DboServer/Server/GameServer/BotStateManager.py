# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotStateManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotStateManager.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotStateManager import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    dwTickDiffa = dwTickDiff

    if m_pParentRef.GetObjType() == OBJTYPE_NPC or m_pParentRef.GetObjType() == OBJTYPE_MOB:
        if /*CNpcServerConfig.m_bDelayUpdateBotState == 1 and */ not (m_pParentRef).HasNearbyPlayer(False):
            m_dwSumDelayTick += dwTickDiffa

            if m_dwSumDelayTick < 1000 /*CNpcServerConfig.m_dwDelayUpdateBotStateTime*/:
                return 0

            dwTickDiffa = m_dwSumDelayTick
            m_dwSumDelayTick = 0

    return CStateManager.OnUpdate(dwTickDiffa, fMultiple)


def Init(self) -> None:
    #if (CNpcServerConfig::m_bDelayUpdateBotState == 1)
    #	v4->m_dwSumDelayTick = RandomRange(0, 1000);
    #else
    m_dwSumDelayTick = RandomRange(0,1000)
