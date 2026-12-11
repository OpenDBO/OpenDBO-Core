# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rplodatm/rplodatm.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rplodatm/rplodatm.c` (1692 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# LOD Management

#
# \ingroup rplodatm
# \page rplodatmoverview RpLODAtomic Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rplodatm.h
# \li \b Libraries: rwcore, rpworld, rplodatm
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpLODAtomicPluginAttach
#
# \subsection lodatmoverview Overview
# This plugin provides high-level support for LOD management in your
# models and extends RenderWare Graphics by providing dynamic level-of-detail
# support for the RpAtomic datatype exposed by RpWorld.
#
# LOD management is linked to individual RpAtomic datatypes. The process
# is usually as follows:
#
# \li Up to ten RpGeometry objects containing the different levels of detail
# are associated with the RpAtomic using the plugin뭩 functions.
#
# \li The maximum and minimum LOD thresholds are set. The plugin uses linear
# interpolation to determine which of the RpGeometry objects is to be rendered
# at any particular time.
#
# \li The developer hooks the plugin뭩 renderer to the RpAtomic(s) for which
# LOD data has been created. (The developer can optionally use their own callback
# function instead of the default routine.)
#
# The RpLODAtomic plugin will then take care of switching between the different
# RpGeometry objects for the atomic.

#
#
# File :     rplodatm.c
#
# Abstract : Handle level of detail (LOD) geometry in RenderWare
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

from rpplugin import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rplodatm import *  # noqa: F403 (it is fine)

#
# Local Globals.

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpLodatmStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

#
# Global Types

RpLODAtomicGlobalVars = struct _rpLODAtomicGlobalVars
@dataclass  # was a struct
class _rpLODAtomicGlobalVars:
    self.engineOffset: "RwInt32" = None
    /* Offset into global data */
    self.atmCacheOffset: "RwInt32" = None
    /* Offset into global data */
    self.atmCamera: "RwCamera" = None
    self.atmCacheFreeList: "RwFreeList" = None

RpLODAtomicCache = struct _rpLODAtomicCache
@dataclass  # was a struct
class _rpLODAtomicCache:
    self.hook: "RwBool" = None
    self.atomicRender: "RpAtomicCallBackRender" = None
    self.atomicSelectLOD: "RpLODAtomicLODCallBack" = None
    self.farRange: "RwReal" = None
    self.invFarRange: "RwReal" = None
    self.curLOD: "RwInt32" = None
    self.lodGeometry = [None] * RPLODATOMICMAXLOD  # was RpGeometry[RPLODATOMICMAXLOD]

RPLODFROMATOMIC = lambda _atomic: None
((((_atomic)) + RpLODAtomicOffset))

RPLODOFFSET = lambda _ptr, _offset: None
(*(((_ptr)) + _offset))

RpLODAtomicGlobals: "RpLODAtomicGlobalVars" = None

#
static RpAtomic *
def LODAtomicDefaultLODZero(atomic, rpLODAtomicCache):
    result: "RpAtomic" = None
    geom: "RpGeometry" = None

    RWFUNCTION(RWSTRING("LODAtomicDefaultLODZero"))

    result = atomic

    RWASSERT(atomic != None)
    RWASSERT(rpLODAtomicCache != None)

    geom = RpAtomicGetGeometry(atomic)

    if geom != None:
        RpGeometryAddRef(geom)

    rpLODAtomicCache.lodGeometry[0] = geom

    RWRETURN(result)

