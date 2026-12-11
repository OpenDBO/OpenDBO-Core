# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph.h` (503 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RPDMORPH_H  (preprocessor? i barely know her)
RPDMORPH_H = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

# #if ((defined(GCN_DRVMODEL_H) || \
defined(XBOX_DRVMODEL_H)))
from dmorphplatformapi import *  # noqa: F403 (it is fine)
# #endif

# ---- start: ./dmorph.h----
#
# \defgroup rpdmorph RpDMorph
# \ingroup deltamorphing
#
# Delta Morphing Plugin for RenderWare Graphics.
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    extern RwBool RpDMorphPluginAttach( void )

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# ---- end: ./dmorph.h----
# ---- start: ./dmphanim.h----
rpDMORPHNULLFRAME = ((RwUInt32)~0)
# --- rpDMorphFrame ---------------------------------------------------------
#
# Animation frame.
rpDMorphFrame = struct rpDMorphFrame

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphFrame:
    # Ordering must be maintained here for stream compatibility

    # --- Interpolation data ---
    self.startValue: "RwReal" = None
    self.endValue: "RwReal" = None
    self.duration: "RwReal" = None
    # --- Utility data ---
    self.recipDuration: "RwReal" = None
    # --- Linking ---
    self.nextFrame: "RwUInt32" = None
# #endif /* (!defined(DOXYGEN)) */

# --- rpDMorphFrameSequence -------------------------------------------------
#
# A linked sequence of animation frames.
rpDMorphFrameSequence = struct rpDMorphFrameSequence

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphFrameSequence:
    self.numFrames: "RwUInt32" = None
    self.frames: "rpDMorphFrame" = None

# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpdmorph
# \struct RpDMorphAnimation
# Contains frame sequences for animating delta
# morph target objects.
# This should be considered an opaque type.
# Use the RpDMorphAnimation API
# functions to access.
RpDMorphAnimation = struct RpDMorphAnimation

# --- RpDMorphAnimation -----------------------------------------------------
#
# An array of animation sequences, one for each morph target.
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpDMorphAnimation:
    self.numDMorphTargets: "RwUInt32" = None
    self.frameSequences: "rpDMorphFrameSequence" = None
