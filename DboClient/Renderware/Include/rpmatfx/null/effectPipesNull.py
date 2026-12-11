# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/null/effectPipesNull.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/null/effectPipesNull.c` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ----------------------------------------------------------------------
# *
# Module  :                                                            *
# *
# Purpose :                                                            *
# *
# FX      :                                                            *
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# -   Includes                                                         -*
# ----------------------------------------------------------------------

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

# ==== RW libs includes =====
from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI

from matfx import *  # noqa: F403 (it is fine)
from effectpipes import *  # noqa: F403 (it is fine)

# ----------------------------------------------------------------------
# -   Local Types                                                      -*
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# -   Local/static Globals                                             -*
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# -   Globals across program                                           -*
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# -   Defines                                                          -*
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# -   Functions                                                        -*
# ----------------------------------------------------------------------

# --- Create and destroy pipelines ------------------------------------------
RwBool
_rpMatFXPipelinesCreate(void)
    RWFUNCTION(RWSTRING("_rpMatFXPipelinesCreate"))
    RWRETURN(True)

RwBool
_rpMatFXPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpMatFXPipelinesDestroy"))
    RWRETURN(True)

# --- Attach pipelines ------------------------------------------------------
RpAtomic *
_rpMatFXPipelineAtomicSetup(RpAtomic * atomic)
    RWFUNCTION(RWSTRING("_rpMatFXPipelineAtomicSetup"))
    RWASSERT(atomic)
    RWRETURN(atomic)

RpWorldSector *
_rpMatFXPipelineWorldSectorSetup(RpWorldSector * worldSector)
    RWFUNCTION(RWSTRING("_rpMatFXPipelineWorldSectorSetup"))
    RWASSERT(worldSector)
    RWRETURN(worldSector)

# --- Upload texture --------------------------------------------------------

# --- Device data fucntions -------------------------------------------------
RwBool
_rpMatFXSetupDualRenderState(MatFXDualData * __RWUNUSEDRELEASE__ dualData, RwRenderState __RWUNUSED__ nState)
    RWFUNCTION(RWSTRING("_rpMatFXSetupDualRenderState"))
    RWASSERT(dualData)
    RWRETURN(True)

RwTexture *
_rpMatFXSetupBumpMapTexture(const RwTexture *baseTexture, const RwTexture *effectTexture)
    texture: "RwTexture" = None
    RWFUNCTION(RWSTRING("_rpMatFXSetupBumpMapTexture"))

    texture = _rpMatFXTextureMaskCreate(baseTexture, effectTexture)

    RWRETURN(texture)
