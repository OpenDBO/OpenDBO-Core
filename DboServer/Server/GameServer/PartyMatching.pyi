# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PartyMatching.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/PartyMatching.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_PARTY_MATCHING_H__  (preprocessor? i barely know her)
__INC_DBOG_PARTY_MATCHING_H__ = True

from NtlParty import *  # noqa: F403 (it is fine)
from NtlSingleton import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CParty = object  # forward declaration (python: "what is a forward declaration")


# PARTY MANAGER
class CPartyMatching(CNtlSingleton<CPartyMatching>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sPARTY_MARCHING:
        self.pkParty: "CParty" = None
        self.byDifficulty: "BYTE" = None
        self.byDungeonType: "BYTE" = None
        self.byRegionType: "BYTE" = None

        def __init__(self, party, diffi, dungeontype, regiontype):
            super().__init__()  # was a C++ initializer list: pkParty(party), byDifficulty(diffi), byDungeonType(dungeontype), byRegionType(regiontype)


    dict m_map_PartyMatching


    # public:  (we are all consenting adults here)

    def LoadPartyMatchingList(self, player, byPage, byDungeonType, byRegion) -> None: ...

    def Register(self, player, byDifficulty, byDungeonType, byRegion, hItem, rankBattleWorldId) -> None: ...

    def Unregister(self, player, partyid=INVALID_PARTYID) -> None: ...

    def GetPartyInfo(self, player, partyid, byDungeonType, byRegion) -> None: ...

    def Join(self, player, partyid, byDungeonType, byRegion) -> None: ...

GetPartyMatching = lambda : CPartyMatching.GetInstance()
g_pPartyMatching = GetPartyMatching()


# #endif
