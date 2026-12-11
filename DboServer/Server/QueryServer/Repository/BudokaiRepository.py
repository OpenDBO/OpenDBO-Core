# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/BudokaiRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/BudokaiRepository.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BudokaiRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def LoadBudokaiState(self) -> "smart_ptr<QueryResult>":
    return GetLogDB.Query("SELECT * FROM budokai")

def InsertWinnerIndividual(self, wSeasonCount, byBudokaiType, byMatchType, winnerCharId) -> None:
    GetLogDB.Execute("INSERT INTO budokai_winners (budokai_number,type,match_type,winner_char_id_1) VALUES (%u, %u, %u, %u)", wSeasonCount, byBudokaiType, byMatchType, winnerCharId)

def InsertWinnerTeam(self, wSeasonCount, byBudokaiType, byMatchType, winnerCharId1, winnerCharId2, winnerCharId3, winnerCharId4, winnerCharId5) -> None:
    GetLogDB.Execute("INSERT INTO budokai_winners (budokai_number,type,match_type,winner_char_id_1,winner_char_id_2,winner_char_id_3,winner_char_id_4,winner_char_id_5) VALUES (%u, %u, %u, %u, %u, %u, %u, %u)", wSeasonCount, byBudokaiType, byMatchType, winnerCharId1, winnerCharId2, winnerCharId3, winnerCharId4, winnerCharId5)

def UpdateSeasonCount(self, wSeasonCount) -> None:
    GetLogDB.Execute("UPDATE budokai SET season_count=%u", wSeasonCount)