#
RwInt32: "static" = None
def LODAtomicCallBackSelectLOD(atomic):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RwInt32" = None
    offset: "RwInt32" = None
    RwV3d vAt, atomicPos, cameraPos, cameraAt
    dot: "RwReal" = None
    camera: "RwCamera" = None

    RWFUNCTION(RWSTRING("LODAtomicCallBackSelectLOD"))

    result = -1
    offset = RpLODAtomicGlobals.atmCacheOffset
    camera = RwCameraGetCurrentCamera()

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)
    RWASSERT(camera != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        # Calculate how far the atomic is away from the viewer.
        atomicPos = RwFrameGetLTM(RpAtomicGetFrame(atomic)).pos
        cameraPos = RwFrameGetLTM(RwCameraGetFrame(camera)).pos
        cameraAt = RwFrameGetLTM(RwCameraGetFrame(camera)).at

        RwV3dSub(vAt, atomicPos, cameraPos)

        dot = RwV3dDotProduct(vAt, cameraAt)

        result = RwInt32FromRealMacro(dot * rpLODAtomicCache.invFarRange)

        result = (result < 0) ? 0 :
            pass  # TODO(snake): port the rest of this
        (result >= RPLODATOMICMAXLOD) ? RPLODATOMICMAXLOD - 1 :
            pass  # TODO(snake): port the rest of this
        result

    RWRETURN(result)

#
static RpAtomic *
def LODAtomicSelectLOD(atomic, rpLODAtomicCache):
    result: "RpAtomic" = None
    lodIdx: "RwInt32" = None
    RpGeometry *lodGeom, *geom

    RWFUNCTION(RWSTRING("LODAtomicSelectLOD"))

    result = None

    RWASSERT(atomic != None)
    RWASSERT(rpLODAtomicCache != None)

    lodIdx = (rpLODAtomicCache.atomicSelectLOD) (atomic)

    lodIdx = (lodIdx < 0) ? rpLODAtomicCache.curLOD :
        pass  # TODO(snake): port the rest of this
    (lodIdx >= RPLODATOMICMAXLOD) ? RPLODATOMICMAXLOD - 1 : lodIdx

    lodGeom = rpLODAtomicCache.lodGeometry[lodIdx]

    # Reset the geometry if changed.
    geom = RpAtomicGetGeometry(atomic)

    if lodGeom != geom:
        RpAtomicSetGeometry(atomic, lodGeom, 0)

    rpLODAtomicCache.curLOD = lodIdx

    # If we switching in a NULL geometry, then we should stop the
    # rendering atomic.
    if lodGeom != None:
        result = atomic

    RWRETURN(result)

#
#@{ Jaewon 20050602
# Removed 'static'
RpAtomic *
#@} Jaewon
def LODAtomicCallBackRender(atomic):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWFUNCTION(RWSTRING("LODAtomicCallBackRender"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        RWASSERT(rpLODAtomicCache.atomicRender != LODAtomicCallBackRender)

        result = LODAtomicSelectLOD(atomic, rpLODAtomicCache)

        if result != None:
            #@{ Jaewon 20050423
            # rpLODAtomicCache->atomicRender can be null... why?==;
            if rpLODAtomicCache.atomicRender:
                result = (rpLODAtomicCache.atomicRender(atomic))
            #@} Jaewon
    else:
        # Problem. We should not get here. Calling the atomic render
        # may end up again here so do nothing and return an error.
        RWASSERT(False)

        result = None

    RWRETURN(result)

#
static RpAtomic *
def LODAtomicHookRender(atomic, rpLODAtomicCache):
    RWFUNCTION(RWSTRING("LODAtomicHookRender"))

    RWASSERT(rpLODAtomicCache != None)

    if rpLODAtomicCache.hook == False:
        rpLODAtomicCache.atomicRender =
        RpAtomicGetRenderCallBack(atomic)

        RpAtomicSetRenderCallBack(atomic, LODAtomicCallBackRender)

        rpLODAtomicCache.hook = True

    RWRETURN(atomic)

#
static RpAtomic *
def LODAtomicUnHookRender(atomic, rpLODAtomicCache):
    RWFUNCTION(RWSTRING("LODAtomicUnHookRender"))

    RWASSERT(rpLODAtomicCache != None)

    if rpLODAtomicCache.hook:
        if rpLODAtomicCache.atomicRender != None:
            RpAtomicSetRenderCallBack(atomic, rpLODAtomicCache.atomicRender)

        rpLODAtomicCache.atomicRender = None
        rpLODAtomicCache.hook = False

    RWRETURN(atomic)

#
static RpLODAtomicCache *
def LODAtomicInitCache(rpLODAtomicCache):
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("LODAtomicInitCache"))

    RWASSERT(rpLODAtomicCache != None)

    rpLODAtomicCache.hook = False
    rpLODAtomicCache.atomicRender = None
    rpLODAtomicCache.atomicSelectLOD = LODAtomicCallBackSelectLOD

    rpLODAtomicCache.farRange = -1
    rpLODAtomicCache.invFarRange = -1

    rpLODAtomicCache.curLOD = -1

    for i in range(0, RPLODATOMICMAXLOD):
        rpLODAtomicCache.lodGeometry[i] = None

    RWRETURN(rpLODAtomicCache)

#
static RpLODAtomicCache *
def LODAtomicNewCache():
    rpLODAtomicCache: "RpLODAtomicCache" = None

    RWFUNCTION(RWSTRING("LODAtomicNewCache"))

    rpLODAtomicCache = (RpLODAtomicCache *)
    RwFreeListAlloc(RpLODAtomicGlobals.atmCacheFreeList, rwID_LODATMPLUGIN | rwMEMHINTDUR_EVENT)

    if rpLODAtomicCache != None:
        LODAtomicInitCache(rpLODAtomicCache)

    RWRETURN(rpLODAtomicCache)

#
static RpLODAtomicCache *
def LODAtomicCopyCache(rpDstLODAtomicCache, rpSrcLODAtomicCache):
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("LODAtomicCopyCache"))

    RWASSERT(rpDstLODAtomicCache != None)
    RWASSERT(rpSrcLODAtomicCache != None)

    rpDstLODAtomicCache.hook = rpSrcLODAtomicCache.hook
    rpDstLODAtomicCache.atomicRender =
    rpSrcLODAtomicCache.atomicRender

    rpDstLODAtomicCache.atomicSelectLOD =
    rpSrcLODAtomicCache.atomicSelectLOD

    rpDstLODAtomicCache.farRange = rpSrcLODAtomicCache.farRange

    rpDstLODAtomicCache.invFarRange = rpSrcLODAtomicCache.invFarRange

    rpDstLODAtomicCache.curLOD = rpSrcLODAtomicCache.curLOD

    for i in range(0, RPLODATOMICMAXLOD):
        rpDstLODAtomicCache.lodGeometry[i] =
        rpSrcLODAtomicCache.lodGeometry[i]

        if rpDstLODAtomicCache.lodGeometry[i]:
            RpGeometryAddRef(rpDstLODAtomicCache.lodGeometry[i])

    RWRETURN(rpSrcLODAtomicCache)

#
void: "static" = None
def LODAtomicDestroyCache(rpLODAtomicCache):
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("LODAtomicDestroyCache"))

    RWASSERT(rpLODAtomicCache != None)

    for i in range(0, RPLODATOMICMAXLOD):
        if rpLODAtomicCache.lodGeometry[i]:
            RpGeometryDestroy(rpLODAtomicCache.lodGeometry[i])

    LODAtomicInitCache(rpLODAtomicCache)

    RwFreeListFree(RpLODAtomicGlobals.atmCacheFreeList, rpLODAtomicCache)

    RWRETURNVOID()

