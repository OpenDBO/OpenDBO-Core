# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/patchlod.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/patchlod.c` (343 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchlod.c                                                 -*
# -                                                                         -*
# -  Purpose :   General patch handling.                                    -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppatch import *  # noqa: F403 (it is fine)

from patchlod import *  # noqa: F403 (it is fine)
from patchatomic import *  # noqa: F403 (it is fine)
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

#
# _rpPatchLODAtomicDefaultSelectLOD
#
# Default lod atomic function. Calculates the lod on a linear law between
# the minimum lod and maximum lod range.
#
# Inputs :   atomice  - Pointer to atomic.
# userData - Unused user data.
# Outputs:   RwUInt32 - LOD value, between rpPATCHLODMINVALUE and
# rpPATCHLODMAXVALUE.
RwUInt32
_rpPatchLODAtomicDefaultSelectLOD( RpAtomic *atomic, RpPatchLODUserData userData __RWUNUSED__ )
    engineData: "PatchEngineData" = None

    frame: "RwFrame" = None
    ltm: "RwMatrix" = None
    camera: "RwCamera" = None
    viewMatrix: "RwMatrix" = None
    xForm: "RwMatrix" = None
    result: "RwUInt32" = None
    z: "RwReal" = None

    RWFUNCTION(RWSTRING("_rpPatchLODAtomicDefaultSelectLOD"))
    RWASSERT(None != atomic)

    # Get the engine data.
    engineData = PATCHENGINEGETDATA(RwEngineInstance)

    # Get the frame, ltm, camera, viewMatrix.
    frame = rwObjectGetParent(atomic)
    RWASSERT(None != frame)
    ltm = RwFrameGetLTM(frame)
    RWASSERT(None != ltm)
    camera = RWSRCGLOBAL(curCamera)
    RWASSERT(None != camera)
    viewMatrix = &(camera.viewMatrix)
    RWASSERT(None != viewMatrix)

    RwMatrixMultiply(xForm, ltm, viewMatrix)
    z = RwMatrixGetPos(xForm).z

    if z >= engineData.lod.range.maxRange:
        result = engineData.lod.range.minLod
    elif z <= engineData.lod.range.minRange:
        result = engineData.lod.range.maxLod
    else:
        zDiff: "RwReal" = None
        realResult: "RwReal" = None

        zDiff = z - engineData.lod.range.minRange

        realResult = zDiff * engineData.lod.cached.deltaLOD +
        engineData.lod.range.maxLod

        result = RwInt32FromRealMacro(realResult)

    RWASSERT(rpPATCHLODMINVALUE <= result)
    RWASSERT(rpPATCHLODMAXVALUE >= result)
    RWRETURN(result)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatch
# \ref RpPatchAtomicSetPatchLODCallBack is used to define a callback function
# that determines which LOD should be used to facet the specified atomic.
# This allows a custom LOD selection defined by the application.
#
# If a NULL callback is specified then a default callback is registered for
# the atomic that calculates the LOD using linear interpolation between
# a near and far range.
#
# Values beyond the range are clamped to use the max \ref rpPATCHLODMAXVALUE
# and min \ref rpPATCHLODMINVALUE LOD respectively.
#
# The format of the callback function is \ref RpPatchLODCallBack:
#
# \ref RwUInt32 (* \ref RpPatchLODCallBack)
# ( \ref RpAtomic *atomic,
# \ref RpPatchLODUserData userData );
#
# The patch plugin must be attached before using this function.
#
# \param atomic   Pointer to the atomic containing the patch mesh.
# \param callback The callback function to apply to the atomic.
# \param userData Pointer to user-supplied data to pass to the callback
# function.
#
# \return TRUE if successful: FALSE otherwise.
#
# \see RpPatchAtomicGetPatchLODCallBack
# \see RpPatchSetDefaultLODCallBackRange
# \see RpPatchGetDefaultLODCallBackRange
RwBool
def RpPatchAtomicSetPatchLODCallBack(atomic, callback, userData):
    atomicData: "PatchAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpPatchAtomicSetPatchLODCallBack"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != atomic)

    # Get the atomic data extension.
    atomicData = PATCHATOMICGETDATA(atomic)
    RWASSERT(None != atomicData)

    # If the call back is NULL we set the default call back.
    if None == callback:
        RWASSERT(None != _rpPatchLODGetDefaultCallBack())
        atomicData.lod.callback = _rpPatchLODGetDefaultCallBack()
    else:
        RWASSERT(None != callback)
        atomicData.lod.callback = callback

    # Set the call back user data.
    atomicData.lod.userData = userData

    # Make sure we have a call back - as we're just going to call it later.
    RWASSERT(None != atomicData.lod.callback)

    # Return.
    RWRETURN(True)

