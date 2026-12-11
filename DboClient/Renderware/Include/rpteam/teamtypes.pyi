# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teamtypes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teamtypes.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMTYPES_H  (preprocessor? i barely know her)
TEAMTYPES_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Platform specific extention -------------------------------------------*
# ===========================================================================
# #if (defined(SKY2_DRVMODEL_H))
from sky2.teamskytypes import *  # noqa: F403 (it is fine)
# #endif

#
# We define the following extension to support open and closing of
# rendering pipelines.
#
# I've disabled this for the PS2 as it renders with all in one pipes.

# #if (!defined(SKY2_DRVMODEL_H))
# #if (!defined(GCN_DRVMODEL_H))
TEAMPIPEEXTENSIONS = True
# #endif /* (!defined(GCN_DRVMODEL_H)) */
TEAMGLOBALPOINTS = True
# #endif /* (!defined(SKY2_DRVMODEL_H)) */

# ===========================================================================
# --- Public Types ----------------------------------------------------------*
# ===========================================================================

# If a platform hasn't defined the Unions, we define then here.
# #if (!defined(TEAMSKYUNION))
TeamSkyUnion = struct TeamSkyUnion
@dataclass  # was a struct
class TeamSkyUnion:
    struct
        v: "RwV3d" = None
# #endif /* (!defined(TEAMSKYUNION)) */

# #if (!defined(TEAMSKYMATRIXUNION))
TeamSkyMatrixUnion = struct TeamSkyMatrixUnion
@dataclass  # was a struct
class TeamSkyMatrixUnion:
    self.matrix: "RwMatrix" = None
# #endif /* (!defined(TEAMSKYMATRIXUNION)) */

# ===========================================================================
# --- Public Global Variables -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

# #endif /* TEAMTYPES_H */