#
static RwStream *
def LODAtomicCallBackReadChunk(stream, len, atomic, offset, size):
    result: "RwStream" = None
    RwUInt32 structSize, version

    RWFUNCTION(RWSTRING("LODAtomicCallBackReadChunk"))

    result = None

    if RwStreamFindChunk(stream, rwID_STRUCT, structSize, version):
        i: "RwInt32" = None
        lodGeometry: "RpGeometry" = None
        rpLODAtomicCache: "RpLODAtomicCache" = None

        RWASSERT(version >= rwLIBRARYBASEVERSION)
        RWASSERT(version <= rwLIBRARYCURRENTVERSION)

        result = stream

        rpLODAtomicCache = LODAtomicNewCache()

        # Read the atomic cache from the stream.
        RWASSERT(structSize <= len(RpLODAtomicCache))

        RwStreamRead(stream, rpLODAtomicCache, structSize)

        RwMemNative32(rpLODAtomicCache, len(RpLODAtomicCache))

        # Check if we need to read in any additional lod geometry.
        for i in range(0, RPLODATOMICMAXLOD):
            if (rpLODAtomicCache.lodGeometry[i] != None) and (i != rpLODAtomicCache.curLOD):
                if RwStreamFindChunk(stream, rwID_GEOMETRY, None, version):
                    RWASSERT(version >= rwLIBRARYBASEVERSION)
                    RWASSERT(version <= rwLIBRARYCURRENTVERSION)

                    lodGeometry = RpGeometryStreamRead(stream)
                    #@{ Jaewon 20050412
                    # Sometimes 'lodGeometry' is null... why?--;
                    if lodGeometry:
                        #@} Jaewon
                        RpGeometryAddRef(lodGeometry)

                    rpLODAtomicCache.lodGeometry[i] = lodGeometry

        # Set the missing curLOD geometry.
        if rpLODAtomicCache.curLOD >= 0:
            lodGeometry = RpAtomicGetGeometry(atomic)
            RpGeometryAddRef(lodGeometry)

            rpLODAtomicCache.lodGeometry[rpLODAtomicCache.curLOD] =
            lodGeometry

        # Reset the select LOD to the default.
        rpLODAtomicCache.atomicSelectLOD = LODAtomicCallBackSelectLOD

        # Hook into the atomic render.
        rpLODAtomicCache.hook = False
        LODAtomicHookRender(atomic, rpLODAtomicCache)

        RPLODOFFSET(atomic, offset) = rpLODAtomicCache
    else:
        RPLODOFFSET(atomic, offset) = None

    RWRETURN(result)

