# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamplayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamplayer.h` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMPLAYER_H  (preprocessor? i barely know her)
TEAMPLAYER_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

from teamshadow import *  # noqa: F403 (it is fine)
from teamlod import *  # noqa: F403 (it is fine)
from teamskin import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
RpTeamPlayerData = struct RpTeamPlayerData
/* 12 bytes total. */
@dataclass  # was a struct
class RpTeamPlayerData:
    self.numOfPlayerElements: "RwUInt32" = None
    /* 4 bytes. */
    self.numOfPlayers: "RwUInt32" = None
    /* 4 bytes. */
    self.optimized: "RwBool" = None
    /* 4 bytes. */

class PlayerFlags(IntEnum):
    TEAMPLAYERNONE = 0x00
    TEAMPLAYERSELECTED = 0x01
    TEAMPLAYERRENDER = 0x02
    TEAMPLAYERSHADOW = 0x04
    TEAMPLAYERCLONE = 0x08
    TEAMFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
PlayerFlags = enum PlayerFlags

PlayerCallBackData = struct PlayerCallBackData
/* 12 bytes total. */
@dataclass  # was a struct
class PlayerCallBackData:
    self.preRenderCallBack: "RpTeamPlayerRenderCallBack" = None
    /* 4 bytes. */
    self.postRenderCallBack: "RpTeamPlayerRenderCallBack" = None
    /* 4 bytes. */
    self.renderData: "RpTeamRenderData" = None
    /* 4 bytes. */

# ===========================================================================
# --- Public Types ----------------------------------------------------------*
# ===========================================================================

# This structure needs to be 16 bytes aligned (for the ps2).
struct RpTeamPlayer /* 284 . 288 bytes total. */
    shadowData: "RpTeamShadowRenderData" = None
    /* 224 bytes. */
    boundingSphere: "RwSphere" = None
    /* 16 bytes. */
    flags: "RwUInt32" = None
    /* 4 bytes. */
    elementFlags: "RwUInt32" = None
    /* 4 bytes. */
    lod: "RpTeamPlayerLOD" = None
    /* 8 bytes. */
    team: "RpTeam" = None
    /* 4 bytes. */
    elements: "RwUInt32" = None
    /* 4 bytes. */
    frame: "RwFrame" = None
    /* 4 bytes. */
    # #if(defined(TEAMMATRIXCACHECACHE))
    matrixCache: "RwMatrix" = None
    /* 4 bytes. */
    # #else
    skinCache: "SkinCache" = None
    /* 12 bytes. */
    # #endif
    callBack: "PlayerCallBackData" = None
    /* 12 bytes. */
    pad = [None] * 4  # was RwUInt8[4]
    /* 4 bytes. */

# ===========================================================================
# --- Private Variables -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
extern RpTeamPlayer *
_rpTeamPlayerDestroy( RpTeamPlayer *player )

_rpTeamPlayerGetPlayerIndex = lambda player: None
((player) - (player).team.players)

# ===========================================================================
# --- Pipeline access data --------------------------------------------------*
# ===========================================================================
# #if (defined(TEAMGLOBALPOINTS))

_rpTeamPlayerRenderCurrent: "RpTeamPlayer" = None

_rpTeamPlayerGetCurrentPlayer = lambda : None
_rpTeamPlayerRenderCurrent

_rpTeamPlayerSetCurrentPlayer = lambda player: None
_rpTeamPlayerRenderCurrent = player

# #else /* (defined(TEAMGLOBALPOINTS)) */

_rpTeamPlayerGetCurrentPlayer = lambda : None
_rpTeamPlayerSetCurrentPlayer = lambda player: None

# #endif /* (defined(TEAMGLOBALPOINTS)) */

# #endif /* TEAMPLAYER_H */
