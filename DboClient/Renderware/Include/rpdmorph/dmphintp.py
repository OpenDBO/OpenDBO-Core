# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph/dmphintp.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph/dmphintp.c` (1300 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# dmphintp.c - delta morph interpolation

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================


import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from dmphanim import *  # noqa: F403 (it is fine)
from dmphgeom import *  # noqa: F403 (it is fine)
from dmorph import *  # noqa: F403 (it is fine)

from dmphintp import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Global variables ------------------------------------------------------*
# ===========================================================================

rpDMorphAtomicDataOffset = 0

# ===========================================================================
# --- Internal functions ----------------------------------------------------*
# ===========================================================================

# --- DMorphAtomicLinearBuild ------------------------------------------
static RpAtomic *
def DMorphAtomicLinearBuild(atomic):
    atomicData: "rpDMorphAtomicData" = None
    geometryData: "rpDMorphGeometryData" = None

    RWFUNCTION(RWSTRING("DMorphAtomicLinearBuild"))
    RWASSERT(atomic)

    # Get our atomic extension data.
    atomicData = RPDMORPHATOMICGETDATA(atomic)

    # Get our geometry extension data.
    geometryData = *RPDMORPHGEOMETRYGETDATA(RpAtomicGetGeometry(atomic))

    if (None != geometryData) and (None != atomicData.values):
        # Perform delta blending

        geometry: "RpGeometry" = None
        dMorphTarget: "RpDMorphTarget" = None
        rle: "rpDMorphRLE" = None

        # Base pointers.
        baseVertices: "RwV3d" = None
        baseNormals: "RwV3d" = None
        basePreLightColors: "RwRGBA" = None
        baseTexCoords: "RwTexCoords" = None

        # Delta pointers.
        vertices: "RwV3d" = None
        normals: "RwV3d" = None
        preLightColors: "RwRGBA" = None
        texCoords: "RwTexCoords" = None

        dDelta: "RwReal" = None

        RwUInt32 i, j, k, m
        l: "RwUInt8" = None

        # Lets get the base geometry to jiggle with.
        geometry = RpAtomicGetGeometry(atomic)
        baseVertices = RPDMORPHGEOMETRYGETVERTICES(geometry)
        baseNormals = RPDMORPHGEOMETRYGETNORMALS(geometry)
        basePreLightColors = RPDMORPHGEOMETRYGETPRELIGHTCOLORS(geometry)
        baseTexCoords = RPDMORPHGEOMETRYGETTEXCOORDS(geometry)

        # Might have to apply a delta for each DMorphTarget.
        for i in range(0, geometryData.numDMorphTargets):
            # Are we presently delta morphing this DMorphTarget?
            if atomicData.values[i] != geometryData.currValues[i]:
                # Yes - we'll it's MORPHING TIME.

                # Let calculate the deltaDelta.
                dDelta = atomicData.values[i] - geometryData.currValues[i]

                # Lets grab the DMorpTarget and RLE for easy access.
                dMorphTarget = geometryData.dMorphTargets[i]
                rle = &(dMorphTarget.rle)

                vertices = dMorphTarget.vertices
                normals = dMorphTarget.normals
                preLightColors = dMorphTarget.preLightColors
                texCoords = dMorphTarget.texCoords

                # Lets lock the geometry.
                RpGeometryLock( geometry, dMorphTarget.lockFlags )

                #
                # j: element of the code array.
                # k: element of the geometry's vertices.
                # l: loop to process all of the deltas for each code element.
                # m: element in the target delta array.
                if dMorphTarget.flags & rpGEOMETRYPOSITIONS:
                    for j in range(0, k = 0, m = 0, rle.numCodeElements):
                        if rle.code[j] & 0x80:
                            # We've got a delta packet.
                            while True:  # was: for(l = 0; l < (rle->code[j] & 0x7f); k++, l++, m++)  TODO(snake): figure out what this loop does
                                # Lets apply the delta to the base.
                                baseVertices[k].x += dDelta * vertices[m].x
                                baseVertices[k].y += dDelta * vertices[m].y
                                baseVertices[k].z += dDelta * vertices[m].z
                        else:
                            k += (rle.code[j] & 0x7f)

                if dMorphTarget.flags & rpGEOMETRYNORMALS:
                    for j in range(0, k = 0, m = 0, rle.numCodeElements):
                        if rle.code[j] & 0x80:
                            # We've got a delta packet.
                            while True:  # was: for(l = 0; l < (rle->code[j] & 0x7f); k++, l++, m++)  TODO(snake): figure out what this loop does
                                # Lets apply the delta to the base.
                                baseNormals[k].x += dDelta * normals[m].x
                                baseNormals[k].y += dDelta * normals[m].y
                                baseNormals[k].z += dDelta * normals[m].z
                        else:
                            k += (rle.code[j] & 0x7f)

                if dMorphTarget.flags & rpGEOMETRYPRELIT:
                    for j in range(0, k = 0, m = 0, rle.numCodeElements):
                        if rle.code[j] & 0x80:
                            # We've got a delta packet.
                            while True:  # was: for(l = 0; l < (rle->code[j] & 0x7f); k++, l++, m++)  TODO(snake): figure out what this loop does
                                # Hopefully compiler should lose these.
                                shift: "RwInt32" = None
                                lastValue = geometryData.currValues[i]
                                thisValue = atomicData.values[i]

                                shift = RwInt32FromRealMacro(lastValue * preLightColors[m].alpha)
                                basePreLightColors[k].alpha -= shift
                                shift = RwInt32FromRealMacro(lastValue * preLightColors[m].blue)
                                basePreLightColors[k].blue -= shift
                                shift = RwInt32FromRealMacro(lastValue * preLightColors[m].green)
                                basePreLightColors[k].green -= shift
                                shift = RwInt32FromRealMacro(lastValue * preLightColors[m].red)
                                basePreLightColors[k].red -= shift

                                shift = RwInt32FromRealMacro(thisValue * preLightColors[m].alpha)
                                basePreLightColors[k].alpha += shift
                                shift = RwInt32FromRealMacro(thisValue * preLightColors[m].blue)
                                basePreLightColors[k].blue += shift
                                shift = RwInt32FromRealMacro(thisValue * preLightColors[m].green)
                                basePreLightColors[k].green += shift
                                shift = RwInt32FromRealMacro(thisValue * preLightColors[m].red)
                                basePreLightColors[k].red += shift
                        else:
                            k += (rle.code[j] & 0x7f)

                if dMorphTarget.flags & rpGEOMETRYTEXTURED:
                    for j in range(0, k = 0, m = 0, rle.numCodeElements):
                        if rle.code[j] & 0x80:
                            # We've got a delta packet.
                            while True:  # was: for(l = 0; l < (rle->code[j] & 0x7f); k++, l++, m++)  TODO(snake): figure out what this loop does
                                # Lets apply the delta to the base.
                                baseTexCoords[k].u += dDelta * texCoords[m].u
                                baseTexCoords[k].v += dDelta * texCoords[m].v
                        else:
                            k += (rle.code[j] & 0x7f)

                # Lets unlock the geometry.
                RpGeometryUnlock( geometry )

            #
            # Make a checky copy of the present value for
            # the DMorphTargets present interpolator.
            geometryData.currValues[i] = atomicData.values[i]

    # Call the default renderer.
    (atomicData.defRenderCallBack)(atomic)

    RWRETURN(atomic)

