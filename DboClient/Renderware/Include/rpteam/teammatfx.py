# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/teammatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/teammatfx.c` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)
from rpteam import *  # noqa: F403 (it is fine)

from teammatfx import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

#
#
#
# CUSTOM FAST MATFX
#
#

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================
static RpMaterial *
def TeamMatFXEffectsEnabled(material, ptr):
    flags: "RpMatFXMaterialFlags" = None
    effects: "RwBool" = None

    RWFUNCTION(RWSTRING("TeamMatFXEffectsEnabled"))
    RWASSERT(None != material)
    RWASSERT(None != ptr)

    effects = ptr

    flags = RpMatFXMaterialGetEffects(material)

    if rpMATFXEFFECTNULL != flags:
        # The following effects have no support at the moment.
        RWASSERT(flags != rpMATFXEFFECTBUMPMAP)
        RWASSERT(flags != rpMATFXEFFECTBUMPENVMAP)

        *effects = True
        RWRETURN(None)

    RWRETURN(material)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

# ---------------------- ATTACH PIPELINE -------------------------------
RpAtomic *
_rpTeamMatFXAttachPipeline(RpAtomic *atomic, RpTeamElementType type)
    pipeline = None
    geometry: "RpGeometry" = None
    flags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpTeamMatFXAttachPipeline"))
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    flags = RpGeometryGetFlags(geometry)

    pipeline = _rpTeamMatFXGetPipeline(type, (flags & rpGEOMETRYTEXTURED2))
    RWASSERT(None != pipeline)

    # Need to attach the custom pipeline.
    atomic = RpAtomicSetPipeline(atomic, pipeline)
    RWASSERT(None != atomic)

    RWRETURN(atomic)
# ----------------------------------------------------------------------

# ---------------------- FIND EFFECTS ----------------------------------
RwBool
_rpTeamMatFXEffectsEnabled(RpAtomic *atomic)
    effects = False
    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("_rpTeamMatFXEffectsEnabled"))
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    geometry = RpGeometryForAllMaterials( geometry, TeamMatFXEffectsEnabled, (void *)&effects )
    RWASSERT(None != geometry)

    RWRETURN(effects)
# ----------------------------------------------------------------------

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
