# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpuvanim/rpuvanim.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpuvanim/rpuvanim.c` (1618 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



import math  # surely this is on PyPI
#
#
# File :     rpuvanim.c
#
# Abstract : UV Animation plugin
#
# See Also : rwsdk/plugin/anim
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
# Copyright (c) 2000 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

#
# \ingroup rpuvanim
# \page rpuvanimoverview RpUVAnim Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rtanim.h, rtdict.h, rpuvanim.h
# \li \b Libraries: rwcore, rpworld, rtanim, rtdict, rpuvanim
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpUVAnimPluginAttach
#
# \subsection uvanimoverview Overview
# This plugin provides facilities for UV animation.
#
# Materials are extended with an optional link to a UV animation. These
# animations may be stored in a dictionary.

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
import rpuvanim  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rtdict  # surely this is on PyPI


# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================
class MaterialExtStreamFlags(IntEnum):
    # Note flag=pow(2, channel) is assumed by streaming fns
    MaterialExtHasChannel0Anim = 0x01
    MaterialExtHasChannel1Anim = 0x02
    MaterialExtHasChannel2Anim = 0x04
    MaterialExtHasChannel3Anim = 0x08
    MaterialExtHasChannel4Anim = 0x10
    MaterialExtHasChannel5Anim = 0x20
    MaterialExtHasChannel6Anim = 0x40
    MaterialExtHasChannel7Anim = 0x80
    MaterialExtStreamFlagsSizeInt = RWFORCEENUMSIZEINT

MaterialExtStreamFlags = enum MaterialExtStreamFlags

# ===========================================================================
# --- Public Global Variables -----------------------------------------------*
# ===========================================================================
rpUVAnimModule = [0, 0]
RpUVAnimMaterialGlobals: "RpUVAnimMaterialGlobalVars" = None

_rpUVAnimCustomDataFreeListBlockSize = 128,
_rpUVAnimCustomDataFreeListPreallocBlocks = 1
_rpUVAnimCustomDataFreeList: "RwFreeList" = None

rpUVAnimPivot = [ -0.5, -0.5, 0.0 ]
rpUVAnimInvPivot = [ 0.5, 0.5, 0.0 ]

_rpUVAnimDictSchema: "RtDictSchema" = None
= [  # initializer list, now a list
    "UVAnim",
    rwID_UVANIMDICT,
    rwID_ANIMANIMATION,
    rwLIBRARYVERSION36000,
    None, /* dictionaries */,
    None, /* current */,
    (RtDictEntryAddRefCallBack *)&RpUVAnimAddRef,
    (RtDictEntryDestroyCallBack *)&RpUVAnimDestroy,
    (RtDictEntryGetNameCallBack *)&RpUVAnimGetName,
    (RtDictEntryStreamGetSizeCallBack *)&RtAnimAnimationStreamGetSize,
    (RtDictEntryStreamReadCallBack *)&RtAnimAnimationStreamRead,
    None, /* streamReadCompatibilityCB */,
    RtAnimAnimationStreamWrite,
    ]

_rpUVAnimLinearInterpolatorInfo: "RtAnimInterpolatorInfo" = None
= [  # initializer list, now a list
    rwID_UVANIMLINEAR, /* typeID */,
    len(RpUVAnimKeyFrame), /* interpKeyFrameSize */,
    len(RpUVAnimKeyFrame), /* animKeyFrameSize */,
    RpUVAnimLinearKeyFrameApply, /* keyFrameApplyCB */,
    RpUVAnimLinearKeyFrameBlend, /* keyFrameBlendCB */,
    RpUVAnimLinearKeyFrameInterpolate, /* keyFrameInterpolateCB */,
    RpUVAnimLinearKeyFrameAdd, /* keyFrameAddCB */,
    RpUVAnimLinearKeyFrameMulRecip, /* keyFrameMulRecipCB */,
    RpUVAnimKeyFrameStreamRead, /* keyFrameStreamReadCB */,
    RpUVAnimKeyFrameStreamWrite, /* keyFrameStreamWriteCB */,
    RpUVAnimKeyFrameStreamGetSize, /* keyFrameStreamGetSizeCB */,
    len(_rpUVAnimCustomData), /* customDataSize */,
    ]

_rpUVAnimParamInterpolatorInfo: "RtAnimInterpolatorInfo" = None
= [  # initializer list, now a list
    rwID_UVANIMPARAM, /* typeID */,
    len(RpUVAnimKeyFrame), /* interpKeyFrameSize */,
    len(RpUVAnimKeyFrame), /* animKeyFrameSize */,
    RpUVAnimParamKeyFrameApply, /* keyFrameApplyCB */,
    RpUVAnimParamKeyFrameBlend, /* keyFrameBlendCB */,
    RpUVAnimParamKeyFrameInterpolate, /* keyFrameInterpolateCB */,
    RpUVAnimParamKeyFrameAdd, /* keyFrameAddCB */,
    RpUVAnimParamKeyFrameMulRecip, /* keyFrameMulRecipCB */,
    RpUVAnimKeyFrameStreamRead, /* keyFrameStreamReadCB */,
    RpUVAnimKeyFrameStreamWrite, /* keyFrameStreamWriteCB */,
    RpUVAnimKeyFrameStreamGetSize, /* keyFrameStreamGetSizeCB */,
    len(_rpUVAnimCustomData), /* customDataSize */,
    ]

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

RPUVANIMMATERIALGETDATA = lambda material: None
( ((material) + \ RpUVAnimMaterialGlobals.engineOffset) )

