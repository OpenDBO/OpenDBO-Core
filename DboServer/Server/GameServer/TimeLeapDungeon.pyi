# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TimeLeapDungeon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TimeLeapDungeon.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from DungeonTable import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")
CWpsAlgoObject = object  # forward declaration (python: "what is a forward declaration")

# Sky dungeons share the time leap dungeon instance. Entries are limited per day, the day starts at 04:00.
SKY_DUNGEON_DAILY_ENTER_LIMIT = 4
SKY_DUNGEON_DAILY_RESET_HOUR = 4
SKY_DUNGEON_ENTER_MIN_LEVEL = 40

class CTimeLeapDungeon:

    # public:  (we are all consenting adults here)
    def __init__(self, pPlayer, pDungeonTbldat): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetOwner(self) -> "CPlayer":
        return m_pOwner

    def GetTbldat(self) -> "sDUNGEON_TBLDAT":
        return m_pDungeonTbldat

    def GetWorld(self) -> "CWorld":
        return m_pWorld

    # private:  (we are all consenting adults here)

    self.m_pOwner: "CPlayer" = None

    self.m_pDungeonTbldat: "sDUNGEON_TBLDAT" = None

    self.m_pWorld: "CWorld" = None
