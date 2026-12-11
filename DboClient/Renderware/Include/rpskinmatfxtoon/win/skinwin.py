# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/win/skinwin.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/win/skinwin.c` (358 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

from rpskin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from x86matbl import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
defRenderCallback = None

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
SkinGlobals _rpSkinGlobals =
    0,
    0,
    0,
    0,
    None,
    { /* SkinGlobalPlatform platform */
    0
,
None

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

#
# - SkinMatBlendAtomicRender
#
# - Matrix blending Atomic render function - performs weighted transform of
# an atomic's vertices according to the attached RpSkin data.
#
# - If NOASM=0 then an Intel x86 assembler function is used for matrix blending.
# Otherwise...
#
# THIS IS A VERY SLOW, GENERIC "C" IMPLEMENTATION AND SHOULD BE OVERLOADED
# WITH SOMETHING FAST, SEXY AND PLATFORM-SPECIFIC.
#
# - Inputs :   RpAtomic *    A pointer to the atomic.
# - Outputs:   RwBool        TRUE on success
static RpAtomic *
def SkinMatBlendAtomicRender(atomic):
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("SkinMatBlendAtomicRender"))
    RWASSERT(None != atomic)
    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)
    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if None != skin:
        morphTarget: "RpMorphTarget" = None
        hierarchy: "RpHAnimHierarchy" = None

        vertices: "RwV3d" = None
        normals: "RwV3d" = None

        originalVertices: "RwV3d" = None
        originalNormals: "RwV3d" = None

        matrixArray = None

        i: "RwInt32" = None

        skinToBone: "RwMatrix" = None

        # Get the bone information.
        skinToBone = RpSkinGetSkinToBoneMatrices(skin)
        RWASSERT(None != skinToBone)

        # Perform matrix blending
        RpGeometryLock( geometry, rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS)

        morphTarget = RpGeometryGetMorphTarget(geometry, 0)
        RWASSERT(None != morphTarget)

        vertices = RpMorphTargetGetVertices(morphTarget)
        normals = RpMorphTargetGetVertexNormals(morphTarget)

        originalVertices = skin.platformData.vertices
        originalNormals = skin.platformData.normals

        hierarchy = RPSKINATOMICGETDATA(atomic).hierarchy

        matrixArray = _rpSkinPrepareAtomicMatrix(atomic, skin, hierarchy)

        # Vertex blending
        # #if !defined( NOASM )  (preprocessor? i barely know her)

        _rpSkinIntelx86MatrixBlend( RpGeometryGetNumVertices( geometry ), skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d) )

        # #else /* !defined( NOASM ) */

        _rpSkinGenericMatrixBlend( RpGeometryGetNumVertices( geometry ), skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d) )

        # #endif /* !defined( NOASM ) */

        RpGeometryUnlock(geometry)

        (*defRenderCallback)(atomic)

    RWRETURN(atomic)


# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpSkinPipelinesCreate
# Create the skinning pipelines.
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpSkinPipelinesCreate(RwUInt32 pipes __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rpSkinPipelinesCreate"))

    # #if !defined( NOASM ) && defined( RWDEBUG )

    _rpSkinIntelx86ConfirmConstants()

    # #endif /* !defined( NOASM ) && defined( RWDEBUG ) */

    RWRETURN(True)


#
# _rpSkinPipelinesDestroy
# Destroy the skinning pipelines.
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpSkinPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpSkinPipelinesDestroy"))

    RWRETURN(True)


#
# _rpSkinPipelinesAttach
# Attach the generic skinning pipeline to an atomic.
# Inputs :   atomic *   - Pointer to the atomic.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpSkinPipelinesAttach(RpAtomic *atomic)
    RWFUNCTION(RWSTRING("_rpSkinPipelinesAttach"))

    #
    # Obviously these don't chain, as we should probably store each atomic's
    # atomic render callback.
    if defRenderCallback == None:
        defRenderCallback = RpAtomicGetRenderCallBack(atomic)

    RpAtomicSetRenderCallBack(atomic, SkinMatBlendAtomicRender)

    RWRETURN(atomic)


#
# _rpSkinInitialize
#
# Initialise an atomic's matrix-blending skin data.
#
# Inputs :   RpGeometry * - Pointer to a skinned geometry.
# Outputs:   RpGeometry * - Pointer to the skinned geometry on success.
RpGeometry *
_rpSkinInitialize(RpGeometry *geometry)
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinInitialize"))
    RWASSERT(None != geometry)

    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if skin != None:
        morphTarget: "RpMorphTarget" = None
        numVertices: "RwUInt32" = None

        originalVertices: "RwV3d" = None
        originalNormals: "RwV3d" = None
        srcVertices: "RwV3d" = None
        srcNormals: "RwV3d" = None
        i: "RwUInt32" = None

        RpGeometryLock( geometry, rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS )

        numVertices = RpGeometryGetNumVertices(geometry)

        # Add a copy of the original vertices and normals to
        # the platform-specific skin data pointer
        morphTarget = RpGeometryGetMorphTarget(geometry, 0)
        RWASSERT(None != morphTarget)

        srcVertices = RpMorphTargetGetVertices(morphTarget)
        srcNormals = RpMorphTargetGetVertexNormals(morphTarget)

        if None != srcNormals:
            bytes: "RwUInt32" = None

            bytes = len(RwV3d) * numVertices * 2
            originalVertices = RwMalloc(bytes, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT)
            RWASSERT(None != originalVertices)

            memset(originalVertices, 0, bytes)

            originalNormals = &(originalVertices[numVertices])
        else:
            bytes: "RwUInt32" = None

            bytes = len(RwV3d) * numVertices
            originalVertices = RwMalloc(bytes, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT)
            RWASSERT(None != originalVertices)

            memset(originalVertices, 0, bytes)

            originalNormals = None

        skin.platformData.vertices = originalVertices
        skin.platformData.normals = originalNormals

        for i in range(0, numVertices):
            originalVertices[i] = srcVertices[i]

        if None != originalNormals:
            for i in range(0, numVertices):
                originalNormals[i] = srcNormals[i]

        RpGeometryUnlock(geometry)

    RWRETURN(geometry)


#
# _rpSkinDeinitialize
# Platform specific deinitialize function for skinned geometry's.
# Inputs :  *geometry    - Pointer to the skinned geometry.
# Outputs:  RpGeometry * - The geometry which has been deinitialized.
RpGeometry *
_rpSkinDeinitialize(RpGeometry *geometry)
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinDeinitialize"))
    RWASSERT(None != geometry)

    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if None != skin:
        if None != skin.platformData.vertices:
            RwFree(skin.platformData.vertices)

        skin.platformData.vertices = None
        skin.platformData.normals = None

    RWRETURN(geometry)


# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
