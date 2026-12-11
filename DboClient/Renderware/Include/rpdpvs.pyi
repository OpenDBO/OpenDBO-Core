# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdpvs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpdpvs.h` (329 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     rpdpvs.h
#
# Abstract : Handles all syncronisation between RW and dPVS by
# chaining the dirty-frame syncronisation of RW.
# Geometry,Atomic and Camera all have dPVS structures
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Criterion Software Ltd.
#

# #if (!defined(RPDPVS_H))  (preprocessor? i barely know her)
RPDPVS_H = True
# Doxygen plugin groups.

#
# Include files
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpdpvs.rpe__________.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

# #if (defined(__cplusplus))
# #endif /* (defined(__cplusplus)) */

#
# \ingroup rpdpvs
# \ref RpDPVSGetTimeCallBack is the function called by dPVS when it needs
# to know the elapsed time.
#
# \warning This function is needed by dPVS. The timer function
# should provide a mimimum 20Hz timer.
#
# \return time value
# typedef             RwReal(*RpDPVSGetTimeCallBack) (void)

#
# \ingroup rpdpvs
# \ref RpDPVSVisibleAtomicCallBack is the function called by dPVS when an
# atomic is found to be visible.This allows the user to perform specific
# actions on the visible atomics.
#
# \param atomic pointer to a visible atomic
# typedef void        (*RpDPVSVisibleAtomicCallBack) (RpAtomic * atomic)

#
# \ingroup rpdpvs
# \ref RpDPVSVisibleWorldSectorCallBack is the function called by dPVS when
# an world sector is found to be visible. This allows the user to perform
# specific action on the visible world sectors.
#
# \param sector pointer to a world sector
# typedef void        (*RpDPVSVisibleWorldSectorCallBack) (RpWorldSector * sector)

#
# \ingroup rpdpvs
# \ref RpDPVSDebugOutput2DLinesCallBack is the function called by dPVS when it
# needs to render 2D lines. It provides a way for the user to render debugging
# output.
#
# \param  verts pointer a table of type RwV2d
# \param  color color of the line
# typedef void        (*RpDPVSDebugOutput2DLinesCallBack) (const RwV2d * verts, const RwRGBA color)

#
# \ingroup rpdpvs
# \ref RpDPVSDebugOutput2DLinesCallBack is the function called by dPVS when it
# needs to render 3D lines. It provides a way for the user to render debugging output.
#
# \param  verts pointer a table of type RwV3d
# \param  color color of the line
# typedef void        (*RpDPVSDebugOutput3DLinesCallBack) (const RwV3d * verts, const RwRGBA color)

#
# \ingroup rpdpvs
# \ref RpDPVSDebugOutputBufferCallBack is the function called by dPVS when it needs
# to display a buffer,
# for example a depth buffer or a occulusion buffer. It provides
# a way for the user to render debugging output.
#
# \param  buffer      pointer to an 8bit buffer
# \param  bw          width of the buffer
# \param  bh          height of the buffer
# \param  bufferType  type of the buffer
# typedef void        (*RpDPVSDebugOutputBufferCallBack) (const unsigned char *buffer, int bw, int bh, RwUInt32 bufferType)

