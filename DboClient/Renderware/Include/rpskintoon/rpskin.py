# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/rpskin.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/rpskin.c` (1804 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   rpskin.c                                                   -*
# -                                                                         -*
# -  Purpose :   API skin setup.                                            -*
# -                                                                         -*
# ===========================================================================

#
# \ingroup rpskin
# \page rpskinoverview RpSkin Plugin Overview
#
# \par Requirements
# There are two versions of the RpSkin libraries in the RenderWare
# Graphics SDK. They are both fully featured versions on the RpSkin
# plugin, and they contain identical APIs. However, because the
# rendering pipelines are large, we have taken the step to compile
# different versions of the plugin so that you can precisely select
# the pipelines you want to use.
#
# \note You need to have a matrix array setup before you can do any
# skinning. This can be done by calling \ref RpHAnimHierarchyUpdateMatrices
# on an animation that has interpolation keyframes setup. Or, you can
# setup a matrix array yourself.
#
# \par Requirements for rpskin library
# The rpskin.lib library only contains the \ref rpSKINTYPEGENERIC pipeline.
# \li \b Headers: rwcore.h, rpworld.h, rphanim.h, rtanim.h, rpskin.h
# \li \b Libraries: rwcore, rpworld, rtquat, rphanim, rtanim, rpskin
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach,
# \ref RpHAnimPluginAttach,
# \ref RtAnimInitialize,
# \ref RpSkinPluginAttach
#
# \par Requirements for rpskinmatfx library
# The rpskinmatfx.lib library contains both the \ref rpSKINTYPEGENERIC and
# \ref rpSKINTYPEMATFX pipelines.
# \li \b Headers: rwcore.h, rpworld.h, rphanim.h, rtanim.h, rpmatfx.h, rpskin.h
# \li \b Libraries: rwcore, rpworld, rtquat, rphanim, rpmatfx, rpskinmatfx
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach,
# \ref RpHAnimPluginAttach,
# \ref RtAnimInitialize,
# \ref RpMatFXPluginAttach,
# \ref RpSkinPluginAttach
#
# \par Restrictions
# Each platform has a restriction on the number of bones that can be used with
# a skin. Please refer to the platform specific section of the skin
# documentation for information on this subject, \ref rpskinbonelimit.
#
# If a model requires more bones than this limit, it needs to be
# 'split' into smaller groups such that each group requires less bones
# than this limit. See the toolkit, \ref rtskinsplit, for more detail
# on splitting a model to fit onto a target platform.
#
#
# \note Only one of the skinning libraries
# should be used in an application at once.
#
# \subsection skinoverview Overview
# The skin plugin provides a means to animate a model while
# reducing the 'folding' and 'creasing' of polygons as the model
# animates. A bone hierarchy is defined in a model and it is linked
# to the model's mesh, so that animating the bone hierarchy
# animates the mesh's vertices. The custom skinning rendering pipes
# allow up to four bones to affect each vertex in the mesh.
#
# The skinning definition and rendering is defined in this plugin,
# whereas the animation and hierarchy is defined in the
# \ref rphanim plugin.
#
# Before any of the skinning functions can be used the plugin must
# be registered with RenderWare with:
# \li \ref RpSkinPluginAttach
#
# The \ref RpSkin defines the relationship between the vertices
# and bones. The following functions create and destroy a skin:
# \li \ref RpSkinCreate  Creates and initialized the skin for
# a \ref RpGeometry or a \ref RpPatchMesh.
# \li \ref RpSkinDestroy Destroys the skin.
#
# Information about a skin can be queried with the following
# functions:
# \li \ref RpSkinGetNumBones           Returns the number of
# bones in the skin.
# \li \ref RpSkinGetVertexBoneWeights  Returns the vertex bone
# weights.
# \li \ref RpSkinGetVertexBoneIndices  Returns the vertex bone
# indices.
# \li \ref RpSkinGetSkinToBoneMatrices Returns the skin-space to
# bone-space transformation
# matrices.
# \li \ref RpSkinIsSplit               Returns whether the skin has
# been split.
#
# Once the skin has been created and setup, it can be attached
# to a \ref RpGeometry or \ref RpPatchMesh with:
# \li \ref RpSkinGeometrySetSkin Attaches a skin on to a geometry.
# \li \ref RpSkinGeometryGetSkin Queries a skin attached on a geometry.
# \li \ref RpPatchMeshSetSkin Attaches a skin on to a patch mesh.
# \li \ref RpPatchMeshGetSkin Queries a skin attached to a patch mesh.
#
# The \ref RpHAnimHierarchy used to animate the skin needs to be
# attached to the \ref RpAtomic. This allows a number of atomics
# to reference the same geometry, hence the same skin, and
# animate it in different ways. The following functions control
# the setting of the hierarchy:
# \li \ref RpSkinAtomicSetHAnimHierarchy  Attach a hierarchy to
# the atomic to use
# positioning the bones.
# \li \ref RpSkinAtomicGetHAnimHierarchy  Query the hierarchy
# attached to an atomic.
#
# The atomic still needs it's rendering pipeline overloaded with
# a custom skinning rendering pipeline. These pipelines are
# defined by \ref RpSkinType. The skinned atomic should have
# their pipelines overloaded with:
# \li \ref RpSkinAtomicSetType Set the pipeline on to the atomic.
# \li \ref RpSkinAtomicGetType Query the type of the pipeline
# attached to the atomic.
#
# If the atomic has a patch mesh attached instead of a geometry.
# Then a patch mesh skinning rendering pipeline should be attached
# instead. These are defined by \ref RpPatchType and the pipeline
# is overloaded with:
# \li \ref RpPatchAtomicSetType Set the pipeline on to a patch
# atomic.
# \li \ref RpPatchAtomicGetType Query the type of a patch
# pipeline attached to the atomic.

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rphanim import *  # noqa: F403 (it is fine)
from rptoon import *  # noqa: F403 (it is fine)
from rpskin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)
from bsplit import *  # noqa: F403 (it is fine)

