# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ScrambleBalloonHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ScrambleBalloonHelper.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ScrambleBalloonHelper.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 6. 18
# Abstract		:
#
# Desc			: 도장전 말풍선 관리자의 생성, 소멸을 주관한다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)


class ScrambleBalloonHelper(RWS.CEventHandler):
    class eBATTLE_BALLOON_STATE(IntEnum):
        BATTLE_BALLOON_STATE_NOT_CREATE = auto()
        BATTLE_BALLOON_STATE_CREATED = auto()
        BATTLE_BALLOON_STATE_FAIL_CREATE = auto()

    @dataclass  # was a struct
    class sBALLOON_INFO:
        self.eBattleBalloonState: "eBATTLE_BALLOON_STATE" = None
        self.byTickCount: "RwUInt8" = None

    MAP_PLAYER_BALLOON = dict

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...
    def ClearBalloon(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_mapPlayerBalloon: "MAP_PLAYER_BALLOON" = None