# #if (defined(__cplusplus))
extern "C"
    # #endif /* (defined(__cplusplus)) */

    # flags for passing onto DPVS
    rpDPVS_OCCLUDER_SILHOUETTES = 1
    rpDPVS_OBJECT_BOUNDS = 2
    rpDPVS_COVERAGE_BUFFER = 3
    rpDPVS_DEPTH_BUFFER = 4
    rpDPVS_FULLBLOCKS_BUFFER = 5

    #
    # \ingroup rpdpvs
    # \ref RpDPVSAtomicFlag represents the different flags that can modify the
    # behaviors of atomics during the visibility queries.
    class RpDPVSAtomicFlag(IntEnum):
        rpDPVS_ATOMIC_ENABLED = 0
        /**<if the ENABLED flag is set to FALSE = auto()
        * it will be interpreted as if the = auto()
        * atomic did not exist at all during = auto()
        * visibility queries. Non-enabled = auto()
        * objects have zero processing overhead = auto()
        * during visibility traversals. Large = auto()
        * portions of a scene can thus be = auto()
        * disabled and ensure that the = auto()
        * disabled objects will not slow down = auto()
        * the visibility processing.*/ = auto()
        rpDPVS_ATOMIC_CONTRIBUTION_CULLING = auto()
        /**<An object can be subjected to = auto()
        * contribution culling unless the = auto()
        * CONTRIBUTION_CULLING flag is = auto()
        * disabled. See \ref RpDPVSSetCoverage = auto()
        * for mores information on contribution = auto()
        *  culling.*/ = auto()
        rpDPVS_ATOMIC_UNBOUNDED = auto()
        /**<If the UNBOUNDED flag is set = auto()
        the = auto()
        * object is treated as having an = auto()
        * infinite size = auto()
        regardless of its = auto()
        * actual size. An unbounded object is = auto()
        * always visible if its world sector = auto()
        * is visible. No view frustum or = auto()
        * occlusion culling is ever performed. = auto()
        * The unbounded atomic is never used = auto()
        * as an occluder.*/ = auto()
        rpDPVS_ATOMIC_FORCEENUMSIZE = RWFORCEENUMSIZEINT
    RpDPVSAtomicFlag = enum RpDPVSAtomicFlag


    class RpDPVSAddAtomicHints(IntEnum):
        rpDPVS_USE_GEOMETRY = 0
        rpDPVS_USE_BOUNDING_BOX = auto()
        rpDPVS_USE_BOUNDING_SPHERE = auto()
        rpDPVS_USE_FORCEENUMSIZE = RWFORCEENUMSIZEINT

    #
    # \ingroup rpdpvs
    # \ref RpDPVSAddAtomicHints allows the user to specify the
    # way dPVS should handle an atomic.
    #
    RpDPVSAddAtomicHints = enum RpDPVSAddAtomicHints

    # controlling rendering
    void: "extern" = None
    RpDPVSAtomicUseParentVisibility(RpAtomic * atomic)

    void: "extern" = None
    RpDPVSAddFlags(RwUInt32 flags)

    void: "extern" = None
    RpDPVSRemoveFlags(RwUInt32 flags)

    void: "extern" = None
    RpDPVSCommand(const RwChar * message)

    extern RwCamera *
    RpDPVSSetCoverage(RwCamera * camera, RwReal w, RwReal h, RwReal opacity)

    extern RwCamera *
    RpDPVSSetCulling(RwCamera * camera, RwBool enable)

    extern RpWorld *
    RpDPVSWorldRemoveAtomic(RpWorld * world, RpAtomic * atomic)

    extern RpWorld *
    RpDPVSWorldAddOccludingAtomic(RpWorld * world, RpAtomic *atomic)

    extern RpWorld *
    RpDPVSWorldAddNonOccludingAtomic(RpWorld *world, RpAtomic *atomic, RwUInt32 hints)

    extern RpWorld *
    RpDPVSWorldRemoveClump(RpWorld * world, RpClump * clump)

    extern RpWorld *
    RpDPVSWorldAddOccludingClump(RpWorld * world, RpClump * clump)

    extern RpWorld *
    RpDPVSWorldAddNonOccludingClump(RpWorld * world, RpClump * clump, RwUInt32 hints)

    extern RpWorld *
    RpDPVSWorldRemoveCamera(RpWorld * world, RwCamera * camera)

    extern RpWorld *
    RpDPVSWorldAddCamera(RpWorld * world, RwCamera * camera)

    # render the objects in view
    void: "extern" = None
    RpDPVSWorldRender(RpWorld * world)

    void: "extern" = None
    RpDPVSStatisticsGet(RwInt32 * viscount, RwInt32 * cullcount, RwInt32 * ocount, RwInt32 * synccount)

    # initisalisation
    RwInt32: "extern" = None
    RpDPVSPluginAttach(void)

    void: "extern" = None
    RpDPVSOpen(void)

    void: "extern" = None
    RpDPVSSetGetTimeCallBack(RpDPVSGetTimeCallBack getTimeCallBack)

    void: "extern" = None
    RpDPVSSetVisibleAtomicCallBack(const RpDPVSVisibleAtomicCallBack visibleAtomicCallBack)

    RpDPVSVisibleAtomicCallBack: "extern" = None
    RpDPVSGetVisibleAtomicCallBack(void)

    void: "extern" = None
    RpDPVSSetVisibleWorldSectorCallBack(const RpDPVSVisibleWorldSectorCallBack visibleWorldSectorCallBack)

    RpDPVSVisibleWorldSectorCallBack: "extern" = None
    RpDPVSGetVisibleWorldSectorCallBack(void)

    void: "extern" = None
    RpDPVSSetDebugOutput2DLinesCallBack(const RpDPVSDebugOutput2DLinesCallBack debugOutput2DLinesCallBack)

    RpDPVSDebugOutput2DLinesCallBack: "extern" = None
    RpDPVSGetDebugOutput2DLinesCallBack(void)

    void: "extern" = None
    RpDPVSSetDebugOutput3DLinesCallBack(const RpDPVSDebugOutput3DLinesCallBack debugOutput3DLinesCallBack)

    RpDPVSDebugOutput3DLinesCallBack: "extern" = None
    RpDPVSGetDebugOutput3DLinesCallBack(void)

    void: "extern" = None
    RpDPVSSetDebugOutputBufferCallBack(const RpDPVSDebugOutputBufferCallBack debugOutputBufferCallBack)

    RpDPVSDebugOutputBufferCallBack: "extern" = None
    RpDPVSGetDebugOutputBufferCallBack(void)

    extern RpAtomic *
    RpDPVSAtomicSetFlag(RpAtomic *atomic, RwUInt32 flag, RwBool value)

    RwBool: "extern" = None
    RpDPVSAtomicGetFlag(RpAtomic *atomic, RwUInt32 flag)

    extern void RpDPVSClose(void)

    # #if (defined(__cplusplus))
/* extern "C" */
# #endif /* (defined(__cplusplus)) */


# alias through RpDPVS plugin
# #if (!defined(_RPDPVS))
RpWorldRender = RpDPVSWorldRender
RpWorldRemoveAtomic = RpDPVSWorldRemoveAtomic
# #if (defined(_RPDPVS_FORCE_NONOCCLUDE))
RpWorldAddAtomic = lambda w,c: RpDPVSWorldAddNonOccludingAtomic(w,c,rpDPVS_USE_BOUNDING_BOX)
RpWorldAddClump = lambda w,c: RpDPVSWorldAddNonOccludingClump(w,c,rpDPVS_USE_BOUNDING_BOX)
# #else /* (defined(_RPDPVS_FORCE_NONOCCLUDE)) */
RpWorldAddAtomic = RpDPVSWorldAddOccludingAtomic
RpWorldAddClump = RpDPVSWorldAddOccludingClump
# #endif /* (defined(_RPDPVS_FORCE_NONOCCLUDE)) */
RpWorldRemoveClump = RpDPVSWorldRemoveClump
RpWorldRemoveCamera = RpDPVSWorldRemoveCamera
RpWorldAddCamera = RpDPVSWorldAddCamera
# #endif /* (!defined(_RPDPVS)) */

# #endif                          /* RPDPVS_H */