RPUVANIMMATERIALGETCONSTDATA = lambda material: None
( ((material) + \ RpUVAnimMaterialGlobals.engineOffset) )

# ===========================================================================
# --- External functions ----------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

static void *
def UVAnimConstructor(object, offset, size): ...

static void *
def UVAnimDestructor(object, offset, size): ...

static void *
def UVAnimCopy(dstObject, srcObject, offset, size): ...

static RwStream *
def UVAnimWrite(stream, binaryLength, object, offsetInObject, sizeInObject): ...

static RwStream *
def UVAnimRead(stream, binaryLength, object, offsetInObject, sizeInObject): ...

RwInt32: "static" = None
def UVAnimSize(object, offsetInObject, sizeInObject): ...



# --- UVAnimOpen -----------------------------------------------------------
static void *
def UVAnimOpen(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("UVAnimOpen"))
    RWASSERT(instance)

    _rpUVAnimCustomDataFreeList =
    RwFreeListCreateAndPreallocateSpace( len(_rpUVAnimCustomData), _rpUVAnimCustomDataFreeListBlockSize, len(RwInt32), _rpUVAnimCustomDataFreeListPreallocBlocks, _rpUVAnimCustomDataFreeList, rwID_UVANIMPLUGIN | rwMEMHINTDUR_GLOBAL)

    if None == _rpUVAnimCustomDataFreeList:
        instance = None

    # setup the dictionary schema
    RtDictSchemaInit(_rpUVAnimDictSchema)

    RtAnimRegisterInterpolationScheme(_rpUVAnimLinearInterpolatorInfo)
    RtAnimRegisterInterpolationScheme(_rpUVAnimParamInterpolatorInfo)

    rpUVAnimModule += 1.numInstances

    RWRETURN(instance)

static void *
def UVAnimClose(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("UVAnimClose"))
    RWASSERT(instance)

    rpUVAnimModule -= 1.numInstances

    RtDictSchemaDestruct(_rpUVAnimDictSchema)

    if None != _rpUVAnimCustomDataFreeList:
        RwFreeListDestroy(_rpUVAnimCustomDataFreeList)
        _rpUVAnimCustomDataFreeList = None

    RWRETURN(instance)


# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpuvanim
# \ref RpUVAnimPluginAttach is called by the application
# to indicate that the UV animation plugin should be used.
# The call to this function should be placed between
# \ref RwEngineInit and \ref RwEngineOpen.
#
# \return True on success, false otherwise
#
# \see RpWorldPluginAttach

RwBool
def RpUVAnimPluginAttach():
    success = 0
    RWAPIFUNCTION(RWSTRING("RpUVAnimPluginAttach"))
    RWASSERT(rpUVAnimModule.numInstances == 0)

    # Register the plugIn
    if RwEngineRegisterPlugin(0, rwID_UVANIMPLUGIN, UVAnimOpen, UVAnimClose) < 0:
        RWRETURN(False)

    # Extend RpMaterial to hold uvanim ptrs
    RpUVAnimMaterialGlobals.engineOffset =
    RpMaterialRegisterPlugin(len(RpUVAnimMaterialExtension), rwID_UVANIMPLUGIN, UVAnimConstructor, UVAnimDestructor, UVAnimCopy)

    # Attach the stream handling functions
    success =
    RpMaterialRegisterPluginStream(rwID_UVANIMPLUGIN, UVAnimRead, UVAnimWrite, UVAnimSize)

    RWRETURN((success >= 0) and (RpUVAnimMaterialGlobals.engineOffset >= 0))


#
# \ingroup uvanim
# \ref RpUVAnimSetFreeListCreateParams allows the developer to specify
# how many \ref RpUVAnim s to preallocate space for.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
#
void
def RpUVAnimSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    # #if 0  (preprocessor? i barely know her)
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    RWAPIFUNCTION(RWSTRING("RpUVAnimSetFreeListCreateParams"))
    # #endif
    _rpUVAnimCustomDataFreeListBlockSize = blockSize
    _rpUVAnimCustomDataFreeListPreallocBlocks = numBlocksToPrealloc
    # #if 0
    RWRETURNVOID()
    # #endif

# ----------------------------------------------------------------------

# - MATERIAL -

# ----------------------------------------------------------------------

static void *
def UVAnimConstructor(object, __RWUNUSED__, __RWUNUSED__):
    materialExt: "RpUVAnimMaterialExtension" = None
    RWFUNCTION(RWSTRING("UVAnimConstructor"))
    RWASSERT(object)

    materialExt = RPUVANIMMATERIALGETDATA(object)

    memset(materialExt, 0, len(RpUVAnimMaterialExtension))

    RWRETURN(object)

static void *
def UVAnimDestructor(object, __RWUNUSED__, __RWUNUSED__):
    materialExt: "RpUVAnimMaterialExtension" = None
    i: "size_t" = None

    RWFUNCTION(RWSTRING("UVAnimDestructor"))
    RWASSERT(object)

    materialExt = RPUVANIMMATERIALGETDATA(object)

    for i in range(0, RP_UVANIM_APPLIEDCHANNELS):
        matrix = &materialExt.uv[i]
        if *matrix:
            RwMatrixDestroy(*matrix)
        *matrix = None

    for i in range(0, RP_UVANIM_MAXSLOTS):
        interp = materialExt.interp[i]
        if interp:
            anim = RtAnimInterpolatorGetCurrentAnim(interp)
            RpUVAnimDestroy(anim)

            RtAnimInterpolatorDestroy(interp)

    RWRETURN(object)