#
static RwStream *
def LODAtomicCallBackWriteChunk(stream, len, atomic, offset, size):
    i: "RwInt32" = None
    rpLODAtomicCache: "RpLODAtomicCache" = None

    RWFUNCTION(RWSTRING("LODAtomicCallBackWriteChunk"))

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        tmpLODAtomicCache: "RpLODAtomicCache" = None

        RwStreamWriteChunkHeader(stream, rwID_STRUCT, len(RpLODAtomicCache))

        # Write out the cache.
        tmpLODAtomicCache = *rpLODAtomicCache

        #>@ 2005.3.30 gemani
        tmpLODAtomicCache.atomicRender = None
        tmpLODAtomicCache.atomicSelectLOD = None
        for i in range(0, RPLODATOMICMAXLOD):
            if tmpLODAtomicCache.lodGeometry[i]:
                #@{ 20050513 DDonSS : Warning을 피하기 위해 형변환 처리함
                tmpLODAtomicCache.lodGeometry[i] = (RpGeometry*)1
            #@} DDonSS

        RwMemLittleEndian32(tmpLODAtomicCache, len(tmpLODAtomicCache))

        #RwStreamWrite(stream, rpLODAtomicCache,
        #              sizeof(RpLODAtomicCache));

        RwStreamWrite(stream, tmpLODAtomicCache, len(RpLODAtomicCache))
        # <@

        # Write out any lod geometry. We skip the cur lod to avoid
        # duplication.
        for i in range(0, RPLODATOMICMAXLOD):
            if (rpLODAtomicCache.lodGeometry[i] != None) and (i != rpLODAtomicCache.curLOD):
                RpGeometryStreamWrite(rpLODAtomicCache.lodGeometry[i], stream)

    RWRETURN(stream)

#
RwInt32: "static" = None
def LODAtomicCallBackGetChunkSize(atomic, offset, size):
    RwInt32 i, totalsize, geomsize
    rpLODAtomicCache: "RpLODAtomicCache" = None

    RWFUNCTION(RWSTRING("LODAtomicCallBackGetChunkSize"))

    size = 0
    totalsize = 0

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        totalsize = len(RpLODAtomicCache) + rwCHUNKHEADERSIZE

        for i in range(0, RPLODATOMICMAXLOD):
            if (rpLODAtomicCache.lodGeometry[i] != None) and (i != rpLODAtomicCache.curLOD):
                geomsize =
                RpGeometryStreamGetSize
                (rpLODAtomicCache.lodGeometry[i]) +
                rwCHUNKHEADERSIZE

                totalsize += geomsize

    RWRETURN(totalsize)

#
static void *
def LODAtomicCallBackConstructor(atomic, offset, size):
    RWFUNCTION(RWSTRING("LODAtomicCallBackConstructor"))

    RPLODOFFSET(atomic, offset) = None

    RWRETURN(atomic)

#
static void *
def LODAtomicCallBackCopy(dstAtomic, srcAtomic, offset, size):
    RpLODAtomicCache *rpSrcLODAtomicCache, *rpDstLODAtomicCache

    RWFUNCTION(RWSTRING("LODAtomicCallBackCopy"))

    RWASSERT(dstAtomic)
    RWASSERT(srcAtomic)

    rpSrcLODAtomicCache = RPLODOFFSET(srcAtomic, offset)

    # Check if the src is empty.
    if rpSrcLODAtomicCache != None:
        # Check if we need to create a new cache for the destination.
        rpDstLODAtomicCache = RPLODOFFSET(dstAtomic, offset)

        if rpDstLODAtomicCache == None:
            rpDstLODAtomicCache = LODAtomicNewCache()

        if rpDstLODAtomicCache != None:
            LODAtomicCopyCache(rpDstLODAtomicCache, rpSrcLODAtomicCache)

        RPLODOFFSET(dstAtomic, offset) = rpDstLODAtomicCache

    RWRETURN(srcAtomic)

#
static void *
def LODAtomicCallBackDestructor(atomic, offset, size):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    RWFUNCTION(RWSTRING("LODAtomicCallBackDestructor"))

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        LODAtomicUnHookRender(atomic, rpLODAtomicCache)

        LODAtomicDestroyCache(rpLODAtomicCache)

        RPLODOFFSET(atomic, offset) = None

    RWRETURN(atomic)



