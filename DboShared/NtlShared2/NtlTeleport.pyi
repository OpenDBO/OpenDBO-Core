# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlTeleport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlTeleport.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlVector import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
NTL_MAX_BIND_RADIUS = (8.0)
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------

# Teleport type
class eTELEPORT_TYPE(IntEnum):
    TELEPORT_TYPE_DEFAULT = auto()  # General situation
    TELEPORT_TYPE_GAME_IN = auto()  # When you first enter the game
    TELEPORT_TYPE_GAME_OUT = auto()  # If you leave the game
    TELEPORT_TYPE_TELEPOPO = auto()  # When using a teleoppo item
    TELEPORT_TYPE_SKILL = auto()  # When using skill such as instant movement
    TELEPORT_TYPE_NPC_PORTAL = auto()  # Using NPC portal service
    TELEPORT_TYPE_POPOSTONE = auto()  # When resurrected and summoned to Stone of the Popo
    TELEPORT_TYPE_WORLD_MOVE = auto()  # If you move from one world to another
    TELEPORT_TYPE_TMQ_WORLD_MOVE = auto()  # Entering or leaving the TMQ region
    TELEPORT_TYPE_TMQ_PORTAL = auto()  # Teleported within the TMQ region

    TELEPORT_TYPE_RANKBATTLE = auto()
    TELEPORT_TYPE_TIMEQUEST = auto()
    TELEPORT_TYPE_TUTORIAL = auto()
    TELEPORT_TYPE_BUDOKAI = auto()  # Tianhe First Ball
    TELEPORT_TYPE_MATCH = auto()  # National Ballroom Competition
    TELEPORT_TYPE_MINORMATCH = auto()  # Tianhe First Ball Promotion Teleport
    TELEPORT_TYPE_MAJORMATCH = auto()  # Tianhe First Ball Festival Teleport
    TELEPORT_TYPE_FINALMATCH = auto()  # The first ball of the world

    TELEPORT_TYPE_COMMAND = auto()
    TELEPORT_TYPE_GM = auto()
    TELEPORT_TYPE_DUNGEON = auto()
    TELEPORT_TYPE_DOJO = auto()

    TELEPORT_TYPE_SCS = auto()
    TELEPORT_TYPE_QUICK_TELEPORT = auto()
    TELEPORT_TYPE_PARTY_POPO = auto()
    TELEPORT_TYPE_DWC = auto()

    TELEPORT_TYPE_PARTY_SUMMON = auto()  # SUMMON PARTY WITH MASCOT SKILL
    TELEPORT_TYPE_GUILD_SUMMON = auto()  # SUMMON GUILD WITH MASCOT SKILL

    TELEPORT_TYPE_COUNT = auto()

    TELEPORT_TYPE_INVALID = 0xFF

    TELEPORT_TYPE_FIRST = TELEPORT_TYPE_GAME_IN
    TELEPORT_TYPE_LAST = TELEPORT_TYPE_COUNT - 1

class eDBO_REVIVAL_REQUEST_TYPE(IntEnum):
    DBO_REVIVAL_REQUEST_TYPE_TELEPORT_SOMEWHERE = 0
    DBO_REVIVAL_REQUEST_TYPE_CURRENT_POSITION = auto()

    DBO_REVIVAL_REQUEST_TYPE_COUNT = auto()

    DBO_REVIVAL_REQUEST_TYPE_FIRST = DBO_REVIVAL_REQUEST_TYPE_TELEPORT_SOMEWHERE
    DBO_REVIVAL_REQUEST_TYPE_LAST = DBO_REVIVAL_REQUEST_TYPE_COUNT - 1

# Resurrection Type
class eREVIVAL_TYPE(IntEnum):
    REVIVAL_TYPE_CURRENT_POSITION = 0  # Resurrect right from your current location
    REVIVAL_TYPE_BIND_POINT = auto()  # Move to bind location
    REVIVAL_TYPE_RESCUED = auto()  # Resurrected immediately by skill or other gm command
    REVIVAL_TYPE_SPECIFIED_POSITION = auto()  # Resurrected from the specified location

    REVIVAL_TYPE_FIRST = REVIVAL_TYPE_CURRENT_POSITION
    REVIVAL_TYPE_LAST = REVIVAL_TYPE_RESCUED
    INVALID_REVIVAL_TYPE = 0xFF

# Bind type
class eDBO_BIND_TYPE(IntEnum):
    DBO_BIND_TYPE_INITIAL_LOCATION = 0  # After the character is generated even once the state is not the bind
    DBO_BIND_TYPE_POPO_STONE = auto()  # The state of the bind position in the popostone
    DBO_BIND_TYPE_GM_TOOL = auto()  # The bind position is specified by the GM tool
    DBO_BIND_TYPE_SKILL = auto()  # Bind position specified by skill

    DBO_BIND_TYPE_FIRST = DBO_BIND_TYPE_INITIAL_LOCATION
    DBO_BIND_TYPE_LAST = DBO_BIND_TYPE_SKILL
    DBO_BIND_TYPE_INVALID = 0xFF

#-----------------------------------------------------------------------------------
# 포탈저장 최대개수
#-----------------------------------------------------------------------------------
NTL_PORTAL_MAX_COUNT = 100

DBO_TELEPORT_PROPOSAL_WAIT_TIME = 120  # Teleport proposal window maximum wait time

#new
DBO_PARTY_TELEPORT_PROPOSAL_WAIT_TIME = 60
NTL_QUICK_PORTAL_MAX_COUNT = 10
NTL_QUICK_PORTAL_FAINTED_SLOT = 0


#-----------------------------------------------------------------------------------
# #pragma pack(1)

# Server Move Information
@dataclass  # was a struct
class sSERVERTELEPORT_INFO:
    def Init(self) -> None:
        byTeleportType = INVALID_BYTE
        worldId = INVALID_WORLDID
        worldTblidx = INVALID_TBLIDX
        serverChannelId = INVALID_SERVERCHANNELID
        serverIndex = INVALID_SERVERINDEX

    self.byTeleportType: "BYTE" = None  # eTELEPORT_TYPE
    self.worldId: "WORLDID" = None
    self.worldTblidx: "TBLIDX" = None
    self.vLoc: "sVECTOR3" = None
    self.vDir: "sVECTOR3" = None
    self.serverChannelId: "SERVERCHANNELID" = None
    self.serverIndex: "SERVERINDEX" = None

@dataclass  # was a struct
class sQUICK_TELEPORT_INFO:
    self.bySlotNum: "BYTE" = None
    self.worldTblidx: "TBLIDX" = None
    self.vLoc: "sVECTOR3" = None
    self.tSaveTime: "sDBO_TIME" = None
    self.mapNameTblidx: "TBLIDX" = None

# #pragma pack()
