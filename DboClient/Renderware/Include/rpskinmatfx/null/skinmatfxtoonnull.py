# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfx/null/skinmatfxtoonnull.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfx/null/skinmatfxtoonnull.c` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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
from rpmatfx import *  # noqa: F403 (it is fine)
from rptoon import *  # noqa: F403 (it is fine)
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

    RWFUNCTION(RWSTRING("_rpSkinPipelinesCreate"))

    if pipes & rpSKINPIPELINESKINGENERIC:
        pipe = RxPipelineCreate()
        RWASSERT(None != pipe)

        pipe.pluginId = rwID_SKINPLUGIN
        pipe.pluginData = rpSKINTYPEGENERIC

        _rpSkinPipeline(rpSKINNULLPIPELINEGENERIC) = pipe
        RWASSERT(None != _rpSkinPipeline(rpSKINNULLPIPELINEGENERIC))

    if pipes & rpSKINPIPELINESKINMATFX:
        pipe = RxPipelineCreate()
        RWASSERT(None != pipe)

        pipe.pluginId = rwID_SKINPLUGIN
        pipe.pluginData = rpSKINTYPEMATFX

        _rpSkinPipeline(rpSKINNULLPIPELINEMATFX) = pipe
        RWASSERT(None != _rpSkinPipeline(rpSKINNULLPIPELINEMATFX))

    if pipes & rpSKINPIPELINESKINTOON:
        pipe = RxPipelineCreate()
        RWASSERT(None != pipe)

        pipe.pluginId = rwID_SKINPLUGIN
        pipe.pluginData = rpSKINTYPETOON

        _rpSkinPipeline(rpSKINNULLPIPELINETOON) = pipe
        RWASSERT(None != _rpSkinPipeline(rpSKINNULLPIPELINETOON))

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

    if None != _rpSkinPipeline(rpSKINNULLPIPELINEMATFX):
        RxPipelineDestroy(_rpSkinPipeline(rpSKINNULLPIPELINEMATFX))
        _rpSkinPipeline(rpSKINNULLPIPELINEMATFX) = None

    if None != _rpSkinPipeline(rpSKINNULLPIPELINETOON):
        RxPipelineDestroy(_rpSkinPipeline(rpSKINNULLPIPELINETOON))
        _rpSkinPipeline(rpSKINNULLPIPELINETOON) = None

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
_rpSkinPipelinesAttach( RpAtomic *atomic, RpSkinType type )
    iPipeline: "RpSkinNullPipeline" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))
    RWASSERT(None != atomic)

    # Ok we've been given a hint.
    match type:
        case rpSKINTYPEMATFX:
            iPipeline = rpSKINNULLPIPELINEMATFX
        break
        case rpSKINTYPETOON:
            iPipeline = rpSKINNULLPIPELINETOON
        break
        case _:
            # we haven't got other stuff, you get generic
            iPipeline = rpSKINNULLPIPELINEGENERIC
        break

    RWASSERT(rpSKINNULLPIPELINEMAX > iPipeline)

    pipeline = RpSkinGetNullPipeline(iPipeline)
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