_rpLODAtomicCacheFreeListBlockSize = 4096 / len(RpLODAtomicCache),
_rpLODAtomicCacheFreeListPreallocBlocks = 1
_rpLODAtomicCacheFreeList: "RwFreeList" = None

#
# \ingroup rplodatm
# \ref RpLODAtomicCacheSetFreeListCreateParams allows the developer to specify
# how many RpLODAtomicCache s to preallocate space for.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
#
void
def RpLODAtomicCacheSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    # #if 0
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    RWAPIFUNCTION(RWSTRING("RpLODAtomicCacheSetFreeListCreateParams"))
    # #endif
    _rpLODAtomicCacheFreeListBlockSize = blockSize
    _rpLODAtomicCacheFreeListPreallocBlocks = numBlocksToPrealloc
    # #if 0
    RWRETURNVOID()
    # #endif




#
static void *
def LODAtomicCallBackOpen(ptr, offset, size):
    result: "void" = None

    RWFUNCTION(RWSTRING("LODAtomicCallBackOpen"))

    result = ptr

    RpLODAtomicGlobals.atmCacheFreeList =
    RwFreeListCreateAndPreallocateSpace(len(RpLODAtomicCache), _rpLODAtomicCacheFreeListBlockSize, len(RwUInt32), _rpLODAtomicCacheFreeListPreallocBlocks, _rpLODAtomicCacheFreeList, rwID_LODATMPLUGIN | rwMEMHINTDUR_EVENT)

    if RpLODAtomicGlobals.atmCacheFreeList == None:
        result = None

    RWRETURN(result)

#
static void *
def LODAtomicCallBackClose(ptr, offset, size):
    RWFUNCTION(RWSTRING("LODAtomicCallBackClose"))

    if RpLODAtomicGlobals.atmCacheFreeList != None:
        RwFreeListDestroy(RpLODAtomicGlobals.atmCacheFreeList)

    RpLODAtomicGlobals.atmCacheFreeList = None

    RWRETURN(ptr)

#
#
# Function:       RpLODPluginAttach()
#
# Description:    This function is called by the application to indicate
# that the LOD plugin should be used. The call
# to this function should be placed after RwEngineInit
#
# Parameters:     None.
#
# Return Value:   True on success, false otherwise
#

#
# \ingroup rplodatm
# \ref RpLODAtomicPluginAttach is used to attach the LOD plugin to the
# RenderWare system to enable the use of level-of-detail modelling for
# atomics. The LOD plugin must be attached between initializing the
# system with RwEngineInit and opening it with RwEngineOpen.
#
# Note that the include file rplodatm.h is required and must be included
# by an application wishing to use this plugin.  The LOD plugin library is
# contained in the file rplodatm.lib.
#
# \return True on success, false otherwise
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RwBool
def RpLODAtomicPluginAttach():
    offset: "RwInt32" = None
    result = False

    RWAPIFUNCTION(RWSTRING("RpLODAtomicPluginAttach"))

    # Extend the global data block to include LOD globals

    # Need to initialise the global here before engine open to pick up the
    # offsets
    RpLODAtomicGlobals.engineOffset =
    RwEngineRegisterPlugin(0, rwID_LODATMPLUGIN, LODAtomicCallBackOpen, LODAtomicCallBackClose)

    RpLODAtomicGlobals.atmCacheOffset =
    RpAtomicRegisterPlugin(len(RpLODAtomicCache *), rwID_LODATMPLUGIN, LODAtomicCallBackConstructor, LODAtomicCallBackDestructor, LODAtomicCallBackCopy)

    offset =
    RpAtomicRegisterPluginStream(rwID_LODATMPLUGIN, LODAtomicCallBackReadChunk, LODAtomicCallBackWriteChunk, LODAtomicCallBackGetChunkSize)

    RpLODAtomicGlobals.atmCamera = None
    RpLODAtomicGlobals.atmCacheFreeList = None

    result = (RpLODAtomicGlobals.atmCacheOffset >= 0)

    RWRETURN(result)