#
# \ingroup rppatch
# \ref RpPatchAtomicGetPatchLODCallBack is used to retrieve the atomic's
# LOD callback function.
#
# The patch plugin must be attached before using this function.
#
# \param atomic   Pointer to the atomic containing the patch mesh.
# \param callback Pointer to receive the LOD callback function.
# \param userData Pointer to receive the user-supplied data.
#
# \return TRUE if successful: FALSE otherwise.
#
# \see RpPatchAtomicSetPatchLODCallBack
# \see RpPatchSetDefaultLODCallBackRange
# \see RpPatchGetDefaultLODCallBackRange
RwBool
def RpPatchAtomicGetPatchLODCallBack(atomic, callback, userData):
    atomicData: "PatchAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpPatchAtomicGetPatchLODCallBack"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != atomic)

    # Get the atomic data extension.
    atomicData = PATCHATOMICGETCONSTDATA(atomic)
    RWASSERT(None != atomicData)

    # Return the call back function.
    if None != callback:
        *callback = atomicData.lod.callback

    # Return the user data.
    if None != userData:
        *userData = atomicData.lod.userData

    # Return.
    RWRETURN(True)

#
# \ingroup rppatch
# \ref RpPatchSetDefaultLODCallBackRange is used to setup the default LOD
# callback. The values in \ref RpPatchLODRange are used by the default
# patch atomic LOD callback.
#
# The minimum range defines the distance when the patch is at the maximum LOD.
# Atomics closer than this distance are facetted at the maximum LOD.
# The maximum range defines the distance when the patch is at the minimum LOD.
# Atomics futher than this distance are facetted at the minimum LOD.
# Atomics within the minimum and maximum range will have an LOD
# in inverse proportion to the distance from the viewer.
# The minimum and maximum values set the minimum and maximum LOD.
#
# The patch plugin must be attached before using this function.
#
# \param lodRange Pointer to the definition structure \ref RpPatchLODRange:
# \li \ref RwUInt32 minLod - Minimum LOD value.
# \li \ref RwUInt32 maxLod - Maximum LOD value.
# \li \ref RwReal minRange - Minimum LOD range.
# \li \ref RwReal maxRange - Maximum LOD range.
#
# \return TRUE if successful: FALSE otherwise.
#
# \see RpPatchAtomicSetPatchLODCallBack
# \see RpPatchAtomicGetPatchLODCallBack
# \see RpPatchGetDefaultLODCallBackRange
RwBool
def RpPatchSetDefaultLODCallBackRange(lodRange):
    engineData: "PatchEngineData" = None

    RWAPIFUNCTION(RWSTRING("RpPatchSetDefaultLODCallBackRange"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != lodRange)
    RWASSERT(0 < lodRange.minRange)
    RWASSERT(lodRange.minRange < lodRange.maxRange)
    RWASSERT(lodRange.minLod <= lodRange.maxLod)
    RWASSERT(rpPATCHLODMINVALUE <= lodRange.minLod)
    RWASSERT(rpPATCHLODMAXVALUE >= lodRange.maxLod)

    # Get the engine data.
    engineData = PATCHENGINEGETDATA(RwEngineInstance)

    # Copy the range data.
    _rpPatchLODRangeAssign(&(engineData.lod.range), lodRange)

    # Calculate the cached values.
    engineData.lod.cached.recipRange =
    ((RwReal)1.0) / (lodRange.maxRange - lodRange.minRange)
    engineData.lod.cached.deltaLOD =
    ((lodRange.minLod) - (lodRange.maxLod))
    engineData.lod.cached.deltaLOD *= engineData.lod.cached.recipRange

    # Return.
    RWRETURN(True)

#
# \ingroup rppatch
# \ref RpPatchGetDefaultLODCallBackRange is used to query the setup of the
# default LOD callback. The values returned in \ref RpPatchLODRange are used
# by the default patch atomic LOD callback.
#
# The patch plugin must be attached before using this function.
#
# \param lodRange Pointer to the query structure \ref RpPatchLODRange:
#
# \return TRUE if successful: FALSE otherwise.
#
# \see RpPatchAtomicSetPatchLODCallBack
# \see RpPatchAtomicGetPatchLODCallBack
# \see RpPatchSetDefaultLODCallBackRange
RwBool
def RpPatchGetDefaultLODCallBackRange(lodRange):
    engineData: "PatchEngineData" = None

    RWAPIFUNCTION(RWSTRING("RpPatchGetDefaultLODCallBackRange"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != lodRange)

    # Get the engine data.
    engineData = PATCHENGINEGETCONSTDATA(RwEngineInstance)

    # Copy out the range data.
    _rpPatchLODRangeAssign(lodRange, &(engineData.lod.range))

    # Return.
    RWRETURN(True)
