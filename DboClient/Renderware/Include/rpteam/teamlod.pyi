# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamlod.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamlod.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMLOD_H  (preprocessor? i barely know her)
TEAMLOD_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
TeamLODAtomic = RpAtomic

RpTeamLOD = struct RpTeamLOD
@dataclass  # was a struct
class RpTeamLOD:
    self.camera: "RpTeamLODCamera" = None
    self.farRange: "RwReal" = None
    self.invFarRange: "RwReal" = None
    self.callBack: "RpTeamLODCallBack" = None
    self.data: "RpTeamLODData" = None

RpTeamPlayerLOD = struct RpTeamPlayerLOD
@dataclass  # was a struct
class RpTeamPlayerLOD:
    self.currentLOD: "RwUInt32" = None
    self.syncLODPerFrame: "RwBool" = None

# ===========================================================================
# --- Public Types ----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
RwUInt32: "extern" = None
_rpTeamLODNumOf( TeamLODAtomic element )

RwUInt32: "extern" = None
_rpTeamPlayerLODDefaultSelectLODCallBack( const RpTeam *team, RwUInt32 playerIndex, RpTeamLODData data )

# #endif /* TEAMLOD_H */