# --- DMorphAtomicCreateDMorphValues ------------------------------------
static RpAtomic *
def DMorphAtomicCreateDMorphValues(atomic):
    atomicData = RPDMORPHATOMICGETDATA(atomic)
    memSize: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DMorphAtomicCreateDMorphValues"))
    RWASSERT(atomic)
    RWASSERT(atomic.geometry)

    # Get required size of array
    memSize = RpDMorphGeometryGetNumDMorphTargets(atomic.geometry)
    * len(RwReal)

    # Get memory
    atomicData.values = RwMalloc(memSize, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
    if None == atomicData.values:
        RWERROR((E_RW_NOMEM, memSize))
        RWRETURN(None)

    # Initialize
    memset(atomicData.values, 0, memSize)

    RWRETURN(atomic)

# --- DMorphAtomicCreateInterpolator ----------------------------------------
static RpAtomic *
def DMorphAtomicCreateInterpolator(atomic):
    interpolator: "rpDMorphInterpolator" = None
    RwUInt32 numTargets, memSize

    RWFUNCTION(RWSTRING("DMorphAtomicCreateInterpolator"))
    RWASSERT(atomic)
    RWASSERT(atomic.geometry)

    # Get required size of memory block
    numTargets = RpDMorphGeometryGetNumDMorphTargets(atomic.geometry)
    memSize = len(rpDMorphInterpolator) +
    numTargets * (len(rpDMorphFrame *) + len(RwReal))

    # Get memory
    interpolator = RwMalloc(memSize, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
    if not interpolator:
        RWERROR((E_RW_NOMEM, memSize))
        RWRETURN(None)

    # Initialize
    memset(interpolator, 0, memSize)
    interpolator.currTimes = (interpolator + 1)
    interpolator.currFrames =
    (interpolator.currTimes + numTargets)

    RPDMORPHATOMICGETDATA(atomic).interpolator = interpolator

    RWRETURN(atomic)

# --- DMorphAtomicCtor -----------------------------------------------------
static void *
def DMorphAtomicCtor(object, __RWUNUSED__, __RWUNUSED__):
    atomic: "RpAtomic" = None
    atomicData: "rpDMorphAtomicData" = None

    RWFUNCTION(RWSTRING("DMorphAtomicCtor"))
    RWASSERT(object)

    atomic = object
    atomicData = RPDMORPHATOMICGETDATA(atomic)

    # Initialize atomic data - overloading render callback
    atomicData.values = None
    atomicData.interpolator = None
    atomicData.defRenderCallBack = None

    RWRETURN(object)

# --- DMorphAtomicDtor -----------------------------------------------------
static void *
def DMorphAtomicDtor(object, __RWUNUSED__, __RWUNUSED__):
    atomic: "RpAtomic" = None
    atomicData: "rpDMorphAtomicData" = None

    RWFUNCTION(RWSTRING("DMorphAtomicDtor"))
    RWASSERT(object)

    atomic = object
    atomicData = RPDMORPHATOMICGETDATA(object)

    # Destroy morph data
    if atomicData.values:
        RwFree(atomicData.values)
        atomicData.values = None

    # Destroy anim data
    if atomicData.interpolator:
        RwFree(atomicData.interpolator)
        atomicData.interpolator = None

    # Reset the render callback.
    atomicData.defRenderCallBack = None

    RWRETURN(object)

# --- DMorphAtomicCopy -----------------------------------------------------
static void *
def DMorphAtomicCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcAtomic = srcObject
    dstAtomic = dstObject
    geom: "RpGeometry" = None

    RWFUNCTION(RWSTRING("DMorphAtomicCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    # Check if the atomic has a geometry
    geom = RpAtomicGetGeometry(srcAtomic)
    if geom:
        numTargets: "RwUInt32" = None

        # Check if there is any delta morph data
        numTargets = RpDMorphGeometryGetNumDMorphTargets(geom)
        if numTargets > 0:
            srcAtomicData: "rpDMorphAtomicData" = None
            dstAtomicData: "rpDMorphAtomicData" = None

            srcAtomicData = RPDMORPHATOMICGETCONSTDATA(srcAtomic)
            dstAtomicData = RPDMORPHATOMICGETDATA(dstAtomic)

            # Copy any source morph values or otherwise initialize to zero
            if DMorphAtomicCreateDMorphValues(dstAtomic):
                if srcAtomicData.values:
                    memcpy( dstAtomicData.values, srcAtomicData.values, numTargets * len(RwReal) )
                else:
                    memset( dstAtomicData.values, 0, numTargets * len(RwReal) )

            # No animation
            dstAtomicData.interpolator = None

            # Set up render callback etc
            dstAtomicData.defRenderCallBack =
            srcAtomicData.defRenderCallBack

    RWRETURN(dstObject)

# --- DMorphAtomicAlways ---------------------------------------------------
RwBool: "static" = None
def DMorphAtomicAlways(object, __RWUNUSED__, __RWUNUSED__):
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None

    numDMorphTargets: "RwUInt32" = None
    result = True

    RWFUNCTION(RWSTRING("DMorphAtomicAlways"))
    RWASSERT(None != object)

    atomic = object
    RWASSERT(None != atomic)
    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    # Do we have any delta morph targets?
    numDMorphTargets = RpDMorphGeometryGetNumDMorphTargets(geometry)
    if numDMorphTargets > 0:
        atomic = RpDMorphAtomicInitialize(atomic)
        RWASSERT(None != atomic)

    RWRETURN(result)

# --- DMorphAtomicRights ---------------------------------------------------
RwBool: "static" = None
def DMorphAtomicRights(object, __RWUNUSED__, __RWUNUSED__, extraData):
    atomic: "RpAtomic" = None
    type: "RpDMorphType" = None

    RWFUNCTION(RWSTRING("DMorphAtomicRights"))
    RWASSERT(None != object)

    atomic = object
    RWASSERT(None != atomic)

    type = extraData

    RpDMorphAtomicSetType(atomic, rpDMORPHTYPEGENERIC)

    RWRETURN(True)

# ===========================================================================
# --- Plugin internal functions ---------------------------------------------*
# ===========================================================================

# --- _rpDMorphAtomicPluginAttach -------------------------------------------
RwBool
_rpDMorphAtomicPluginAttach(void)
    success: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpDMorphAtomicPluginAttach"))

    # Register the plugin with the atomic.
    rpDMorphAtomicDataOffset =
    RpAtomicRegisterPlugin( len(rpDMorphAtomicData), rwID_DMORPHPLUGIN, DMorphAtomicCtor, DMorphAtomicDtor, DMorphAtomicCopy )

    if 0 > rpDMorphAtomicDataOffset:
        RWRETURN(False)

    # Attach an always callback streaming function.
    success = RpAtomicSetStreamAlwaysCallBack( rwID_DMORPHPLUGIN, DMorphAtomicAlways )
    RWASSERT(0 < success)

    # Attach a rights callback streaming function.
    success = RpAtomicSetStreamRightsCallBack( rwID_DMORPHPLUGIN, DMorphAtomicRights )
    RWASSERT(0 < success)

    RWRETURN(True)

# ===========================================================================
# --- API functions ---------------------------------------------------------*
# ===========================================================================

# --- DMorphAtomic functions ------------------------------------------------

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicInitialize is used to setup the
# \ref RpAtomic to render a delta morphed \ref RpGeometry.
# The atomics' render callback is overloaded and chained
# after the delta morphing render callback.
#
# RpDMorphAtomicInitialize should only be called once only per atomic, or after
# atomic's render callback is changed.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic Pointer to the atomic.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the atomic.
RpAtomic *
def RpDMorphAtomicInitialize(atomic):
    atomicData: "rpDMorphAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicInitialize"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)

    atomicData = RPDMORPHATOMICGETDATA(atomic)

    RWASSERTM(atomic.renderCallBack != DMorphAtomicLinearBuild, (RWSTRING("RpAtomic already being processed by RpDMorph. ") RWSTRING("RpDMorphAtomicInitialize should be called once only ") RWSTRING("per atomic, or after atomic\'s render callback is changed")))

    # Setup the atomic render callback.
    atomicData.defRenderCallBack = atomic.renderCallBack
    atomic.renderCallBack = DMorphAtomicLinearBuild

    RWRETURN(atomic)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicSetType
#
# Sets up the delta morph \ref RpAtomic with the correct rendering pipeline.
#
# \param atomic Pointer to the atomic.
# \param type   Atomic rendering type.
#
# \return A pointer to the \ref RpAtomic if successful, or NULL
# otherwise.
#
# \see RpDMorphAtomicGetType
RpAtomic *
def RpDMorphAtomicSetType(atomic, PLATFORM_PIPELINES):
    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicSetType"))
    RWASSERT(0 < rpDMorphModule.numInstances)
    RWASSERT(None != atomic)

    # #if defined(PLATFORM_PIPELINES)  (preprocessor? i barely know her)
    if True:  # scoped block (python does not have those, so here is an if)
        atomicData: "rpDMorphAtomicData" = None

        atomicData = RPDMORPHATOMICGETDATA(atomic)
        RWASSERT(None != atomicData)

        if atomicData.defRenderCallBack != None:
            atomic.renderCallBack = atomicData.defRenderCallBack
            atomicData.defRenderCallBack = None

        atomic = _rpDMorphPipelinesAttach(atomic, type)
    # #endif /* defined(PLATFORM_PIPELINES) */

    RWRETURN(atomic)

#
# \ingroup rpskin
# \ref RpDMorphAtomicGetType
#
# Gets the delta morph type attached to the atomic.
#
# \param atomic Pointer to the atomic.
#
# \return The \ref RpDMorphType of the pipeline attached to the atomic,
# or \ref rpNADMORPHTYPE otherwise.
#
# \see RpDMorphAtomicSetType
RpDMorphType
def RpDMorphAtomicGetType(atomic):
    pipeline: "RxPipeline" = None
    type: "RpDMorphType" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicGetType"))
    RWASSERT(0 < rpDMorphModule.numInstances)
    RWASSERT(None != atomic)

    RpAtomicGetPipeline(atomic, pipeline)
    RWASSERT(None != pipeline)

    # #if defined(PLATFORM_PIPELINES)
    type = (pipeline.pluginId == rwID_DMORPHPLUGIN)
    ? (pipeline.pluginData)
    super().__init__()  # was a C++ initializer list: rpNADMORPHTYPE
    # #else /* defined(PLATFORM_PIPELINES) */
    type = rpNADMORPHTYPE
    # #endif /* defined(PLATFORM_PIPELINES) */

    RWRETURN(type)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicGetDMorphValues is used to
# retrieve the array of values from a delta morph atomic
# specifying the amounts of each delta morph target in the
# current morph state.
#
# The values may be altered to change the morph state. This
# may be done in combination with a standard delta morph animation
# (\ref RpDMorphAnimation) or as part of an alternative animation system.
#
# If the array does not currently exist then it will be
# created based on the number of delta morph targets in the
# geometry attached to the atomic.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic  Pointer to the atomic.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the array of values.
#
# \see RpDMorphAtomicInitialize
# \see RpDMorphAtomicGetAnimation
# \see RpDMorphAtomicGetAnimTime
# \see RpDMorphAtomicGetAnimLoopCallBack
# \see RpDMorphAtomicGetAnimFrame
# \see RpDMorphAtomicGetAnimFrameTime
RwReal *
def RpDMorphAtomicGetDMorphValues(atomic):
    atomicData: "rpDMorphAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicGetDMorphValues"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)

    atomicData = RPDMORPHATOMICGETDATA(atomic)

    if None == atomicData.values:
        DMorphAtomicCreateDMorphValues(atomic)

    RWRETURN(atomicData.values)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicSetAnimation is used to set the current animation
# for a delta morph atomic. This is only applicable where the atomic
# has a delta morph target geometry attached.
#
# The atomic has an animation interpolator which is set to the initial
# frames in the delta morph animation for each morph target, and
# interpolation times are set to zero. The morph values are set to
# those at the start of the animation.
#
# It is possible to override a delta morph animation on an atomic, or
# control the morphing without an animation, by directly accessing the
# morph values (see \ref RpDMorphAtomicGetDMorphValues).
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic        Pointer to the atomic.
# \param animation     Pointer to the delta morph animation.
#
# \return A pointer to the atomic or NULL if there is an error.
#
# \see RpDMorphAtomicInitialize
# \see RpDMorphAnimationCreate
# \see RpDMorphAnimationRead
# \see RpDMorphAtomicAddTime
# \see RpDMorphAtomicSetAnimLoopCallBack
# \see RpDMorphAtomicGetAnimLoopCallBack
RpAtomic *
def RpDMorphAtomicSetAnimation(atomic, animation):
    atomicData = RPDMORPHATOMICGETDATA(atomic)

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicSetAnimation"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomic.geometry)

    # Are we unsetting an animation?
    if animation == None:
        # Detach interpolator
        if atomicData.interpolator:
            i: "RwUInt32" = None

            for i in range(0, RpDMorphGeometryGetNumDMorphTargets(atomic.geometry)):
                atomicData.interpolator.currFrames[i] =
                None

            atomicData.interpolator.animation = None
    else:
        i: "RwUInt32" = None
        interpolator: "rpDMorphInterpolator" = None
        values: "RwReal" = None

        # Get interpolator and morph values
        if not atomicData.interpolator and not DMorphAtomicCreateInterpolator(atomic):
            RWRETURN(None)

        if not atomicData.values and not DMorphAtomicCreateDMorphValues(atomic):
            RWRETURN(None)

        interpolator = atomicData.interpolator
        values = atomicData.values

        # Initialize animation
        interpolator.animation = animation
        interpolator.animTime = 0.0

        for i in range(0, RpDMorphGeometryGetNumDMorphTargets(atomic.geometry)):
            # Is there a sequence for this morph target?
            if i < animation.numDMorphTargets and animation.frameSequences[i].frames:
                interpolator.currFrames[i] =
                animation.frameSequences[i].frames
                interpolator.currTimes[i] = 0.0
                values[i] = animation.frameSequences[i].frames[0].startValue
            else:
                interpolator.currFrames[i] = None
                interpolator.currTimes[i] = 0.0
                values[i] = 0.0

    RWRETURN(atomic)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicGetAnimation is used to retrieve the current animation
# for a delta morph atomic. This would have previously been set using
# \ref RpDMorphAtomicSetAnimation.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic        Pointer to the atomic.
#
# \return A pointer to the animation, or NULL if one is not set.
#
# \see RpDMorphAtomicSetAnimation
# \see RpDMorphAtomicAddTime
RpDMorphAnimation *
def RpDMorphAtomicGetAnimation(atomic):
    atomicData = RPDMORPHATOMICGETCONSTDATA(atomic)

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicGetAnimation"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)

    if not atomicData.interpolator:
        RWRETURN(None)

    RWRETURN(atomicData.interpolator.animation)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicAddTime is used to advance the animation of
# a delta morph atomic by the given amount of time. An animation must
# have already been attached with \ref RpDMorphAtomicSetAnimation.
# It is not possible to play an animation backwards, and adding negative
# time will produce invalid results.
#
# Note that if the animation loops, the time returned by this function
# does not reset to zero. It is the total time added to the animation
# including loops.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic       Pointer to the atomic.
# \param deltaTime    The amount of time to add.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the atomic.
#
# \see RpDMorphAtomicSetAnimFrameTime
# \see RpDMorphAtomicGetAnimFrameTime
RpAtomic *
def RpDMorphAtomicAddTime(atomic, deltaTime):
    atomicData = RPDMORPHATOMICGETDATA(atomic)
    interpolator: "rpDMorphInterpolator" = None
    seqFrame: "rpDMorphFrame" = None
    frameTime: "RwReal" = None
    looped = False
    i: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicAddTime"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomic.geometry)
    RWASSERT(deltaTime >= 0.0)

    # Get the interpolator
    interpolator = atomicData.interpolator
    RWASSERT(interpolator)
    RWASSERT(interpolator.animation)
    RWASSERT(interpolator.currFrames)
    RWASSERT(interpolator.currTimes)

    # Update record of animation time
    interpolator.animTime += deltaTime

    # Update interpolation
    seqFrame = interpolator.currFrames
    frameTime = interpolator.currTimes

    for i in range(0, RpDMorphGeometryGetNumDMorphTargets(atomic.geometry)):
        # Is there a frame sequence connected for this target?
        if *seqFrame:
            # Update the time
            *frameTime += deltaTime

            while *frameTime > (*seqFrame).duration:
                *frameTime -= (*seqFrame).duration

                # Check for the null frame
                if (*seqFrame).nextFrame == rpDMORPHNULLFRAME:
                    *seqFrame = None
                    break
                else:
                    rpDMorphFrame *nextFrame =
                    interpolator.animation.frameSequences[i].frames
                    + (*seqFrame).nextFrame

                    # Record whether animation has looped
                    looped |= (nextFrame < *seqFrame)

                    # Goto next
                    *seqFrame = nextFrame

            # Update morph values
            if *seqFrame != None:
                atomicData.values[i] = (*seqFrame).startValue +
                (*frameTime) *
                (*seqFrame).recipDuration *
                ((*seqFrame).endValue - (*seqFrame).startValue)

        seqFrame += 1
        frameTime += 1

    # Do we need to call the loop callback?
    if looped and interpolator.loopCallBack:
        interpolator.loopCallBack(atomic, interpolator.loopCallBackData)

    RWRETURN(atomic)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicGetAnimTime is used to obtain the total amount
# of time added to the animation of a delta morph atomic.
#
# It is not possible to set the absolute animation time directly. However,
# this may be achieved by re-setting the animation using
# \ref RpDMorphAtomicSetAnimation and then adding the appropriate time,
# with \ref RpDMorphAtomicAddTime.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic    Pointer to the delta morph atomic.
#
# \return Returns the animation time.
#
# \see RpDMorphAtomicAddTime
RwReal
def RpDMorphAtomicGetAnimTime(atomic):
    atomicData = RPDMORPHATOMICGETCONSTDATA(atomic)

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicGetAnimTime"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomicData.interpolator)

    RWRETURN(atomicData.interpolator.animTime)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicSetAnimLoopCallBack is used to set an atomic callback
# that will be called whenever a delta morph animation loops during
# \ref RpDMorphAtomicAddTime. A pointer to some data may also be specified
# for passing to the callback.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic    Pointer to the atomic.
# \param callBack  Function pointer to the callback.
# \param data      Pointer to user data to pass to the callback.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the atomic.
#
# \see RpDMorphAtomicGetAnimLoopCallBack
# \see RpDMorphAtomicAddTime
RpAtomic *
def RpDMorphAtomicSetAnimLoopCallBack(atomic, callBack, data):
    atomicData = RPDMORPHATOMICGETDATA(atomic)

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicSetAnimLoopCallBack"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomicData.interpolator)

    # Set the atomics callback.
    atomicData.interpolator.loopCallBack = callBack
    atomicData.interpolator.loopCallBackData = data

    RWRETURN(atomic)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicGetAnimLoopCallBack is used to retrieve the
# the function that will be called whenever a delta morph animation
# loops. The callback data pointer may also be returned if required.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic        Pointer to the atomic.
# \param callBackData  A pointer to the loop callback data is passed
# back via this pointer if not NULL.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the callback function.
#
# \see RpDMorphAtomicSetAnimLoopCallBack
RpAtomicCallBack
def RpDMorphAtomicGetAnimLoopCallBack(atomic, callBackData):
    atomicData = RPDMORPHATOMICGETCONSTDATA(atomic)

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicGetAnimLoopCallBack"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomicData.interpolator)

    # Pass back callback data if required
    if callBackData:
        *callBackData = atomicData.interpolator.loopCallBackData

    # Return the callback function.
    RWRETURN(atomicData.interpolator.loopCallBack)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicSetAnimFrame will set the specified delta morph
# target to the start of a particular frame in an animation.
#
# A value of rpDMORPHNULLFRAME may be specified for the frame index. This
# effectively disconnects a particular morph target from the animation.
# During \ref RpDMorphAtomicAddTime the value for the delta morph target
# will not be updated. However, it may be modified directly for procedural
# animation (see \ref RpDMorphAtomicGetDMorphValues).
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic                Pointer to the atomic.
# \param dMorphTargetIndex     Index of the delta morph target.
# \param frameIndex            Index of the frame in the sequence.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the atomic.
#
# \see RpDMorphAtomicGetAnimFrame
# \see RpDMorphAtomicSetAnimFrameTime
RpAtomic *
def RpDMorphAtomicSetAnimFrame(atomic, dMorphTargetIndex, frameIndex):
    atomicData = RPDMORPHATOMICGETDATA(atomic)
    interpolator: "rpDMorphInterpolator" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicSetAnimFrame"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomic.geometry)
    RWASSERT(dMorphTargetIndex < RpDMorphGeometryGetNumDMorphTargets(atomic.geometry))

    # Get interpolator
    interpolator = atomicData.interpolator
    RWASSERT(interpolator)
    RWASSERT(interpolator.animation)
    RWASSERT(interpolator.currFrames)
    RWASSERT(interpolator.currTimes)
    RWASSERT(dMorphTargetIndex < interpolator.animation.numDMorphTargets)
    RWASSERT((frameIndex == rpDMORPHNULLFRAME) or frameIndex < interpolator.animation.frameSequences[dMorphTargetIndex].numFrames)

    # Set the frame
    if frameIndex == rpDMORPHNULLFRAME:
        interpolator.currFrames[dMorphTargetIndex] = None
    else:
        interpolator.currFrames[dMorphTargetIndex] =
        &(interpolator.animation. frameSequences[dMorphTargetIndex].frames[frameIndex])

        # Initialize the time and value
        interpolator.currTimes[dMorphTargetIndex] = (RwReal) 0.0
        atomicData.values[dMorphTargetIndex] =
        interpolator.currFrames[dMorphTargetIndex].startValue

    RWRETURN(atomic)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicGetAnimFrame is used to obtain
# the index of the current frame in an animation to which
# a specific delta morph target is attached.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic             Pointer to the atomic.
# \param dMorphTargetIndex  Index of the delta morph target.
#
# \return Returns the index of the frame, or rpDMORPHNULLFRAME if
# if the morph target is not connected to the animation.
#
# \see RpDMorphAtomicSetAnimFrame
RwUInt32
def RpDMorphAtomicGetAnimFrame(atomic, dMorphTargetIndex):
    atomicData = RPDMORPHATOMICGETCONSTDATA(atomic)
    interpolator: "rpDMorphInterpolator" = None
    frameIndex: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicGetAnimFrame"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomic.geometry and dMorphTargetIndex < RpDMorphGeometryGetNumDMorphTargets(atomic.geometry))

    # Get interpolator
    interpolator = atomicData.interpolator
    RWASSERT(interpolator)
    RWASSERT(interpolator.animation)
    RWASSERT(interpolator.currTimes)
    RWASSERT(dMorphTargetIndex < interpolator.animation.numDMorphTargets)

    # Do we have a null frame?
    if None == interpolator.currFrames[dMorphTargetIndex]:
        frameIndex = rpDMORPHNULLFRAME
    else:
        frameIndex = interpolator.currFrames[dMorphTargetIndex] -
        interpolator.animation.frameSequences[dMorphTargetIndex].frames

    RWRETURN(frameIndex)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicSetAnimFrameTime is used to
# set the interpolation time within the current animation frame
# for a particular delta morph target. A time of zero corresponds to the
# start of the frame, and the time should not bet set greater than
# the duration of the frame. The morph target value is updated
# according to the linear interpolation at the given time.
#
# To set the interpolator to a different frame use
# \ref RpDMorphAtomicSetAnimFrame.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic                Pointer to the atomic.
# \param dMorphTargetIndex     Index of the delta morph target.
# \param time                  The value for the interpolation time.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the atomic.
#
# \see RpDMorphAtomicAddTime
# \see RpDMorphAtomicGetAnimFrameTime
# \see RpDMorphAtomicSetAnimFrame
# \see RpDMorphAtomicGetAnimFrame
RpAtomic *
def RpDMorphAtomicSetAnimFrameTime(atomic, dMorphTargetIndex, time):
    atomicData = RPDMORPHATOMICGETDATA(atomic)
    interpolator: "rpDMorphInterpolator" = None
    frame: "rpDMorphFrame" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicSetAnimFrameTime"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomic.geometry and dMorphTargetIndex < RpDMorphGeometryGetNumDMorphTargets(atomic.geometry))
    RWASSERT(0 <= time)

    # Get interpolator
    interpolator = atomicData.interpolator
    RWASSERT(interpolator)
    RWASSERT(interpolator.animation)
    RWASSERT(interpolator.currFrames)
    RWASSERT(interpolator.currTimes)

    # Get current frame for this morph target
    frame = interpolator.currFrames[dMorphTargetIndex]
    if not frame:
        RWRETURN(None)

    RWASSERT(time <= frame.duration)

    # Set the DMorphTargets positions, depending on time
    interpolator.currTimes[dMorphTargetIndex] = time
    atomicData.values[dMorphTargetIndex] =
    frame.startValue + time * frame.recipDuration *
    (frame.endValue - frame.startValue)

    RWRETURN(atomic)

#
# \ingroup rpdmorph
# \ref RpDMorphAtomicGetAnimFrameTime returns
# the interpolation time within the current animation frame
# of the specified delta morph target. The time is zero at the
# start of the frame and equal to the frame duration at the end.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param atomic                Pointer to the atomic.
# \param dMorphTargetIndex     Index of the delta morph target.
#
# \return Returns the interpolation time.
#
# \see RpDMorphAtomicSetAnimation
# \see RpDMorphAtomicAddTime
# \see RpDMorphAtomicSetAnimFrame
# \see RpDMorphAtomicGetAnimFrame
# \see RpDMorphAtomicSetAnimFrameTime
RwReal
def RpDMorphAtomicGetAnimFrameTime(atomic, dMorphTargetIndex):
    atomicData = RPDMORPHATOMICGETCONSTDATA(atomic)
    interpolator: "rpDMorphInterpolator" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphAtomicGetAnimFrameTime"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(atomic)

    # Get interpolator
    interpolator = atomicData.interpolator
    RWASSERT(interpolator)
    RWASSERT(interpolator.animation)
    RWASSERT(interpolator.currTimes)
    RWASSERT(dMorphTargetIndex < interpolator.animation.numDMorphTargets)

    # Return the current time for the specified morph target
    RWRETURN(interpolator.currTimes[dMorphTargetIndex])