# =========================================================================
# --- Private Types -------------------------------------------------------*
# =========================================================================

# =========================================================================
# --- Private Global Variables --------------------------------------------*
# =========================================================================

# =========================================================================
# --- Private Defines -----------------------------------------------------*
# =========================================================================

# =========================================================================
# --- Local Types ---------------------------------------------------------*
# =========================================================================

# =========================================================================
# --- Local Global Variables ----------------------------------------------*
# =========================================================================
# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
_rpSkinStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

# =========================================================================
# --- Local Defines -------------------------------------------------------*
# =========================================================================
rpSKINENTRIESPERBLOCK = 20
rpSKINALIGNMENT = len(RwUInt32)

ROUNDUP16 = lambda x: (((x) + 16 - 1) & ~(16 - 1))

CHECKSTREAMANDRETURN = lambda success: None
MACRO_START \
{ \
if None == (success):
    \
{ \
RWRETURN(None); \
\
\
MACRO_STOP

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================
RwBool: "static" = None
def MatfxPluginIsAttached():
    RWFUNCTION(RWSTRING("MatfxPluginIsAttached"))

    RWRETURN(RwEngineGetPluginOffset(rwID_MATERIALEFFECTSPLUGIN) != -1)

RwBool: "static" = None
def ToonPluginIsAttached():
    RWFUNCTION(RWSTRING("ToonPluginIsAttached"))


    RWRETURN(RwEngineGetPluginOffset(rwID_TOONPLUGIN) != -1)

static RpAtomic *
def SkinAtomicAttachBestPipeForAttachedPlugins(atomic, type):
    RWFUNCTION(RWSTRING("SkinAtomicAttachBestPipeForAttachedPlugins"))

    # Demote the atomic type to generic if we haven't got these plugins.
    if not MatfxPluginIsAttached() and (type == rpSKINTYPEMATFX):
        RwDebugSendMessage(rwDEBUGMESSAGE, "SkinAtomicAttachBestPipeForAttachedPlugins", "Attempting to load a SKINMATFX object without the RpMatFX plugin attached. Object demoted to SKINGENERIC.")
        type = rpSKINTYPEGENERIC
    elif not ToonPluginIsAttached() and (type == rpSKINTYPETOON):
        RwDebugSendMessage(rwDEBUGMESSAGE, "SkinAtomicAttachBestPipeForAttachedPlugins", "Attempting to load a SKINTOON object without the RpToon plugin attached. Object demoted to SKINGENERIC.")
        type = rpSKINTYPEGENERIC

    # _rpSkinPipelinesAttach may still have to demote further, depending what
    # combination library was linked. E.g. just because you attach RpMatFX doesn't
    # mean you've linked rpskinmatfx.lib.
    RWRETURN(_rpSkinPipelinesAttach(atomic, type))

static RpAtomic *
def SkinAtomicSetup(atomic, type):
    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("SkinAtomicSetup"))
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)

    if None != geometry:
        skin: "RpSkin" = None

        skin = RpSkinGeometryGetSkin(geometry)

        if None != skin:
            success: "RpAtomic" = None

            success = SkinAtomicAttachBestPipeForAttachedPlugins(atomic, type)
            RWASSERT(None != success)

    RWRETURN(atomic)

#
# SkinFindMaxWeights
void: "static" = None
def SkinFindMaxWeights(skin, matrixWeights, numVertices):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("SkinFindMaxWeights"))
    RWASSERT(None != skin)

    # Find the maximum number of weights to be used
    skin.vertexMaps.maxWeights = 1

    for i in range(0, numVertices):
        j: "RwUInt32" = None

        RWASSERT(0 != *((matrixWeights[i].w0)))

        for j in range(skin.vertexMaps.maxWeights, 4):
            if 0 != *(((matrixWeights[i].w0) + j)):
                skin.vertexMaps.maxWeights += 1

                if 4 == skin.vertexMaps.maxWeights:
                    RWRETURNVOID()
            else:
                break

    RWRETURNVOID()

#
# SkinFindNumUsedBones
void: "static" = None
def SkinFindNumUsedBones(skin, indices, weights, usedBoneList, numUsedBones, numVertices):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("SkinFindNumUsedBones"))
    RWASSERT(None != skin)

    *numUsedBones = 0

    for i in range(0, numVertices):
        j: "RwUInt32" = None

        for j in range(0, skin.vertexMaps.maxWeights):
            if 0 != *(((weights[i].w0) + j)):
                k: "RwUInt32" = None
                index: "RwUInt32" = None
                newBone = True

                index = (indices[i] >> (8 * j)) & 0xFF

                for k in range(0, *numUsedBones):
                    if index == usedBoneList[k]:
                        newBone = False
                        break

                if newBone:
                    usedBoneList[*numUsedBones] = index
                    (*numUsedBones)++

    RWRETURNVOID()

