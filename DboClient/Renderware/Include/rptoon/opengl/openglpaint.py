# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/opengl/openglpaint.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/opengl/openglpaint.c` (2385 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  openglpaint.c
#
# Purpose: OpenGL Toon Implementation
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toonink import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)
from toonmaterial import *  # noqa: F403 (it is fine)
from toongeo import *  # noqa: F403 (it is fine)
from toon import *  # noqa: F403 (it is fine)
from genericedgerender import *  # noqa: F403 (it is fine)
from brutesilhouette import *  # noqa: F403 (it is fine)
from crease import *  # noqa: F403 (it is fine)
from pipes import *  # noqa: F403 (it is fine)

from openglpaint import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================
# #if defined(RWMETRICS)  (preprocessor? i barely know her)
UPDATERENDERCBMETRICS = lambda _instData: None
MACRO_START \
match (_instData).primType:
    \
{ \
case GL_TRIANGLES:
    \
{ \
if None != (_instData).indexData:
    \
{ \
RWSRCGLOBAL(metrics).numProcTriangles += \
(_instData).numIndices / 3; \
\
else:
    \
{ \
RWSRCGLOBAL(metrics).numProcTriangles += \
(_instData).numVertices / 3; \
\
\
break
\
\
case GL_TRIANGLE_STRIP:
    \
case GL_TRIANGLE_FAN:
    \
{ \
if None != (_instData).indexData:
    \
{ \
RWSRCGLOBAL(metrics).numProcTriangles += \
(_instData).numIndices - 2; \
\
else:
    \
{ \
RWSRCGLOBAL(metrics).numProcTriangles += \
(_instData).numVertices - 2; \
\
\
break
\
\
MACRO_STOP
# #else /* defined(RWMETRICS) */
UPDATERENDERCBMETRICS = lambda _instData: None
# #endif /* defined(RWMETRICS) */


# =====================================================================
# Module specific type definitions
# =====================================================================
# typedef void (*openglPaintRenderTypeFn)( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )


# =====================================================================
# Static variables
# =====================================================================
openglToonAtomicPipeline = None

openglToonSectorPipeline = None

openglToonPaintRender = [None] * RPTOON_PAINTTYPE_COUNT  # was openglPaintRenderTypeFn[RPTOON_PAINTTYPE_COUNT]

openglToonTextureTransform: "RwMatrix" = None

openglToonPosAndNormalArray = None

openglToonSortedInstanceDataArray = None

openglToonTexCoordsBlock = None

openglToonUnitCamSpaceNormalsVAO = 0



# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================
static RxPipeline *
openglToonCreatePipeline( const RwUInt32 type )

static RpAtomic *
openglToonAtomicRender( RpAtomic *atomic )

static RpWorldSector *
openglToonSectorRender( RpWorldSector *sector )

void: "static" = None
openglToonFlatOpen( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )

# multi-pass, no texture gen
void: "static" = None
openglToonShadeOpenMP( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )

# multi-pass, with texture gen
void: "static" = None
openglToonShadeOpenMPCM( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )

# multitexture, no texture gen
void: "static" = None
openglToonShadeOpenMT( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )

# multitexture, with texture gen
void: "static" = None
openglToonShadeOpenMTCM( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )

static RpLight *
openglToonFindFirstGlobalLight()

void: "static" = None
openglToonUpdateCameraSpaceLightMatrix( void )

int: "static" = None
openglToonMeshMinVertexQSortCB( const void *elem1, const void *elem2 )

static void *
openglToonCalculateToonTexCoords( const RxOpenGLMeshInstanceData *instanceData )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpToonPipelinesCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpToonPipelinesCreate( void )
    RWFUNCTION( RWSTRING( "_rpToonPipelinesCreate" ) )

    # create a toon atomic pipeline
    openglToonAtomicPipeline = openglToonCreatePipeline( rpATOMIC )

    # create a toon world sector pipeline
    openglToonSectorPipeline = openglToonCreatePipeline( rwSECTORATOMIC )

    # initialize the edge renderer
    _rpToonGenericEdgeRenderInit()
    _rpToonBruteSilhouetteInit()

    openglToonPaintRender[RPTOON_PAINTTYPE_FLAT] = openglToonFlatOpen

    # choose the appropriate rendering code according to the capabilities
    # of the video card
    if _rwOpenGLExt.MaxTextureUnits < 2:
        if False == _rwOpenGLExt.TextureCubeMapARB:
            if _rwOpenGLVertexHeapAvailable():
                RWMESSAGE( (RWSTRING( "Without the GL_TextureCubeMapARB extension, toon will run slowly since we must read from video memory" )) )
            openglToonPaintRender[RPTOON_PAINTTYPE_TOONSHADE] = openglToonShadeOpenMP
        else:
            openglToonPaintRender[RPTOON_PAINTTYPE_TOONSHADE] = openglToonShadeOpenMPCM
    else:
        if False == _rwOpenGLExt.TextureCubeMapARB:
            if _rwOpenGLVertexHeapAvailable():
                RWMESSAGE( (RWSTRING( "Without the GL_TextureCubeMapARB extension, toon will run slowly since we must read from video memory" )) )
            openglToonPaintRender[RPTOON_PAINTTYPE_TOONSHADE] = openglToonShadeOpenMT
        else:
            openglToonPaintRender[RPTOON_PAINTTYPE_TOONSHADE] = openglToonShadeOpenMTCM

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpToonPipelinesDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpToonPipelinesDestroy( void )
    RWFUNCTION( RWSTRING( "_rpToonPipelinesDestroy" ) )

    # free the soft-calculated tex coords block
    if None != openglToonTexCoordsBlock:
        RwFree( openglToonTexCoordsBlock )
        openglToonTexCoordsBlock = None

    # free the local position and normal arrays
    if None != openglToonPosAndNormalArray:
        RwFree( openglToonPosAndNormalArray )
        openglToonPosAndNormalArray = None

    if None != openglToonSortedInstanceDataArray:
        RwFree( openglToonSortedInstanceDataArray )
        openglToonSortedInstanceDataArray = None

    # free the VAO
    if None != _rwOpenGLExt.FreeObjectBufferATI:
        if GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglToonUnitCamSpaceNormalsVAO ):
            _rwOpenGLExt.FreeObjectBufferATI( openglToonUnitCamSpaceNormalsVAO )
            openglToonUnitCamSpaceNormalsVAO = 0

    _rpToonBruteSilhouetteClean()
    _rpToonGenericEdgeRenderClean()

    # destroy the toon atomic pipeline
    if None != openglToonAtomicPipeline:
        RxPipelineDestroy( openglToonAtomicPipeline )
        openglToonAtomicPipeline = None

    # destroy the toon world sector pipeline
    if None != openglToonSectorPipeline:
        RxPipelineDestroy( openglToonSectorPipeline )
        openglToonSectorPipeline = None

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpToonAtomicPipelinesAttach
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpToonAtomicPipelinesAttach( RpAtomic *atomic )
    success: "RpAtomic" = None


    RWFUNCTION( RWSTRING( "_rpToonAtomicPipelinesAttach" ) )

    RWASSERT( None != atomic )
    RWASSERT( None != openglToonAtomicPipeline )

    success = RpAtomicSetPipeline( atomic, openglToonAtomicPipeline )

    _rpToonAtomicChainAtomicRenderCallback( atomic )

    RWRETURN( None != success )


# ---------------------------------------------------------------------
# Function: _rpToonSectorPipelinesAttach
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpToonSectorPipelinesAttach( RpWorldSector *sector )
    success: "RpWorldSector" = None

    toonGeo: "RpToonGeo" = None

    world: "RpWorld" = None

    lastWorld = None

    defSectorRenderCallback = None


    RWFUNCTION( RWSTRING( "_rpToonSectorPipelinesAttach" ) )

    RWASSERT( None != sector )
    RWASSERT( None != openglToonSectorPipeline )

    success = RpWorldSectorSetPipeline( sector, openglToonSectorPipeline )
    if None == success:
        RWRETURN( False )

    toonGeo = RpToonWorldSectorGetToonGeo( sector )
    RWASSERT( None != toonGeo )

    world = RpWorldSectorGetWorld( sector )
    RWASSERT( None != world )

    if None == lastWorld:
        lastWorld = world
        defSectorRenderCallback = RpWorldGetSectorRenderCallBack( world )

    RWASSERT( world == lastWorld )

    toonGeo.defSectorRenderCallback = defSectorRenderCallback

    RpWorldSetSectorRenderCallBack( world, openglToonSectorRender )

    toonGeo.defAtomicRenderCallback = None

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpToonAtomicChainAtomicRenderCallback
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpToonAtomicChainAtomicRenderCallback( RpAtomic *atomic )
    geometry: "RpGeometry" = None

    toonGeo: "RpToonGeo" = None


    RWFUNCTION( RWSTRING( "_rpToonAtomicChainAtomicRenderCallback" ) )

    RWASSERT( None != atomic )

    geometry = RpAtomicGetGeometry( atomic )
    RWASSERT( None != geometry )

    toonGeo = RpToonGeometryGetToonGeo( geometry )
    RWASSERT( None != toonGeo )

    if openglToonAtomicRender != RpAtomicGetRenderCallBack( atomic ):
        toonGeo.defAtomicRenderCallback = RpAtomicGetRenderCallBack( atomic )
        toonGeo.defSectorRenderCallback = None

        RpAtomicSetRenderCallBack( atomic, openglToonAtomicRender )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rpToonAtomicChainSkinnedAtomicRenderCallback
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpToonAtomicChainSkinnedAtomicRenderCallback( RpAtomic *atomic )
    geometry: "RpGeometry" = None

    toonGeo: "RpToonGeo" = None


    RWFUNCTION( RWSTRING( "_rpToonAtomicChainSkinnedAtomicRenderCallback" ) )

    RWASSERT( None != atomic )

    geometry = RpAtomicGetGeometry( atomic )
    RWASSERT( None != geometry )

    toonGeo = RpToonGeometryGetToonGeo( geometry )
    RWASSERT( None != toonGeo )

    toonGeo.isSkinned = True

    _rpToonAtomicChainAtomicRenderCallback( atomic )

    RWRETURNVOID()



# ---------------------------------------------------------------------
# Function: _rpToonOpenGLAllInOneRenderCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpToonOpenGLAllInOneRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )
    toonGeo: "RpToonGeo" = None

    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "_rpToonOpenGLAllInOneRenderCB" ) )

    RWASSERT( None != object )

    # get the toon geometry
    if rpATOMIC == type:
        atomic: "RpAtomic" = None

        geometry: "RpGeometry" = None


        atomic = object

        geometry = RpAtomicGetGeometry( atomic )
        RWASSERT( None != geometry )

        toonGeo = RpToonGeometryGetToonGeo( geometry )
        RWASSERT( None != toonGeo )
    else:
        sector: "RpWorldSector" = None


        sector = object

        toonGeo = RpToonWorldSectorGetToonGeo( sector )
        RWASSERT( None != toonGeo )

    RWASSERT( None != toonGeo.paint )

    # Update camera space light matrix if needed
    if 0 != (flags & rxGEOMETRY_LIGHT):
        openglToonUpdateCameraSpaceLightMatrix()

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        toonMaterial: "RpToonMaterial" = None

        toonPaint: "RpToonPaint" = None

        toonPaintType: "RpToonPaintType" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        else:
            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, False )

        toonMaterial = *RPTOONMATERIALGETCONSTDATA( instanceData.material )

        if (None != toonMaterial) and (False != toonMaterial.overrideGeometryPaint) and (None != toonMaterial.paint):
            toonPaint = toonMaterial.paint
        else:
            toonPaint = toonGeo.paint

        toonPaintType = toonPaint.type

        if (0 == (flags & rxGEOMETRY_LIGHT)) or ((RPTOON_PAINTTYPE_TOONSHADE == toonPaintType) and (0 == toonPaint.gradient)):
            toonPaintType = RPTOON_PAINTTYPE_FLAT

        (openglToonPaintRender[toonPaintType])( instanceData, flags, toonPaint )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    RWRETURNVOID()


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglToonCreatePipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RxPipeline *
openglToonCreatePipeline( const RwUInt32 type )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "openglToonCreatePipeline" ) )

    pipe = RxPipelineCreate()
    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_TOONPLUGIN

        lockedPipe = RxPipelineLock( pipe )
        if None != lockedPipe:
            allinoneNodeDef: "RxNodeDefinition" = None


            if rpATOMIC == type:
                allinoneNodeDef = RxNodeDefinitionGetOpenGLAtomicAllInOne()
            else:
                allinoneNodeDef = RxNodeDefinitionGetOpenGLWorldSectorAllInOne()
            RWASSERT( None != allinoneNodeDef )

            lockedPipe = RxLockedPipeAddFragment( lockedPipe, None, allinoneNodeDef, None )
            RWASSERT( None != lockedPipe )

            lockedPipe = RxLockedPipeUnlock( lockedPipe )

            RWASSERT( lockedPipe == pipe )

            if None != lockedPipe:
                pipeNode: "RxPipelineNode" = None


                pipeNode = RxPipelineFindNodeByName( pipe, allinoneNodeDef.name, None, None )
                RWASSERT( None != pipeNode )

                # remove the lighting callback
                RxOpenGLAllInOneSetLightingCallBack( pipeNode, None )

                # toon render callback
                RxOpenGLAllInOneSetRenderCallBack( pipeNode, _rpToonOpenGLAllInOneRenderCB )

                # we need both display lists and vertex arrays
                RxOpenGLAllInOneSetInstanceDLandVA( pipeNode, True )

                RWRETURN( pipe )

        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: openglToonAtomicRender
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RpAtomic *
openglToonAtomicRender( RpAtomic *atomic )
    geometry: "RpGeometry" = None

    toonGeo: "RpToonGeo" = None

    positions: "RwV3d" = None

    normals: "RwV3d" = None

    faceNormalsInvalid: "RwBool" = None

    posAndNormalArraySize = 0

    cachedNumMeshes = 0

    atomicFrame: "RwFrame" = None

    lineTransform: "RwMatrix" = None


    RWFUNCTION( RWSTRING( "openglToonAtomicRender" ) )

    RWASSERT( None != atomic )

    geometry = RpAtomicGetGeometry( atomic )
    RWASSERT( None != geometry )

    toonGeo = RpToonGeometryGetToonGeo( geometry )
    RWASSERT( None != toonGeo )

    # custom atomic pipeline
    (*(toonGeo.defAtomicRenderCallback))( atomic )

    faceNormalsInvalid = False

    # have we got static or dynamic vertices?
    if (False == toonGeo.isSkinned) and (1 == RpGeometryGetNumMorphTargets(geometry)):
        morph: "RpMorphTarget" = None


        # static
        morph = RpGeometryGetMorphTarget( geometry, 0 )
        RWASSERT( None != morph )

        positions = RpMorphTargetGetVertices( morph )
        normals = toonGeo.extrusionVertexNormals

        # maybe dmorph or some other thing going on in the render callback chain
        if False != toonGeo.vertexPositionsDirty:
            faceNormalsInvalid = True

            if None != RpMorphTargetGetVertexNormals( morph ):
                normals = RpMorphTargetGetVertexNormals( morph )

            toonGeo.vertexPositionsDirty = False
    else:
        resEntry: "RwResEntry" = None

        resEntryHeader: "RxOpenGLResEntryHeader" = None

        instanceData: "RxOpenGLMeshInstanceData" = None

        geomNumVertices: "RwUInt32" = None

        numMeshes: "RwUInt32" = None

        offset: "RwUInt32" = None


        # dynamic

        # if the geometry has more than one morph target the resEntry in the
        # atomic is used else the resEntry in the geometry
        if 1 != RpGeometryGetNumMorphTargets(geometry):
            resEntry = atomic.repEntry
        else:
            resEntry = geometry.repEntry
        RWASSERT( None != resEntry )

        # get the instanced data
        resEntryHeader = (resEntry + 1)
        RWASSERT( None != resEntryHeader )

        instanceData = (resEntryHeader + 1)
        RWASSERT( None != instanceData )

        # there shouldn't be a display list for dynamic data
        RWASSERT( 0 == instanceData.displayList )

        geomNumVertices = RpGeometryGetNumVertices( geometry )

        # re-use the position and normal arrays where possible
        if 2 * geomNumVertices * len(RwV3d) > posAndNormalArraySize:
            posAndNormalArraySize = 2 * geomNumVertices * len(RwV3d)
            if None != openglToonPosAndNormalArray:
                RwFree( openglToonPosAndNormalArray )
            openglToonPosAndNormalArray = RwMalloc( posAndNormalArraySize, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
            RWASSERT( None != openglToonPosAndNormalArray )

        numMeshes = resEntryHeader.numMeshes

        # re-use the sorted instance data array memory where possible
        if numMeshes > cachedNumMeshes:
            cachedNumMeshes = numMeshes
            if None != openglToonSortedInstanceDataArray:
                RwFree( openglToonSortedInstanceDataArray )
            openglToonSortedInstanceDataArray = RwMalloc( len(RxOpenGLMeshInstanceData*) * cachedNumMeshes, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT )
            RWASSERT( None != openglToonSortedInstanceDataArray )

        # fill the instance data array
        while numMeshes -= 1:
            openglToonSortedInstanceDataArray[numMeshes] = instanceData
            instanceData += 1

        numMeshes = resEntryHeader.numMeshes

        # sort the array, so that the instance mesh with the largest minVertexIdx is first
        # and the instance mesh with zero minVertexIdx is last
        qsort( openglToonSortedInstanceDataArray, numMeshes, len(RxOpenGLMeshInstanceData*), openglToonMeshMinVertexQSortCB )

        offset = 0
        while numMeshes -= 1:
            curMesh: "RxOpenGLMeshInstanceData" = None

            vertexMem: "RwUInt8" = None

            i: "RwUInt32" = None


            # we access the sorted instance data array in reverse, hence the need
            # for it to be in descending order
            curMesh = openglToonSortedInstanceDataArray[numMeshes]

            vertexMem = curMesh.vidMemVertexData
            if None == vertexMem:
                vertexMem = curMesh.sysMemVertexData
            RWASSERT( None != vertexMem )

            for i in range(0, curMesh.numVertices):
                openglToonPosAndNormalArray[offset + i] = *vertexMem
                openglToonPosAndNormalArray[offset + i + geomNumVertices] = *(vertexMem + len(RwV3d))

                vertexMem += curMesh.vertexStride

            offset += curMesh.numVertices
        RWASSERT( offset == geomNumVertices )

        positions = openglToonPosAndNormalArray
        normals = (openglToonPosAndNormalArray + geomNumVertices)

        faceNormalsInvalid = True

    atomicFrame = RpAtomicGetFrame( atomic )
    RWASSERT( None != atomicFrame )

    lineTransform = RwFrameGetLTM( atomicFrame )

    _rpToonUpdateAtomicPerspectiveScale( toonGeo, atomic )

    # edge detection & render
    _rpToonGenericEdgeRenderPushState()
    _rpToonBruteSilhouetteRender( toonGeo, positions, normals, faceNormalsInvalid, lineTransform )
    _rpToonCreaseRender( toonGeo, positions, lineTransform )
    _rpToonGenericEdgeRenderPopState()

    RWRETURN( atomic )


# ---------------------------------------------------------------------
# Function: openglToonSectorRender
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RpWorldSector *
openglToonSectorRender( RpWorldSector *sector )
    toonGeo: "RpToonGeo" = None


    RWFUNCTION( RWSTRING( "openglToonSectorRender" ) )

    RWASSERT( None != sector )

    toonGeo = RpToonWorldSectorGetToonGeo( sector )
    RWASSERT( None != toonGeo )

    # cell shade set up paint render with custom pipeline
    (*(toonGeo.defSectorRenderCallback))(sector)

    # sector might be a space filling one
    if 0 != toonGeo.numVerts:
        transform: "RwMatrix" = None


        RwMatrixSetIdentity( transform )

        RWASSERT( None != sector.vertices )

        _rpToonUpdateWorldPerspectiveScale(toonGeo)

        _rpToonGenericEdgeRenderPushState()
        _rpToonBruteSilhouetteRender( toonGeo, sector.vertices, toonGeo.extrusionVertexNormals, False, transform )
        _rpToonCreaseRender( toonGeo, sector.vertices, transform )
        _rpToonGenericEdgeRenderPopState()

    RWRETURN( sector )


# ---------------------------------------------------------------------
# Function: openglToonFlatOpen
#
# Purpose : Flat toon renderer.
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglToonFlatOpen( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint __RWUNUSED__ )
    baseTexture: "RwTexture" = None


    RWFUNCTION( RWSTRING( "openglToonFlatOpen" ) )

    # bind the base texture
    baseTexture = RpMaterialGetTexture( instanceData.material )
    if (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))) and (None != baseTexture):
        RwOpenGLSetTexture( baseTexture )
    else:
        RwOpenGLSetTexture( None )

    # use the material color or not depending on the flags
    if 0 != (flags & rxGEOMETRY_MODULATE):
        glColor4ubv( (const GLubyte *)&(instanceData.material.color) )
    else:
        glColor4ub( 0xFF, 0xFF, 0xFF, 0xFF )

    if 0 != instanceData.displayList:
        RWASSERT( GL_FALSE != glIsList( instanceData.displayList ) )

        # execute the display list
        glCallList( instanceData.displayList )
    elif (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
        RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

        # set up client state pointers
        RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

        RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

        RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

        RwOpenGLVASetTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))) and (None != baseTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

        # render
        if None != instanceData.indexData:
            glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
        else:
            glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
    else:
        # set up client state pointers
        RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

        RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

        RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

        RwOpenGLVASetTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))) and (None != baseTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

        # render
        if None != instanceData.indexData:
            glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
        else:
            glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )

        # video memory specific additions
        if None != instanceData.vidMemVertexData:
            if _rwOpenGLVertexHeapAvailable():
                _rwOpenGLVertexHeapSetNVFence( instanceData.vidMemVertexData )

    UPDATERENDERCBMETRICS(instanceData)

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglToonShadeOpenMP
#
# Purpose : Multi-pass toon shader, soft-calculating toon texture coordinates.
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglToonShadeOpenMP( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )
    firstPass: "RwBool" = None


    RWFUNCTION( RWSTRING( "openglToonShadeOpenMP" ) )

    # use the material color or not depending on the flags
    if 0 != (flags & rxGEOMETRY_MODULATE):
        glColor4ubv( (const GLubyte *)&(instanceData.material.color) )
    else:
        glColor4ub( 0xFF, 0xFF, 0xFF, 0xFF )

    firstPass = False

    # render first pass if textured
    if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
        RwOpenGLSetTexture( RpMaterialGetTexture( instanceData.material ) )

        if 0 != instanceData.displayList:
            RWASSERT( GL_FALSE != glIsList( instanceData.displayList ) )

            # execute the display list
            glCallList( instanceData.displayList )
        elif (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
        else:
            # set up client state pointers
            RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

            RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

            RwOpenGLVASetTexCoord( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )

            # video memory specific additions
            if None != instanceData.vidMemVertexData:
                if _rwOpenGLVertexHeapAvailable():
                    _rwOpenGLVertexHeapSetNVFence( instanceData.vidMemVertexData )

        UPDATERENDERCBMETRICS(instanceData)

        firstPass = True
    else:
        RwOpenGLSetTexture( None )

    # second pass, the toon paint
    if None != paint.gradient:
        toonTexture: "RwTexture" = None

        vertexAlpha: "RwBool" = None

        srcBlend: "RwBlendFunction" = None

        dstBlend: "RwBlendFunction" = None

        unitCamSpaceNormals: "RwV3d" = None


        toonTexture = paint.gradient

        RwOpenGLSetTexture( toonTexture )

        if False != firstPass:
            _rwOpenGLGetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, (void *)&vertexAlpha )
            _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
            _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&dstBlend )

            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
            _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDZERO )
            _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDSRCCOLOR )

        # software texture generation
        unitCamSpaceNormals = openglToonCalculateToonTexCoords( instanceData )

        glMatrixMode( GL_TEXTURE )
        glPushMatrix()

        # set the texture transform matrix
        glLoadIdentity()
        _rwOpenGLApplyRwMatrix( openglToonTextureTransform )

        # must use vertex arrays since we have to force a new set of texture coordinates
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( True, 2, GL_FLOAT, len(RwV3d), unitCamSpaceNormals, 0 )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
        else:
            # set up client state pointers
            RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

            RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

            RwOpenGLVASetTexCoord( True, 3, GL_FLOAT, len(RwV3d), unitCamSpaceNormals )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )

            # video memory specific additions
            if None != instanceData.vidMemVertexData:
                if _rwOpenGLVertexHeapAvailable():
                    _rwOpenGLVertexHeapSetNVFence( instanceData.vidMemVertexData )

        UPDATERENDERCBMETRICS(instanceData)

        if False != firstPass:
            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlpha )
            _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
            _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, dstBlend )

    if None != paint.gradient:
        glPopMatrix()
        glMatrixMode( GL_MODELVIEW )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglToonShadeOpenMPCM
#
# Purpose : Multi-pass toon shader, auto-generating toon texture coordinates.
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglToonShadeOpenMPCM( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )
    firstPass: "RwBool" = None


    RWFUNCTION( RWSTRING( "openglToonShadeOpenMPCM" ) )

    # use the material color or not depending on the flags
    if 0 != (flags & rxGEOMETRY_MODULATE):
        glColor4ubv( (const GLubyte *)&(instanceData.material.color) )
    else:
        glColor4ub( 0xFF, 0xFF, 0xFF, 0xFF )

    firstPass = False

    # render first pass if textured
    if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
        RwOpenGLSetTexture( RpMaterialGetTexture( instanceData.material ) )

        if 0 != instanceData.displayList:
            RWASSERT( GL_FALSE != glIsList( instanceData.displayList ) )

            # execute the display list
            glCallList( instanceData.displayList )
        elif (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
        else:
            # set up client state pointers
            RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

            RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

            RwOpenGLVASetTexCoord( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )

            # video memory specific additions
            if None != instanceData.vidMemVertexData:
                if _rwOpenGLVertexHeapAvailable():
                    _rwOpenGLVertexHeapSetNVFence( instanceData.vidMemVertexData )

        UPDATERENDERCBMETRICS(instanceData)

        firstPass = True
    else:
        RwOpenGLSetTexture( None )

    # second pass, the toon paint
    if None != paint.gradient:
        toonTexture: "RwTexture" = None

        vertexAlpha: "RwBool" = None

        srcBlend: "RwBlendFunction" = None

        dstBlend: "RwBlendFunction" = None


        toonTexture = paint.gradient

        RwOpenGLSetTexture( toonTexture )

        if False != firstPass:
            _rwOpenGLGetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, (void *)&vertexAlpha )
            _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
            _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&dstBlend )

            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
            _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDZERO )
            _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDSRCCOLOR )

        # auto-texture generation
        RwOpenGLEnable( rwGL_NORMALIZE )

        RwOpenGLEnable( rwGL_TEXTURE0_GEN_S )
        RwOpenGLEnable( rwGL_TEXTURE0_GEN_T )
        RwOpenGLEnable( rwGL_TEXTURE0_GEN_R )

        glTexGeni( GL_S, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )
        glTexGeni( GL_T, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )
        glTexGeni( GL_R, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )

        glMatrixMode( GL_TEXTURE )
        glPushMatrix()

        # set the texture transform matrix
        glLoadIdentity()
        _rwOpenGLApplyRwMatrix( openglToonTextureTransform )

        if 0 != instanceData.displayList:
            RWASSERT( GL_FALSE != glIsList( instanceData.displayList ) )

            # execute the display list
            glCallList( instanceData.displayList )
        elif (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVADisableTexCoord( 0 )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
        else:
            # set up client state pointers
            RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

            RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

            RwOpenGLVADisableTexCoord( 0 )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )

            # video memory specific additions
            if None != instanceData.vidMemVertexData:
                if _rwOpenGLVertexHeapAvailable():
                    _rwOpenGLVertexHeapSetNVFence( instanceData.vidMemVertexData )

        UPDATERENDERCBMETRICS(instanceData)

        if False != firstPass:
            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlpha )
            _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
            _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, dstBlend )

    if None != paint.gradient:
        glPopMatrix()
        glMatrixMode( GL_MODELVIEW )

        RwOpenGLDisable( rwGL_TEXTURE0_GEN_S )
        RwOpenGLDisable( rwGL_TEXTURE0_GEN_T )
        RwOpenGLDisable( rwGL_TEXTURE0_GEN_R )

        RwOpenGLDisable( rwGL_NORMALIZE )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglToonShadeOpenMT
#
# Purpose : Multitexture toon shader, soft-calculating toon texture coordinates.
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglToonShadeOpenMT( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )
    unitCamSpaceNormals = None


    RWFUNCTION( RWSTRING( "openglToonShadeOpenMT" ) )

    # use the material color or not depending on the flags
    if 0 != (flags & rxGEOMETRY_MODULATE):
        glColor4ubv( (const GLubyte *)&(instanceData.material.color) )
    else:
        glColor4ub( 0xFF, 0xFF, 0xFF, 0xFF )

    # set the base texture in texture unit 0
    RwOpenGLSetActiveTextureUnit( 0 )
    if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
        RwOpenGLSetTexture( RpMaterialGetTexture( instanceData.material ) )
    else:
        RwOpenGLSetTexture( None )

    # bind the toon paint to texture unit 1
    RwOpenGLSetActiveTextureUnit( 1 )
    if None != paint.gradient:
        RwOpenGLSetTexture( paint.gradient )

        # software texture generation
        unitCamSpaceNormals = openglToonCalculateToonTexCoords( instanceData )

        glMatrixMode( GL_TEXTURE )
        glPushMatrix()

        # set the texture transform matrix
        glLoadIdentity()
        _rwOpenGLApplyRwMatrix( openglToonTextureTransform )
    else:
        RwOpenGLSetTexture( None )

    # must use vertex arrays since we have to force a new set of texture coordinates
    if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
        RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

        # set up client state pointers
        RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

        RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

        RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

        RwOpenGLVASetMultiTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

        RwOpenGLVASetMultiTexCoordATI( (None != paint.gradient), 1, 3, GL_FLOAT, len(RwV3d), unitCamSpaceNormals, 0)

        # render
        if None != instanceData.indexData:
            glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
        else:
            glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
    else:
        # set up client state pointers
        RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

        RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

        RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

        RwOpenGLVASetMultiTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

        RwOpenGLVASetMultiTexCoord( (None != paint.gradient), 1, 3, GL_FLOAT, len(RwV3d), unitCamSpaceNormals )

        # render
        if None != instanceData.indexData:
            glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
        else:
            glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )

        # video memory specific additions
        if None != instanceData.vidMemVertexData:
            if _rwOpenGLVertexHeapAvailable():
                _rwOpenGLVertexHeapSetNVFence( instanceData.vidMemVertexData )

    UPDATERENDERCBMETRICS(instanceData)

    if None != paint.gradient:
        glPopMatrix()
        glMatrixMode( GL_MODELVIEW )

        RwOpenGLSetTexture( None )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglToonShadeOpenMTCM
