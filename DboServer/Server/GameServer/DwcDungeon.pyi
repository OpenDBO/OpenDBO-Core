# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DwcDungeon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/DwcDungeon.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from DwcTable import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")
CWpsAlgoObject = object  # forward declaration (python: "what is a forward declaration")

# the system quests the dwc scripts run (dwc 1: 13000-13012, dwc 2: 13100-13109), reset on every entry and exit
# because they can only be completed once and the dwc is played many times
DWC_SYSTEM_QUEST_MIN = 13000
DWC_SYSTEM_QUEST_MAX = 13200

class eDWC_DUNGEON_STATE(IntEnum):
    DWC_DUNGEON_STATE_PROPOSAL = auto()  # every member has to accept the entry
    DWC_DUNGEON_STATE_DIRECTION = auto()  # the enter direction plays, members are teleported afterwards
    DWC_DUNGEON_STATE_PLAY = auto()
    DWC_DUNGEON_STATE_FAIL = auto()  # members are sent home once the fail wait time is over
    DWC_DUNGEON_STATE_END = auto()  # no member left, the dungeon can be deleted

class CDwcDungeon:

    @dataclass  # was a struct
    class sMEMBER:
        self.charId: "CHARACTERID" = None
        self.bAccepted: "bool" = None
        self.bInside: "bool" = None  # teleported into the dwc world
        self.returnWorldId: "WORLDID" = None
        self.vReturnLoc: "CNtlVector" = None
        self.vReturnDir: "CNtlVector" = None

    # public:  (we are all consenting adults here)

    def __init__(self, dwID, pTbldat, hNpc): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, rMembers, bProposal) -> "bool": ...

    def Destroy(self) -> None: ...

    def TickProcess(self, dwTickDiff) -> "bool": ...  # true once the dungeon can be deleted

    # public:  (we are all consenting adults here)

    def GetID(self) -> "DWORD":
        return m_dwID

    def GetTbldat(self) -> "sDWC_TBLDAT":
        return m_pTbldat

    def GetWorld(self) -> "CWorld":
        return m_pWorld

    def GetState(self) -> "BYTE":
        return m_byState

    # public:  (we are all consenting adults here)

    def Confirm(self, pPlayer, bEnter) -> None: ...

    def Fail(self) -> None: ...

    def Leave(self) -> None: ...

    def LeaveDungeon(self, pPlayer) -> None: ...

    def GetReturnLocation(self, hPlayer, rWorldId, rLoc, rDir) -> "bool": ...

    # private:  (we are all consenting adults here)

    def AddMember(self, pMember, bAccepted) -> None: ...

    def Cancel(self, wResultCode) -> None: ...

    def StartDirection(self, bDirection) -> None: ...

    def EnterWorld(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_dwID: "DWORD" = None

    self.m_pTbldat: "sDWC_TBLDAT" = None

    self.m_hNpc: "HOBJECT" = None

    self.m_pWorld: "CWorld" = None

    self.m_pScript: "CWpsAlgoObject" = None

    self.m_byState: "BYTE" = None

    self.m_dwWaitTime: "DWORD" = None

    self.m_bLeaving: "bool" = None

    dict m_mapMembers
