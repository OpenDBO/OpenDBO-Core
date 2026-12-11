# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/d3d9/patchd3d9.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/d3d9/patchd3d9.c` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from nodeD3D9patchatomicinstance import *  # noqa: F403 (it is fine)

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
        None, /* RxPipeline *pipeline generic */
        None, /* RxPipeline *pipeline matfx */
        None, /* RxPipeline *pipeline skin */
        None, /* RxPipeline *pipeline skinmatfx */
    ,
    False, /* Hardware T&L */
    False /* Can use 32bits indices */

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
# Create the patch pipelines.
# Inputs :   pipes - RwUInt32 bit-field defining which pipes to create
# rpPATCHPIPELINEGENERIC = 0x01,
# rpPATCHPIPELINESKINNED = 0x02,
# rpPATCHPIPELINEMATFX   = 0x04,
# Outputs:   RwBool - on success.
RwBool
_rpPatchPipelinesCreate(RwUInt32 pipes __RWUNUSED__)
    d3d9Caps: "D3DCAPS9" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesCreate"))

    for i in range(0, rpPATCHD3D9PIPELINEMAX):
        _rpPatchGlobals.platform.pipelines[i] = None


    _rpPatchGlobals.platform.pipelines[rpPATCHD3D9PIPELINEGENERIC] =
    _rwD3D9PatchPipelineCreateGeneric()

    _rpPatchGlobals.platform.pipelines[rpPATCHD3D9PIPELINEMATFX] =
    _rwD3D9PatchPipelineCreateMatFX()

    _rpPatchGlobals.platform.pipelines[rpPATCHD3D9PIPELINESKINNED] =
    _rwD3D9PatchPipelineCreateSkin()

    _rpPatchGlobals.platform.pipelines[rpPATCHD3D9PIPELINESKINMATFX] =
    _rwD3D9PatchPipelineCreateSkinMatFX()

    RWASSERT(None != _rpPatchGlobals.platform.pipelines)

    d3d9Caps = RwD3D9GetCaps()

    _rpPatchGlobals.platform.hardwareTL =
    ((d3d9Caps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0)

    _rpPatchGlobals.platform.use32bitsIndexBuffers =
    (_rpPatchGlobals.platform.hardwareTL and (d3d9Caps.VertexShaderVersion & 0xffff) >= 0x0101)

    RWRETURN(True)

#
# _rpPatchPipelinesDestroy
# Destroy the patch pipelines.
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpPatchPipelinesDestroy(void)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesDestroy"))

    for i in range(0, rpPATCHD3D9PIPELINEMAX):
        if None != _rpPatchGlobals.platform.pipelines[i]:
            RxPipelineDestroy(_rpPatchGlobals.platform.pipelines[i])
            _rpPatchGlobals.platform.pipelines[i] = None

    RWRETURN(True)

#
# \ingroup rppatchd3d9
# \ref RpPatchGetD3D9Pipeline returns a pointer to the \ref RxPipeline that has
# been created for the specific type of patch renderer. \e d3d9Pipeline can
# be one of \ref RpPatchD3D9Pipeline.
#
# The \ref rppatch plugin must be attached before using this function.
#
# \param d3d9Pipeline \ref RpPatchD3D9Pipeline
#
# \return Pointer to the \ref RxPipeline associated with the specified patch renderer.
#
# \see RpPatchAtomicSetType
# \see RpPatchAtomicGetType
RxPipeline *
def RpPatchGetD3D9Pipeline(d3d9Pipeline):
    RWAPIFUNCTION(RWSTRING("RpPatchGetD3D9Pipeline"))
    RWASSERT(d3d9Pipeline < rpPATCHD3D9PIPELINEMAX)

    RWRETURN(_rpPatchGlobals.platform.pipelines[d3d9Pipeline])

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