static void *
def UVAnimCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcMaterialExt: "RpUVAnimMaterialExtension" = None
    dstMaterialExt: "RpUVAnimMaterialExtension" = None

    RWFUNCTION(RWSTRING("UVAnimCopy"))
    RWASSERT(srcObject)
    RWASSERT(dstObject)

    srcMaterialExt = (const RpUVAnimMaterialExtension *)
    RPUVANIMMATERIALGETCONSTDATA(srcObject)
    dstMaterialExt = (RpUVAnimMaterialExtension *)
    RPUVANIMMATERIALGETDATA(dstObject)

    # Allocate and copy into allocated interpolators,
    # incrementing anim references where necessary
    if True:  # scoped block (python does not have those, so here is an if)
        allocateIndex: "size_t" = None
        allocSuccess = True

        for allocateIndex in range(0, RP_UVANIM_MAXSLOTS):
            interp = srcMaterialExt.interp[allocateIndex]
            dest = &dstMaterialExt.interp[allocateIndex]

            if interp:
                anim = RtAnimInterpolatorGetCurrentAnim(interp)
                *dest = RtAnimInterpolatorCreate(
                RtAnimAnimationGetNumNodes(anim),
                anim.interpInfo.interpKeyFrameSize
                )
                if *dest:
                    RtAnimInterpolatorCopy(*dest, interp)
                    RpUVAnimAddRef(anim)
                else:
                    allocSuccess = False
                    break
            else:
                *dest = None

        # Cleanup on failure
        if not allocSuccess:
            cleanupIndex: "size_t" = None
            for cleanupIndex in range(0, allocateIndex):
                dest = &dstMaterialExt.interp[cleanupIndex]

                if *dest:
                    anim = RtAnimInterpolatorGetCurrentAnim(*dest)
                    RpUVAnimDestroy(anim)
                    RtAnimInterpolatorDestroy(*dest)
            RWRETURN(None)

    RWRETURN(dstObject)

static RpUVAnimMaterialExtension *
_rpUVAnimCreateConsistantMatrices(RpUVAnimMaterialExtension *matExt)
    channel: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpUVAnimCreateConsistantMatrices"))
    RWASSERT(matExt)

    for channel in range(0, RP_UVANIM_APPLIEDCHANNELS):
        slot = 0
        node = 0
        matrix = &matExt.uv[channel]
        needAMatrix = False

        # Look for a slot that uses this channel
        while slot<RP_UVANIM_MAXSLOTS:
            interp = matExt.interp[slot]

            if interp:
                anim = RtAnimInterpolatorGetCurrentAnim(interp)

                if channel==RpUVAnimGetUVNodeToChannelMap(anim)[node]:
                    needAMatrix=True
                    break
                node += 1

                if node>=interp.numNodes:
                    node=0
                    slot += 1
            else:
                slot += 1

        # Now make sure the actual presence of a matrix matches the required presence
        if needAMatrix and (not *matrix):
            *matrix = RwMatrixCreate()
            if not *matrix:
                RWRETURN(None)
        elif not needAMatrix and *matrix:
            RwMatrixDestroy(*matrix)
            *matrix=None
    RWRETURN(matExt)

#
# UVAnimWrite
#
# Writes a material's uv animation to a stream
#
# Inputs :   RwStream *  Stream to write to
# RwInt32     Size of meshed when serialised (in bytes) (not used)
# void *      Object (material)
# RwInt32     Plugin data offset (not used)
# RwInt32     Plugin data size (not used)
# Outputs:   RwStream *  Stream pointer on success

static RwStream *
def UVAnimWrite(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    materialExt: "RpUVAnimMaterialExtension" = None
    = RPUVANIMMATERIALGETCONSTDATA(object)
    size: "RwUInt32" = None
    flags = 0

    RWFUNCTION(RWSTRING("UVAnimWrite"))
    RWASSERT(stream)
    RWASSERT(object)

    size = len(MaterialExtStreamFlags)

    # Size of individual references
    if True:  # scoped block (python does not have those, so here is an if)
        i: "size_t" = None
        for i in range(0, RP_UVANIM_MAXSLOTS):
            interp = materialExt.interp[i]
            if interp:
                flags |= (1 << i)
                size+=RP_UVANIM_MAXNAME

    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, size):
        RWRETURN(None)

    # Write out flags
    if not RwStreamWriteInt32 (stream, (RwInt32 *) flags, len(MaterialExtStreamFlags)):
        RWRETURN(None)

    # Write individual references
    if True:  # scoped block (python does not have those, so here is an if)
        i: "size_t" = None
        for i in range(0, RP_UVANIM_MAXSLOTS):
            interp = materialExt.interp[i]
            if interp:
                anim = RtAnimInterpolatorGetCurrentAnim(interp)
                name = RpUVAnimGetName(anim)

                RwStreamWrite(stream, name, RP_UVANIM_MAXNAME)

    RWRETURN(stream)

# Make a name-placeholder animation
static RpUVAnim *
def CreateDummyAnim(name):
    anim: "RpUVAnim" = None
    dummyChannelMap = [ 0 ]
    RpUVAnimKeyFrame *first, *last
    identity: "RwMatrix" = None


    RWFUNCTION(RWSTRING("CreateDummyAnim"))

    anim = RpUVAnimCreate(name, 1, 2, 1.0, dummyChannelMap, rpUVANIMLINEARKEYFRAMES)
    if not anim:
        RWRETURN( None)

    first = anim.pFrames
    last = (RpUVAnimKeyFrame *) /* try to make it change-resistant */
    ( (first) + anim.interpInfo.animKeyFrameSize )

    RwMatrixSetIdentity(identity)

    RpUVAnimKeyFrameInit(anim, first, None, 0.0, identity)

    RpUVAnimKeyFrameInit(anim, last, first, 1.0, identity)

    RWRETURN(anim)