#
# SkinCreateSkinData
RwBool: "static" = None
def SkinCreateSkinData(skin, numBones, numUsedBones, numVertices, usedBoneList, vertexWeights, vertexIndices, inverseMatrices):
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("SkinCreateSkinData"))
    RWASSERT(None != skin)
    RWASSERT(0 < numBones)
    RWASSERT(0 < numUsedBones)
    RWASSERT(0 < numVertices)

    # Calc memory size
    size = ((len(RwUInt32) + len(RwMatrixWeights)) * numVertices) +
    (len(RwMatrix) * numBones) +
    (len(RwUInt8) * numUsedBones) + 15

    # Allocate & clean the memory
    skin.unaligned = RwMalloc(size, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT)
    if not skin.unaligned:
        RWRETURN(False)

    memset(skin.unaligned, 0, size)

    # Store the number of bones
    skin.boneData.numBones = numBones

    # Store the number of used bones
    skin.boneData.numUsedBones = numUsedBones

    # Used bone list
    skin.boneData.usedBoneList = skin.unaligned
    RWASSERT(None != skin.boneData.usedBoneList)

    # Inverse bone to skin matrices
    skin.boneData.invBoneToSkinMat =
    ROUNDUP16(skin.boneData.usedBoneList + numUsedBones)
    RWASSERT(None != skin.boneData.invBoneToSkinMat)

    # Matrix indices indices
    skin.vertexMaps.matrixIndices =
    (skin.boneData.invBoneToSkinMat + numBones)
    RWASSERT(None != skin.vertexMaps.matrixIndices)

    # Matrix weights
    skin.vertexMaps.matrixWeights =
    (skin.vertexMaps.matrixIndices + numVertices)
    RWASSERT(None != skin.vertexMaps.matrixWeights)

    # Set up the used bone list
    if (None != usedBoneList) and (0 != numUsedBones):
        size: "RwUInt32" = None

        size = len(RwUInt8) * numUsedBones

        memcpy(skin.boneData.usedBoneList, usedBoneList, size)

    # Set up initial boneToSkin matrices
    if None != inverseMatrices:
        iBone: "RwUInt32" = None

        iBone = skin.boneData.numBones
        while iBone -= 1:
            RwMatrixCopy(&(skin.boneData.invBoneToSkinMat[iBone]), &(inverseMatrices[iBone]))

    # Setup the skin's vertex maps.
    if None != vertexIndices:
        size: "RwUInt32" = None

        size = len(RwUInt32) * numVertices

        memcpy(skin.vertexMaps.matrixIndices, vertexIndices, size)

    if None != vertexWeights:
        size: "RwUInt32" = None

        size = len(RwMatrixWeights) * numVertices

        memcpy(skin.vertexMaps.matrixWeights, vertexWeights, size)

    RWRETURN(True)

static RpSkin *
def SkinCreate(numVertices, numBones, numBonesUsed, maxWeights, vertexWeights, vertexIndices, inverseMatrices):
    usedBoneList = [None] * 256  # was RwUInt8[256]
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("SkinCreate"))
    RWASSERT(0 < numVertices)
    RWASSERT(0 < numBones)

    # Get a new skin
    skin = RwFreeListAlloc(_rpSkinGlobals.freeList, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(None != skin)

    # Clean the skin
    memset(skin, 0, len(RpSkin))

    # Find the maximum number of weights used
    if 0 == maxWeights:
        SkinFindMaxWeights(skin, vertexWeights, numVertices)

    # Find the number of used bones
    if 0 == numBonesUsed:
        SkinFindNumUsedBones( skin, vertexIndices, vertexWeights, usedBoneList, numBonesUsed, numVertices)

    # Setup the skin's bones
    if not SkinCreateSkinData( skin, numBones, numBonesUsed, numVertices, usedBoneList, vertexWeights, vertexIndices, inverseMatrices):
        RwFreeListFree(_rpSkinGlobals.freeList, skin)
        RWRETURN(None)

    RWRETURN(skin)

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================
_rpSkinFreeListBlockSize = rpSKINENTRIESPERBLOCK,
_rpSkinFreeListPreallocBlocks = 1
_rpSkinFreeList: "RwFreeList" = None

#
# \ingroup rpskin
# \ref RpSkinSetFreeListCreateParams allows the developer to specify
# how many \ref RpSkin s to preallocate space for.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
#
void
def RpSkinSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    # #if 0
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    RWAPIFUNCTION(RWSTRING("RpSkinSetFreeListCreateParams"))
    # #endif
    _rpSkinFreeListBlockSize = blockSize
    _rpSkinFreeListPreallocBlocks = numBlocksToPrealloc
    # #if 0
    RWRETURNVOID()
    # #endif


static void *
def SkinOpen(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("SkinOpen"))
    RWASSERT(None != instance)

    # Create the skinning pipelines, only once.
    if _rpSkinGlobals.module.numInstances == 0:
        pipes: "RwUInt32" = None
        success: "RwBool" = None
        size: "RwUInt32" = None

        # Assume we always want the generic pipe.
        pipes = rpSKINPIPELINESKINGENERIC

        # Is the matfx plugin attached?
        if MatfxPluginIsAttached():
            pipes |= rpSKINPIPELINESKINMATFX

        # Is the toon plugin attached?
        if ToonPluginIsAttached():
            pipes |= rpSKINPIPELINESKINTOON

        # Set up the pipeline.
        success = _rpSkinPipelinesCreate(pipes)
        RWASSERT(False != success)

        # Create a RpSkin freelist.
        _rpSkinGlobals.freeList = RwFreeListCreateAndPreallocateSpace( len(RpSkin), _rpSkinFreeListBlockSize, rpSKINALIGNMENT, _rpSkinFreeListPreallocBlocks, _rpSkinFreeList, rwID_SKINPLUGIN | rwMEMHINTDUR_GLOBAL)
        RWASSERT(None != _rpSkinGlobals.freeList)

        # Create the skinning matrix cache.
        size = (len(RwMatrix) * rpSKINMAXNUMBEROFMATRICES) + 15

        _rpSkinGlobals.matrixCache.unaligned = RwMalloc(size, rwID_SKINPLUGIN | rwMEMHINTDUR_GLOBAL)
        RWASSERT(None != _rpSkinGlobals.matrixCache.unaligned)

        # Clean the memory.
        memset(_rpSkinGlobals.matrixCache.unaligned, 0, size)

        _rpSkinGlobals.matrixCache.aligned = (RwMatrix *)
        ROUNDUP16(_rpSkinGlobals.matrixCache.unaligned)

    # Another instance.
    _rpSkinGlobals.module.numInstances += 1

    RWRETURN(instance)

static void *
def SkinClose(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("SkinClose"))
    RWASSERT(None != instance)
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)

    # One less module instance.
    _rpSkinGlobals.module.numInstances -= 1

    if 0 == _rpSkinGlobals.module.numInstances:
        success: "RwBool" = None

        # Destroy the skinning pipelines.
        success = _rpSkinPipelinesDestroy()
        RWASSERT(False != success)

        # Destroy the skin free list.
        RWASSERT(None != _rpSkinGlobals.freeList)
        RwFreeListDestroy(_rpSkinGlobals.freeList)
        _rpSkinGlobals.freeList = None

        # Destroy the matrix cache.
        RWASSERT(None != _rpSkinGlobals.matrixCache.unaligned)
        RwFree(_rpSkinGlobals.matrixCache.unaligned)
        _rpSkinGlobals.matrixCache.unaligned = None

    RWRETURN(instance)

