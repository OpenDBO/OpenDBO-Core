# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/null/patchnull.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatch/null/patchnull.c` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

from rppatch import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
PatchGlobals _rpPatchGlobals =
    0, /* RwInt32 engineOffset */
    0, /* RwInt32 atomicOffset */
    0, /* RwInt32 geometryOffset */
    None, /* RwFreeList *atomicFreeList */
    None, /* RwFreeList *geometryFreeList */
        { /* PatchPlatform platform */
        None, /* rpPATCHNULLPIPELINEGENERIC */
        None, /* rpPATCHNULLPIPELINEMATFX */
        None, /* rpPATCHNULLPIPELINESKINNED */
        None /* rpPATCHNULLPIPELINESKINMATFX */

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
# Create the patch pipelines.
#
# Inputs :   pipes - RwUInt32 bit-field defining which pipes to create
# rpPATCHPIPELINEGENERIC = 0x01,
# rpPATCHPIPELINESKINNED = 0x02,
# rpPATCHPIPELINEMATFX   = 0x04,
# Outputs:   RwBool - on success.
RwBool
_rpPatchPipelinesCreate(RwUInt32 pipes)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesCreate"))

    if pipes & rpPATCHPIPELINEGENERIC:
        pipe = RxPipelineCreate()
        RWASSERT(None != pipe)

        pipe.pluginId = rwID_PATCHPLUGIN
        pipe.pluginData = rpPATCHTYPEGENERIC

        _rpPatchPipeline(rpPATCHNULLPIPELINEGENERIC) = pipe
        RWASSERT(None != _rpPatchPipeline(rpPATCHNULLPIPELINEGENERIC))

    RWRETURN(True)

#
# _rpPatchPipelinesDestroy
#
# Destroy the patch pipelines.
#
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpPatchPipelinesDestroy(void)
    iPipeline: "RpPatchNullPipeline" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesDestroy"))

    while True:  # was: for(iPipeline = rpPATCHNULLPIPELINEGENERIC; iPipeline < rpPATCHNULLPIPELINEMAX; iPipeline = (RpPatchNullPipeline)(1 + (RwUInt32)iPipeline))  TODO(snake): figure out what this loop does
        if None != _rpPatchPipeline(iPipeline):
            RxPipelineDestroy(_rpPatchPipeline(iPipeline))
            _rpPatchPipeline(iPipeline) = None
        RWASSERT(None == _rpPatchPipeline(iPipeline))

    RWRETURN(True)

#
# _rpPatchPipelinesAttach
#
# Attach the correct patch pipeline to the atomic.
#
# Inputs :   atomic *   - Pointer to the atomic.
# type       - RpPatchType requested.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpPatchPipelinesAttach( RpAtomic *atomic, RpPatchType type __RWUNUSED__ )
    patchMesh: "RpPatchMesh" = None

    iPipeline: "RpPatchNullPipeline" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesAttach"))
    RWASSERT(None != atomic)

    # Get the patch mesh.
    patchMesh = RpPatchAtomicGetPatchMesh(atomic)
    RWASSERT(None != patchMesh)

    iPipeline = rpPATCHNULLPIPELINEGENERIC

    pipeline = RpPatchGetNullPipeline(iPipeline)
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