#
#
# Function:       RpLODAtomicSetGeometry()
#
# Description:    This function is called to set geometry for
# each LOD.
#
# Parameters:     atomic : The LOD's atomic.
# lodIdx : LOD level.
# geom   : Geometry for this LOD.
#
# Return Value:   The atomic if successful, NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicSetGeometry is used to define the LOD geometry
# for the specified atomic.
#
# The index of the highest LOD geometry is zero (this is the base geometry).
# The maximum number of possible levels is 10 (indices 0 to 9). If the LOD
# geometry for the given index already exists, it is first destroyed before
# the new one is registered. For each LOD level, the default geometry is
# NULL, which is an allowed value; for any levels with NULL geometry the
# atomic is not rendered.
#
# The LOD plugin must be attached before using this function.
#
# \param atomic  The LOD's atomic.
# \param lodIdx  LOD level.
# \param lodGeom   Geometry for this LOD.
#
# \return The atomic if successful, NULL otherwise.
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RpAtomic *
def RpLODAtomicSetGeometry(atomic, lodIdx, lodGeom):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicSetGeometry"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    RWASSERT(lodIdx < RPLODATOMICMAXLOD)
    RWASSERT(lodIdx >= 0)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache == None:
        rpLODAtomicCache = LODAtomicNewCache()

        RPLODOFFSET(atomic, offset) = rpLODAtomicCache

        if rpLODAtomicCache != None:
            LODAtomicDefaultLODZero(atomic, rpLODAtomicCache)

    if rpLODAtomicCache != None:
        if lodGeom != None:
            RpGeometryAddRef(lodGeom)

        if rpLODAtomicCache.lodGeometry[lodIdx] != None:
            RpGeometryDestroy(rpLODAtomicCache.lodGeometry[lodIdx])

        rpLODAtomicCache.lodGeometry[lodIdx] = lodGeom

        result = LODAtomicHookRender(atomic, rpLODAtomicCache)

    RWRETURN(result)

#
#
# Function:       RpLODAtomicGetGeometry()
#
# Description:    This function is called to get the geometry for
# the LOD.
#
# Parameters:     atomic : The LOD's atomic.
# lodIdx : LOD level.
#
# Return Value:   The geometry if successful, NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicGetGeometry is used to retrieve the LOD geometry
# in the specified atomic that is indexed with the given value.
#
# The index of the highest LOD geometry is zero (this is the base
# geometry).  The maximum number of possible levels is 10 (indices 0 to 9)
#
# The LOD plugin must be attached before using this function.
#
# \param atomic  The LOD's atomic.
# \param lodIdx  LOD level.
#
# \return The geometry if successful, NULL otherwise.
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RpGeometry *
def RpLODAtomicGetGeometry(atomic, lodIdx):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpGeometry" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicGetGeometry"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    RWASSERT(lodIdx < RPLODATOMICMAXLOD)
    RWASSERT(lodIdx >= 0)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        result = rpLODAtomicCache.lodGeometry[lodIdx]

    RWRETURN(result)

#
#
# Function:       RpLODAtomicSetCurrentLOD()
#
# Description:    This function is called to set LOD for the atomic.
#
# Parameters:     atomic : The LOD's atomic.
# lodIdx : LOD level.
#
# Return Value:   The atomic if successful, NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicSetCurrentLOD sets the LOD for the atomic. This disables
# the automatic switching of the LOD during rendering. Instead, only the set
# LOD geometry is used by the atomic during rendering.
#
# \param atomic  The LOD's atomic.
# \param lodIdx  LOD level.
#
# \return The atomic if successful, NULL otherwise.
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RpAtomic *
def RpLODAtomicSetCurrentLOD(atomic, lodIdx):
    lodGeom: "RpGeometry" = None
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicSetCurrentLOD"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    RWASSERT(lodIdx < RPLODATOMICMAXLOD)
    RWASSERT(lodIdx >= 0)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        lodGeom = rpLODAtomicCache.lodGeometry[lodIdx]

        if rpLODAtomicCache.curLOD != lodIdx:
            RpAtomicSetGeometry(atomic, lodGeom, 0)

        rpLODAtomicCache.curLOD = lodIdx

        result = LODAtomicUnHookRender(atomic, rpLODAtomicCache)

    RWRETURN(result)

#
#
# Function:       RpLODAtomicGetCurrentLOD()
#
# Description:    This function is called to get the current LOD.
#
# Parameters:     atomic : The LOD's atomic.
#
# Return Value:   The LOD if successful, -1 otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicGetCurrentLOD gets the current LOD.
#
# \param atomic  The LOD's atomic.
#
# \return The LOD if successful, -1 otherwise.
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RwInt32
def RpLODAtomicGetCurrentLOD(atomic):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RwInt32" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicGetCurrentLOD"))

    result = -1
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        result = rpLODAtomicCache.curLOD

    RWRETURN(result)

