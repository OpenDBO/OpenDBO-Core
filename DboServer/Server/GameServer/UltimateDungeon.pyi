# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/UltimateDungeon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/UltimateDungeon.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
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

class CUltimateDungeon:

    # public:  (we are all consenting adults here)

    def __init__(self, partyId, pDungeonTbldat): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, pPlayer) -> "bool": ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetPartyID(self) -> "PARTYID":
        return m_partyId

    def GetTbldat(self) -> "sDUNGEON_TBLDAT":
        return m_pDungeonTbldat

    def GetWorld(self) -> "CWorld":
        return m_pWorld

    # public:  (we are all consenting adults here)

    def AddPlayer(self, hPlayer) -> None: ...

    def JoinDungeon(self, pPlayer) -> None: ...

    def LeaveDungeon(self, hPlayer) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_partyId: "PARTYID" = None

    self.m_pDungeonTbldat: "sDUNGEON_TBLDAT" = None

    self.m_pWorld: "CWorld" = None

    self.m_setPlayers: "set" = None
