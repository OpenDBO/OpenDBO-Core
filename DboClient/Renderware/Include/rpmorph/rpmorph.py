# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmorph/rpmorph.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmorph/rpmorph.c` (1306 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Morph target animation plugin

#
# \ingroup rpmorph
# \page rpmorphoverview RpMorph Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpmorph.h
# \li \b Libraries: rwcore, rpworld, rpmorph
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpMorphPluginAttach
#
# \subsection morphoverview Overview
# The RpMorph plugin extends the core RenderWare Graphics API by adding morph animation
# facilities to the developer뭩 arsenal.
#
# Morph animation is used to generate the intermediate frames needed to seamlessly
# morph a geometry to match another. (Eg: changing a facial expression from a frown to a smile.)
#
# In use, the developer specifies a starting and ending RpGeometry objects for an
# RpAtomic. These two objects are the morph targets. The RpMorph functions are then
# used to generate interpolated new RpGeometry data from the two morph targets over time.

#
#
# Hierarchical animation controller
# Copyright (C) 1998 Criterion Technologies
#
# Module  : rpmorph.c
#
# Purpose : Functions for creating and controlling morph target animation
#

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpmorph import *  # noqa: F403 (it is fine)

#
# Local Defines

RPGEOMETRYGETANIM = lambda geometry: None
(((geometry) + geomAnimOffset))

RPGEOMETRYGETCONSTANIM = lambda geometry: None
(((geometry) + \ geomAnimOffset))

RWATOMICGETANIM = lambda atomic: None
(((atomic) + atomicAnimOffset))

RWATOMICGETCONSTANIM = lambda atomic: None
(((atomic) + atomicAnimOffset))

#
# External non API RW functions

#
# Local (static) Types

RpMorphGeometryAnim = struct RpMorphGeometryAnim
@dataclass  # was a struct
class RpMorphGeometryAnim:
    # This defines animation sequence,
    # and is an extension to RwGeometries
    self.numInterpolators: "RwInt32" = None
    self.fpAnimCntrlCB: "RpMorphGeometryCallBack" = None
    self.allInterps: "RpMorphInterpolator" = None

RpMorphAtomicAnim = struct RpMorphAtomicAnim
@dataclass  # was a struct
class RpMorphAtomicAnim:
    # This defines the current position of the animation,
    # and is an extension to RpAtomics
    self.interp: "RpMorphInterpolator" = None
    self.position: "RwReal" = None
    self.lastGeom: "RpGeometry" = None

_rpBinaryAnimInterpolator = struct _rpBinaryAnimInterpolator
@dataclass  # was a struct
class _rpBinaryAnimInterpolator:
    # This is for the binary storage of animation data
    self.flags: "RwInt32" = None
    self.startMorphTarget: "RwInt32" = None
    self.endMorphTarget: "RwInt32" = None
    self.time: "RwReal" = None
    # Even though the interpolators are joined in a loop,
    # * we don't rely on this, we store the sequence explicitly.
    # * Makes it easier later!!!
    self.nextInterpIndex: "RwInt32" = None

# used for animation optimization

rpInterpInfo = struct rpInterpInfo
@dataclass  # was a struct
class rpInterpInfo:
    self.newIndex: "RwInt32" = None
    self.refCntr: "RwInt32" = None
    self.optimized: "RwBool" = None
    self.loopStart: "RwBool" = None
    self.cut: "RwBool" = None
    self.visitedBy: "RwInt32" = None
    self.interp: "RpMorphInterpolator" = None
    self.next: "rpInterpInfo" = None

rpKeyInfo = struct rpKeyInfo
@dataclass  # was a struct
class rpKeyInfo:
    self.used: "RwBool" = None
    self.newIndex: "RwInt16" = None

# typedef             RwBool
(*rpInterpInfoSpanTestCallBack) (rpInterpInfo ** interpSpanStart, RwInt32 interval, void *keys, RwReal delta)

#
# Local (static) Globals

#
# Public Globals

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpMorphStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

morphModule: "RwModuleInfo" = None

atomicAnimOffset = 0
geomAnimOffset = 0

#
# Local (Static) Prototypes

# No binary stream stuff for atomics

