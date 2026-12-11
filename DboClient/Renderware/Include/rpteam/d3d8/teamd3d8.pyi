# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamd3d8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamd3d8.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMD3D8_H  (preprocessor? i barely know her)
TEAMD3D8_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from teamstaticd3d8 import *  # noqa: F403 (it is fine)
from teamskind3d8 import *  # noqa: F403 (it is fine)
from teammatfxd3d8 import *  # noqa: F403 (it is fine)
from teamshadowd3d8 import *  # noqa: F403 (it is fine)

TEAMSHADOWALLINONE = /* Render shadows as all in one. */
TEAMSHADOWSPRIVATELOOPx = /* Render shadows all together. */

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
class TeamD3D8PipeId(IntEnum):
    TEAMD3D8PIPEID_NAPIPE = 0
    TEAMD3D8PIPEID_STATIC = auto()
    TEAMD3D8PIPEID_SKINNED = auto()
    TEAMD3D8PIPEID_STATIC_MATFX = auto()
    TEAMD3D8PIPEID_SKINNED_MATFX = auto()
    TEAMD3D8PIPEID_STATIC_SHADOW = auto()
    TEAMD3D8PIPEID_SKINNED_SHADOW = auto()
    TEAMD3D8PIPEID_MAX = auto()

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

void: "extern" = None
_rpTeamD3D8SetRenderPipeline(RxPipeline *pipe, TeamD3D8PipeId pipeId)

# #endif /* TEAMD3D8_H */
