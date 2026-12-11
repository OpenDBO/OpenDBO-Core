# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DragonballScramble.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/DragonballScramble.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DRAGONBALL_SCRAMBLE_EVENT_SYSTEM__  (preprocessor? i barely know her)
__DRAGONBALL_SCRAMBLE_EVENT_SYSTEM__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)


CPlayer = object  # forward declaration (python: "what is a forward declaration")
CItem = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")

class CDragonballScramble(CNtlSingleton<CDragonballScramble>):
    @dataclass  # was a struct
    class sBALLS:
        self.bOnGround: "bool" = None
        self.hOwner: "HOBJECT" = None
        self.vLoc: "sVECTOR3" = None
        self.hHandle: "HOBJECT" = None
        self.tblidx: "TBLIDX" = None

    class eSTATE(IntEnum):
        eREFRESH = auto()  #dragon ball turn shiny and can collect them
        eSTART = auto()
        eCOOLTIME = auto()  #dragonball turned into stone message
        eEND = auto()

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Create(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTick) -> None: ...

    def StartEvent(self, bStartByCommand=True) -> None: ...

    def EndEvent(self, bForce=False) -> None: ...
    def EndEventNfy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def RequestJoin(self, pPlayer) -> None: ...

    def RequestBallLoc(self, pPlayer, bEnable) -> None: ...

    def SpawnBall(self, pPlayer, bFaint=False, bLogout=False) -> None: ...

    def PickUpBall(self, pPlayer, hHandle, tblidx) -> None: ...

    def ThrowBall(self, pPlayer, pItem) -> "bool": ...  # player discarded a ball from the inventory: put it on the ground

    # private:  (we are all consenting adults here)

    def BroadCast(self, pPacket) -> None: ...

    def SendDragonballLocation(self, pPlayer=None) -> None: ...


    # public:  (we are all consenting adults here)

    def IsOn(self) -> "bool":
        return m_bOnOff

    def GetRemainingTime(self) -> "DBOTIME": ...

    def GetJoinedCount(self) -> "size_t":
        return m_mapPlayers.size()

    def GetBallsOnGroundCount(self) -> "BYTE": ...

    def LoadEvent(self, pChar) -> None: ...

    def RefreshEvent(self, pChar) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_bOnOff: "bool" = None

    self.m_timeStart: "DBOTIME" = None

    self.m_timeEnd: "DBOTIME" = None

    self.m_dwNextUpdateTick: "DWORD" = None

    dict m_mapPlayers

    self.m_arrBalls = [None] * NTL_ITEM_MAX_DRAGONBALL  # was sBALLS[NTL_ITEM_MAX_DRAGONBALL]

GetDragonballScrambleEvent = lambda : CDragonballScramble.GetInstance()
g_pDragonballScramble = GetDragonballScrambleEvent()

# #endif