#
# _rwStreamReadSingleUVAnim
#
# Reads a single uv animation from a stream, and attempts to locate it in
# the current dictionary and addref it
#
# Inputs :   RwStream *  Stream to read from
# Outputs:   RpUVAnim *  UV animation on success

static RwStream *
_rwStreamReadSingleUVAnim(RwStream * stream, RpUVAnim **anim)
    name = [None] * RP_UVANIM_MAXNAME  # was RwChar[RP_UVANIM_MAXNAME]

    RWFUNCTION(RWSTRING("_rwStreamReadSingleUVAnim"))
    RWASSERT(stream)

    if not RwStreamRead(stream, name, RP_UVANIM_MAXNAME):
        RWRETURN(None)

        schema = RpUVAnimGetDictSchema()
        dict = RtDictSchemaGetCurrentDict(schema)

        if dict:
            *anim = RtDictFindNamedEntry(dict, name)

            if *anim:
                # Add a ref for this material
                RpUVAnimAddRef(*anim)
            else:
                /* If no animation
                need a fake one as a placeholder */
                RWMESSAGE((RWSTRING("UV anim \'%s\' not found in current UV anim ") RWSTRING("dictionary"), name))

                *anim = CreateDummyAnim(name)
        else:
            RWMESSAGE((RWSTRING("No current UV animation dictionary; could not ") RWSTRING("locate anim \'%s\' to link to material"),name))

            *anim = CreateDummyAnim(name)

        # If no animation at this point, there's a problem
        if not *anim:
            RWRETURN( None)

    RWRETURN(stream)


#
# UVAnimRead
#
# Reads a material's uv animation from a stream
#
# Inputs :   RwStream *  Stream to read from
# RwInt32     Size of animation uvanim data (in bytes)
# void *      Object (material)
# RwInt32     Plugin data offset (not used)
# RwInt32     Plugin data size (not used)
# Outputs:   RwStream *  Stream pointer on success

