# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_DirectPlay.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_DirectPlay.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_DirectPlay import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_DIRECT_PLAY, pParent)
    m_byDirectPlayType = INVALID_BYTE
    m_directTblidx = INVALID_TBLIDX

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    CCharState.OnEnter()

def OnExit(self) -> None:
    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return None

def CanTransition(self, stateID) -> "bool":
    if m_pParent.IsPC():
        if stateID == CHARSTATE_SPAWNING or stateID == CHARSTATE_DESPAWNING or stateID == CHARSTATE_STANDING:
            return True
    else:
        return True

    return False

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateDirectPlay.byDirectPlayType = m_byDirectPlayType
    pStateDetail.sCharStateDirectPlay.directTblidx = m_directTblidx
    return len(sCHARSTATE_DIRECT_PLAY)

def CopyFrom(self, pStateDetail) -> None:
    m_byDirectPlayType = pStateDetail.sCharStateDirectPlay.byDirectPlayType
    m_directTblidx = pStateDetail.sCharStateDirectPlay.directTblidx
