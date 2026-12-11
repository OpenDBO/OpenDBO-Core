# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/null/skinplatform.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/null/skinplatform.c` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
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

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpskinnull
# \ref RpSkinGetNullPipeline
#
# Returns one of the RpSkins internal platform specific pipelines.
#
# The skin plugin must be attached before using this function.
#
# \param nullPipeline Type of the requested pipeline.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
#
# \see RpSkinAtomicSetType
# \see RpSkinAtomicGetType
RxPipeline *
def RpSkinGetNullPipeline(nullPipeline):
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpSkinGetNullPipeline"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(rpNASKINNULLPIPELINE < nullPipeline)
    RWASSERT(rpSKINNULLPIPELINEMAX > nullPipeline)

    pipeline = _rpSkinPipeline(nullPipeline)

    RWRETURN(pipeline)