#
#
# Function:       RpLODAtomicSetRange()
#
# Description:    This function is called to set the maximum range for
# the LOD.
#
# Parameters:     atomic : The LOD's atomic.
# farFrange : Maximum Range of the LODs.
#
# Return Value:   The atomic if successful, NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicSetRange RpLODAtomicSetRange is used to define
# the range from the camera over which LOD switching for the specified
# atomic takes place.
#
# The range is used by the atomic's default LOD callback to determine
# which LOD geometry should be used to render the atomic, given the
# distance of the atomic from the camera.  The default LOD callback
# calculates the LOD level using linear interpolation between zero
# and the far range.  For distances beyond the far range only the lowest
# LOD geometry is used for rendering the atomic.
#
# The LOD plugin must be attached before using this function.
#
# \param atomic  The LOD's atomic.
# \param farRange  Maximum Range of the LODs.
#
# \return The atomic if successful, NULL otherwise.
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicUnHookRender
RpAtomic *
def RpLODAtomicSetRange(atomic, farRange):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicSetRange"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)
    RWASSERT(farRange > (RwReal) 0.0)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache == None:
        rpLODAtomicCache = LODAtomicNewCache()

        RPLODOFFSET(atomic, offset) = rpLODAtomicCache

        if rpLODAtomicCache != None:
            LODAtomicDefaultLODZero(atomic, rpLODAtomicCache)

    if rpLODAtomicCache != None:
        rpLODAtomicCache.farRange = farRange
        rpLODAtomicCache.invFarRange =
        RPLODATOMICMAXLOD / farRange

        result = LODAtomicHookRender(atomic, rpLODAtomicCache)

    RWRETURN(result)

#
#
# Function:       RpLODAtomicGetRange()
#
# Description:    This function is called to get the far set.
#
# Parameters:     atomic : The LOD's atomic.
#
# Return Value:   The far range if successful, -1 otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicGetRange gets the far range
#
# \param atomic  The LOD's atomic.
#
# \return The far range if successful, -1 otherwise.
#
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RwReal
def RpLODAtomicGetRange(atomic):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RwReal" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicGetRange"))

    result = (RwReal) - 1.0
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        result = rpLODAtomicCache.farRange

    RWRETURN(result)

#
#
# Function:       RpLODAtomicSetCamera()
#
# Description:    This function is called to set the current camera
# used for rendering. This camera is used for selecting
# LOD based on the distance of object from the viewer.
#
# Parameters:     The LOD's camera.
#
# Return Value:   None.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicSetCamera is used to register the specified camera
# as the one for determining the range of an atomic and, therefore,
# the LOD geometry that is used for rendering.  Usually, this camera is
# the same one that is used for rendering LOD atomics. This camera is
# used for selecting LOD based on the distance of object from the viewer.
#
# The LOD plugin must be attached before using this function.
#
# \param camera  The LOD's camera.
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
void
def RpLODAtomicSetCamera(camera):
    RWAPIFUNCTION(RWSTRING("RpLODAtomicSetCamera"))

    RpLODAtomicGlobals.atmCamera = camera

    RWRETURNVOID()

