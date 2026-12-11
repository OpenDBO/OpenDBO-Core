# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamoptimize.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamoptimize.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMOPTIMIZE_H  (preprocessor? i barely know her)
TEAMOPTIMIZE_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

from teamlod import *  # noqa: F403 (it is fine)
from teamtypes import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ---------------------------------------------------------------------------
# STATIC OPTIMIZATION DATA
# ---------------------------------------------------------------------------
RpTeamRenderStatic = struct RpTeamRenderStatic
@dataclass  # was a struct
class RpTeamRenderStatic:
    # #if (defined(TEAMBRIDGECLONE))
    self.localNormal: "TeamSkyUnion" = None
    self.localPosition: "TeamSkyUnion" = None
    self.localProjections = [None] * 4  # was TeamSkyUnion[4]
    self.transType: "RwUInt32" = None
    self.pad = [None] * 4  # was RwUInt8[4]
    # #endif

    self.matrices: "RwMatrix" = None
    self.player: "RpTeamPlayer" = None

# ---------------------------------------------------------------------------
# SKINNED OPTIMIZATION DATA
# ---------------------------------------------------------------------------
RpTeamRenderSkin = struct RpTeamRenderSkin
@dataclass  # was a struct
class RpTeamRenderSkin:
    # #if (!defined(TEAMMATRIXCACHECACHE))
    self.matrixCache: "RwMatrix" = None
    # #endif

    self.player: "RpTeamPlayer" = None

    # #if (defined(TEAMBRIDGECLONE))
    self.transType: "RwUInt32" = None
    # #endif

# ---------------------------------------------------------------------------
# JOINT OPTIMIZATION DATA
# ---------------------------------------------------------------------------
RpTeamOptElement = struct RpTeamOptElement
@dataclass  # was a struct
class RpTeamOptElement:
    self.numClones: "RwUInt32" = None
    self.stack: "RwUInt32" = None
    self.lodAtomic: "TeamLODAtomic" = None

    union
        staticRender: "RpTeamRenderStatic" = None
        skinRender: "RpTeamRenderSkin" = None

# ---------------------------------------------------------------------------
RpTeamOptStatic = struct RpTeamOptStatic
@dataclass  # was a struct
class RpTeamOptStatic:
    self.optimized: "RwBool" = None
    self.numElements: "RwUInt32" = None
    self.data: "RpTeamOptElement" = None

# ---------------------------------------------------------------------------
RpTeamOptSkin = struct RpTeamOptSkin
@dataclass  # was a struct
class RpTeamOptSkin:
    self.optimized: "RwBool" = None
    self.numElements: "RwUInt32" = None
    self.data: "RpTeamOptElement" = None
    self.firstSkin: "RpSkin" = None

# ---------------------------------------------------------------------------
# PATCH OPTIMIZATION DATA
# ---------------------------------------------------------------------------
RpTeamOptPatch = struct RpTeamOptPatch
@dataclass  # was a struct
class RpTeamOptPatch:
    self.optimized: "RwBool" = None

# ---------------------------------------------------------------------------
RpTeamOptElements = struct RpTeamOptElements
@dataclass  # was a struct
class RpTeamOptElements:
    # Is the present team optimized?
    self.optimized: "RwBool" = None
    # Type data.
    self.stat: "RpTeamOptStatic" = None
    self.skin: "RpTeamOptSkin" = None
    self.patch: "RpTeamOptPatch" = None
    # Locked data.

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
extern RpTeam *
_rpTeamOptimizeCreate( RpTeam *team, RwUInt32 type, RwUInt32 locked )

extern RpTeam *
_rpTeamOptimizeDestroy( RpTeam *team, RwUInt32 type, RwUInt32 locked )

extern RpTeam *
_rpTeamSetElementTypeOptimized( RpTeam *team, RwUInt32 type, RwUInt32 locked, RwBool optimized )

# #endif /* TEAMOPTIMIZE_H */