#
# Purpose : Multitexture toon shader, auto-calculating toon texture coordinates.
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglToonShadeOpenMTCM( const RxOpenGLMeshInstanceData *instanceData, const RwUInt32 flags, const RpToonPaint *paint )
    RWFUNCTION( RWSTRING( "openglToonShadeOpenMTCM" ) )

    # use the material color or not depending on the flags
    if 0 != (flags & rxGEOMETRY_MODULATE):
        glColor4ubv( (const GLubyte *)&(instanceData.material.color) )
    else:
        glColor4ub( 0xFF, 0xFF, 0xFF, 0xFF )

    # set the base texture in texture unit 0
    RwOpenGLSetActiveTextureUnit( 0 )
    if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
        RwOpenGLSetTexture( RpMaterialGetTexture( instanceData.material ) )
    else:
        RwOpenGLSetTexture( None )

    # bind the toon paint to texture unit 1
    RwOpenGLSetActiveTextureUnit( 1 )
    if None != paint.gradient:
        RwOpenGLSetTexture( paint.gradient )

        RwOpenGLEnable( rwGL_NORMALIZE )

        RwOpenGLEnable( rwGL_TEXTURE1_GEN_S )
        RwOpenGLEnable( rwGL_TEXTURE1_GEN_T )
        RwOpenGLEnable( rwGL_TEXTURE1_GEN_R )

        glTexGeni( GL_S, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )
        glTexGeni( GL_T, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )
        glTexGeni( GL_R, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )

        glMatrixMode( GL_TEXTURE )
        glPushMatrix()

        # set the texture transform matrix
        glLoadIdentity()
        _rwOpenGLApplyRwMatrix( openglToonTextureTransform )
    else:
        RwOpenGLSetTexture( None )

    if 0 != instanceData.displayList:
        RWASSERT( GL_FALSE != glIsList( instanceData.displayList ) )

        # execute the display list
        glCallList( instanceData.displayList )
    elif (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
        RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

        # set up client state pointers
        RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

        RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

        RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

        RwOpenGLVASetMultiTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

        # render
        if None != instanceData.indexData:
            glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
        else:
            glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
    else:
        # set up client state pointers
        RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

        RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

        RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

        RwOpenGLVASetMultiTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

        # render
        if None != instanceData.indexData:
            glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
        else:
            glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )

        # video memory specific additions
        if None != instanceData.vidMemVertexData:
            if _rwOpenGLVertexHeapAvailable():
                _rwOpenGLVertexHeapSetNVFence( instanceData.vidMemVertexData )

    UPDATERENDERCBMETRICS(instanceData)

    if None != paint.gradient:
        RwOpenGLSetActiveTextureUnit( 1 )

        glPopMatrix()
        glMatrixMode( GL_MODELVIEW )

        RwOpenGLDisable( rwGL_TEXTURE1_GEN_S )
        RwOpenGLDisable( rwGL_TEXTURE1_GEN_T )
        RwOpenGLDisable( rwGL_TEXTURE1_GEN_R )

        RwOpenGLDisable( rwGL_NORMALIZE )

        RwOpenGLSetTexture( None )

    RwOpenGLSetActiveTextureUnit( 0 )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglToonFindFirstGlobalLight
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RpLight *
openglToonFindFirstGlobalLight()
    world: "RpWorld" = None

    cur: "RwLLLink" = None

    end: "RwLLLink" = None


    RWFUNCTION( RWSTRING( "openglToonFindFirstGlobalLight" ) )

    world = RWSRCGLOBAL(curWorld)

    cur = rwLinkListGetFirstLLLink(world.directionalLightList)
    end = rwLinkListGetTerminator(world.directionalLightList)
    while cur != end:
        light: "RpLight" = None


        light = rwLLLinkGetData( cur, RpLight, inWorld )

        # NB light may actually be a dummyTie from a enclosing ForAll
        if (None != light) and (rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS)):
            match RpLightGetType(light):
                case rpLIGHTAMBIENT:
                    # nothing
                    break

                case rpLIGHTDIRECTIONAL:
                    RWRETURN( light )
                break

                case _:
                    RWASSERT( False ); /* unsupported light type */

        # next light
        cur = rwLLLinkGetNext(cur)

    RWRETURN( None )


