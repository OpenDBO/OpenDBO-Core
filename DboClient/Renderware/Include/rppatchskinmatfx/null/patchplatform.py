# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/null/patchplatform.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/null/patchplatform.c` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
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

from patch import *  # noqa: F403 (it is fine)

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
# \ingroup rppatchnull
# \ref RpPatchGetNullPipeline
#
# Returns one of the RpPatch internal platform specific pipelines.
#
# The patch plugin must be attached before using this function.
#
# \param nullPipeline Pointer to the atomic.
#
# \return The \ref RxPipeline requested from the plugin, or NULL if the
# pipeline wasn't constructed.
#
# \see RpPatchAtomicSetType
# \see RpPatchAtomicGetType
RxPipeline *
def RpPatchGetNullPipeline(nullPipeline):
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpPatchGetNullPipeline"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(rpNAPATCHNULLPIPELINE < nullPipeline)
    RWASSERT(rpPATCHNULLPIPELINEMAX > nullPipeline)

    pipeline = _rpPatchPipeline(nullPipeline)

    RWRETURN(pipeline)
