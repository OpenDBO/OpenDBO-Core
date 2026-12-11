# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_wait_user.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoAction_CCBD_wait_user.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_wait_user import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    bFlag = True

    pPlayer = GetOwner().GetPlayersFirst()
    while pPlayer:
        if pPlayer.GetWorldID() != GetOwner().GetWorld().GetID() or pPlayer.GetCharStateID() == CHARSTATE_DIRECT_PLAY or pPlayer.GetCharStateID() == CHARSTATE_SPAWNING or pPlayer.GetCharStateID() == CHARSTATE_DESPAWNING or pPlayer.GetCharStateID() == CHARSTATE_TELEPORTING:
            bFlag = False
            break

        pPlayer = GetOwner().GetPlayersNext()

    if bFlag:
        m_status = COMPLETED


    return m_status
