# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfx/null/skinnull.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfx/null/skinnull.c` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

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

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpSkinPipelinesCreate
#
# Create the skinning pipelines.
# We create the generic pipelines by cloning the generic rendering pipelines
# and attaching the pluginId and pluginData fields to the clone.
#
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpSkinPipelinesCreate(RwUInt32 pipes)
    pipe: "RxPipeline" = None
    clone: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesCreate"))

    if pipes & rpSKINPIPELINESKINGENERIC:
        # We create the GENERIC pipe by cloning the default pipe.
        pipe = RpAtomicGetDefaultPipeline()
        RWASSERT(None != pipe)

        clone = RxPipelineClone(pipe)
        RWASSERT(None != clone)

        clone.pluginId = rwID_SKINPLUGIN
        clone.pluginData = rpSKINTYPEGENERIC

        _rpSkinPipeline(rpSKINNULLPIPELINEGENERIC) = clone
        RWASSERT(None != _rpSkinPipeline(rpSKINNULLPIPELINEGENERIC))

    RWRETURN(True)


#
# _rpSkinPipelinesDestroy
# Destroy the skinning pipelines.
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpSkinPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpSkinPipelinesDestroy"))

    if None != _rpSkinPipeline(rpSKINNULLPIPELINEGENERIC):
        RxPipelineDestroy(_rpSkinPipeline(rpSKINNULLPIPELINEGENERIC))
        _rpSkinPipeline(rpSKINNULLPIPELINEGENERIC) = None

    RWRETURN(True)


#
# _rpSkinPipelinesAttach
#
# Attach the generic skinning pipeline to an atomic.
#
# Inputs :   atomic *   - Pointer to the atomic.
# type       - RpSkinType requested.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpSkinPipelinesAttach( RpAtomic *atomic, RpSkinType type __RWUNUSED__ )
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))
    RWASSERT(None != atomic)

    pipeline = _rpSkinPipeline(rpSKINNULLPIPELINEGENERIC)
    RWASSERT(None != pipeline)

    atomic = RpAtomicSetPipeline(atomic, pipeline)
    RWASSERT(None != atomic)

    RWRETURN(atomic)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