static void *
def SkinGeometryConstructor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("SkinGeometryConstructor"))
    RWASSERT(None != object)

    *RPSKINGEOMETRYGETDATA(object) = None

    RWRETURN(object)

static void *
def SkinGeometryDestructor(object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("SkinGeometryDestructor"))
    RWASSERT(None != object)

    # Get the skin data from the geometry extension .
    geometry = object
    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if None != skin:
        # Give the platforms a chance to destroy the skin.
        _rpSkinDeinitialize(geometry)

        # Destroy the skin, and remove the extension.
        *RPSKINGEOMETRYGETDATA(geometry) = RpSkinDestroy(skin)

    RWASSERT(None == *RPSKINGEOMETRYGETDATA(object))
    RWRETURN(object)

static void *
def SkinGeometryCopy(dstObject, __RWUNUSEDRELEASE__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("SkinGeometryCopy"))
    RWASSERT(None != srcObject)
    RWASSERT(None != dstObject)

    #
    # Should never be able to get here as there is no
    # RpGeometryCopy/Clone function
    RWASSERT(0)

    RWRETURN(dstObject)

static void *
def SkinAtomicConstructor(object, __RWUNUSED__, __RWUNUSED__):
    atomic: "RpAtomic" = None
    atomicData: "SkinAtomicData" = None

    RWFUNCTION(RWSTRING("SkinAtomicConstructor"))
    RWASSERT(None != object)

    # Get the atomic and it's extension data.
    atomic = object
    atomicData = RPSKINATOMICGETDATA(atomic)

    # Clean the memory
    memset(atomicData, 0, len(SkinAtomicData))

    RWRETURN(object)

static void *
def SkinAtomicDestructor(object, __RWUNUSED__, __RWUNUSED__):
    atomic: "RpAtomic" = None
    atomicData: "SkinAtomicData" = None

    RWFUNCTION(RWSTRING("SkinAtomicDestructor"))
    RWASSERT(None != object)

    # Get the atomic and it's extension data.
    atomic = object
    atomicData = RPSKINATOMICGETDATA(atomic)

    if None != atomicData.hierarchy:
        atomicData.hierarchy = None

    RWRETURN(object)

static void *
def SkinAtomicCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    srcAtomic: "RpAtomic" = None
    srcAtomicData: "SkinAtomicData" = None

    dstAtomic: "RpAtomic" = None
    dstAtomicData: "SkinAtomicData" = None

    RWFUNCTION(RWSTRING("SkinAtomicCopy"))
    RWASSERT(None != srcObject)
    RWASSERT(None != dstObject)

    # Get the atomic from the objects.
    srcAtomic = srcObject
    RWASSERT(None != srcAtomic)
    dstAtomic = dstObject
    RWASSERT(None != dstAtomic)

    # Get and setup the atomic extension.
    srcAtomicData = RPSKINATOMICGETCONSTDATA(srcAtomic)
    RWASSERT(None != srcAtomicData)
    dstAtomicData = RPSKINATOMICGETDATA(dstAtomic)
    RWASSERT(None != dstAtomicData)


    # Copy the present hierarchy.
    dstAtomicData.hierarchy = srcAtomicData.hierarchy

    #
    # Note: no need to set the correct pipeline as this should be
    # done for us (as it's a property of the atomic not the plugin
    # extension.

    RWRETURN(dstObject)

RwBool: "static" = None
def SkinAtomicAlways(object, __RWUNUSED__, __RWUNUSED__):
    # Pre-rights streaming matfxed skinned atomic legacy compatibility.
    # Try and determine the pipe to use to render with from atomic's data.
    # Assume it's generic unless we find some.
    type = rpSKINTYPEGENERIC
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("SkinAtomicAlways"))
    RWASSERT(None != object)

    atomic = object
    RWASSERT(None != atomic)

    # Sneaky macro checks matfx plugin atomic enabled flag
    # without requiring matfx plugin to be attached.
    SKINATOMICGETMATFXENABLED = lambda _atomic: None
    ((*((_atomic) + \ RpAtomicGetPluginOffset(rwID_MATERIALEFFECTSPLUGIN))))

    if MatfxPluginIsAttached() and SKINATOMICGETMATFXENABLED(atomic):
        type = rpSKINTYPEMATFX

    atomic = SkinAtomicSetup(atomic, type)
    RWASSERT(None != atomic)

    RWRETURN(True)

RwBool: "static" = None
def SkinAtomicRights(object, __RWUNUSED__, __RWUNUSED__, extraData):
    atomic: "RpAtomic" = None
    type: "RpSkinType" = None

    RWFUNCTION(RWSTRING("SkinAtomicRights"))
    RWASSERT(None != object)

    atomic = object
    RWASSERT(None != atomic)
    type = extraData

    atomic = SkinAtomicSetup(atomic, type)
    RWASSERT(None != atomic)

    RWRETURN(True)

