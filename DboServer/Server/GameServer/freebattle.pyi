# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/freebattle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/freebattle.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_FREEBATTLE_MANAGER__  (preprocessor? i barely know her)
__SERVER_FREEBATTLE_MANAGER__ = True

from NtlVector import *  # noqa: F403 (it is fine)
from NtlSingleton import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

CPlayer = object  # forward declaration (python: "what is a forward declaration")


@dataclass  # was a struct
class sFreeBattle:
    self.uiInvitor: "CHARACTERID" = None
    self.uiTarget: "CHARACTERID" = None
    self.vRefereeLoc: "sVECTOR3" = None
    self.dwStartTick: "QWORD" = None
    self.bIsStart: "bool" = None


class CFreeBattleManager(CNtlSingleton<CFreeBattleManager>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    self.m_dwFreeBattleID: "DWORD" = None
    self.m_vFreeBattleIDVec: "list" = None

    dict m_map_Freebattle

    # public:  (we are all consenting adults here)

    def CreateFreeBattle(self, invitor, target) -> None: ...
    def DeleteFreeBattle(self, dwFreeBattleID) -> None: ...

    def BeginFreeBattle(self, dwFreeBattleID) -> "bool": ...
    def EndFreeBattle(self, dwFreeBattleID, uiWinner) -> None: ...

    def ReturnFreeBattle(self, dwFreeBattleID) -> "sFreeBattle": ...

    def IsOutsideFreebattle(self, player) -> "bool": ...

GetFreeBattleManager = lambda : CFreeBattleManager.GetInstance()
g_pFreeBattleManager = GetFreeBattleManager()

# #endif
