# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d9/teamd3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d9/teamd3d9.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMD3D9_H  (preprocessor? i barely know her)
TEAMD3D9_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from teamstaticd3d9 import *  # noqa: F403 (it is fine)
from teamskind3d9 import *  # noqa: F403 (it is fine)
from teammatfxd3d9 import *  # noqa: F403 (it is fine)
from teamshadowd3d9 import *  # noqa: F403 (it is fine)

TEAMSHADOWALLINONE = /* Render shadows as all in one. */
TEAMSHADOWSPRIVATELOOPx = /* Render shadows all together. */

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
class TeamD3D9PipeId(IntEnum):
    TEAMD3D9PIPEID_NAPIPE = 0
    TEAMD3D9PIPEID_STATIC = auto()
    TEAMD3D9PIPEID_SKINNED = auto()
    TEAMD3D9PIPEID_STATIC_MATFX = auto()
    TEAMD3D9PIPEID_SKINNED_MATFX = auto()
    TEAMD3D9PIPEID_STATIC_SHADOW = auto()
    TEAMD3D9PIPEID_SKINNED_SHADOW = auto()
    TEAMD3D9PIPEID_MAX = auto()

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

void: "extern" = None
_rpTeamD3D9SetRenderPipeline(RxPipeline *pipe, TeamD3D9PipeId pipeId)

# #endif /* TEAMD3D9_H */
