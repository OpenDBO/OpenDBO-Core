# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/opengl/patchopenglskinrender.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/opengl/patchopenglskinrender.c` (389 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglskinrender.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchatomic import *  # noqa: F403 (it is fine)
from patchgeom import *  # noqa: F403 (it is fine)

from patchopenglskinrender import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================
static RpAtomic*
openglPatchSkinAtomicBlend( RpAtomic *atomic, void *vertices, void *normals )

openglPatchSkinInterleavedArraySize = 0


# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpPatchOpenGLSkinAtomicRenderCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpAtomic*
_rpPatchOpenGLSkinAtomicRenderCB( RpAtomic *atomic )
    geom: "RpGeometry" = None

    patchGeom: "RpGeometry" = None

    atomicData: "PatchAtomicData" = None


    RWFUNCTION( RWSTRING( "_rpPatchOpenGLSkinAtomicRenderCB" ) )

    RWASSERT( None != atomic )

    geom = RpAtomicGetGeometry(atomic)
    RWASSERT( None != geom )

    RWASSERT( 1 == RpGeometryGetNumMorphTargets(geom) )

    atomicData = PATCHATOMICGETDATA(atomic)
    RWASSERT( None != atomicData )

    if None == geom.repEntry:
        patchGeom = _rpPatchToGeometry( atomic, openglPatchSkinAtomicBlend )
    else:
        geometry: "RpGeometry" = None

        skin: "RpSkin" = None

        hierarchy: "RpHAnimHierarchy" = None

        earlyOut: "RwBool" = None


        RwResourcesUseResEntry( geom.repEntry )

        # can we early out if there's no skin or hierarchy?
        earlyOut = False

        geometry = RpAtomicGetGeometry( atomic )
        RWASSERT( None != geometry )

        skin = RpSkinGeometryGetSkin( geometry )
        hierarchy = RpSkinAtomicGetHAnimHierarchy( atomic )
        if (None == skin) or (None == hierarchy):
            earlyOut = True

        if False != earlyOut:
            patchMesh: "PatchMesh" = None

            numQuadPatches: "RwUInt32" = None

            numTriPatches: "RwUInt32" = None

            patchLOD: "RwInt32" = None

            numVerts: "RwUInt32" = None


            patchGeom = *(geom.repEntry + 1)

            # get the patch mesh info
            patchMesh = atomicData.patchMesh
            RWASSERT(None != patchMesh)

            numQuadPatches = _rpPatchMeshGetNumQuadPatches(patchMesh)
            numTriPatches = _rpPatchMeshGetNumTriPatches(patchMesh)

            # query for the LOD
            patchLOD = (atomicData.lod.callback)(atomic, atomicData.lod.userData)

            # total number of verts
            numVerts = (numQuadPatches * PATCHQUADNUMVERT(patchLOD + 1)) +
            (numTriPatches * PATCHTRINUMVERT(patchLOD + 1))

            if (geom.mesh.serialNum != patchGeom.mesh.serialNum) or (0 != geom.lockedSinceLastInst) or (numVerts != _rpPatchOpenGLGetNumVerticesFromResEntry( patchGeom.repEntry )):
                # LOD or something has changed, force a reinstance
                earlyOut = False

        if False == earlyOut:
            # might be better to orphan the ResEntry here
            RwResourcesFreeResEntry( geom.repEntry )
            geom.lockedSinceLastInst = 0
            patchGeom = _rpPatchToGeometry( atomic, openglPatchSkinAtomicBlend )

    if None == patchGeom:
        RWRETURN( None )

    # swap geometries over
    atomic.geometry = patchGeom

    # render
    atomicData.openglLocals.renderCallback(atomic)

    # swap back
    atomic.geometry = geom

    RWRETURN( atomic )



# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglPatchSkinAtomicBlend
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RpAtomic*
openglPatchSkinAtomicBlend( RpAtomic *atomic, void *vertices, void *normals )
    geometry: "RpGeometry" = None

    originalVertices: "RwV3d" = None

    originalNormals: "RwV3d" = None

    geomNumVerts: "RwUInt32" = None

    skin: "RpSkin" = None

    hierarchy: "RpHAnimHierarchy" = None

    matrixArray: "RwMatrix" = None

    geomFlags: "RpGeometryFlag" = None

    vertexStride: "RwUInt32" = None

    interleavedArraySize: "RwUInt32" = None

    interleavedVertices: "RwUInt8" = None

    interleavedNormals: "RwUInt8" = None

    i: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglPatchSkinAtomicBlend" ) )

    RWASSERT( None != atomic )
    RWASSERT( None != vertices )

    geometry = RpAtomicGetGeometry( atomic )
    RWASSERT( None != geometry )

    originalVertices = geometry.morphTarget[0].verts
    originalNormals = geometry.morphTarget[0].normals
    if None == normals:
        RWASSERT( None == originalNormals )

    geomNumVerts = RpGeometryGetNumVertices( geometry )

    skin = RpSkinGeometryGetSkin( geometry )
    hierarchy = RpSkinAtomicGetHAnimHierarchy( atomic )
    if (None == skin) or (None == hierarchy):
        # no skin or hierarchy, just copy the vertices/normals from the geometry
        memcpy( vertices, originalVertices, len(RwV3d) * geomNumVerts )
        if None != originalNormals:
            memcpy( normals, originalNormals, len(RwV3d) * geomNumVerts )

        RWRETURN( atomic )

    # perform matrix blending
    matrixArray = _rpSkinOpenGLPrepareAtomicMatrix( atomic, skin, hierarchy )
    RWASSERT( None != matrixArray )

    geomFlags = RpGeometryGetFlags( geometry )

    vertexStride = len(RwV3d)
    if 0 != (geomFlags & rpGEOMETRYNORMALS):
        vertexStride += len(RwV3d)
    if 0 != (geomFlags & rpGEOMETRYPRELIT):
        vertexStride += len(RwRGBA)
    vertexStride += len(RwTexCoords) * RpGeometryGetNumTexCoordSets( geometry )

    # we are given two arrays that are streams of positions and normals, but not interleaved, and
    # the skinning blending algorithms below work on interleaved arrays.
    interleavedArraySize = 2 * vertexStride * geomNumVerts
    if interleavedArraySize > openglPatchSkinInterleavedArraySize:
        if None != openglPatchSkinInterleavedArrays:
            RwFree( openglPatchSkinInterleavedArrays )

        openglPatchSkinInterleavedArrays = RwMalloc( interleavedArraySize, rwID_PATCHPLUGIN | rwMEMHINTDUR_EVENT)
        openglPatchSkinInterleavedArraySize = interleavedArraySize

    interleavedVertices = openglPatchSkinInterleavedArrays
    interleavedNormals = (interleavedVertices + len(RwV3d))

    # #if !defined( NOASM )  (preprocessor? i barely know her)

    # #if !defined( NOSSEASM )

    if False != _rwIntelSSEsupported():
        skinMaxWeights: "RwUInt32" = None


        skinMaxWeights = _rpSkinOpenGLSkinPlatformGetMaxWeights(skin)

        if skinMaxWeights > 2:
            _rpSkinIntelSSEMatrixBlend( geomNumVerts, RpSkinGetVertexBoneWeights( skin ), RpSkinGetVertexBoneIndices( skin ), matrixArray, interleavedVertices, originalVertices, interleavedNormals, originalNormals, vertexStride )
        elif skinMaxWeights > 1:
            _rpSkinIntelSSEMatrixBlend2Weights( geomNumVerts, RpSkinGetVertexBoneWeights( skin ), RpSkinGetVertexBoneIndices( skin ), matrixArray, interleavedVertices, originalVertices, interleavedNormals, originalNormals, vertexStride )
        else:
            # weight is unity
            _rpSkinIntelSSEMatrixBlend1Weight( geomNumVerts, RpSkinGetVertexBoneIndices( skin ), matrixArray, interleavedVertices, originalVertices, interleavedNormals, originalNormals, vertexStride )
    else:

        # #endif /* !defined( NOSSEASM ) */

        _rpSkinIntelx86MatrixBlend( geomNumVerts, RpSkinGetVertexBoneWeights( skin ), RpSkinGetVertexBoneIndices( skin ), matrixArray, interleavedVertices, originalVertices, interleavedNormals, originalNormals, vertexStride )

        # #if !defined( NOSSEASM )


    # #endif /* !defined( NOSSEASM ) */

    # #else /* !defined( NOASM ) */

    _rpSkinGenericMatrixBlend( geomNumVerts, RpSkinGetVertexBoneWeights( skin ), RpSkinGetVertexBoneIndices( skin ), matrixArray, interleavedVertices, originalVertices, interleavedNormals, originalNormals, vertexStride )

    # #endif /* !defined( NOASM ) */

    # now we need to copy the interleaved data into the streamed data
    for i in range(0, geomNumVerts):
        RwV3dAssign( (vertices) + i, (interleavedVertices + vertexStride * i) )
        RwV3dAssign( (normals) + i, (interleavedNormals + vertexStride * i) )

    RWRETURN( atomic )