# ---------------------------------------------------------------------
# Function: openglToonUpdateCameraSpaceLightMatrix
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglToonUpdateCameraSpaceLightMatrix( void )
    RWFUNCTION( RWSTRING( "openglToonUpdateCameraSpaceLightMatrix" ) )

    RwMatrixSetIdentity( openglToonTextureTransform )

    # ensure dark shading if no light is present
    openglToonTextureTransform.right.x = 0.0

    if None != RWSRCGLOBAL(curWorld):
        dirLight: "RpLight" = None


        dirLight = openglToonFindFirstGlobalLight()

        if None != dirLight:
            camera: "RwCamera" = None

            cameraFrame: "RwFrame" = None

            at: "RwV3d" = None

            inverseCamLTM: "RwMatrix" = None

            transLight: "RwV3d" = None


            camera = RwCameraGetCurrentCamera()
            RWASSERT( None != camera )

            cameraFrame = RwCameraGetFrame( camera )
            RWASSERT( None != cameraFrame )

            at = RwMatrixGetAt( RwFrameGetLTM( RpLightGetFrame(dirLight) ) )

            RwMatrixInvert( inverseCamLTM, RwFrameGetLTM(cameraFrame) )

            RwV3dTransformVector( transLight, at, inverseCamLTM )

            openglToonTextureTransform.right.x = transLight.x
            openglToonTextureTransform.up.x = -transLight.y
            openglToonTextureTransform.at.x = transLight.z

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglToonMeshMinVertexQSortCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
int: "static" = None
openglToonMeshMinVertexQSortCB( const void *elem1, const void *elem2 )
    mesh1: "RxOpenGLMeshInstanceData" = None

    mesh2: "RxOpenGLMeshInstanceData" = None


    RWFUNCTION( RWSTRING( "openglToonMeshMinVertexQSortCB" ) )

    mesh1 = *(elem1)
    mesh2 = *(elem2)

    RWRETURN( mesh2.minVertexIdx - mesh1.minVertexIdx )