# #if (defined(_RWSTRDUP))
static RwChar *
_rwStrDup(RwChar * name)
    newName: "RwChar" = None

    RWFUNCTION(RWSTRING("_rwStrDup"))

    newName = RwMalloc(rwstrlen(name) + 1, rwID_MORPHPLUGIN | rwMEMHINTDUR_EVENT)
    if newName:
        rwstrcpy(newName, name)
    RWRETURN(newName)
# #endif /* (defined(_RWSTRDUP)) */

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Plugin constructor/destructor functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

static void *
def AnimOpen(instance, offset, size):
    RWFUNCTION(RWSTRING("AnimOpen"))
    RWASSERT(instance)

    # one more module instance
    morphModule.numInstances += 1

    RWRETURN(instance)

static void *
def AnimClose(instance, offset, size):
    RWFUNCTION(RWSTRING("AnimClose"))
    RWASSERT(instance)

    # one less module instance
    morphModule.numInstances -= 1

    RWRETURN(instance)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# Morph target animation functions
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

static void *
def AtomicAnimCtorDtor(object, offset, size):
    atomicAnim: "RpMorphAtomicAnim" = None

    RWFUNCTION(RWSTRING("AtomicAnimCtorDtor"))
    RWASSERT(object)

    atomicAnim = RWATOMICGETANIM(object)

    # Most of this gets set up when we try and add time
    # NOTE: Constructor and Destructor are the same
    atomicAnim.interp = None
    atomicAnim.position = (0.0)
    atomicAnim.lastGeom = None

    RWRETURN(object)

