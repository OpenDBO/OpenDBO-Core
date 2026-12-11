# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopengl.c` (311 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopengl.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchatomic import *  # noqa: F403 (it is fine)
from patchgeom import *  # noqa: F403 (it is fine)

from patchopengl import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================

# =====================================================================
# Global variables
# =====================================================================
PatchGlobals _rpPatchGlobals =
    0, /* RwInt32 engineOffset */
    0, /* RwInt32 atomicOffset */
    0, /* RwInt32 geometryOffset */
    None, /* RwFreeList *atomicFreeList */
    None, /* RwFreeList *geometryFreeList */
    { /* PatchPlatform platform */
        None, /* RxPipeline * pipeline generic */
        None, /* RxPipeline * pipeline matfx */
        None, /* RxPipeline * pipeline skin */
        None, /* RxPipeline * pipeline skinmatfx */

openglPatchSkinInterleavedArrays = None


# =====================================================================
# Static function prototypes
# =====================================================================


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpPatchPipelinesDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpPatchPipelinesDestroy( void )
    openglPipe: "RpPatchOpenGLPipeline" = None


    RWFUNCTION( RWSTRING( "_rpPatchPipelinesDestroy" ) )

    while True:  # was: for(openglPipe = rpPATCHOPENGLPIPELINEGENERIC; openglPipe < rpPATCHOPENGLPIPELINEMAX; openglPipe += (RpPatchOpenGLPipeline)(1))  TODO(snake): figure out what this loop does
        if None != _rpPatchOpenGLPipeline(openglPipe):
            RxPipelineDestroy( _rpPatchOpenGLPipeline(openglPipe) )
            _rpPatchOpenGLPipeline(openglPipe) = None
        RWASSERT( None == _rpPatchOpenGLPipeline(openglPipe) )

    if None != openglPatchSkinInterleavedArrays:
        RwFree( openglPatchSkinInterleavedArrays )
        openglPatchSkinInterleavedArrays = None

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpPatchOpenGLAtomicRenderCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpAtomic*
_rpPatchOpenGLAtomicRenderCB( RpAtomic *atomic )
    geom: "RpGeometry" = None

    atomicData: "PatchAtomicData" = None

    patchGeom: "RpGeometry" = None


    RWFUNCTION( RWSTRING( "_rpPatchOpenGLAtomicRenderCB" ) )

    RWASSERT( None != atomic )

    geom = RpAtomicGetGeometry(atomic)
    RWASSERT( None != geom )

    RWASSERT( 1 == RpGeometryGetNumMorphTargets(geom) )

    atomicData = PATCHATOMICGETDATA(atomic)
    RWASSERT( None != atomicData )

    if None == geom.repEntry:
        patchGeom = _rpPatchToGeometry( atomic, None )
    else:
        patchMesh: "PatchMesh" = None

        numQuadPatches: "RwUInt32" = None

        numTriPatches: "RwUInt32" = None

        patchLOD: "RwInt32" = None

        numVerts: "RwUInt32" = None


        RwResourcesUseResEntry( geom.repEntry )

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

        # we need to check that we don't need to recreate the patch
        if (geom.mesh.serialNum != patchGeom.mesh.serialNum) or (0 != geom.lockedSinceLastInst) or (numVerts != _rpPatchOpenGLGetNumVerticesFromResEntry( patchGeom.repEntry )):
            # might be better to orphan the ResEntry here
            RwResourcesFreeResEntry( geom.repEntry )
            geom.lockedSinceLastInst = 0
            patchGeom = _rpPatchToGeometry( atomic, None )

    if None == patchGeom:
        RWRETURN( None )

    # swap geometries over
    atomic.geometry = patchGeom

    # render
    atomicData.openglLocals.renderCallback(atomic)

    # swap back
    atomic.geometry = geom

    RWRETURN( atomic )


# ---------------------------------------------------------------------
# Function: _rpPatchOpenGLCreateGenericPipe
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpPatchOpenGLCreateGenericPipe( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpPatchOpenGLCreateGenericPipe" ) )

    pipe = RxPipelineCreate()
    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_PATCHPLUGIN
        pipe.pluginData = rpPATCHTYPEGENERIC

        lockedPipe = RxPipelineLock( pipe )

        if None != lockedPipe:
            lockedPipe = RxLockedPipeAddFragment( lockedPipe, None, RxNodeDefinitionGetOpenGLAtomicAllInOne(), None )

            lockedPipe = RxLockedPipeUnlock(lockedPipe)

            RWASSERT( pipe == lockedPipe )

            if None != lockedPipe:
                _rpPatchOpenGLPipeline(rpPATCHOPENGLPIPELINEGENERIC) = pipe

                RWRETURN( pipe )

        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: _rpPatchOpenGLGetNumVerticesFromResEntry
#
# Purpose : This is buggy!
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwUInt32
_rpPatchOpenGLGetNumVerticesFromResEntry( const RwResEntry *resEntry )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwInt32" = None

    numVerts: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rpPatchOpenGLGetNumVerticesFromResEntry" ) )

    RWASSERT( None != resEntry )

    # get the instanced data
    resEntryHeader = (resEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)

    # get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    numVerts = 0
    while numMeshes -= 1:
        numVerts += instanceData.numVertices

        instanceData += 1

    RWRETURN( numVerts )



# =====================================================================
# Static function definitions
# =====================================================================