# #endif /* (!defined(DOXYGEN)) */
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ===========================================================================
    # --- Plugin API Functions --------------------------------------------------*
    # ===========================================================================

    # --- Animation Functions --------------------------------------------------
    extern RpDMorphAnimation *
    RpDMorphAnimationCreate(RwUInt32 numDMorphTargets)

    extern RpDMorphAnimation *
    RpDMorphAnimationDestroy(RpDMorphAnimation *anim)

    RwUInt32: "extern" = None
    RpDMorphAnimationGetNumDMorphTargets(RpDMorphAnimation *animation)

    # Animation Frames
    extern RpDMorphAnimation *
    RpDMorphAnimationCreateFrames(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 numFrames)

    extern RpDMorphAnimation *
    RpDMorphAnimationDestroyFrames(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex)

    RwUInt32: "extern" = None
    RpDMorphAnimationGetNumFrames(RpDMorphAnimation *animation, RwUInt32 dMorphTargetIndex)

    # Stream I/O
    extern RpDMorphAnimation *
    RpDMorphAnimationStreamRead(RwStream *stream)

    extern RpDMorphAnimation *
    RpDMorphAnimationStreamWrite(RpDMorphAnimation *animation, RwStream *stream)

    RwUInt32: "extern" = None
    RpDMorphAnimationStreamGetSize(RpDMorphAnimation *animation)

    extern RpDMorphAnimation *
    RpDMorphAnimationRead(const RwChar *filename)

    extern RpDMorphAnimation *
    RpDMorphAnimationWrite(RpDMorphAnimation *animation, const RwChar *filename)

    # --- Animation Frame Functions --------------------------------------------
    #
    # These functions work on the DMorphAnimationFrame level.
    # Each Frame can have a reference to the next Frame for the
    # DMorphTarget.
    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetNext(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwUInt32 nextFrame )

    RwUInt32: "extern" = None
    RpDMorphAnimationFrameGetNext(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSet(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal startValue, RwReal endValue, RwReal duration, RwUInt32 nextFrame )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetStartValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal startValue )

    RwReal: "extern" = None
    RpDMorphAnimationFrameGetStartValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetEndValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal endValue )

    RwReal: "extern" = None
    RpDMorphAnimationFrameGetEndValue(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    extern RpDMorphAnimation *
    RpDMorphAnimationFrameSetDuration(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex, RwReal duration )

    RwReal: "extern" = None
    RpDMorphAnimationFrameGetDuration(RpDMorphAnimation *anim, RwUInt32 dMorphTargetIndex, RwUInt32 frameIndex )

    # #ifdef __cplusplus
# #endif /* __cplusplus */
# ---- end: ./dmphanim.h----
# ---- start: ./dmphintp.h----
# --- RpDMorphInterpolator --------------------------------------------------
#
# Data holding current position in an animation.
rpDMorphInterpolator = struct rpDMorphInterpolator

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphInterpolator:
    self.animation: "RpDMorphAnimation" = None
    self.animTime: "RwReal" = None
    self.currFrames: "rpDMorphFrame" = None
    self.currTimes: "RwReal" = None
    self.loopCallBack: "RpAtomicCallBack" = None
    self.loopCallBackData: "void" = None
# #endif /* (!defined(DOXYGEN)) */

# --- rpDMorphAtomicData ---------------------------------------------------
#
# This is an extension to RpAtomic.
rpDMorphAtomicData = struct rpDMorphAtomicData

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphAtomicData:
    # --- Morph state data ---
    self.values: "RwReal" = None

    # --- Animation interpolator ---
    self.interpolator: "rpDMorphInterpolator" = None

    # --- Render callback chaining ---
    self.defRenderCallBack: "RpAtomicCallBackRender" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpdmorph
# \ref RpDMorphType defines the different ways a dmorph atomic can
# be rendered. Once a dmorph \ref RpGeometry has been attached to
# an \ref RpAtomic the atomic must be setup with the correct dmorph
# rendering pipeline with \ref RpDMorphAtomicSetType.
class RpDMorphType(IntEnum):
    rpNADMORPHTYPE = 0
    /**<Invalid DMorph pipeline.           */ = auto()
    rpDMORPHTYPEGENERIC = 1
    /**<Generic DMorph rendering.          */ = auto()
    rpDMORPHTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpDMorphType = enum RpDMorphType

# ===========================================================================
# --- Macros ----------------------------------------------------------------*
# ===========================================================================

# --- Atomic data ---
RPDMORPHATOMICGETDATA = lambda atomic: None
(((atomic)+ \ (rpDMorphAtomicDataOffset)))

RPDMORPHATOMICGETCONSTDATA = lambda atomic: None
(((atomic)+ \ (rpDMorphAtomicDataOffset)))
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ===========================================================================
    # --- Global variables ------------------------------------------------------*
    # ===========================================================================

    rpDMorphAtomicDataOffset: "RwInt32" = None

    # ===========================================================================
    # --- Plugin API Functions --------------------------------------------------*
    # ===========================================================================

    # --- DMorphAtomic functions ------------------------------------------------
    #
    # These functions work at the DMorphAtomic level.
    extern RpAtomic *
    RpDMorphAtomicInitialize( RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicSetType(RpAtomic *atomic, RpDMorphType type)
    RpDMorphType: "extern" = None
    RpDMorphAtomicGetType(RpAtomic *atomic)

    extern RwReal *
    RpDMorphAtomicGetDMorphValues( RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicSetAnimation( RpAtomic *atomic, RpDMorphAnimation *animation )

    extern RpDMorphAnimation *
    RpDMorphAtomicGetAnimation( const RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicAddTime( RpAtomic *atomic, RwReal time )

    RwReal: "extern" = None
    RpDMorphAtomicGetAnimTime( const RpAtomic *atomic )

    extern RpAtomic *
    RpDMorphAtomicSetAnimLoopCallBack( RpAtomic *atomic, RpAtomicCallBack callBack, void *data )

    RpAtomicCallBack: "extern" = None
    RpDMorphAtomicGetAnimLoopCallBack( const RpAtomic *atomic, void **callBackData )

    extern RpAtomic *
    RpDMorphAtomicSetAnimFrame( RpAtomic *atomic, RwUInt32 dMorphTargetIndex, RwUInt32 index )

    RwUInt32: "extern" = None
    RpDMorphAtomicGetAnimFrame( const RpAtomic *atomic, RwUInt32 dMorphTargetIndex )


    extern RpAtomic *
    RpDMorphAtomicSetAnimFrameTime( RpAtomic *atomic, RwUInt32 dMorphTargetIndex, RwReal time )

    RwReal: "extern" = None
    RpDMorphAtomicGetAnimFrameTime( const RpAtomic *atomic, RwUInt32 dMorphTargetIndex )

    # #ifdef __cplusplus
# #endif /* __cplusplus */
# ---- end: ./dmphintp.h----
# ---- start: ./dmphgeom.h----
# --- rpDMorphRLE --------------------------------------------------------
#
# Contains the run length encoding of the delta data.
rpDMorphRLE = struct rpDMorphRLE

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphRLE:
    self.code: "RwUInt8" = None
    self.numCodeElements: "RwUInt32" = None
    self.numDataElements: "RwUInt32" = None
    self.data: "void" = None
# #endif /* (!defined(DOXYGEN)) */

# --- _RpDMorphTarget -------------------------------------------------------

#
# \ingroup rpdmorph
# \struct RpDMorphTarget
# Delta morph target object for defining a target for
# a base geometry.
# This should be considered an opaque type.
# Use the RpDMorphGeometry and RpDMorphTarget API
# functions to access.
RpDMorphTarget = struct RpDMorphTarget

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpDMorphTarget:
    # --- DMorphTarget ---
    self.geometry: "RpGeometry" = None
    self.name: "RwChar" = None
    self.flags: "RwUInt32" = None
    self.lockFlags: "RwUInt32" = None
    self.rle: "rpDMorphRLE" = None
    # --- DMorphGeometry ---
    self.vertices: "RwV3d" = None
    self.normals: "RwV3d" = None
    self.preLightColors: "RwRGBA" = None
    self.texCoords: "RwTexCoords" = None
    # --- Bounding sphere ---
    self.boundingSphere: "RwSphere" = None
# #endif /* (!defined(DOXYGEN)) */

# --- rpDMorphGeometryData -------------------------------------------------
#
# This is an extension to RpGeometry. This defines the number of
# DMorphTargets.
rpDMorphGeometryData = struct rpDMorphGeometryData

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphGeometryData:
    # --- DMorphTargets ---
    self.numDMorphTargets: "RwUInt32" = None
    self.dMorphTargets: "RpDMorphTarget" = None

    # --- Current morph state of the geometry ---
    self.currValues: "RwReal" = None

    # #if defined(PLATFORM_DATA)
    # --- Render callback chaining ---
    self.platformData: "DMorphPlatformData" = None
    # #endif /* defined(PLATFORM_DATA) */
# #endif /* (!defined(DOXYGEN)) */

# ===========================================================================
# --- Macros ----------------------------------------------------------------*
# ===========================================================================

# --- Geometry data ---
RPDMORPHGEOMETRYGETDATA = lambda geometry: None
((rpDMorphGeometryData **) \ ((geometry)+ \ (rpDMorphGeometryDataOffset)))

RPDMORPHGEOMETRYGETCONSTDATA = lambda geometry: None
((const rpDMorphGeometryData * const *) \ ((geometry)+ \ (rpDMorphGeometryDataOffset)))
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ===========================================================================
    # --- Global variables ------------------------------------------------------*
    # ===========================================================================

    rpDMorphGeometryDataOffset: "RwInt32" = None
    # ===========================================================================
    # --- Plugin API Functions --------------------------------------------------*
    # ===========================================================================

    # --- DMorphGeometry functions ----------------------------------------------
    #
    # These functios work on the DMorphGeometry level.
    # Each DMorphGeometry has a list of DMorphTargets.
    extern RpGeometry *
    RpDMorphGeometryCreateDMorphTargets( RpGeometry *geometry, RwUInt32 number )

    extern RpGeometry *
    RpDMorphGeometryDestroyDMorphTargets( RpGeometry *geometry )

    extern RpGeometry *
    RpDMorphGeometryAddDMorphTarget( RpGeometry *geometry, RwUInt32 index, RwV3d *vertices, RwV3d *normals, RwRGBA *preLightColors, RwTexCoords *texCoords, RwUInt32 flags )

    extern RpGeometry *
    RpDMorphGeometryRemoveDMorphTarget( RpGeometry *geometry, RwUInt32 index )

    extern RpDMorphTarget *
    RpDMorphGeometryGetDMorphTarget( const RpGeometry *geometry, RwUInt32 index )

    RwUInt32: "extern" = None
    RpDMorphGeometryGetNumDMorphTargets( const RpGeometry *geometry )

    extern RpGeometry *
    RpDMorphGeometryTransformDMorphTargets( RpGeometry *geometry, const RwMatrix *matrix )

    extern const RwSphere *
    RpDMorphTargetGetBoundingSphere( const RpDMorphTarget *dMorphTarget )

    extern RpDMorphTarget *
    RpDMorphTargetSetName( RpDMorphTarget *dMorphTarget, RwChar *name )

    extern RwChar *
    RpDMorphTargetGetName( RpDMorphTarget *dMorphTarget )

    RpGeometryFlag: "extern" = None
    RpDMorphTargetGetFlags( RpDMorphTarget *dMorphTarget )

    # #ifdef __cplusplus
# #endif /* __cplusplus */
# ---- end: ./dmphgeom.h----

# #endif /* RPDMORPH_H */
