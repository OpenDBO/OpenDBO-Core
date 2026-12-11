# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/opengl/skinopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/opengl/skinopengl.c` (1128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  skinopengl.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
import string.h_.__for_memcpy__.  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from skinopengl import *  # noqa: F403 (it is fine)
from skin import *  # noqa: F403 (it is fine)

# #if defined( _WIN32 )  (preprocessor? i barely know her)
from x86matbl import *  # noqa: F403 (it is fine)

# #if !defined( NOSSEASM )
from ssematbl import *  # noqa: F403 (it is fine)
# #endif /* !defined( NOSSEASM ) */

# #elif defined( MACOS )
from macmatbl import *  # noqa: F403 (it is fine)
# #endif /* (defined( _WIN32) || defined( MACOS )) */


# =====================================================================
# Defines
# =====================================================================
FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================
rpSkinOpenGLUnity = 1.0

rpSkinOpenGLZero = 0.0

openglDefaultReinstanceCB = None


# =====================================================================
# Global variables
# =====================================================================
SkinGlobals _rpSkinGlobals =
    0,
    0,
    0,
    0,
    None,
        { /* SkinGlobalPlatform OpenGL platform */
        None, /* rpSKINOPENGLPIPELINEGENERIC */
        None, /* rpSKINOPENGLPIPELINEMATFX */
        None, /* rpSKINOPENGLPIPELINETOON */
        None /* rpSKINOPENGLPIPELINETOONMATFX */
    ,
    None, /* Last hierarchy used */
    0, /* Last render frame */
    None /* Last frame */
,
None


# =====================================================================
# Static function prototypes
# =====================================================================
RwBool: "static" = None
openglSkinAllInOneAtomicInstanceCB( void *object, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA, const RwBool reinstance )

RwBool: "static" = None
openglSkinAllInOneAtomicReinstanceCB( void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpSkinPipelinesDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpSkinPipelinesDestroy( void )
    pipeline: "RpSkinOpenGLPipeline" = None


    RWFUNCTION( RWSTRING( "_rpSkinPipelinesDestroy" ) )

    while True:  # was: for(pipeline = rpSKINOPENGLPIPELINEGENERIC; pipeline < rpSKINOPENGLPIPELINEMAX; pipeline += (RpSkinOpenGLPipeline)(1))  TODO(snake): figure out what this loop does
        if None != _rpSkinOpenGLPipeline( pipeline ):
            RxPipelineDestroy( _rpSkinOpenGLPipeline( pipeline ) )
            _rpSkinOpenGLPipeline( pipeline ) = None

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpSkinInitialize
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpGeometry *
_rpSkinInitialize( RpGeometry *geometry )
    skin: "RpSkin" = None


    RWFUNCTION( RWSTRING( "_rpSkinInitialize" ) )

    RWASSERT( None != geometry )

    skin = *RPSKINGEOMETRYGETDATA( geometry )
    if None != skin:
        matrixWeights: "RwMatrixWeights" = None

        matrixIndexMap: "RwUInt32" = None

        idx: "RwInt32" = None


        matrixWeights = skin.vertexMaps.matrixWeights

        matrixIndexMap = skin.vertexMaps.matrixIndices

        skin.platformData.maxWeights = 1

        for idx in range(0, RpGeometryGetNumVertices( geometry )):
            RWASSERT( FLOATASINT(matrixWeights.w0) > FLOATASINT(rpSkinOpenGLZero) )

            if FLOATASINT(matrixWeights.w0) < FLOATASINT(rpSkinOpenGLUnity):
                bCheck: "RwBool" = None


                # Sort indices and weights
                # #if defined(rwBIGENDIAN)
                # order of the indices is reversed
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    bCheck = False

                    if FLOATASINT(matrixWeights.w0) < FLOATASINT(matrixWeights.w1):
                        indices = (matrixIndexMap + idx)

                        temp = indices[3]
                        tempf = matrixWeights.w0

                        indices[3] = indices[2]
                        indices[2] = temp

                        matrixWeights.w0 = matrixWeights.w1
                        matrixWeights.w1 = tempf

                        bCheck = True

                    if FLOATASINT(matrixWeights.w1) < FLOATASINT(matrixWeights.w2):
                        indices = (matrixIndexMap + idx)

                        temp = indices[2]
                        tempf = matrixWeights.w1

                        indices[2] = indices[1]
                        indices[1] = temp

                        matrixWeights.w1 = matrixWeights.w2
                        matrixWeights.w2 = tempf

                        bCheck = True

                    if FLOATASINT(matrixWeights.w2) < FLOATASINT(matrixWeights.w3):
                        indices = (matrixIndexMap + idx)

                        temp = indices[1]
                        tempf = matrixWeights.w2

                        indices[1] = indices[0]
                        indices[0] = temp

                        matrixWeights.w2 = matrixWeights.w3
                        matrixWeights.w3 = tempf

                        bCheck = True
                while False != bCheck:
                    # #else /* defined(rwBIGENDIAN) */
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        bCheck = False

                        if FLOATASINT(matrixWeights.w0) < FLOATASINT(matrixWeights.w1):
                            indices = (matrixIndexMap + idx)

                            temp = indices[0]
                            tempf = matrixWeights.w0

                            indices[0] = indices[1]
                            indices[1] = temp

                            matrixWeights.w0 = matrixWeights.w1
                            matrixWeights.w1 = tempf

                            bCheck = True

                        if FLOATASINT(matrixWeights.w1) < FLOATASINT(matrixWeights.w2):
                            indices = (matrixIndexMap + idx)

                            temp = indices[1]
                            tempf = matrixWeights.w1

                            indices[1] = indices[2]
                            indices[2] = temp

                            matrixWeights.w1 = matrixWeights.w2
                            matrixWeights.w2 = tempf

                            bCheck = True

                        if FLOATASINT(matrixWeights.w2) < FLOATASINT(matrixWeights.w3):
                            indices = (matrixIndexMap + idx)

                            temp = indices[2]
                            tempf = matrixWeights.w2

                            indices[2] = indices[3]
                            indices[3] = temp

                            matrixWeights.w2 = matrixWeights.w3
                            matrixWeights.w3 = tempf

                            bCheck = True
                while False != bCheck:
                    # #endif /* defined(rwBIGENDIAN) */

                    # Check maximun number of weights
                    if FLOATASINT(matrixWeights.w3) > FLOATASINT(rpSkinOpenGLZero):
                        skin.platformData.maxWeights = 4
                else:
                    if FLOATASINT(matrixWeights.w2) > FLOATASINT(rpSkinOpenGLZero):
                        if skin.platformData.maxWeights < 3:
                            skin.platformData.maxWeights = 3
                    else:
                        if skin.platformData.maxWeights < 2:
                            skin.platformData.maxWeights = 2

            matrixWeights += 1

        # #if defined(RWDEBUG)
        match skin.platformData.maxWeights:
            case 1:
                RWMESSAGE( (RWSTRING("Only ONE weight has been detected in this geometry")) )
            break

            case 2:
                RWMESSAGE( (RWSTRING("If available, a 2-weight skinning algorithm will be used for this geometry")) )
            break

            case 3:
                RWMESSAGE( (RWSTRING("If available, a 3-weight skinning algorithm will be used for this geometry")) )
            break

            case 4:
                RWMESSAGE( (RWSTRING("Using the default 4-weight skinner for this geometry")) )
            break

            case _:
                RWASSERT( ( 1 >= skin.platformData.maxWeights ) and ( 4 <= skin.platformData.maxWeights ) )
        # #endif /* defined(RWDEBUG) */

    RWRETURN( geometry )


# ---------------------------------------------------------------------
# Function: _rpSkinDeinitialize
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpGeometry *
_rpSkinDeinitialize( RpGeometry *geometry )
    RWFUNCTION( RWSTRING( "_rpSkinDeinitialize" ) )

    RWASSERT( None != geometry )

    RWRETURN( geometry )



# ---------------------------------------------------------------------
# Function: _rpSkinGeometryNativeSize
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwInt32
_rpSkinGeometryNativeSize( const RpGeometry *geometry __RWUNUSEDRELEASE__ )
    # #if 0
    size: "RwInt32" = None

    skin: "RpSkin" = None
    # #endif /* 0 */

    RWFUNCTION( RWSTRING( "_rpSkinGeometryNativeSize" ) )

    RWASSERT( None != geometry )

    # #if 0
    # Chunk header for version number + platform specific ID
    size = rwCHUNKHEADERSIZE + len(RwPlatformID)

    # Num bones.
    size += len(RwUInt32)

    # ...

    RWRETURN(size)
    # #endif /* 0 */

    RWRETURN( 0 )


# ---------------------------------------------------------------------
# Function: _rpSkinGeometryNativeWrite
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwStream *
_rpSkinGeometryNativeWrite( RwStream *stream, const RpGeometry *geometry )
    id = rwID_PCOGL

    size: "RwInt32" = None

    skin: "RpSkin" = None


    RWFUNCTION( RWSTRING( "_rpSkinGeometryNativeWrite" ) )

    RWASSERT( None != stream )
    RWASSERT( None != geometry )

    # get size of data to write
    size = _rpSkinGeometryNativeSize(geometry) - rwCHUNKHEADERSIZE

    # write a chunk header so we get a VERSION NUMBER
    if None == RwStreamWriteChunkHeader(stream, rwID_STRUCT, size):
        RWRETURN( None )

    # write a platform unique identifier
    if None == RwStreamWriteInt32(stream, (void *)&id, len(RwPlatformID)):
        RWRETURN( None )

    skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

    # write the number of bones
    if None == RwStreamWriteInt32( stream, (const RwInt32 *)&(skin.boneData.numBones), len(RwUInt32)):
        RWRETURN( None )

    RWRETURN( stream )


# ---------------------------------------------------------------------
# Function: _rpSkinGeometryNativeRead
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwStream *
_rpSkinGeometryNativeRead( RwStream *stream, RpGeometry *geometry )
    version: "RwUInt32" = None

    size: "RwUInt32" = None

    id: "RwPlatformID" = None

    skin: "RpSkin" = None


    RWFUNCTION( RWSTRING( "_rpSkinGeometryNativeRead" ) )

    RWASSERT( None != stream )
    RWASSERT( None != geometry )

    if False == RwStreamFindChunk(stream, rwID_STRUCT, (RwUInt32 *)&size, version):
        RWRETURN( None )

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR( (E_RW_BADVERSION) )
        RWRETURN( None )

    # read the platform unique identifier
    if None == RwStreamReadInt32(stream, (void *)&id, len(RwPlatformID)):
        RWRETURN( None )

    # check this data is valid for this platform
    if rwID_PCOGL != id:
        RWASSERT( rwID_PCOGL == id )
        RWRETURN( None )

    # create a new skin
    skin = RwFreeListAlloc( _rpSkinGlobals.freeList, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT )
    RWASSERT( None != skin )

    # clean the skin
    memset( skin, 0, len(RpSkin) )

    # read the number of bones
    if None == RwStreamReadInt32( stream, (void *)&skin.boneData.numBones, len(RwUInt32)):
        RWRETURN( None )

    RpSkinGeometrySetSkin( geometry, skin )

    RWRETURN( stream )


# ---------------------------------------------------------------------
# Function: _rpSkinOpenGLPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpSkinOpenGLPipelineCreate( const RpSkinType type, RxOpenGLAllInOneRenderCallBack renderCB )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpSkinOpenGLPipelineCreate" ) )

    pipe = RxPipelineCreate()
    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_SKINPLUGIN
        pipe.pluginData = type

        lockedPipe = RxPipelineLock( pipe )
        if None != lockedPipe:
            allinoneNodeDef: "RxNodeDefinition" = None


            allinoneNodeDef = RxNodeDefinitionGetOpenGLAtomicAllInOne()
            RWASSERT( None != allinoneNodeDef )

            lockedPipe = RxLockedPipeAddFragment( lockedPipe, None, allinoneNodeDef, None )
            RWASSERT( None != lockedPipe )

            lockedPipe = RxLockedPipeUnlock( lockedPipe )

            RWASSERT( lockedPipe == pipe )

            if None != lockedPipe:
                pipeNode: "RxPipelineNode" = None


                pipeNode = RxPipelineFindNodeByName( pipe, allinoneNodeDef.name, None, None )
                RWASSERT( None != pipeNode )


                RxOpenGLAllInOneSetInstanceCallBack( pipeNode, openglSkinAllInOneAtomicInstanceCB )

                openglDefaultReinstanceCB = RxOpenGLAllInOneGetReinstanceCallBack( pipeNode )
                RxOpenGLAllInOneSetReinstanceCallBack( pipeNode, openglSkinAllInOneAtomicReinstanceCB )

                if None != renderCB:
                    RxOpenGLAllInOneSetRenderCallBack( pipeNode, renderCB )

                RWRETURN( pipe )

        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: _rpSkinOpenGLPrepareAtomicMatrix
#
# Purpose : Wrapper on _rpSkinPrepareAtomicMatrix to eliminate SSE
# exceptions.
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwMatrix *
_rpSkinOpenGLPrepareAtomicMatrix( RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy )
    RWFUNCTION( RWSTRING( "_rpSkinOpenGLPrepareAtomicMatrix" ) )

    # only prepare matrices when we really have to
    if (hierarchy != _rpSkinGlobals.platform.lastHierarchyUsed ) or (RWSRCGLOBAL(renderFrame) != _rpSkinGlobals.platform.lastRenderFrame) or (RpAtomicGetFrame(atomic) != _rpSkinGlobals.platform.lastFrame):
        matrix: "RwMatrix" = None

        i: "RwInt32" = None


        _rpSkinPrepareAtomicMatrix( atomic, skin, hierarchy )

        matrix = _rpSkinGlobals.matrixCache.aligned
        for i in range(0, hierarchy.numNodes):
            # zero the flags and padding to eliminate SSE exceptions
            matrix.flags = 0
            matrix.pad1 = 0
            matrix.pad2 = 0
            matrix.pad3 = 0

            matrix += 1

        _rpSkinGlobals.platform.lastHierarchyUsed = hierarchy
        _rpSkinGlobals.platform.lastRenderFrame = RWSRCGLOBAL(renderFrame)
        _rpSkinGlobals.platform.lastFrame = RpAtomicGetFrame(atomic)

    RWRETURN( _rpSkinGlobals.matrixCache.aligned )


# ---------------------------------------------------------------------
# Function: _rpSkinOpenGLSkinPlatformGetMaxWeights
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwUInt32
_rpSkinOpenGLSkinPlatformGetMaxWeights( const RpSkin *skin )
    RWFUNCTION( RWSTRING( "_rpSkinOpenGLSkinPlatformGetMaxWeights" ) )

    RWASSERT( None != skin )

    RWRETURN( skin.platformData.maxWeights )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglSkinAllInOneAtomicInstanceCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool: "static" = None
openglSkinAllInOneAtomicInstanceCB( void *object, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA __RWUNUSED__, const RwBool reinstance )
    atomic: "RpAtomic" = None

    geometry: "RpGeometry" = None

    numTexCoords: "RwInt32" = None

    geomFlags: "RpGeometryFlag" = None

    numMorphTargets: "RwInt32" = None

    startMT: "RwInt32" = None

    endMT: "RwInt32" = None

    morphScale: "RwReal" = None


    RWFUNCTION( RWSTRING( "openglSkinAllInOneAtomicInstanceCB" ) )

    RWASSERT( None != object )
    RWASSERT( None != instanceData )

    # get the atomic
    atomic = object

    # get the atomic's geometry
    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT( None != geometry )

    # get the number of texture coordinates in this geometry
    numTexCoords = RpGeometryGetNumTexCoordSets(geometry )

    # geometry's flags
    geomFlags = RpGeometryGetFlags(geometry)

    # get the vertex descriptor
    instanceData.vertexDesc = geomFlags

    # get the number of morph targets
    numMorphTargets = RpGeometryGetNumMorphTargets(geometry)

    if 1 != numMorphTargets:
        interp: "RpInterpolator" = None


        interp = RpAtomicGetInterpolator( atomic )
        RWASSERT( None != interp )

        startMT = RpInterpolatorGetStartMorphTarget(interp)
        endMT = RpInterpolatorGetEndMorphTarget(interp)

        if (startMT >= numMorphTargets) or (endMT >= numMorphTargets):
            # clamp
            startMT = endMT = 0

        morphScale = interp.recipTime * interp.position
    else:
        startMT = endMT = 0
        morphScale = 0.0

    # if anything has changed, we have to instance our geometry
    if (0 != (geometry.lockedSinceLastInst & rpGEOMETRYLOCKALL)) or (False == reinstance):
        baseVertexMem: "RwUInt8" = None

        offset: "RwUInt8" = None

        idx: "RwInt32" = None


        baseVertexMem = None

        if False == reinstance:
            # position
            instanceData.vertexStride = len(RwV3d)

            # normals
            if 0 != (geomFlags & rxGEOMETRY_NORMALS):
                instanceData.vertexStride += len(RwV3d)

            # prelight
            if 0 != (geomFlags & rxGEOMETRY_PRELIT):
                instanceData.vertexStride += len(RwRGBA)

            # texture coordinates
            instanceData.vertexStride += numTexCoords * len(RwTexCoords)

            instanceData.vertexDataSize = instanceData.numVertices * instanceData.vertexStride

            # allocate a block either in video or system memory
            if _rwOpenGLVertexHeapAvailable():
                RWASSERT( None == instanceData.sysMemVertexData )

                if None != instanceData.vidMemVertexData:
                    _rwOpenGLVertexHeapDynamicDiscard( instanceData.vidMemVertexData )
                # always generate a fence on this block
                instanceData.vidMemVertexData = _rwOpenGLVertexHeapDynamicMalloc( instanceData.vertexDataSize, True )
                instanceData.vidMemDataIsStatic = False
                RWASSERT( None != instanceData.vidMemVertexData )

                baseVertexMem = instanceData.vidMemVertexData
            # TODO: ATI support
            else:
                RWASSERT( None == instanceData.vidMemVertexData )

                instanceData.sysMemVertexData = RwMalloc( instanceData.vertexDataSize, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT)
                RWASSERT( None != instanceData.sysMemVertexData )

                baseVertexMem = instanceData.sysMemVertexData
        else:
            baseVertexMem = instanceData.vidMemVertexData
            if None == baseVertexMem:
                baseVertexMem = instanceData.sysMemVertexData
        RWASSERT( None != baseVertexMem )

        _rxOpenGLAllInOneAtomicInstanceVertexArray( instanceData, atomic, geometry, geomFlags, numTexCoords, reinstance, None, baseVertexMem )

        offset = baseVertexMem

        instanceData.position = offset
        offset += len(RwV3d)

        # normals
        if 0 != (geomFlags & rxGEOMETRY_NORMALS):
            instanceData.normal = offset
            offset += len(RwV3d)

        # prelight
        if 0 != (geomFlags & rxGEOMETRY_PRELIT):
            instanceData.color = offset
            offset += len(RwRGBA)

        # texture coordinates
        for idx in range(0, numTexCoords):
            instanceData.texCoord[idx] = offset
            offset += len(RwTexCoords)

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglSkinAllInOneAtomicReinstanceCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool: "static" = None
openglSkinAllInOneAtomicReinstanceCB( void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )
    atomic: "RpAtomic" = None

    geometry: "RpGeometry" = None

    geomNumVerts: "RwInt32" = None

    resEntryHdr: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    skin: "RpSkin" = None

    hierarchy: "RpHAnimHierarchy" = None

    matrixArray: "RwMatrix" = None

    boneWeights: "RwMatrixWeights" = None

    boneIndices: "RwUInt32" = None

    numMeshes: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglSkinAllInOneAtomicReinstanceCB" ) )

    RWASSERT( None != object )
    RWASSERT( None != resEntry )
    RWASSERT( None != meshHeader )

    # get the atomic
    atomic = object

    # get the atomic's geometry
    geometry = RpAtomicGetGeometry( atomic )
    RWASSERT( None != geometry )

    geomNumVerts = RpGeometryGetNumVertices( geometry )

    resEntryHdr = (resEntry + 1)
    RWASSERT( None != resEntryHdr )

    instanceData = (resEntryHdr + 1)
    RWASSERT( None != instanceData )

    # call the default reinstance callback to get all the other updated
    # instance data, e.g. texcoords, or prelit colors
    openglDefaultReinstanceCB( object, resEntry, meshHeader, instanceDLandVA, instanceCB )

    skin = RpSkinGeometryGetSkin( geometry )
    if None == skin:
        RWRETURN( True )

    # get hierarchy info
    hierarchy = RpSkinAtomicGetHAnimHierarchy( atomic )
    if None == hierarchy:
        RWRETURN( True )

    # perform matrix blending
    matrixArray = _rpSkinOpenGLPrepareAtomicMatrix( atomic, skin, hierarchy )
    RWASSERT( None != matrixArray )

    boneWeights = RpSkinGetVertexBoneWeights( skin )
    RWASSERT( None != boneWeights )

    boneIndices = RpSkinGetVertexBoneIndices( skin )
    RWASSERT( None != boneIndices )

    numMeshes = meshHeader.numMeshes
    while numMeshes -= 1:
        originalVertices: "RwV3d" = None

        originalNormals: "RwV3d" = None

        baseVertexMem: "RwUInt8" = None

        vertices: "RwUInt8" = None

        normals: "RwUInt8" = None

        meshBoneWeights: "RwMatrixWeights" = None

        meshBoneIndices: "RwUInt32" = None


        # offset the original vertices for this mesh
        originalVertices = geometry.morphTarget[0].verts + instanceData.minVertexIdx

        # offset the normals (if they exist) for this mesh
        originalNormals = geometry.morphTarget[0].normals
        if None != originalNormals:
            originalNormals += instanceData.minVertexIdx

        # get the instanced vertex array data
        baseVertexMem = instanceData.vidMemVertexData
        if None == baseVertexMem:
            baseVertexMem = instanceData.sysMemVertexData
        else:
            # skinning data cannot be static
            RWASSERT( False == instanceData.vidMemDataIsStatic )

            if _rwOpenGLVertexHeapAvailable():
                # if we're using nVIDIAs vertex array range extension
                # then ensure that the previous render has finished
                _rwOpenGLVertexHeapFinishNVFence( baseVertexMem )
        RWASSERT( None != baseVertexMem )
        RWASSERT( GL_FALSE == glIsList( instanceData.displayList ) )

        vertices = baseVertexMem
        if None == originalNormals:
            normals = None
        else:
            normals = baseVertexMem + len(RwV3d)

        # offset the bones and weights for this mesh
        meshBoneWeights = boneWeights + instanceData.minVertexIdx
        meshBoneIndices = boneIndices + instanceData.minVertexIdx

        # #if !defined( NOASM )

        # #if !defined( NOSSEASM )

        if False != _rwIntelSSEsupported():
            if skin.platformData.maxWeights > 2:
                _rpSkinIntelSSEMatrixBlend( instanceData.numVertices, meshBoneWeights, meshBoneIndices, matrixArray, vertices, originalVertices, normals, originalNormals, instanceData.vertexStride )
            elif skin.platformData.maxWeights > 1:
                _rpSkinIntelSSEMatrixBlend2Weights( instanceData.numVertices, meshBoneWeights, meshBoneIndices, matrixArray, vertices, originalVertices, normals, originalNormals, instanceData.vertexStride )
            else:
                # weight is unity
                _rpSkinIntelSSEMatrixBlend1Weight( instanceData.numVertices, meshBoneIndices, matrixArray, vertices, originalVertices, normals, originalNormals, instanceData.vertexStride )
        else:

            # #endif /* !defined( NOSSEASM ) */

            _rpSkinIntelx86MatrixBlend( instanceData.numVertices, meshBoneWeights, meshBoneIndices, matrixArray, vertices, originalVertices, normals, originalNormals, instanceData.vertexStride )

            # #if !defined( NOSSEASM )


        # #endif /* !defined( NOSSEASM ) */

        # #else /* !defined( NOASM ) */

        _rpSkinGenericMatrixBlend( instanceData.numVertices, meshBoneWeights, meshBoneIndices, matrixArray, vertices, originalVertices, normals, originalNormals, instanceData.vertexStride )

        # #endif /* !defined( NOASM ) */

        # next RxOpenGLMeshInstanceData
        instanceData += 1

    RWRETURN( True )
