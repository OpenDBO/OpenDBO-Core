# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/BudokaiManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/BudokaiManager.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __QUERY_BUDOKAI_MANAGER__  (preprocessor? i barely know her)
__QUERY_BUDOKAI_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI
import set  # surely this is on PyPI
from NtlBudokai import *  # noqa: F403 (it is fine)

class CBudokaiManager(CNtlSingleton<CBudokaiManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def SendInitNfy(self, hSession) -> None: ...

    def UpdateState(self, stateData) -> None: ...
    def UpdateMatchState(self, byMatchType, stateData) -> None: ...

    def JoinIndividual(self, handle, charId, fPoint, hSession) -> None: ...
    def LeaveIndividual(self, handle, charId, hSession) -> None: ...

    def TournamentIndividualAddEntry(self, wJoinId, byMatchIndex, byWinnerJoinResult, byLoserResultCondition, byLoserJoinState) -> None: ...

    def JoinTeam(self, handle, charId, wszTeamName, byMemberCount, aMembers, fPoint, aTeamInfo, hSession) -> None: ...
    def LeaveLeam(self, handle, charId, hSession) -> None: ...

    def TournamentTeamAddEntry(self, wJoinId, byMatchIndex, byWinnerJoinResult, byLoserResultCondition, byLoserJoinState) -> None: ...

    def HistoryWrite(self, byBudokaiType, byMatchType) -> None: ...

    def Clear(self) -> None: ...

    # private:  (we are all consenting adults here)

    def GenerateJoinId(self) -> "JOINID": ...
    def EraseJoinId(self, wId) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_sBudokai: "sBUDOKAI_UPDATEDB_INITIALIZE" = None

    self.m_wJoinId: "JOINID" = None
    self.m_vevJoinId: "list" = None


    std.multimap<JOINID, CHARACTERID> m_mapJoinID

    dict m_mapJoinInfo  #first = wJoinId

    dict m_mapDojoSeed  #list of dojo which already seeded


GetBudokaiManager = lambda : CBudokaiManager.GetInstance()
g_pBudokaiManager = GetBudokaiManager()

# #endif
