# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/generic/skincommon.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/generic/skincommon.c` (524 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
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

from skincommon import *  # noqa: F403 (it is fine)
from skin import *  # noqa: F403 (it is fine)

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
MATRIXPROCESSX = lambda m, o, w: None
( ( (m.right.x * o.x) + \ (m.up.x * o.y) + \ (m.at.x * o.z) + \ (m.pos.x) ) * w )

MATRIXPROCESSY = lambda m, o, w: None
( ( (m.right.y * o.x) + \ (m.up.y * o.y) + \ (m.at.y * o.z) + \ (m.pos.y) ) * w )

MATRIXPROCESSZ = lambda m, o, w: None
( ( (m.right.z * o.x) + \ (m.up.z * o.y) + \ (m.at.z * o.z) + \ (m.pos.z) ) * w )

MATRIXSKIN = lambda v, m, o, w: None
MACRO_START \
{ \
v.x = MATRIXPROCESSX( m, o, w ); \
v.y = MATRIXPROCESSY( m, o, w ); \
v.z = MATRIXPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXPLUSSKIN = lambda v, m, o, w: None
MACRO_START \
{ \
v.x += MATRIXPROCESSX( m, o, w ); \
v.y += MATRIXPROCESSY( m, o, w ); \
v.z += MATRIXPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXNORMALPROCESSX = lambda m, o, w: None
( ( (m.right.x * o.x) + \ (m.up.x * o.y) + \ (m.at.x * o.z) ) * w )

MATRIXNORMALPROCESSY = lambda m, o, w: None
( ( (m.right.y * o.x) + \ (m.up.y * o.y) + \ (m.at.y * o.z) ) * w )

MATRIXNORMALPROCESSZ = lambda m, o, w: None
( ( (m.right.z * o.x) + \ (m.up.z * o.y) + \ (m.at.z * o.z) ) * w )

MATRIXNORMALSKIN = lambda n, m, o, w: None
MACRO_START \
{ \
n.x = MATRIXNORMALPROCESSX( m, o, w ); \
n.y = MATRIXNORMALPROCESSY( m, o, w ); \
n.z = MATRIXNORMALPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXNORMALPLUSSKIN = lambda n, m, o, w: None
MACRO_START \
{ \
n.x += MATRIXNORMALPROCESSX( m, o, w ); \
n.y += MATRIXNORMALPROCESSY( m, o, w ); \
n.z += MATRIXNORMALPROCESSZ( m, o, w ); \
\
MACRO_STOP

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
# - SkinMatBlendAtomicRender
#
# - Matrix blending Atomic render function - performs weighted transform of
# an atomic's vertices according to the attached RpSkin data.
#
# THIS IS A VERY SLOW, GENERIC "C" IMPLEMENTATION AND SHOULD BE OVERLOADED
# WITH SOMETHING FAST, SEXY AND PLATFORM-SPECIFIC.
#
# - Inputs :   RpAtomic *    A pointer to the atomic.
# - Outputs:   RwBool        TRUE on success
RpAtomic *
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

        if None != hierarchy:
            matrixArray = _rpSkinGlobals.matrixCache.aligned

            if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:
                frame: "RwFrame" = None
                ltm: "RwMatrix" = None

                inverseAtomicLTM: "RwMatrix" = None
                temmatrix: "RwMatrix" = None
                i: "RwInt32" = None

                frame = RpAtomicGetFrame(atomic)
                RWASSERT(None != frame)
                ltm = RwFrameGetLTM(frame)
                RWASSERT(None != ltm)

                RwMatrixInvert(inverseAtomicLTM, ltm)

                for i in range(0, hierarchy.numNodes):
                    node: "RwFrame" = None
                    ltm: "RwMatrix" = None

                    node = hierarchy.pNodeInfo[i].pFrame
                    RWASSERT(None != node)
                    ltm = RwFrameGetLTM(node)
                    RWASSERT(None != ltm)

                    RwMatrixMultiply( temmatrix, skinToBone[i], ltm )
                    RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )
            elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
                for i in range(0, hierarchy.numNodes):
                    RwMatrixMultiply( matrixArray[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
            else:
                inverseAtomicLTM: "RwMatrix" = None
                temmatrix: "RwMatrix" = None

                RwMatrixInvert(inverseAtomicLTM, RwFrameGetLTM(RpAtomicGetFrame (atomic)))

                for i in range(0, hierarchy.numNodes):
                    RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )
                    RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )

        for i in range(0, RpGeometryGetNumVertices(geometry)):
            matrix: "RwMatrix" = None
            matrixIndices: "RwUInt32" = None
            matrixWeights: "RwMatrixWeights" = None

            matrixIndices = skin.vertexMaps.matrixIndices[i]
            matrixWeights = skin.vertexMaps.matrixWeights[i]

            # Hideously slow matrix operations follow...
            if matrixWeights.w0 > (RwReal) 0.0:
                matrix = matrixArray[matrixIndices & 0xFF]

                MATRIXSKIN( vertices[i], matrix, originalVertices[i], matrixWeights.w0 )

                if None != normals:
                    MATRIXNORMALSKIN( normals[i], matrix, originalNormals[i], matrixWeights.w0 )
            else:
                continue

            if matrixWeights.w1 > (RwReal) 0.0:
                matrix = matrixArray[(matrixIndices >> 8) & 0xFF]

                MATRIXPLUSSKIN( vertices[i], matrix, originalVertices[i], matrixWeights.w1 )

                if None != normals:
                    MATRIXNORMALPLUSSKIN( normals[i], matrix, originalNormals[i], matrixWeights.w1 )
            else:
                continue

            if matrixWeights.w2 > (RwReal) 0.0:
                matrix = matrixArray[(matrixIndices >> 16) & 0xFF]

                MATRIXPLUSSKIN( vertices[i], matrix, originalVertices[i], matrixWeights.w2 )

                if None != normals:
                    MATRIXNORMALPLUSSKIN( normals[i], matrix, originalNormals[i], matrixWeights.w2 )
            else:
                continue

            if matrixWeights.w3 > (RwReal) 0.0:
                matrix = matrixArray[(matrixIndices >> 24) & 0xFF]

                MATRIXPLUSSKIN( vertices[i], matrix, originalVertices[i], matrixWeights.w3 )

                if None != normals:
                    MATRIXNORMALPLUSSKIN( normals[i], matrix, originalNormals[i], matrixWeights.w3 )
            else:
                continue

        RpGeometryUnlock(geometry)

        (*defRenderCallback)(atomic)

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
# --- Plugin Native Serialization Functions ---------------------------------*
# ===========================================================================

#
# _rpSkinGeometryNativeSize
RwInt32
_rpSkinGeometryNativeSize(const RpGeometry *geometry)
    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeSize"))
    RWASSERT(geometry)

    RWRETURN(0)

#
# _rpSkinGeometryNativeWrite
RwStream *
_rpSkinGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry)
    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeWrite"))
    RWASSERT(stream)
    RWASSERT(geometry)

    RWRETURN(stream)

#
# _rpSkinGeometryNativeRead
RwStream *
_rpSkinGeometryNativeRead(RwStream *stream, RpGeometry *geometry)
    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeRead"))
    RWASSERT(stream)
    RWASSERT(geometry)

    RWRETURN(stream)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