# ---------------------------------------------------------------------
# Function: openglToonCalculateToonTexCoords
#
# Purpose : software texture coordinate generation
#
# On entry:
#
# On exit : Returns either a pointer to the unit camera space normals
# vertex array memory, or a VAO name.
# ---------------------------------------------------------------------
static void *
openglToonCalculateToonTexCoords( const RxOpenGLMeshInstanceData *instanceData )
    lastNumVertices = 0

    normals = None

    camSpaceNormals = None

    unitCamSpaceNormals = None

    vertexData: "RwUInt8" = None

    normalIdx: "RwUInt32" = None

    oglModelViewMatrix = [None] * 16  # was GLfloat[16]

    rwModelViewMatrix: "RwMatrix" = None

    invRWModelViewMatrix: "RwMatrix" = None


    RWFUNCTION( RWSTRING( "openglToonCalculateToonTexCoords" ) )

    if instanceData.numVertices > lastNumVertices:
        if None != openglToonTexCoordsBlock:
            RwFree( openglToonTexCoordsBlock )

        if None != _rwOpenGLExt.FreeObjectBufferATI:
            if GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglToonUnitCamSpaceNormalsVAO ):
                _rwOpenGLExt.FreeObjectBufferATI( openglToonUnitCamSpaceNormalsVAO )

        if _rwOpenGLVertexHeapAvailable():
            openglToonTexCoordsBlock = RwMalloc( 2 * instanceData.numVertices * len(RwV3d), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
            RWASSERT( None != openglToonTexCoordsBlock )

            normals = openglToonTexCoordsBlock
            camSpaceNormals = normals + instanceData.numVertices

            if None != unitCamSpaceNormals:
                _rwOpenGLVertexHeapDynamicDiscard( unitCamSpaceNormals )
            unitCamSpaceNormals = _rwOpenGLVertexHeapDynamicMalloc( instanceData.numVertices * len(RwV3d), True )
            RWASSERT( None != unitCamSpaceNormals )
        else:
            openglToonTexCoordsBlock = RwMalloc( 3 * instanceData.numVertices * len(RwV3d), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
            RWASSERT( None != openglToonTexCoordsBlock )

            normals = openglToonTexCoordsBlock
            camSpaceNormals = normals + instanceData.numVertices
            unitCamSpaceNormals = camSpaceNormals + instanceData.numVertices

            if None != _rwOpenGLExt.NewObjectBufferATI:
                openglToonUnitCamSpaceNormalsVAO = _rwOpenGLExt.NewObjectBufferATI( instanceData.numVertices * len(RwV3d), None, GL_DYNAMIC_ATI )
                RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglToonUnitCamSpaceNormalsVAO ) )

        lastNumVertices = instanceData.numVertices

    # can be slow if video memory is used since we have to read from it
    vertexData = instanceData.vidMemVertexData
    if None == vertexData:
        vertexData = instanceData.sysMemVertexData
    RWASSERT( None != vertexData )

    for normalIdx in range(0, instanceData.numVertices):
        RwV3dAssign( &(normals[normalIdx]), (vertexData + instanceData.vertexStride * normalIdx + len(RwV3d)) )

    # get the model view matrix
    glGetFloatv( GL_MODELVIEW_MATRIX, oglModelViewMatrix )

    # convert it to RW format
    _rwOpenGLMatrixToRwMatrix( rwModelViewMatrix, oglModelViewMatrix )

    # invert
    RwMatrixInvert( invRWModelViewMatrix, rwModelViewMatrix )

    # transform the normals to camera space
    RwV3dTransformVectors( camSpaceNormals, normals, instanceData.numVertices, invRWModelViewMatrix )

    # normalize them
    for normalIdx in range(0, instanceData.numVertices):
        RwV3dNormalize( &(unitCamSpaceNormals[normalIdx]), &(camSpaceNormals[normalIdx]) )

    if None != _rwOpenGLExt.UpdateObjectBufferATI:
        _rwOpenGLExt.UpdateObjectBufferATI( openglToonUnitCamSpaceNormalsVAO, 0, instanceData.numVertices * len(RwV3d), unitCamSpaceNormals, GL_DISCARD_ATI )

        RWRETURN( openglToonUnitCamSpaceNormalsVAO )
    else:
        RWRETURN( unitCamSpaceNormals )