static void *
def AtomicAnimCopy(dstObject, srcObject, offset, size):
    dstAtomicAnim: "RpMorphAtomicAnim" = None
    srcAtomicAnim: "RpMorphAtomicAnim" = None
    dstInterpolator: "RpInterpolator" = None
    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("AtomicAnimCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    dstAtomicAnim = RWATOMICGETANIM(dstObject)
    srcAtomicAnim = RWATOMICGETCONSTANIM(srcObject)
    dstInterpolator = RpAtomicGetInterpolator(dstObject)
    geometry = RpAtomicGetGeometry(srcObject)

    # If the geometry has changed underneath the atomic,
    # don't copy anything
    if srcAtomicAnim.lastGeom != geometry:
        dstAtomicAnim.interp = None
        dstAtomicAnim.position = (0.0)
        dstAtomicAnim.lastGeom = None
    else:
        # Duplicate all the fields
        # - we assume that the atomic shares the geometry
        dstAtomicAnim.interp = srcAtomicAnim.interp
        dstAtomicAnim.position = srcAtomicAnim.position
        dstAtomicAnim.lastGeom = srcAtomicAnim.lastGeom

        # Also update the interpolator in the destination
        # if an interpolator is set up
        if dstAtomicAnim.interp:
            RpInterpolatorSetStartMorphTarget(dstInterpolator, dstAtomicAnim. interp.startMorphTarget, dstObject)
            RpInterpolatorSetEndMorphTarget(dstInterpolator, dstAtomicAnim. interp.endMorphTarget, dstObject)
            RpInterpolatorSetScale(dstInterpolator, dstAtomicAnim.interp.time, dstObject)
            RpInterpolatorSetValue(dstInterpolator, dstAtomicAnim.position, dstObject)

    RWRETURN(dstObject)

static void *
def GeomAnimDtor(object, offset, size):
    geomAnim: "RpMorphGeometryAnim" = None

    RWFUNCTION(RWSTRING("GeomAnimDtor"))
    RWASSERT(object)

    geomAnim = RPGEOMETRYGETANIM(object)

    if geomAnim.allInterps:
        # Free up the interpolator memory
        # allocated in RpMorphGeometryCreateInterpolators
        RwFree(geomAnim.allInterps)
    geomAnim.allInterps = None
    geomAnim.numInterpolators = 0

    RWRETURN(object)

static void *
def GeomAnimCopy(dstObject, srcObject, offset, size):
    dstGeomAnim: "RpMorphGeometryAnim" = None
    srcGeomAnim: "RpMorphGeometryAnim" = None

    RWFUNCTION(RWSTRING("GeomAnimCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    dstGeomAnim = RPGEOMETRYGETANIM(dstObject)
    srcGeomAnim = RPGEOMETRYGETCONSTANIM(srcObject)

    # Only need to do stuff if the src has interpolators
    # - dst has already been ctor'ed
    if srcGeomAnim.numInterpolators > 0:
        # Duplicate the interpolators
        RwUInt32 sizeOfInterps =
        srcGeomAnim.numInterpolators * len(RpMorphInterpolator)

        dstGeomAnim.allInterps = (RwMalloc(sizeOfInterps, rwID_MORPHPLUGIN | rwMEMHINTDUR_EVENT))
        if not dstGeomAnim.allInterps:
            # Duplication failed due to malloc failure, send error back
            RWRETURN(None)

        # Copy across the info itself
        dstGeomAnim.numInterpolators = srcGeomAnim.numInterpolators
        memcpy(dstGeomAnim.allInterps, srcGeomAnim.allInterps, sizeOfInterps)

    RWRETURN(dstObject)

static RwStream *
def GeomAnimWriteStream(stream, binaryLength, object, offsetInObject, sizeInObject):
    geomAnim: "RpMorphGeometryAnim" = None
    numInterpolators: "RwInt32" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("GeomAnimWriteStream"))
    RWASSERT(stream)
    RWASSERT(object)

    geomAnim = RPGEOMETRYGETCONSTANIM(object)

    numInterpolators = geomAnim.numInterpolators
    if not RwStreamWriteInt (stream, numInterpolators, len(numInterpolators)):
        # Failed to write to the stream, ooops
        RWRETURN(False)

    for i in range(0, numInterpolators):
        binAnimInterp: "_rpBinaryAnimInterpolator" = None

        RWASSERT(geomAnim.allInterps)

        binAnimInterp.flags = geomAnim.allInterps[i].flags
        binAnimInterp.startMorphTarget =
        geomAnim.allInterps[i].startMorphTarget
        binAnimInterp.endMorphTarget =
        geomAnim.allInterps[i].endMorphTarget
        binAnimInterp.time = geomAnim.allInterps[i].time
        binAnimInterp.nextInterpIndex =
        geomAnim.allInterps[i].next - geomAnim.allInterps

        RwMemRealToFloat32(binAnimInterp.time, len(binAnimInterp.time))
        RwMemLittleEndian32(binAnimInterp, len(binAnimInterp))

        if not RwStreamWrite (stream, binAnimInterp, len(binAnimInterp)):
            # Failed to write to the stream, ooops
            RWRETURN(None)

    # OK, we're all done
    RWRETURN(stream)

static RwStream *
def GeomAnimReadStream(stream, binaryLength, object, offsetInObject, sizeInObject):
    geomAnim: "RpMorphGeometryAnim" = None
    numInterpolators: "RwInt32" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("GeomAnimReadStream"))
    RWASSERT(stream)
    RWASSERT(object)

    geomAnim = RPGEOMETRYGETANIM(object)

    if not RwStreamReadInt (stream, numInterpolators, len(numInterpolators)):
        # Failed to read the stream, ooops
        RWRETURN(None)

    if numInterpolators > 0:
        if not RpMorphGeometryCreateInterpolators (object, numInterpolators):
            # Failed, propagate error back
            RWRETURN(None)

        # Now need to read in interpolators themselves
        for i in range(0, numInterpolators):
            binAnimInterp: "_rpBinaryAnimInterpolator" = None
            size: "RwUInt32" = None

            size = len(binAnimInterp)
            if RwStreamRead(stream, binAnimInterp, size) != size:
                # Failed to read the stream, ooops
                RWRETURN(None)

            RwMemNative32(binAnimInterp, len(binAnimInterp))
            RwMemFloat32ToReal(binAnimInterp.time, len(binAnimInterp.time))

            RWASSERT(geomAnim.allInterps)

            # Do it this way so we can do our own thing
            # with the next pointer!!
            geomAnim.allInterps[i].flags = binAnimInterp.flags
            geomAnim.allInterps[i].startMorphTarget =
            binAnimInterp.startMorphTarget
            geomAnim.allInterps[i].endMorphTarget =
            binAnimInterp.endMorphTarget
            geomAnim.allInterps[i].time = binAnimInterp.time
            geomAnim.allInterps[i].recipTime =
            ((1.0)) / (binAnimInterp.time)
            geomAnim.allInterps[i].next =
            &geomAnim.allInterps[binAnimInterp.nextInterpIndex]

    # All done
    RWRETURN(stream)

RwInt32: "static" = None
def GeomAnimSizeStream(object, offsetInObject, sizeInObject):
    needToStream: "RwBool" = None
    const RpMorphGeometryAnim *geomAnim =
    RPGEOMETRYGETCONSTANIM(object)

    RWFUNCTION(RWSTRING("GeomAnimSizeStream"))

    # No interpolators, no morph data
    needToStream = (0 != geomAnim.numInterpolators)

    if needToStream:
        size: "RwInt32" = None
        size = len(RwInt32); /* numInterpolators */
        size +=
        (geomAnim.numInterpolators * len(_rpBinaryAnimInterpolator))

        RWRETURN(size)

    # By default do not need to stream extension data
    RWRETURN(0)

RwReal: "static" = None
def DefaultGeomAnimCB(atomic, position):
    atomicAnim: "RpMorphAtomicAnim" = None
    newPos: "RwReal" = None

    RWFUNCTION(RWSTRING("DefaultGeomAnimCB"))
    RWASSERT(atomic)

    atomicAnim = RWATOMICGETANIM(atomic)
    newPos = position - atomicAnim.interp.time
    if newPos < (0.0):
        newPos = (0.0)

    atomicAnim.interp = atomicAnim.interp.next

    RWRETURN(newPos)

static void *
def GeomAnimCtor(object, offset, size):
    geomAnim: "RpMorphGeometryAnim" = None

    RWFUNCTION(RWSTRING("GeomAnimCtor"))
    RWASSERT(object)

    geomAnim = RPGEOMETRYGETANIM(object)

    geomAnim.numInterpolators = 0
    geomAnim.allInterps = None
    geomAnim.fpAnimCntrlCB = DefaultGeomAnimCB

    RWRETURN(object)

#
# \ingroup rpmorph
# \ref RpMorphGeometryCreateInterpolators
# is used to create the given number of interpolators in the animation
# extension data of the specified geometry.
#
# The morph plugin must be attached before using this function.
#
# \param geometry Pointer to the geometry.
#
# \param numInterps  A RwInt32 value equal to the number of interpolators.
#
# \return
# a pointer to the geometry if successful or NULL if there is an error.
#
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphPluginAttach
RpGeometry *
def RpMorphGeometryCreateInterpolators(geometry, numInterps):
    geomAnim: "RpMorphGeometryAnim" = None

    RWAPIFUNCTION(RWSTRING("RpMorphGeometryCreateInterpolators"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(geometry)
    RWASSERT(numInterps > 0)

    # Allocate some interpolators
    geomAnim = RPGEOMETRYGETANIM(geometry)

    # Prevent memory leaks by freeing up old interpolators
    if geomAnim.allInterps:
        RwFree(geomAnim.allInterps)
        geomAnim.numInterpolators = 0
        geomAnim.allInterps = None

    geomAnim.allInterps = (RpMorphInterpolator *)
    RwMalloc(numInterps * len(RpMorphInterpolator), rwID_MORPHPLUGIN | rwMEMHINTDUR_EVENT)

    if not geomAnim.allInterps:
        # Malloc failure
        RWRETURN(None)

    # Save the quantity
    geomAnim.numInterpolators = numInterps

    # Clear it all out, so we don't do stupid things
    memset(geomAnim.allInterps, 0, numInterps * len(RpMorphInterpolator))

    RWRETURN(geometry)

#
# \ingroup rpmorph
# \ref RpMorphGeometrySetInterpolator
# is used to initialize the interpolator in the specified geometry with
# the given index using the specified start morph target index, end
# morph target index and time duration (in seconds) that the
# interpolator will run for. The interpolator is specified with an index
# into the interpolator array in the geometry's animation extension
# data. The start and end morph targets are specified with indices into
# the geometry's morph target array.
#
# The morph plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \param interpNum  A RwInt32 value equal to the index of the
# interpolator.
#
# \param startKey  A RwInt32 value equal to the index of the start
# morph target.
#
# \param endKey  A RwInt32 value equal to the index of the end morph
# target.
#
# \param time  A RwReal value equal to the interpolator duration.
#
# \return
# a pointer to the geometry if successful or NULL if there is an error.
#
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphPluginAttach
RpGeometry *
def RpMorphGeometrySetInterpolator(geometry, interpNum, startKey, endKey, time):
    geomAnim: "RpMorphGeometryAnim" = None
    interpolator: "RpMorphInterpolator" = None

    RWAPIFUNCTION(RWSTRING("RpMorphGeometrySetInterpolator"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(geometry)

    geomAnim = RPGEOMETRYGETANIM(geometry)

    RWASSERT(interpNum >= 0)
    RWASSERT(interpNum < geomAnim.numInterpolators)
    RWASSERT(geomAnim.allInterps)

    interpolator = geomAnim.allInterps[interpNum]

    interpolator.flags = 0
    interpolator.startMorphTarget = startKey
    interpolator.endMorphTarget = endKey
    interpolator.time = time
    interpolator.recipTime = ((1.0)) / (time)

    if interpNum == (geomAnim.numInterpolators - 1):
        RWASSERT(geomAnim.allInterps)
        interpolator.next = geomAnim.allInterps[0]
    else:
        interpolator.next = interpolator + 1

    RWRETURN(geometry)

#
# \ingroup rpmorph
# \ref RpMorphGeometrySetNextInterpolator
# is used to set the interpolator that will be executed after the
# current interpolator has expired.
#
# The morph plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \param interpNum  A RwInt32 value equal to the index of the current
# interpolator.
#
# \param interpNumNext  A RwInt32 value equal to the index of the next
# interpolator.
#
# \return
# a pointer to the geometry if successful or NULL if there is an error.
#
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphPluginAttach
RpGeometry *
def RpMorphGeometrySetNextInterpolator(geometry, interpNum, interpNumNext):
    geomAnim: "RpMorphGeometryAnim" = None

    interpolator: "RpMorphInterpolator" = None
    interpolatorNext: "RpMorphInterpolator" = None

    RWAPIFUNCTION(RWSTRING("RpMorphGeometrySetNextInterpolator"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(geometry)

    geomAnim = RPGEOMETRYGETANIM(geometry)

    RWASSERT(interpNum >= 0)
    RWASSERT(interpNum < geomAnim.numInterpolators)

    RWASSERT(geomAnim.allInterps)
    interpolator = geomAnim.allInterps[interpNum]
    interpolatorNext = geomAnim.allInterps[interpNumNext]

    interpolator.next = interpolatorNext

    RWRETURN(geometry)

#
# \ingroup rpmorph
# \ref RpMorphGeometrySetCallBack
# is used to define the callback function associated with the specified
# geometry.
#
# The morph plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \param animCB  Pointer to the callback function.
#
# \return
# pointer to the geometry if successful or NULL if there is an error.
#
# \see RpMorphGeometryGetCallBack
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphPluginAttach
RpGeometry *
def RpMorphGeometrySetCallBack(geometry, animCB):
    geomAnim: "RpMorphGeometryAnim" = None

    RWAPIFUNCTION(RWSTRING("RpMorphGeometrySetCallBack"))

    RWASSERT(morphModule.numInstances)
    RWASSERT(geometry)
    RWASSERT(animCB)

    geomAnim = RPGEOMETRYGETANIM(geometry)

    geomAnim.fpAnimCntrlCB = animCB

    RWRETURN(geometry)

#
# \ingroup rpmorph
# \ref RpMorphGeometryGetCallBack
# is used to retrieve the callback function associated with the
# specified geometry.
#
# The morph plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return
# pointer to the callback function if successful or NULL if there is an
# error.
#
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphPluginAttach
RpMorphGeometryCallBack
def RpMorphGeometryGetCallBack(geometry):
    geomAnim: "RpMorphGeometryAnim" = None

    RWAPIFUNCTION(RWSTRING("RpMorphGeometryGetCallBack"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(geometry)

    geomAnim = RPGEOMETRYGETCONSTANIM(geometry)

    RWRETURN(geomAnim.fpAnimCntrlCB)

#
# \ingroup rpmorph
# \ref RpMorphAtomicSetCurrentInterpolator
# is used to set the specified atomic's current interpolator.
#
# The morph plugin must be attached before using this function.
#
# \param atomic  Pointer to the atomic for which the morph target animation
# extension data is to be set.
# \param interpNum  a RwInt32 value equal to the index of an interpolator which is
# to become the current interpolator.
#
# \return
# a pointer to the atomic if successful or NULL if there is an error.
#
# \see RpMorphAtomicSetCurrentInterpolator
# \see RpMorphGeometryGetInterpolator
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphPluginAttach
RpAtomic *
def RpMorphAtomicSetCurrentInterpolator(atomic, interpNum):

    geometry: "RpGeometry" = None

    RWAPIFUNCTION(RWSTRING("RpMorphAtomicSetCurrentInterpolator"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(atomic)

    geometry = RpAtomicGetGeometry(atomic)

    if geometry:
        atomicAnim = RWATOMICGETANIM(atomic)
        geomAnim = RPGEOMETRYGETANIM(geometry)
        RpInterpolator *interpolator =
        RpAtomicGetInterpolator(atomic)

        start: "RwInt16" = None
        end: "RwInt16" = None
        scale: "RwReal" = None

        RWASSERT(interpNum >= 0)
        RWASSERT(interpNum < geomAnim.numInterpolators)

        # If the geometry has changed then initialise it
        if (atomicAnim.lastGeom != geometry):
            atomicAnim.lastGeom = geometry

        RWASSERT(geomAnim.allInterps)
        atomicAnim.interp = geomAnim.allInterps[interpNum]

        # Just need to update the interpolator in the atomic
        start = atomicAnim.interp.startMorphTarget
        RpInterpolatorSetStartMorphTarget(interpolator, start, atomic)
        end = atomicAnim.interp.endMorphTarget
        RpInterpolatorSetEndMorphTarget(interpolator, end, atomic)
        RpInterpolatorSetValue(interpolator, 0.0, atomic)
        scale = atomicAnim.interp.time
        RpInterpolatorSetScale(interpolator, scale, atomic)

        # All done
        RWRETURN(atomic)

    # No geometry,
    # how can we possible do any morph target animation
    RWERROR((E_RP_MORPH_NOGEOMETRY))
    RWRETURN(None)

#
# \ingroup rpmorph
# \ref RpMorphAtomicGetCurrentInterpolator
# is used to retrieve the index of the specified atomic's current
# interpolator.
#
# The morph plugin must be attached before using this function.
#
# \param atomic  Pointer to the atomic containing morph target animation
# extension data.
#
# \return
# a RwInt32 value equal to the index of the current interpolator if
# successful or - 1 if there is an error.
#
# \see RpMorphAtomicSetCurrentInterpolator
# \see RpMorphGeometryGetInterpolator
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphPluginAttach
RwInt32
def RpMorphAtomicGetCurrentInterpolator(atomic):
    geometry: "RpGeometry" = None

    RWAPIFUNCTION(RWSTRING("RpMorphAtomicGetCurrentInterpolator"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(atomic)

    geometry = RpAtomicGetGeometry(atomic)

    if geometry:
        atomicAnim = RWATOMICGETANIM(atomic)
        geomAnim = RPGEOMETRYGETANIM(geometry)
        i: "RwInt32" = None

        for i in range(0, geomAnim.numInterpolators):
            RWASSERT(geomAnim.allInterps)

            if atomicAnim.interp == geomAnim.allInterps[i]:
                # All done
                RWRETURN(i)

        RWRETURN(-1)

    # No geometry,
    # how can we possible do any morph target animation
    RWERROR((E_RP_MORPH_NOGEOMETRY))
    RWRETURN(-1)

#
# \ingroup rpmorph
# \ref RpMorphGeometryGetInterpolator
# is used to retrieve a pointer to the specified geometry's interpolator
# which has the given index.
#
# The morph plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing morph target animation
# extension data.
#
# \param interpNum  A RwInt32 value equal to the index of the
# interpolator.
#
# \return
# a pointer to the interpolator if successful or NULL if there is an
# error.
#
# \see RpMorphAtomicSetCurrentInterpolator
# \see RpMorphAtomicGetCurrentInterpolator
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetTime
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphPluginAttach
RpMorphInterpolator *
def RpMorphGeometryGetInterpolator(geometry, interpNum):
    geomAnim: "RpMorphGeometryAnim" = None

    RWAPIFUNCTION(RWSTRING("RpMorphGeometryGetInterpolator"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(geometry)

    geomAnim = RPGEOMETRYGETANIM(geometry)

    if (interpNum >= 0) and (interpNum < geomAnim.numInterpolators):
        RWASSERT(geomAnim.allInterps)
        RWRETURN(geomAnim.allInterps[interpNum])

    RWRETURN(None)

# Legacy version of above
RpMorphInterpolator *
_rpMorphAtomicGetInterpolator(RpAtomic * atomic, RwInt32 interpNum)
    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("_rpMorphAtomicGetInterpolator"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(atomic)

    geometry = RpAtomicGetGeometry(atomic)

    if geometry:
        RWRETURN(RpMorphGeometryGetInterpolator(geometry, interpNum))

    # No geometry,
    # how can we possible do any morph target animation
    RWERROR((E_RP_MORPH_NOGEOMETRY))
    RWRETURN(None)

#
# \ingroup rpmorph
# \ref RpMorphAtomicSetTime
# is used to define the position of the specified atomic's current
# interpolator.
#
# The morph plugin must be attached before using this function.
#
# \param atomic  Pointer to the atomic containing morph target animation
# extension data.
#
# \param time  A RwReal value equal to the time.
#
# \return
# a pointer to the atomic if successful or NULL if there is an error.
#
# \see RpMorphAtomicAddTime
# \see RpMorphAtomicSetCurrentInterpolator
# \see RpMorphAtomicGetCurrentInterpolator
# \see RpMorphGeometryGetInterpolator
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphPluginAttach
RpAtomic *
def RpMorphAtomicSetTime(atomic, time):
    geometry: "RpGeometry" = None

    RWAPIFUNCTION(RWSTRING("RpMorphAtomicSetTime"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(atomic)
    RWASSERT(atomic)

    geometry = RpAtomicGetGeometry(atomic)

    if geometry:
        atomicAnim = RWATOMICGETANIM(atomic)
        geomAnim = RPGEOMETRYGETANIM(geometry)
        RpInterpolator *interpolator =
        RpAtomicGetInterpolator(atomic)

        # If the geometry has changed or
        # the interp pointer has not been initialised,
        # then initialise it to the start of the animation...
        if (atomicAnim.lastGeom != geometry) or (not atomicAnim.interp):
            atomicAnim.interp = geomAnim.allInterps
            atomicAnim.lastGeom = geometry

        # Check the atomicAnim has an interpolators
        if atomicAnim.interp:
            start: "RwInt16" = None
            end: "RwInt16" = None
            scale: "RwReal" = None

            RWASSERT(time >= (0.0))
            RWASSERT(time <= atomicAnim.interp.time)

            # Set the time
            atomicAnim.position = time

            # Just need to update the interpolator
            # in the atomic

            start = atomicAnim.interp.startMorphTarget
            RpInterpolatorSetStartMorphTarget(interpolator, start, atomic)

            end = atomicAnim.interp.endMorphTarget
            RpInterpolatorSetEndMorphTarget(interpolator, end, atomic)
            RpInterpolatorSetValue(interpolator, atomicAnim.position, atomic)
            scale = atomicAnim.interp.time
            RpInterpolatorSetScale(interpolator, scale, atomic)

        # All done
        RWRETURN(atomic)

    # No geometry,
    # how can we possible do any morph target animation
    RWERROR((E_RP_MORPH_NOGEOMETRY))
    RWRETURN(None)

#
# \ingroup rpmorph
# \ref RpMorphAtomicAddTime
# is used to advance the morph target animation of the specified atomic
# by the given amount. The time is measured in seconds and would
# normally represent the time elapsed between two successive rendering
# frames.
#
# The morph plugin must be attached before using this function.
#
# \param atomic  Pointer to the atomic containing morph target animation
# extension data.
#
# \param time  A RwReal value equal to the time increment.
#
# \return
# a pointer to the atomic if successful or NULL if there is an error.
#
# \see RpMorphAtomicSetTime
# \see RpMorphAtomicSetCurrentInterpolator
# \see RpMorphAtomicGetCurrentInterpolator
# \see RpMorphGeometryGetInterpolator
# \see RpMorphGeometryCreateInterpolators
# \see RpMorphGeometrySetInterpolator
# \see RpMorphGeometrySetNextInterpolator
# \see RpMorphGeometrySetCallBack
# \see RpMorphGeometryGetCallBack
# \see RpMorphPluginAttach
RpAtomic *
def RpMorphAtomicAddTime(atomic, time):
    geometry: "RpGeometry" = None

    RWAPIFUNCTION(RWSTRING("RpMorphAtomicAddTime"))
    RWASSERT(morphModule.numInstances)
    RWASSERT(atomic)

    geometry = RpAtomicGetGeometry(atomic)

    if geometry:
        atomicAnim = RWATOMICGETANIM(atomic)
        geomAnim = RPGEOMETRYGETANIM(geometry)
        RpInterpolator *interpolator =
        RpAtomicGetInterpolator(atomic)

        # If the geometry has changed or
        # the interp pointer has not been initialised,
        # then initialise it to the start of the animation...
        if (atomicAnim.lastGeom != geometry) or (not atomicAnim.interp):
            atomicAnim.interp = geomAnim.allInterps
            atomicAnim.lastGeom = geometry

        # Check the atomicAnim has an interpolators
        if atomicAnim.interp:
            start: "RwInt16" = None
            end: "RwInt16" = None
            scale: "RwReal" = None

            # Add the time
            atomicAnim.position += time

            # Skip to next interpolator if necessary
            while atomicAnim.position > atomicAnim.interp.time:
                atomicAnim.position =
                geomAnim.fpAnimCntrlCB(atomic, atomicAnim.position)

            # Just need to update the interpolator in the atomic
            start = atomicAnim.interp.startMorphTarget
            RpInterpolatorSetStartMorphTarget(interpolator, start, atomic)
            end = atomicAnim.interp.endMorphTarget
            RpInterpolatorSetEndMorphTarget(interpolator, end, atomic)
            RpInterpolatorSetValue(interpolator, atomicAnim.position, atomic)
            scale = atomicAnim.interp.time
            RpInterpolatorSetScale(interpolator, scale, atomic)

        # All done
        RWRETURN(atomic)

    # No geometry,
    # how can we possible do any morph target animation
    RWERROR((E_RP_MORPH_NOGEOMETRY))
    RWRETURN(None)

#
# \ingroup rpmorph
# \ref RpMorphPluginAttach
# is used to attach the morph plugin to the RenderWare system to enable
# the generation of morph target animations. The plugin must be
# attached between initializing the system with RwEngineInit and opening
# it with RwEngineOpen.
#
# \note The morph plugin requires the world plug-in to be
# attached. The include file rpmorph.h is also required and must be
# included by an application wishing to generate morph target
# animations.
#
# \return
# TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStart
# \see RpWorldPluginAttach
RwBool
def RpMorphPluginAttach():
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMorphPluginAttach"))

    offset =
    RwEngineRegisterPlugin(0, rwID_MORPHPLUGIN, AnimOpen, AnimClose)

    if offset < 0:
        RWRETURN(False)

    # Extend into geometries

    # MORPH ANIMATION
    atomicAnimOffset =
    RpAtomicRegisterPlugin(len(RpMorphAtomicAnim), rwID_MORPHPLUGIN, AtomicAnimCtorDtor, AtomicAnimCtorDtor, AtomicAnimCopy)
    if atomicAnimOffset < 0:
        RWRETURN(False)

    # No details to save from the atomic
    # - everything'll work once we add some time

    # MORPH ANIMATION
    geomAnimOffset =
    RpGeometryRegisterPlugin(len(RpMorphGeometryAnim), rwID_MORPHPLUGIN, GeomAnimCtor, GeomAnimDtor, GeomAnimCopy)
    if geomAnimOffset < 0:
        RWRETURN(False)

    offset =
    RpGeometryRegisterPluginStream(rwID_MORPHPLUGIN, GeomAnimReadStream, GeomAnimWriteStream, GeomAnimSizeStream)
    if offset < 0:
        RWRETURN(False)

    RWRETURN(True)
