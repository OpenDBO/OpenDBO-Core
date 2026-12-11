# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/BudokaiRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/BudokaiRepository.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)

class CBudokaiRepository(CNtlSingleton<CBudokaiRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def LoadBudokaiState(self) -> "smart_ptr<QueryResult>": ...

    def InsertWinnerIndividual(self, wSeasonCount, byBudokaiType, byMatchType, winnerCharId) -> None: ...
    def InsertWinnerTeam(self, wSeasonCount, byBudokaiType, byMatchType, winnerCharId1, winnerCharId2, winnerCharId3, winnerCharId4, winnerCharId5) -> None: ...

    def UpdateSeasonCount(self, wSeasonCount) -> None: ...


GetBudokaiRepository = lambda : CBudokaiRepository.GetInstance()
g_pBudokaiRepository = GetBudokaiRepository()