#
#
# Function:       RpLODAtomicSetLODCallBack()
#
# Description:    This function is called to set call bacl for
# selecting the LOD.
#
# Parameters:     atomic : The LOD atomic
# callback : The callback function.
#
# Return Value:   The atomic if successful. NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicSetLODCallBack is used to define a callback function
# that determines which LOD geometry should be used to render the specified
# atomic.
#
# A default callback is defined for all atomics that calculates the LOD
# level using linear interpolation between zero and the LOD far range.
# For distances beyond the far range the lowest LOD geometry is used for
# rendering the atomic.
#
# The format of the callback function is:
#
# RwInt32 (*RpLODAtomicLODCallBack) (RpAtoimc *atomic);
#
# where the return value is the index of the LOD geometry.
#
# The LOD plugin must be attached before using this function.
#
# \param atomic  The LOD atomic
# \param callback  The callback function.
#
# \return The atomic if successful. NULL otherwise.
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RpAtomic *
def RpLODAtomicSetLODCallBack(atomic, callback):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicSetLODCallBack"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)
    RWASSERT(callback != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache == None:
        rpLODAtomicCache = LODAtomicNewCache()

        RPLODOFFSET(atomic, offset) = rpLODAtomicCache

        if rpLODAtomicCache != None:
            LODAtomicDefaultLODZero(atomic, rpLODAtomicCache)

    if rpLODAtomicCache != None:
        rpLODAtomicCache.atomicSelectLOD = callback

        result = LODAtomicHookRender(atomic, rpLODAtomicCache)

    RWRETURN(result)

#
#
# Function:       RpLODAtomicSelectLOD()
#
# Description:    This function is called to apply the select LOD
# callback to set the current geometry without
# rendering.
#
# Parameters:     atomic : The LOD atomic
#
# Return Value:   The atomic if successful. NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicSelectLOD applies the select LOD
# callback to set the current geometry without rendering.
#
# \param atomic  The LOD atomic
#
# \return The atomic if successful. NULL otherwise.
#
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RpAtomic *
def RpLODAtomicSelectLOD(atomic):
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicSelectLOD"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        result = LODAtomicSelectLOD(atomic, rpLODAtomicCache)

    RWRETURN(result)

#
#
# Function:       RpLODAtomicForAllLOD()
#
# Description:    This function is called to apply the callback to
# all LOD in the atomic.
#
# Parameters:     atomic : The LOD atomic
# callback : The callback function.
# pData : Application private data.
#
# Return Value:   The atomic if successful. NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicForAllLODGeometries applies the callback to
# all LOD in the atomic.
#
# \param atomic  The LOD atomic
# \param callback  The callback function.
# \param pData  Application private data.
#
# \return The atomic if successful. NULL otherwise.
#
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RpAtomic *
def RpLODAtomicForAllLODGeometries(atomic, callback, pData):
    i: "RwInt32" = None
    lodGeom = None
    rpLODAtomicCache: "RpLODAtomicCache" = None

    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicForAllLODGeometries"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)
    RWASSERT(callback != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        result = atomic

        for i in range(0, RPLODATOMICMAXLOD):
            if rpLODAtomicCache.lodGeometry[i] != None:
                lodGeom = (callback)
            (rpLODAtomicCache.lodGeometry[i], pData)

            if lodGeom == None:
                break

    RWRETURN(result)

#
#
# Function:       RpLODAtomicHookRender()
#
# Description:    This function is called to hook into the atomic's
# callback. This effectively enable the LOD.
#
# Parameters:     atomic : The LOD atomic
#
# Return Value:   The atomic if successful. NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicHookRender hooks into the atomic's
# callback. This effectively enables the LOD.
#
# \param atomic  The LOD atomic
#
# \return The atomic if successful. NULL otherwise.
#
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
# \see RpLODAtomicUnHookRender
RpAtomic *
def RpLODAtomicHookRender(atomic):
    rpLODAtomicCache: "RpLODAtomicCache" = None
    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicHookRender"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        result = LODAtomicHookRender(atomic, rpLODAtomicCache)

    RWRETURN(result)

#
#
# Function:       RpLODAtomicUnHookRender()
#
# Description:    This function is called to unhook into the atomic's
# callback. This effectively disable the LOD.
#
# Parameters:     atomic : The LOD atomic
#
# Return Value:   The atomic if successful. NULL otherwise.
#

#
# \ingroup rplodatm
# \ref RpLODAtomicUnHookRender unhooks into the atomic's
# callback. This effectively disable the LOD.
#
# \param atomic  The LOD atomic
#
# \return The atomic if successful. NULL otherwise.
# \see RpLODAtomicForAllLODGeometries
# \see RpLODAtomicGetCurrentLOD
# \see RpLODAtomicGetGeometry
# \see RpLODAtomicGetRange
# \see RpLODAtomicHookRender
# \see RpLODAtomicPluginAttach
# \see RpLODAtomicSelectLOD
# \see RpLODAtomicSetCamera
# \see RpLODAtomicSetCurrentLOD
# \see RpLODAtomicSetGeometry
# \see RpLODAtomicSetLODCallBack
# \see RpLODAtomicSetRange
RpAtomic *
def RpLODAtomicUnHookRender(atomic):
    rpLODAtomicCache: "RpLODAtomicCache" = None
    result: "RpAtomic" = None
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLODAtomicUnHookRender"))

    result = None
    offset = RpLODAtomicGlobals.atmCacheOffset

    RWASSERT(offset >= 0)
    RWASSERT(atomic != None)

    rpLODAtomicCache = RPLODOFFSET(atomic, offset)

    if rpLODAtomicCache != None:
        result = LODAtomicUnHookRender(atomic, rpLODAtomicCache)

    RWRETURN(result)
