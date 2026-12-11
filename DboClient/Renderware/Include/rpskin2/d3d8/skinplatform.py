# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d8/skinplatform.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d8/skinplatform.c` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
# \ingroup rpskind3d8features
# \page skinassembler RpSkin Matrix-blending Code
#
# \note This section only applies if the RenderWare SDK has been
# built with available assembler code. This is the default case.
#
# The matrix-blending code in the skin plugin has been changed in RWD3D8 to utilize x86
# assembler in order to increase performance in the skinning calculations.
#
# \note This assembler code does take advantage of any vector instructions available
# on the host processor.
#

#
# \ingroup rpskind3d8
# \ref RpSkinGetD3D8Pipeline
#
# Returns one of the \ref rpskin's internal platform specific pipelines.
#
# The \ref rpskin plugin must be attached before using this function.
#
# \param d3d8Pipeline Type of the requested pipeline.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
#
# \see RpSkinAtomicSetType
# \see RpSkinAtomicGetType
RxPipeline *
def RpSkinGetD3D8Pipeline(d3d8Pipeline):
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpSkinGetD3D8Pipeline"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(rpNASKIND3D8PIPELINE < d3d8Pipeline)
    RWASSERT(rpSKIND3D8PIPELINEMAX > d3d8Pipeline)

    pipeline = _rpSkinPipeline(d3d8Pipeline)

    RWRETURN(pipeline)
