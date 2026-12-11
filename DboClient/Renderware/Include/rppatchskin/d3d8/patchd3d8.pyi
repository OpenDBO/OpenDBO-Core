# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/d3d8/patchd3d8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/d3d8/patchd3d8.h` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PATCHD3D8_H  (preprocessor? i barely know her)
_PATCHD3D8_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# #if (defined(__VECTORC__) && !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)))
ATOMICGETDEFAULTINSTANCEPIPELINE = lambda : None
(((rwPipeGlobals *) \ (((RwEngineInstance)) + \ (_rxPipelineGlobalsOffset))).currentAtomicPipeline)
# #endif /* (defined(__VECTORC__) .... */

# #if (!defined(ATOMICGETDEFAULTINSTANCEPIPELINE))
ATOMICGETDEFAULTINSTANCEPIPELINE = lambda : None
(RpAtomicGetDefaultPipeline())
# #endif /* (!defined(ATOMICGETDEFAULTINSTANCEPIPELINE)) */

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

PatchPlatform = struct PatchPlatform
@dataclass  # was a struct
class PatchPlatform:
    self.pipelines = [None] * rpPATCHD3D8PIPELINEMAX  # was RxPipeline[rpPATCHD3D8PIPELINEMAX]
    self.hardwareTL: "RwBool" = None
    self.use32bitsIndexBuffers: "RwBool" = None

#
# The refinement node generates new vertices and so has to interpolate
# per-vertex attributes from the original set of vertices to generate
# values for the generated vertices. It can (barycentrically)
# interpolate any number of additional 'passes' of UVs or RGBAs,
# provided that:
# (a) these extra clusters are added by the app at pipeline construction
# time through the use of RxPipelineNodeRequestCluster(),
# (b) the extra UVs/RGBAs are the last clusters added to the node, and
# (c) all the UVs come before the RGBAs (and there are no other cluster
# types sprinkled in amongst the UVs/RGBAs)
@dataclass  # was a struct
class RpNodePatchData:
    self.patchOn: "RwBool" = None
    /* patchOn */
    self.numExtraUVs: "RwInt32" = None
    /* numExtraUVs */
    self.numExtraRGBAs: "RwInt32" = None
    /* numExtraRGBAs */
    self.renderCallback: "RxD3D8AllInOneRenderCallBack" = None
    /* Render callback */
RpNodePatchData = struct RpNodePatchData

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *
    _rwD3D8PatchPipelineCreateGeneric(void)

    extern RxPipeline *
    _rwD3D8PatchPipelineCreateMatFX(void)

    extern RxPipeline *
    _rwD3D8PatchPipelineCreateSkin(void)

    extern RxPipeline *
    _rwD3D8PatchPipelineCreateSkinMatFX(void)


    void: "extern" = None
    _rxD3D8DefaultRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* _PATCHD3D8_H */