RwInt32: "static" = None
def SkinGeometrySize(object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None
    size = 0

    RWFUNCTION(RWSTRING("SkinGeometrySize"))
    RWASSERT(None != object)

    # Get the geometry and the skin.
    geometry = object
    RWASSERT(None != geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)

    skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

    if None != skin:
        if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
            numVertices: "RwUInt32" = None

            # Num of vertices.
            numVertices = RpGeometryGetNumVertices(geometry)

            # Max weights & Num bones.
            size = len(RwUInt32)

            # Used bone list
            size += skin.boneData.numUsedBones * len(RwUInt8)

            # Matrix Indices.
            size += numVertices * len(RwUInt32)

            # Matrix Weights.
            size += numVertices * len(RwMatrixWeights)

            # Inverse Bone to Skin matrices
            size += skin.boneData.numBones * len(RwMatrix)

            # Bone split info.
            size += _rpSkinSplitDataStreamGetSize(skin)
        else:
            size = _rpSkinGeometryNativeSize(geometry)

    RWRETURN(size)

static RwStream *
def SkinGeometryWrite(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("SkinGeometryWrite"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    # Get the geometry and skin
    geometry = object
    RWASSERT(None != geometry)
    skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

    if None != skin:
        if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
            skinInfo: "RwUInt32" = None
            numVertices: "RwUInt32" = None
            success: "RwStream" = None

            # Output skin paramters

            # Num of vertices
            numVertices = RpGeometryGetNumVertices(geometry)

            # Max weights, num used bone & num bones
            skinInfo =
            ((skin.vertexMaps.maxWeights << 16) & 0x00FF0000) |
            ((skin.boneData.numUsedBones << 8) & 0x0000FF00) |
            ((skin.boneData.numBones << 0) & 0x000000FF)

            success = RwStreamWriteInt32(stream, (const RwInt32 *)&skinInfo, len(RwUInt32))
            CHECKSTREAMANDRETURN(success)

            # Used bone list
            success = RwStreamWrite(stream, (skin.boneData.usedBoneList), len(RwUInt8) * skin.boneData.numUsedBones)
            CHECKSTREAMANDRETURN(success)

            # Vertex indices
            success = RwStreamWriteInt32(stream, (skin.vertexMaps.matrixIndices), len(RwUInt32) * numVertices)
            CHECKSTREAMANDRETURN(success)

            # Vertex weights
            success = RwStreamWriteReal(stream, (skin.vertexMaps.matrixWeights), len(RwMatrixWeights) * numVertices)
            CHECKSTREAMANDRETURN(success)

            # Bone info
            success = RwStreamWriteReal(stream, skin.boneData.invBoneToSkinMat, len(RwMatrix) * skin.boneData.numBones)
            CHECKSTREAMANDRETURN(success)

            # Bone split info
            success = _rpSkinSplitDataStreamWrite(stream, skin)
            CHECKSTREAMANDRETURN(success)
        else:
            if None == _rpSkinGeometryNativeWrite(stream, geometry):
                RWRETURN(None)

    RWRETURN(stream)

static RwStream *
def SkinGeometryRead(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("SkinGeometryRead"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    # Get the geometry.
    geometry = object
    RWASSERT(None != geometry)

    if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
        skinInfo: "RwUInt32" = None
        maxWeights: "RwUInt32" = None
        numBones: "RwUInt32" = None
        numUsedBones: "RwUInt32" = None
        numVertices: "RwUInt32" = None
        skin: "RpSkin" = None
        success: "RwStream" = None
        size: "RwUInt32" = None

        # Read the max weights and num bones
        success = RwStreamReadInt32(stream, (RwInt32 *)&skinInfo, len(RwInt32))
        CHECKSTREAMANDRETURN(success)

        numBones = (skinInfo >> 0) & 0xFF
        numUsedBones = (skinInfo >> 8) & 0xFF
        maxWeights = (skinInfo >> 16) & 0xFF

        # Get the number of vertices
        numVertices = RpGeometryGetNumVertices(geometry)

        skin = SkinCreate(numVertices, numBones, numUsedBones, maxWeights, None, None, None)

        if not skin:
            RWASSERT(None != skin)
            RWRETURN(None)

        size = len(RwUInt8) * numUsedBones

        # Used bone list
        if RwStreamRead(stream, skin.boneData.usedBoneList, size) != size:
            RWRETURN(None)

        # Vertex indices
        success = RwStreamReadInt32( stream, skin.vertexMaps.matrixIndices, len(RwUInt32) * numVertices )
        CHECKSTREAMANDRETURN(success)

        # Vertex weights
        success = RwStreamReadReal( stream, skin.vertexMaps.matrixWeights, len(RwMatrixWeights) * numVertices )
        CHECKSTREAMANDRETURN(success)

        skin.vertexMaps.maxWeights = maxWeights

        # Inverse bone to skin matrices
        success = RwStreamReadReal( stream, skin.boneData.invBoneToSkinMat, len(RwMatrix) * skin.boneData.numBones)
        CHECKSTREAMANDRETURN(success)

        # Bone split info.
        success = _rpSkinSplitDataStreamRead(stream, skin)
        CHECKSTREAMANDRETURN(success)

        geometry = RpSkinGeometrySetSkin(geometry, skin)
        RWASSERT(None != geometry)
    else:
        if None == _rpSkinGeometryNativeRead(stream, geometry):
            RWRETURN(None)

    RWRETURN(stream)

static RwStream *
def SkinAtomicRead(stream, __RWUNUSED__, object, __RWUNUSED__, sizeInObject):
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None
    success: "RwStream" = None

    RWFUNCTION(RWSTRING("SkinAtomicRead"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    #
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    # This function remains to allow backwards
    # compatibility with old school skinned atomics.
    # In time it should be removed.
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    atomic = object
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    skin = RpSkinGeometryGetSkin(geometry)
    if None == skin:
        numBones: "RwUInt32" = None
        numVertices: "RwUInt32" = None
        iBone: "RwUInt32" = None

        # Need to load the skin.

        success = RwStreamReadInt(stream, (RwInt32 *)&numBones, len(RwInt32))
        CHECKSTREAMANDRETURN(success)

        numVertices = RpGeometryGetNumVertices(geometry)
        RWASSERT(0 < numVertices)

        skin = SkinCreate(numVertices, numBones, numBones, 4, None, None, None)
        RWASSERT(None != skin)

        success = RwStreamSkip(stream, len(RwInt32))
        CHECKSTREAMANDRETURN(success)

        success = RwStreamReadInt(stream, (skin.vertexMaps.matrixIndices), len(RwUInt32) * numVertices)
        CHECKSTREAMANDRETURN(success)

        success = RwStreamReadReal(stream, (skin.vertexMaps.matrixWeights), len(RwMatrixWeights) * numVertices )
        CHECKSTREAMANDRETURN(success)

        # Read the bone info
        for iBone in range(0, skin.boneData.numBones):
            success = RwStreamSkip(stream, len(RwInt32) * 3)
            CHECKSTREAMANDRETURN(success)

            success = RwStreamReadReal(stream, (RwReal *)&(skin.boneData.invBoneToSkinMat[iBone]), len(RwMatrix))
            CHECKSTREAMANDRETURN(success)

        # Find the maximum number of weights to be used
        SkinFindMaxWeights( skin, skin.vertexMaps.matrixWeights, numVertices)

        SkinFindNumUsedBones( skin, skin.vertexMaps.matrixIndices, skin.vertexMaps.matrixWeights, skin.boneData.usedBoneList, skin.boneData.numUsedBones, numVertices)

        geometry = RpSkinGeometrySetSkin(geometry, skin)
        RWASSERT(None != geometry)
    else:
        success = RwStreamSkip(stream, sizeInObject)
        CHECKSTREAMANDRETURN(success)

    RWRETURN(stream)

static RwStream *
def SkinAtomicWrite(stream, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("SkinAtomicWrite"))
    RWRETURN(stream)

RwInt32: "static" = None
def SkinAtomicGetSize(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    size = 0

    RWFUNCTION(RWSTRING("SkinAtomicGetSize"))

    # #ifdef SKIN_ATOMIC_PLATFORM_STREAM_SIZE
    size += _rpSkinAtomicNativeSize(object)
    # #endif /* SKIN_ATOMIC_PLATFORM_STREAM_SIZE */

    RWRETURN(size)

# ===========================================================================
# --- Global Functions ------------------------------------------------------*
# ===========================================================================

RwMatrix *
_rpSkinGetAlignedMatrixCache(void)
    RWFUNCTION(RWSTRING("_rpSkinGetAlignedMatrixCache"))

    RWRETURN(_rpSkinGlobals.matrixCache.aligned)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpskin
# \ref RpSkinPluginAttach is used to attach the skin plugin to the
# RenderWare system to enable the manipulation of skinned geometries
# and atomics. The plugin must be attached between initializing the
# system with \ref RwEngineInit and opening it with \ref RwEngineOpen.
#
# \note The skin plugin requires the world plugin to be attached.
# The include file rpskin.h is also required and must be included by
# an application wishing to use this plugin.
#
# \return TRUE if successful, FALSE if an error occurs.
RwBool
def RpSkinPluginAttach():
    success: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpSkinPluginAttach"))

    # Register the plugIn
    _rpSkinGlobals.engineOffset =
    RwEngineRegisterPlugin( 0, rwID_SKINPLUGIN, SkinOpen, SkinClose )
    RWASSERT(0 < _rpSkinGlobals.engineOffset)

    # Extend atomic to hold skin atomic data.
    _rpSkinGlobals.atomicOffset =
    RpAtomicRegisterPlugin( len(SkinAtomicData), rwID_SKINPLUGIN, SkinAtomicConstructor, SkinAtomicDestructor, SkinAtomicCopy )
    RWASSERT(0 < _rpSkinGlobals.atomicOffset)

    # Attach the stream handling functions.
    success = RpAtomicRegisterPluginStream( rwID_SKINPLUGIN, SkinAtomicRead, SkinAtomicWrite, SkinAtomicGetSize )
    RWASSERT(0 < success)

    # Attach an always callback streaming function.
    success = RpAtomicSetStreamAlwaysCallBack( rwID_SKINPLUGIN, SkinAtomicAlways )
    RWASSERT(0 < success)

    # Attach a rights callback streaming function.
    success = RpAtomicSetStreamRightsCallBack( rwID_SKINPLUGIN, SkinAtomicRights )
    RWASSERT(0 < success)

    # Extend geometry to hold skin geometry data.
    _rpSkinGlobals.geometryOffset =
    RpGeometryRegisterPlugin( len(RpSkin *), rwID_SKINPLUGIN, SkinGeometryConstructor, SkinGeometryDestructor, SkinGeometryCopy )
    RWASSERT(0 < _rpSkinGlobals.geometryOffset)

    # Attach the stream handling functions
    success = RpGeometryRegisterPluginStream( rwID_SKINPLUGIN, SkinGeometryRead, SkinGeometryWrite, SkinGeometrySize )
    RWASSERT(0 < success)

    RWRETURN(True)

#
# \ingroup rpskin
# \ref RpSkinAtomicSetHAnimHierarchy attaches an \ref RpHAnimHierarchy
# to the \ref RpAtomic. The hierarchy is used to define the positions
# and orientation of the \ref RpSkin's bones. A hierarchy should be
# initialized and attached to the atomic before rendering.
#
# The hierarchy information is attached to the atomic, this allows
# atomics to animate a single skinned \ref RpGeometry.
#
# \param atomic    A pointer to the skinned atomic to attach the
# hierarchy to.
# \param hierarchy A pointer to the \ref RpHAnimHierarchy use to
# animate the skinned geometry.
#
# \return A pointer to the atomic if successful, or NULL otherwise.
#
# \see RpSkinAtomicGetHAnimHierarchy
RpAtomic *
def RpSkinAtomicSetHAnimHierarchy(atomic, hierarchy):
    atomicData: "SkinAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpSkinAtomicSetHAnimHierarchy"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != atomic)
    RWASSERT((not hierarchy) or (hierarchy.numNodes <= rpSKINMAXNUMBEROFMATRICES))

    atomicData = RPSKINATOMICGETDATA(atomic)
    RWASSERT(None != atomicData)

    atomicData.hierarchy = hierarchy

    RWRETURN(atomic)

#
# \ingroup rpskin
# \ref RpSkinAtomicGetHAnimHierarchy returns the
# \ref RpHAnimHierarchy attached to the \ref RpAtomic.
#
# \param atomic A pointer to the skinned atomic to query the
# hierarchy.
#
# \return A pointer to the attached hierarchy, or NULL otherwise.
#
# \see RpSkinAtomicSetHAnimHierarchy
RpHAnimHierarchy *
def RpSkinAtomicGetHAnimHierarchy(atomic):
    atomicData: "SkinAtomicData" = None

    RWAPIFUNCTION(RWSTRING("RpSkinAtomicGetHAnimHierarchy"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != atomic)

    atomicData = RPSKINATOMICGETCONSTDATA(atomic)
    RWASSERT(None != atomicData)

    RWRETURN(atomicData.hierarchy)

#
# \ingroup rpskin
# \ref RpSkinGeometryGetSkin returns the \ref RpSkin attached to
# the \ref RpGeometry.
#
# \param geometry A pointer to the geometry to query the skin.
#
# \return A pointer to the attached skin, or NULL otherwise.
#
# \see RpSkinGeometrySetSkin
RpSkin *
def RpSkinGeometryGetSkin(geometry):
    skin: "RpSkin" = None

    RWAPIFUNCTION(RWSTRING("RpSkinGeometryGetSkin"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != geometry)

    # Grab the skin.
    skin = *RPSKINGEOMETRYGETDATA(geometry)

    RWRETURN(skin)

#
# \ingroup rpskin
# \ref RpSkinGeometrySetSkin attaches the \ref RpSkin to the
# \ref RpGeometry. This extends the geometry to contain the
# skinning data.  Attaching the skin to the geometry isn't
# sufficient to render the geometry as a skinned geometry.
# The \ref RpAtomic that the geometry is attached to must also
# have a \ref RpHAnimHierarchy attached to it with
# \ref RpSkinAtomicSetHAnimHierarchy. Then the atomic should have
# it's rendering pipeline overloaded with a custom skinning
# pipeline. The custom skinning can be automatically attached
# with \ref RpSkinAtomicSetType.
#
# \note The skin can also be attached to a \ref RpPatchMesh with
# \ref RpPatchMeshSetSkin. The patch mesh should be attached
# to an atomic and then have the rendering pipeline overload
# with \ref RpPatchAtomicSetType selecting a patch skinning
# rendering pipeline.
#
# \param geometry A pointer to the geometry to attach the skin.
# \param skin     A pointer to the skin to attach.
#
# \return A pointer to the geometry, or NULL otherwise.
#
# \see RpSkinGeometryGetSkin
RpGeometry *
def RpSkinGeometrySetSkin(geometry, skin):
    oldSkin: "RpSkin" = None

    RWAPIFUNCTION(RWSTRING("RpSkinGeometrySetSkin"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != geometry)

    oldSkin = *RPSKINGEOMETRYGETDATA(geometry)
    if skin != oldSkin:
        # Skins are different hence we need to change something.
        if None != oldSkin:
            # Give the platform a chance to tidy up.
            _rpSkinDeinitialize(geometry)

        # Set the new skin.
        *RPSKINGEOMETRYGETDATA(geometry) = skin

        # Setup the new skin.
        if None != skin:
            # Give the platforms a chance to create the skin.
            if not _rpSkinInitialize(geometry):
                RWRETURN(None)

    RWRETURN(geometry)

#
# \ingroup rpskin
# \ref RpSkinCreate creates an \ref RpSkin which defines the
# skinning data for a \ref RpGeometry. The skin can then be
# attached to the geometry with \ref RpSkinGeometrySetSkin.
#
# A skin maps a geometry's vertices to a set of bones that can
# be animated. The bones are defined by an \ref RpHAnimHierarchy,
# and the animations are normally defined by an
# \ref RtAnimAnimation.
#
# The skin mapping can assign up to four "weights" per vertex
# to allow subtle blending between bones.
#
# Skins use the \ref RwMatrix structures of the
# \ref RpHAnimHierarchy to define the initial bone transformations.
#
# \param numVertices      The number of vertices in the skin. This
# be equal to the number of vertices in the
# geometry.
#
# \param numBones         The number of bones in the skin (the
# maximum number is platform specific).
# This is used to define the array of
# inverse bones matrices.
#
# \param vertexWeights    An array of weights, one per vertex. Each
# bone weight should be in the range 0.0f to
# 1.0f. The total weight for a vertex should
# always sum to 1.0f.
# Process of the weights will stop when the
# weight of a bone is 0.0f. The vertex indices
# must reflect any reordering of the weights.
#
# \param vertexIndices    A pointer to an array of bone indices, one
# per vertex. The 4 8-bit indices are packed
# into each \ref RwUInt32 value, with the least
# significant mapping to w0 in the vertex
# weight array.
#
# \param inverseMatrices  A pointer to an array of \ref RwMatrix's,
# one per bone. The matrices are often known
# as inverse bone matrices, and define the
# transformation from object-space (or
# skin-space) to bone-space for that bone.
#
# The inverse bone matrices are used to transform the vertices from their
# object-space into their bone-space. The key-frame based animation for
# the bone in the hierarchy then transforms the vertex position back into
# object-space in it's animated pose. The model is then rendered.
#
# \note A skin should be generated in exactly the same way for a
# \ref RpPatchMesh. The number of vertices is replaced by
# the number of control points. Instead of attaching the skin
# to a geometry the skin is attached to the patch mesh with
# \ref RpPatchMeshSetSkin.
#
# \return Returns a pointer to the skin that is generated if
# successful, or NULL if there is an error.
#
# \see RpSkinDestroy
RpSkin *
def RpSkinCreate(numVertices, numBones, vertexWeights, vertexIndices, inverseMatrices):
    skin: "RpSkin" = None

    RWAPIFUNCTION(RWSTRING("RpSkinCreate"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(0 < numVertices)
    RWASSERT(None != vertexWeights)
    RWASSERT(None != vertexIndices)
    RWASSERT(None != inverseMatrices)
    RWASSERT(0 < numBones)

    # Create a new skin.
    skin = SkinCreate(numVertices, numBones, 0, 0, vertexWeights, vertexIndices, inverseMatrices)
    if not skin:
        RWRETURN(None)

    RWRETURN(skin)

#
# \ingroup rpskin
# \ref RpSkinDestroy destroys the \ref RpSkin releasing all it's
# allocated memory. Destroying a \ref RpGeometry which has a
# skin attached, will automatically destroy the skin. Any
# \ref RpHAnimHierarchy used to animate the skin is unaffected.
#
# \param skin Pointer to the skin to destroy.
#
# \return NULL if the skin was successfully destroyed.
#
# \see RpSkinCreate
RpSkin *
def RpSkinDestroy(skin):
    RWAPIFUNCTION(RWSTRING("RpSkinDestroy"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != skin)

    # Destroy the skin extension data.
    if skin.unaligned:
        RwFree(skin.unaligned)

    # Destroy skin split data
    _rpSkinSplitDataDestroy(skin)

    # Free the skin.
    RwFreeListFree(_rpSkinGlobals.freeList, skin)
    skin = None

    RWRETURN(skin)

#
# \ingroup rpskin
# \ref RpSkinGetNumBones returns the number of bones in the
# \ref RpSkin.
#
# \param skin Pointer to skin to query.
#
# \return Number of bones.
#
# \see RpSkinGetVertexBoneWeights
# \see RpSkinGetVertexBoneIndices
# \see RpSkinGetSkinToBoneMatrices
RwUInt32
def RpSkinGetNumBones(skin):
    RWAPIFUNCTION(RWSTRING("RpSkinGetNumBones"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != skin)

    RWRETURN(skin.boneData.numBones)

#
# \ingroup rpskin
# \ref RpSkinGetVertexBoneWeights returns read-only access to the
# \ref RpSkin's per-vertex array of bone weights.
#
# \param skin Pointer to skin to query.
#
# \return Read-only per-vertex array of bone weights.
#
# \see RpSkinGetNumBones
# \see RpSkinGetVertexBoneIndices
# \see RpSkinGetSkinToBoneMatrices
const RwMatrixWeights *
def RpSkinGetVertexBoneWeights(skin):
    RWAPIFUNCTION(RWSTRING("RpSkinGetVertexBoneWeights"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != skin)

    RWRETURN(skin.vertexMaps.matrixWeights)

#
# \ingroup rpskin
# \ref RpSkinGetVertexBoneIndices returns read-only access to the
# \ref RpSkin's per-vertex array of bone indices.
#
# \param skin Pointer to skin to query.
#
# \return Read-only per-vertex array of bone indices.
#
# \see RpSkinGetNumBones
# \see RpSkinGetVertexBoneWeights
# \see RpSkinGetSkinToBoneMatrices
const RwUInt32 *
def RpSkinGetVertexBoneIndices(skin):
    RWAPIFUNCTION(RWSTRING("RpSkinGetVertexBoneIndices"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != skin)

    RWRETURN(skin.vertexMaps.matrixIndices)

#
# \ingroup rpskin
# \ref RpSkinGetSkinToBoneMatrices returns read-only access to
# the \ref RpSkin's per-bone array of skin to bone space
# transform matrices.
#
# \param skin Pointer to skin to query.
#
# \return Read-only per-bone array of skin to bone space
# transform matrices.
#
# \see RpSkinGetNumBones
# \see RpSkinGetVertexBoneWeights
# \see RpSkinGetVertexBoneIndices
const RwMatrix *
def RpSkinGetSkinToBoneMatrices(skin):
    RWAPIFUNCTION(RWSTRING("RpSkinGetSkinToBoneMatrices"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != skin)

    RWRETURN(skin.boneData.invBoneToSkinMat)

#
# \ingroup rpskin
# \ref RpSkinIsSplit allows the application to query if the skin has been 'split'
# to support large bone count models.
#
# \param skin Pointer to the skin to query.
#
# \return TRUE if the skin has been split, FALSE otherwise.
#
# \see RpSkinGetNumBones
# \see RtSkinSplitAtomicSplitGeometry
RwBool
def RpSkinIsSplit(skin):
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpSkinIsSplit"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != skin)

    result = (skin.skinSplitData.numMeshes > 0) ? True : False

    RWRETURN(result)


#
# \ingroup rpskin
# \ref RpSkinAtomicSetType
# Set up the skinned \ref RpAtomic with the correct rendering
# pipeline.
#
# The skin plugin must be attached before using this function.
#
# \param atomic Pointer to the atomic.
# \param type   Atomic rendering type.
#
# \return A pointer to the \ref RpAtomic if successful, or NULL
# otherwise.
#
# \see RpSkinAtomicGetType
RpAtomic *
def RpSkinAtomicSetType(atomic, type):
    RWAPIFUNCTION(RWSTRING("RpSkinAtomicSetType"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != atomic)

    atomic = SkinAtomicAttachBestPipeForAttachedPlugins(atomic, type)
    RWASSERT(None != atomic)

    RWRETURN(atomic)

#
# \ingroup rpskin
# \ref RpSkinAtomicGetType
# Returns the \ref RpSkinType of the rendering pipeline attached to
# the atomic.
#
# The skin plugin must be attached before using this function.
#
# \param atomic Pointer to the atomic.
#
# \return The \ref RpSkinType of the pipeline attached to the atomic,
# or \ref rpNASKINTYPE otherwise.
#
# \see RpSkinAtomicSetType
RpSkinType
def RpSkinAtomicGetType(atomic):
    pipeline: "RxPipeline" = None
    type: "RpSkinType" = None

    RWAPIFUNCTION(RWSTRING("RpSkinAtomicGetType"))
    RWASSERT(0 < _rpSkinGlobals.module.numInstances)
    RWASSERT(None != atomic)

    RpAtomicGetPipeline(atomic, pipeline)
    RWASSERT(None != pipeline)

    type = (pipeline.pluginId == rwID_SKINPLUGIN)
    ? (pipeline.pluginData)
    super().__init__()  # was a C++ initializer list: rpNASKINTYPE

    RWRETURN(type)