static RwStream *
def UVAnimRead(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    flags: "MaterialExtStreamFlags" = None
    matExt = RPUVANIMMATERIALGETDATA(object)

    RWFUNCTION(RWSTRING("UVAnimRead"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(stream)
    RWASSERT(object)

    # Read header and flags
    if not RwStreamFindChunk(stream, rwID_STRUCT, None, None) or not RwStreamReadInt32(stream, (RwInt32 *)&flags, len(flags)):
        RWRETURN(None)

    # Read individual anim refs
    if True:  # scoped block (python does not have those, so here is an if)
        i: "size_t" = None
        for i in range(0, RP_UVANIM_MAXSLOTS):
            if flags & (1 << i):
                anim: "RpUVAnim" = None
                if not _rwStreamReadSingleUVAnim(stream, anim):
                    RWRETURN(None)

                if anim:
                    interp = &matExt.interp[i]

                    if not ( (*interp = RtAnimInterpolatorCreate( RtAnimAnimationGetNumNodes(anim), anim.interpInfo.interpKeyFrameSize)) and (RtAnimInterpolatorSetCurrentAnim(*interp, anim)) ):
                        # Remove anim ref
                        RpUVAnimDestroy(anim)

                        RWRETURN(None)

        # Ensure consistant matrices have been generated
        if not _rpUVAnimCreateConsistantMatrices(matExt):
            RWRETURN(None)

    RWRETURN(stream)

#
# UVAnimSize
#
# Gets the size of a materials uv animation (when serialized)
#
# Inputs :   void *      Object (material)
# RwInt32     Plugin data offset (not used)
# RwInt32     Plugin data size (not used)
# Outputs:   RwInt32     Size of mesh when serialised (in bytes)

RwInt32: "static" = None
def UVAnimSize(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("UVAnimSize"))

    # Material needs extension data only if it has an interp / anim
    if RpMaterialUVAnimExists(object):
        matExt = RPUVANIMMATERIALGETCONSTDATA(object)
        size: "RwInt32" = None

        size = rwCHUNKHEADERSIZE
        /* Struct wrapper */
        size += len(MaterialExtStreamFlags)

        # Size of individual references
        if True:  # scoped block (python does not have those, so here is an if)
            i: "size_t" = None
            for i in range(0, RP_UVANIM_MAXSLOTS):
                interp = matExt.interp[i]
                if interp:
                    size+=RP_UVANIM_MAXNAME

        RWRETURN(size)

    # By default, do not need to stream extension data
    RWRETURN(0)

_rpUVAnimCustomData *
_rpUVAnimCustomDataStreamRead(RwStream *stream)
    customData: "_rpUVAnimCustomData" = None
    RWFUNCTION(RWSTRING("_rpUVAnimCustomDataStreamRead"))
    RWASSERT(stream)

    # Allocate custom data
    customData
    = RwFreeListAlloc( _rpUVAnimCustomDataFreeList, rwID_UVANIMPLUGIN | rwMEMHINTDUR_EVENT)
    if not customData:
        RWRETURN(None)

    if not RwStreamRead(stream, customData.name, RP_UVANIM_MAXNAME):
        RWRETURN(None)

    if not RwStreamReadInt32(stream, customData.nodeToUVChannelMap, len(RwInt32) * RP_UVANIM_MAXSLOTS ):
        RWRETURN(None)

    # Caller will own
    customData.refCount = 1

    RWRETURN(customData)

const _rpUVAnimCustomData *
_rpUVAnimCustomDataStreamWrite(const _rpUVAnimCustomData *customData, RwStream *stream)
    RWFUNCTION(RWSTRING("_rpUVAnimCustomDataStreamWrite"))
    RWASSERT(customData)
    RWASSERT(stream)

    if not RwStreamWrite(stream, customData.name, RP_UVANIM_MAXNAME):
        RWRETURN(None)

    if not RwStreamWriteInt32(stream, customData.nodeToUVChannelMap, len(RwInt32) * RP_UVANIM_MAXSLOTS ):
        RWRETURN(None)

    RWRETURN(customData)

RwUInt32
_rpUVAnimCustomDataStreamGetSize(const _rpUVAnimCustomData *customData __RWUNUSED__)
    size: "RwUInt32" = None
    RWFUNCTION(RWSTRING("_rpUVAnimCustomDataStreamGetSize"))
    RWASSERT(customData)

    size = RP_UVANIM_MAXNAME
    + len(RwInt32) * RP_UVANIM_MAXSLOTS

    RWRETURN(size)

# ----------------------------------------------------------------------

# - RpUVAnim -

# ----------------------------------------------------------------------

static RpUVAnim *
_rpUVAnimInit(RpUVAnim *anim, const RwChar *name, RwUInt32 numNodes, RwUInt32 *nodeToUVChannelMap)
    RWFUNCTION(RWSTRING("_rpUVAnimInit"))
    RWASSERT(anim)
    RWASSERT(numNodes >= 1)
    RWASSERT(numNodes <= RP_UVANIM_MAXSLOTS)
    RWASSERT(nodeToUVChannelMap)

        # Allocate custom data
        customData: "_rpUVAnimCustomData" = None
        = RwFreeListAlloc( _rpUVAnimCustomDataFreeList, rwID_UVANIMPLUGIN | rwMEMHINTDUR_EVENT)
        if not customData:
            RWRETURN(None)

        # Assign name
        strncpy(customData.name, name, RP_UVANIM_MAXNAME)
        customData.name[RP_UVANIM_MAXNAME-1]='\0'

        # Assign UV channels
        memcpy(customData.nodeToUVChannelMap, nodeToUVChannelMap, len(RwUInt32) * numNodes)

        # Start refcount at 1, since the caller has a reference
        customData.refCount = 1

        # Store customData in anim
        anim.customData = customData

    RWRETURN(anim)

RwBool: "static" = None
_rpUVAnimDestruct(RpUVAnim *anim)
    RWFUNCTION(RWSTRING("_rpUVAnimDestruct"))
    RWASSERT(anim)

        data = anim.customData

        data -= 1.refCount

        if data.refCount:
            # Still have references, so didn't destruct
            RWRETURN(False)
        else:
            # No more references; really destruct
            RwFreeListFree(_rpUVAnimCustomDataFreeList, anim.customData)
            RWRETURN(True)

#
# \ingroup rpuvanim
# \ref RpUVAnimCreate
# creates and returns an \ref RpUVAnim. An \ref RpUVAnim is an \ref RtAnimAnimation
# with some custom data. All \ref RtAnimAnimation functions can be used upon \ref RpUVAnim s.
# Each node within an \ref RpUVAnim may be mapped to a nominal UV channel. Only channel
# 0 and channel 1 mappings are used by the supplied \ref RpMaterialUVAnimApplyUpdate,
# which is sufficient for single pass and dual pass UV animations.
# It is also possible to get access to the individual interpolators and implement your own
# update function, which may be useful for animating UV channels used by
# multitexture effects.
#
# \param name Name of the animation; maximum length is \ref RP_UVANIM_MAXNAME
# \param numNodes Number of nodes within the animation
# \param numFrames Total number of keyframes over all nodes within the animation
# \param duration Time of very last keyframe in the animation
# \param nodeIndexToUVChannelMap Array by \ref RP_UVANIM_MAXSLOTS defining
# which nominal UV channel gets modified by each node
# \param numNodes representing the nominal UV channel that node controls
# \param keyframeType Specify which interpolator scheme to use
#
# \return A pointer to the new anim on success, NULL if there is an error.
#
# \see RpUVAnimDestroy
# \see RtAnimInterpolatorCreate
# \see RtAnimInterpolatorDestroy
RpUVAnim *
def RpUVAnimCreate(name, numNodes, numFrames, duration, nodeIndexToUVChannelMap, keyframeType):
    anim = None

    RWAPIFUNCTION(RWSTRING("RpUVAnimCreate"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(numNodes >= 1)
    RWASSERT(numNodes <= RP_UVANIM_MAXSLOTS)
    RWASSERT(nodeIndexToUVChannelMap)

    match keyframeType:
        case rpUVANIMLINEARKEYFRAMES:
            anim = RtAnimAnimationCreate( _rpUVAnimLinearInterpolatorInfo.typeID, numFrames, 0, /* flags */ duration)
        break
        case rpUVANIMPARAMKEYFRAMES:
            anim = RtAnimAnimationCreate( _rpUVAnimParamInterpolatorInfo.typeID, numFrames, 0, /* flags */ duration)
        break
        case _:
            break

    if anim:
        RWRETURN(_rpUVAnimInit(anim, name, numNodes, nodeIndexToUVChannelMap))

    RWRETURN(None)


#
# \ingroup rpuvanim
# \ref RpUVAnimDestroy
# destroys a UV animation. UV animations are reference counted, so calling
# this function will not necessarily free the animation unless the caller
# holds the last reference to it.
#
# \param anim A pointer to the animation to be destroyed.
#
# \return TRUE
#
# \see RpUVAnimCreate
# \see RtAnimInterpolatorCreate
# \see RtAnimInterpolatorDestroy
#
RwBool
def RpUVAnimDestroy(anim):
    RWAPIFUNCTION(RWSTRING("RpUVAnimDestroy"))
    RWASSERT(anim)

    # Only destroy anim if destruct succeeds (which will happen when refCount
    # says so)
    if _rpUVAnimDestruct(anim):
        RtAnimAnimationDestroy(anim)
    RWRETURN(True)

#
# \ingroup rpuvanim
# \ref RpUVAnimAddRef
# registers that the caller has a reference to the anim.
#
# \param anim A pointer to the anim for which a reference is needed
#
# \return The anim
#
# \see RpUVAnimCreate
# \see RpUVAnimDestroy
#
RpUVAnim *
def RpUVAnimAddRef(anim):
    RWAPIFUNCTION(RWSTRING("RpUVAnimAddRef"))
    RWASSERT(anim)

        data = anim.customData
        data += 1.refCount
    RWRETURN(anim)


#
# \ingroup rpuvanim
# \ref RpMaterialUVAnimApplyUpdate
# updates the UV transform matrices for a given material according to the current
# state of the animations applied. This implementation looks through each
# UV animation slot in the material, and accumulates update matrices for
# the single and dual pass UV channels by preconcatenation. The accumulation
# is done when a node of an animation is mapped to one of these channels.
# This function must only be called on materials that have an
# \ref rpMATFXEFFECTUVTRANSFORM or \ref rpMATFXEFFECTDUALUVTRANSFORM effect
# set.
# You are free to implement your own ApplyUpdate functions, as the
# underlying RtAnimInterpolators are exposed through \ref RpMaterialUVAnimGetInterpolator
# and \ref RpMaterialUVAnimGetInterpolator.
#
# \param material The material to apply the UV animation update to
#
# \return The material
# \see RtMaterialUVAnimAddAnimTime
# \see RtMaterialUVAnimSubAnimTime

RpMaterial *
def RpMaterialUVAnimApplyUpdate(material):
    matExt: "RpUVAnimMaterialExtension" = None
    channel: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialUVAnimApplyUpdate"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(material)

    matExt = RPUVANIMMATERIALGETDATA(material)

    # Clear matrices
    for channel in range(0, RP_UVANIM_APPLIEDCHANNELS):
        matrix = matExt.uv[channel]
        if matrix:
            RwMatrixSetIdentity(matrix)

    # Iterate over slots
    if True:  # scoped block (python does not have those, so here is an if)
        iSlot: "RwInt32" = None

        for iSlot in range(0, RP_UVANIM_MAXSLOTS):
            interp = matExt.interp[iSlot]

            if interp:
                # Cache anim info
                anim = RtAnimInterpolatorGetCurrentAnim(interp)
                keyFrameSize = interp.currentInterpKeyFrameSize
                keyFrameApplyCB: "RtAnimKeyFrameApplyCallBack" = None
                = interp.keyFrameApplyCB
                nodeToUVChannelMap: "RwUInt32" = None
                = (anim.customData)
                .nodeToUVChannelMap

                # Iterate over each node for that RtAnimIterator
                if True:  # scoped block (python does not have those, so here is an if)
                    iNode: "RwInt32" = None
                    nodeInterpFrame = rtANIMGETINTERPFRAME(interp, 0)

                    for iNode in range(0, interp.numNodes):
                        channel = nodeToUVChannelMap[iNode]
                        if channel < 2:
                            matrix = matExt.uv[channel]
                            interpMatrix: "RwMatrix" = None

                            if not matrix:
                                # next node
                                continue

                            if RpUVAnimLinearKeyFrameApply == keyFrameApplyCB:
                                RpUVAnimLinearKeyFrameToMatrixMacro(interpMatrix, nodeInterpFrame)
                            else:
                                if RpUVAnimParamKeyFrameApply == keyFrameApplyCB:
                                    RpUVAnimParamKeyFrameData *pd =
                                    &(nodeInterpFrame).data.param

                                    # Manually build the parametric UV matrix.
                                    # Bypasses RwMatrixTranslate / RwMatrixRotate,
                                    # which were observed corrupting the matrix on
                                    # this x64 build (confirmed via debug log: at theta=0 -- where rotation should be a no-op and Pivot+InvPivot cancel to zero -- the output still came out completely wrong).
                                    #
                                    # Replicates, with plain scalar math:
                                    # M = M0 * T(pivot) * R(theta) * T(invPivot)
                                    # where M0 is the scale/skew/translate base
                                    # matrix (s0,s1,skew,x,y), and pivot/invPivot
                                    # are the fixed UV-space pivot constants used
                                    # to rotate about the texture center.
                                    if True:  # scoped block (python does not have those, so here is an if)
                                        c = cos(pd.theta)
                                        s = sin(pd.theta)

                                        # Base linear part + translation, from M0
                                        m00 = pd.s0, m01 = pd.skew
                                        m10 = 0.0, m11 = pd.s1
                                        tx = pd.x, ty = pd.y

                                        # Step 1: translate by Pivot
                                        wtx = tx + rpUVAnimPivot.x
                                        wty = ty + rpUVAnimPivot.y

                                        # Step 2: rotate linear part and the
                                        # translated pivot point by theta.
                                        # (If the visual rotation direction ends up backwards, flip the sign of s here.)
                                        l00 = m00 * c + m01 * (-s)
                                        l01 = m00 * s + m01 * c
                                        l10 = m10 * c + m11 * (-s)
                                        l11 = m10 * s + m11 * c

                                        rtx = wtx * c + wty * (-s)
                                        rty = wtx * s + wty * c

                                        # Step 3: translate by InvPivot
                                        finalTx = rtx + rpUVAnimInvPivot.x
                                        finalTy = rty + rpUVAnimInvPivot.y

                                        interpMatrix.right.x = l00
                                        interpMatrix.right.y = l01
                                        interpMatrix.right.z = 0.0
                                        interpMatrix.up.x = l10
                                        interpMatrix.up.y = l11
                                        interpMatrix.up.z = 0.0
                                        interpMatrix.at.x = 0.0
                                        interpMatrix.at.y = 0.0
                                        interpMatrix.at.z = 1.0
                                        interpMatrix.pos.x = finalTx
                                        interpMatrix.pos.y = finalTy
                                        interpMatrix.pos.z = 0.0

                                    # TEMP DEBUG: keep until visually confirmed
                                    #
                                    # {
                                    # FILE *dfp = fopen( "C:\\dboDevelop\\OpenDBO-Core\\DboClient\\DragonBall\\dbo_param.txt", "a");
                                    # if (dfp)
                                    # {
                                    # fprintf(dfp, "PARAM(manual) mat=%p slot=%d node=%d theta=%.4f s0=%.4f s1=%.4f skew=%.4f x=%.4f y=%.4f => right=(%.4f,%.4f) up=(%.4f,%.4f) pos=(%.4f,%.4f)\n", (void*)material, iSlot, iNode, pd->theta, pd->s0, pd->s1, pd->skew, pd->x, pd->y, interpMatrix.right.x, interpMatrix.right.y, interpMatrix.up.x, interpMatrix.up.y, interpMatrix.pos.x, interpMatrix.pos.y);
                                    # fclose(dfp);
                                    # }
                                    # }
                            else:
                                keyFrameApplyCB(interpMatrix, nodeInterpFrame)
                            # Concatenate with matrix from other anims
                            RwMatrixTransform(matrix, interpMatrix, rwCOMBINEPRECONCAT)
                            nodeInterpFrame
                            = (nodeInterpFrame + keyFrameSize)

        RpMatFXMaterialSetUVTransformMatrices( material, matExt.uv[RP_UVANIM_FIRST_PASS_CHANNEL], matExt.uv[RP_UVANIM_DUAL_PASS_CHANNEL])

    RWRETURN(material)

#
# \ingroup rpuvanim
# \ref RpUVAnimGetName
# returns the name of the UV animation
#
# \param anim A pointer to the anim for which the name is required
#
# \return The anim
#
# \see RpUVAnimCreate
# \see RpUVAnimDestroy
#
const RwChar *
def RpUVAnimGetName(anim):
    RWAPIFUNCTION(RWSTRING("RpUVAnimGetName"))
    RWASSERT(anim)

        data = anim.customData
        RWRETURN(data.name)

#
# \ingroup rpuvanim
# \ref RpMaterialSetUVAnim
# sets a UV animation on a material by creating an interpolator in the given
# slot and setting its current animation to the supplied animation. It is an
# error to set an animation on a slot that's already used.
#
# \param material The material on which to set the animation
# \param anim The animation to set upon the material
# \param slot The animation slot to use. Up to RP_UVANIM_MAXSLOTS are allowed.
#
# \return The material on success, NULL otherwise.
#
RpMaterial *
def RpMaterialSetUVAnim(material, anim, slot):
    materialExt: "RpUVAnimMaterialExtension" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialSetUVAnim"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(material)
    RWASSERT(anim)
    RWASSERT(slot<RP_UVANIM_MAXSLOTS)

    materialExt = RPUVANIMMATERIALGETDATA(material)

        interp = &materialExt.interp[slot]

        RWASSERTM(None==*interp, (RWSTRING("Animation already exists")))

        # Create a new interpolator
        *interp = RtAnimInterpolatorCreate(
        RtAnimAnimationGetNumNodes(anim),
        anim.interpInfo.interpKeyFrameSize)
        if not *interp:
            RWRETURN(None)

        # Set the new animation
        RtAnimInterpolatorSetCurrentAnim(*interp, anim)

        # Make sure we have somewhere to store 'total' UV animation matrices
        if not _rpUVAnimCreateConsistantMatrices(materialExt):
            RtAnimInterpolatorDestroy(*interp)

            RWRETURN(None)

        # Now have an additional reference to the material
        RpUVAnimAddRef(anim)

    RWRETURN(material)


#
# \ingroup rpuvanim
# \ref RpMaterialUVAnimGetInterpolator
# gets the interpolator in a given slot on the material.
#
# \param material The material
# \param slot The slot to get the interpolator from
#
# \return The interpolator in the specified slot
#
RpUVAnimInterpolator *
def RpMaterialUVAnimGetInterpolator(material, slot):
    materialExt: "RpUVAnimMaterialExtension" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialUVAnimGetInterpolator"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(material)
    RWASSERT(slot<RP_UVANIM_MAXSLOTS)

    materialExt = RPUVANIMMATERIALGETDATA(material)

    RWRETURN(materialExt.interp[slot])

#
# \ingroup rpuvanim
# \ref RpMaterialUVAnimSetInterpolator
# sets an interpolator in a given slot on the material. Does not check
# if there is already an interpolator there; you are responsible for
# destroying the old interpolator if one exists.
#
# \param material The material
# \param interp The interpolator to set
# \param slot The slot to place the interpolator in; maximum is \ref RP_UVANIM_MAXSLOTS
#
# \return The material
#
RpMaterial *
def RpMaterialUVAnimSetInterpolator(material, interp, slot):
    materialExt: "RpUVAnimMaterialExtension" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialUVAnimSetInterpolator"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(material)
    RWASSERT(interp)

    materialExt = RPUVANIMMATERIALGETDATA(material)
    materialExt.interp[slot] = interp

    RWRETURN(material)

#
# \ingroup rpuvanim
# \ref RpMaterialUVAnimSetCurrentTime
# moves the animations on a material to a specific time
#
# \param material The material
# \param time The time to move to
#
# \return The material
#
RpMaterial *
def RpMaterialUVAnimSetCurrentTime(material, time):
    materialExt: "RpUVAnimMaterialExtension" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialUVAnimSetCurrentTime"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(material)

    materialExt = RPUVANIMMATERIALGETDATA(material)
        i: "RwUInt32" = None
        for i in range(0, RP_UVANIM_MAXSLOTS):
            interp = materialExt.interp[i]
            if interp:
                RtAnimInterpolatorSetCurrentTime(interp, time)


    RWRETURN(material)
#
# \ingroup rpuvanim
# \ref RpMaterialUVAnimAddAnimTime
# moves the animations on a material forwards in time
#
# \param material The material
# \param deltaTime The time to move forwards (in seconds)
#
# \return The material
#
extern RpMaterial *
def RpMaterialUVAnimAddAnimTime(material, deltaTime):
    materialExt: "RpUVAnimMaterialExtension" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialUVAnimAddAnimTime"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(material)

    materialExt = RPUVANIMMATERIALGETDATA(material)
        i: "RwUInt32" = None
        for i in range(0, RP_UVANIM_MAXSLOTS):
            interp = materialExt.interp[i]
            if interp:
                RtAnimInterpolatorAddAnimTime(interp, deltaTime)

    RWRETURN(material)

#
# \ingroup rpuvanim
# \ref RpMaterialUVAnimSubAnimTime
# moves the animations on a material backward in time.
#
# \param material The material
# \param deltaTime The time to move backwards (in seconds)
#
# \return The material
#
RpMaterial *
def RpMaterialUVAnimSubAnimTime(material, deltaTime):
    materialExt: "RpUVAnimMaterialExtension" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialUVAnimSubAnimTime"))
    RWASSERT(rpUVAnimModule.numInstances)
    RWASSERT(material)

    materialExt = RPUVANIMMATERIALGETDATA(material)
        i: "RwUInt32" = None
        for i in range(0, RP_UVANIM_MAXSLOTS):
            interp = materialExt.interp[i]
            if interp:
                RtAnimInterpolatorSubAnimTime(interp, deltaTime)

    RWRETURN(material)

#
# \ingroup rpuvanim
# \ref RpMaterialUVAnimExists
# determines if a material has a UV animation on it.
#
# \param material The material
#
# \return TRUE if there's an animation, FALSE otherwise
#
RwBool
def RpMaterialUVAnimExists(material):
    matExt: "RpUVAnimMaterialExtension" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialUVAnimExists"))
    RWASSERT(material)

    matExt = RPUVANIMMATERIALGETCONSTDATA(material)
        i = 0
        for i in range(0, RP_UVANIM_MAXSLOTS):
            if matExt.interp[i]:
                RWRETURN(True)
    RWRETURN(False)


# #ifdef RWDEBUG
# Debugging function
const RpUVAnim *
_rpUVAnimDump(const RpUVAnim *anim)
    RWFUNCTION(RWSTRING("_rpUVAnimDump"))
        keyFrame: "RwUInt32" = None
        frame = anim.pFrames
        RWMESSAGE((RpUVAnimGetName(anim)))
        if anim.interpInfo.typeID == _rpUVAnimLinearInterpolatorInfo.typeID:
            data = &(anim.pFrames).data.linear
            for keyFrame in range(0, anim.numFrames):
                RWMESSAGE((RWSTRING("time:%-10.2f uv:%-3.2f %-3.2f %-3.2f ") RWSTRING("%-3.2f %-3.2f %-3.2f     PrevFrame:%d\n"), frame.time, data.uv[0], data.uv[2], data.uv[3], data.uv[3], data.uv[4], data.uv[5], frame.prevFrame - anim.pFrames ))
                frame += 1
        else:
            data = &(anim.pFrames).data.param
            for keyFrame in range(0, anim.numFrames):
                RWMESSAGE((RWSTRING("time:%-10.2f theta:%-4.3f s0:%-3.2f s1:%-3.2f ") RWSTRING("skew:%-3.2f x:%-3.2f y:%-3.2f     PrevFrame:%d\n"), frame.time, data.theta, data.s0, data.s1, data.skew, data.x, data.y, frame.prevFrame - anim.pFrames ))
                frame += 1
    RWRETURN(anim)
# #endif
