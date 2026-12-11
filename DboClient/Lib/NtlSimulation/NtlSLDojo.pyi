# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLDojo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLDojo.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlDojo.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 4. 16
# Abstract		:
#
# Desc			: 도장 정보

# pragma once: Python only imports a module once, so this is now a feature

# Share
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

sDBO_DOJO_BRIEF = object  # forward declaration (python: "what is a forward declaration")
sSCRAMBLE_SEAL = object  # forward declaration (python: "what is a forward declaration")


class eSCRAMBLE_TEAM(IntEnum):
    SCRAMBLE_TEAM_OFFENCE = auto()
    SCRAMBLE_TEAM_DEFENCE = auto()

    NUM_SCRAMBLE_TEAM = auto()

    INVALID_SCRAMBLE_TEAM = auto()

@dataclass  # was a struct
class sSCRAMBLE_TEAM:
    self.guildID: "GUILDID" = None
    self.byPlayerCount: "RwUInt8" = None
    self.bySealCount: "RwUInt8" = None
    self.uiScore: "RwUInt32" = None
    self.uiTotalPoint: "RwUInt32" = None
    self.awcGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
    self.tEmblemFactor: "sEmblemFactor" = None

@dataclass  # was a struct
class sSCRAMBLE_SEAL_INFO:
    self.eState: "eTOBJECT_STATE_TYPE_C" = None
    self.v2Pos: "RwV2d" = None

MAP_SCRAMBLE_SEAL = dict

@dataclass  # was a struct
class sSCRAMBLE_INFO:
    self.eDojoState: "eDBO_DOJO_STATUS" = None
    self.eAvatarTeam: "eSCRAMBLE_TEAM" = None
    self.uiScrambleDojoTableIndex: "RwUInt32" = None  #/< 도장 쟁탈전 대상인 도장의 테이블 인덱스
    self.byTeleportProposalIndex: "RwUInt8" = None
    self.mapScrambleSeal: "MAP_SCRAMBLE_SEAL" = None
    self.fLeftTime: "RwReal" = None  #/< 현재 상태에서 다음 상태까지 남은 시간

@dataclass  # was a struct
class sDOJO_INFO:
    # 기본 정보(서버와 항상 동기화 되어 있다)
    self.uiDojoTableIndex: "RwUInt32" = None
    self.guildID: "GUILDID" = None
    self.byLevel: "RwUInt8" = None
    self.tGuildMark: "sDBO_GUILD_MARK" = None


MAP_DOJO = dict

class CNtlDojo(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> None: ...
    def Destroy(self) -> None: ...

    def CreateDojo(self, pDBO_DOJO_BRIEF) -> "sDOJO_INFO": ...
    def ClearDojo(self, uiDojoTableIndex) -> None: ...
    def ClearScrambleInfo(self) -> None: ...

    def GetDojoInfo(self, uiDojoTableIndex) -> "sDOJO_INFO": ...
    def GetDojoInfo_fromGuildID(self, guildID) -> "sDOJO_INFO": ...
    def GetTeam(self, eTeam) -> "sSCRAMBLE_TEAM": ...
    def GetScramble(self) -> "sSCRAMBLE_INFO": ...

    def HandleEvents(self, msg) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_mapDojo: "MAP_DOJO" = None

    self.m_pScrambleTeam = [None] * NUM_SCRAMBLE_TEAM  # was sSCRAMBLE_TEAM[NUM_SCRAMBLE_TEAM]
    self.m_ScrambleInfo: "sSCRAMBLE_INFO" = None
