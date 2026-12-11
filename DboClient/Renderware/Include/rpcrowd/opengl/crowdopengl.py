# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcrowd/opengl/crowdopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpcrowd/opengl/crowdopengl.c` (960 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  crowdopengl.c
#
# Purpose: RpCrowd for OpenGL
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from crowdcommon import *  # noqa: F403 (it is fine)
from crowdstaticbb import *  # noqa: F403 (it is fine)

from crowdopengl import *  # noqa: F403 (it is fine)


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

#
# NUMMATPERSEQ is the number of points in a sequence of an
# RpCrowdAnimation which are simultaneously referenced by materials
# of the crowd. This should be <= rpCROWDANIMATIONMAXSTEPS. Large
# numbers give a crowd more randomness, whereas smaller numbers might
# be more efficient.
NUMMATPERSEQ = rpCROWDANIMATIONMAXSTEPS

NUMCROWDMATERIALS = (rpCROWDANIMATIONNUMSEQ * NUMMATPERSEQ)

OPENGLCROWDSORTINDICES = lambda _idx,_in: None
MACRO_START \
{ \
temp: "RwInt32" = None
\
(_idx)[0] = (_in)[0]; \
(_idx)[1] = (_in)[1]; \
(_idx)[2] = (_in)[2]; \
if (_idx)[0] > (_idx)[1]:
    \
{ \
temp = (_idx)[0]; \
(_idx)[0] = (_idx)[1]; \
(_idx)[1] = temp; \
\
if (_idx)[1] > (_idx)[2]:
    \
{ \
temp = (_idx)[1]; \
(_idx)[1] = (_idx)[2]; \
(_idx)[2] = temp; \
if (_idx)[0] > (_idx)[1]:
    \
{ \
temp = (_idx)[0]; \
(_idx)[0] = (_idx)[1]; \
(_idx)[1] = temp; \
\
\
\
MACRO_STOP


# =====================================================================
# Module specific type definitions
# =====================================================================
_rpOpenGLCrowdInstanceRow = struct _rpOpenGLCrowdInstanceRow
@dataclass  # was a struct
class _rpOpenGLCrowdInstanceRow:
    self.mesh: "RxOpenGLMeshInstanceData" = None

    self.rowIdx: "RwUInt32" = None


# =====================================================================
# Static variables
# =====================================================================
openglCrowdInstanceRenderRow = [None] * NUMCROWDMATERIALS  # was _rpOpenGLCrowdInstanceRow[NUMCROWDMATERIALS]

openglCrowdNumRows: "RwUInt32" = None


# =====================================================================
# Global variables
# =====================================================================
_rpCrowdDeviceDataSize = len( rpCrowdStaticBB )



# =====================================================================
# Static function prototypes
# =====================================================================
static RxPipeline *
openglCrowdPipeCreate( void )

void: "static" = None
openglCrowdRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )

static RpCrowd *
_rpCrowdOpenGLStaticBBCreate( RpCrowd *crowd, rpCrowdStaticBB *staticBB, RwUInt32 numMatPerSeq )

int: "static" = None
openglCrowdSortTriangles( const void *pA, const void *pB )

int: "static" = None
openglCrowdInstanceMeshMaterialSort( const void *pA, const void *pB )

static RpCrowd *
_rpOpenGLCrowdStaticBBSetTextures( RpCrowd *crowd, rpCrowdStaticBB *staticBB )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpCrowdDeviceOpen
#
# Purpose : Create a platform specific crowd pipeline.
#
# On entry: Nothing.
#
# On exit : RwBool, TRUE if successful, FALSE otherwise.
# ---------------------------------------------------------------------
RwBool
_rpCrowdDeviceOpen( void )
    engineData: "CrowdEngineData" = None


    RWFUNCTION( RWSTRING( "_rpCrowdDeviceOpen" ) )

    engineData = CROWDENGINEGETDATA( RwEngineInstance )
    RWASSERT( None != engineData )

    engineData.pipe = openglCrowdPipeCreate()
    if None == engineData.pipe:
        RWRETURN( False )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpCrowdDeviceClose
#
# Purpose : Destroy the platform specific crowd pipeline.
#
# On entry: Nothing.
#
# On exit : RwBool, TRUE if successful, FALSE otherwise.
# ---------------------------------------------------------------------
RwBool
_rpCrowdDeviceClose( void )
    engineData: "CrowdEngineData" = None


    RWFUNCTION( RWSTRING( "_rpCrowdDeviceClose" ) )

    engineData = CROWDENGINEGETDATA( RwEngineInstance )
    RWASSERT( None != engineData )

    if None != engineData.pipe:
        RxPipelineDestroy( engineData.pipe )
        engineData.pipe = None

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpCrowdDeviceInitCrowd
#
# Purpose : Create platform specific data when a crowd is constructed.
#
# On entry: crowd - Pointer to RpCrowd.
#
# On exit : Pointer to RpCrowd, or NULL if failed.
# ---------------------------------------------------------------------
RpCrowd *
_rpCrowdDeviceInitCrowd( RpCrowd *crowd )
    staticBB: "rpCrowdStaticBB" = None


    RWFUNCTION( RWSTRING( "_rpCrowdDeviceInitCrowd" ) )

    RWASSERT( None != crowd )

    staticBB = CROWDGETDEVICEDATA( crowd )
    RWASSERT( None != staticBB )

    if None == _rpCrowdOpenGLStaticBBCreate( crowd, staticBB, NUMMATPERSEQ ):
        RWRETURN( None )

    staticBB.atomic.pipeline = CROWDENGINEGETDATA( RwEngineInstance ).pipe
    RWASSERT( None != staticBB.atomic.pipeline )

    RWRETURN( crowd )


# ---------------------------------------------------------------------
# Function: _rpCrowdDeviceDeInitCrowd
#
# Purpose : Destroy any platform specific data for a crowd.
#
# On entry: crowd - Pointer to RpCrowd.
#
# On exit : RwBool, TRUE if successful, FALSE otherwise.
# ---------------------------------------------------------------------
RwBool
_rpCrowdDeviceDeInitCrowd( RpCrowd *crowd )
    staticBB: "rpCrowdStaticBB" = None


    RWFUNCTION( RWSTRING( "_rpCrowdDeviceDeInitCrowd" ) )

    RWASSERT( None != crowd )

    staticBB = CROWDGETDEVICEDATA( crowd )
    RWASSERT( None != staticBB )

    _rpCrowdStaticBBDestroy( crowd, staticBB )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpCrowdDeviceRenderCrowd
#
# Purpose : Initialize and render platform specific crowd.
#
# On entry: crowd - Pointer to RpCrowd.
#
# On exit : Pointer to RpCrowd, or NULL if failed.
# ---------------------------------------------------------------------
RpCrowd *
_rpCrowdDeviceRenderCrowd( RpCrowd *crowd )
    staticBB: "rpCrowdStaticBB" = None


    RWFUNCTION( RWSTRING( "_rpCrowdDeviceRenderCrowd" ) )

    RWASSERT( None != crowd )

    staticBB = CROWDGETDEVICEDATA( crowd )
    RWASSERT( None != staticBB )

    _rpOpenGLCrowdStaticBBSetTextures( crowd, staticBB )

    # render the atomic
    RpAtomicRender( staticBB.atomic )

    RWRETURN( crowd )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglCrowdPipeCreate
#
# Purpose : Create the OpenGL crowd pipeline, with a custom render callback.
#
# On entry: Nothing.
#
# On exit : Pointer to RxPipeline containing the new pipeline.
# ---------------------------------------------------------------------
static RxPipeline *
openglCrowdPipeCreate( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "openglCrowdPipeCreate" ) )

    pipe = RxPipelineCreate()
    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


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

                RxOpenGLAllInOneSetRenderCallBack( pipeNode, openglCrowdRenderCB )

                RWRETURN( pipe )

        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: openglCrowdRenderCB
#
# Purpose : Custom render callback for OpenGL crowds. Does not use the
# split textures as defined in the default. Instead makes use
# of the GL_TEXTURE matrix mode to move across a single texture.
#
# On entry: repEntry - Pointer to RwResEntry containing the resource arena
# entry to be rendered.
#
# object - Void pointer to the object to be rendered.
#
# type - Constant RwUInt8 containing rpATOMIC or rwSECTORATOMIC.
#
# flags - Constant RwUInt32 containing geometry flags.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglCrowdRenderCB( RwResEntry *repEntry, void *object __RWUNUSED__, const RwUInt8 type __RWUNUSED__, const RwUInt32 flags )
    static RwReal texMatrix[16] =
        1.0, 0.0, 0.0, 0.0,
        0.0, 1.0, 0.0, 0.0,
        0.0, 0.0, 1.0, 0.0,
        0.0, 0.0, 0.0, 1.0

    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    oldAlphaTest: "RwAlphaTestFunction" = None

    oldAlphaRef: "RwInt32" = None

    numMeshes: "RwUInt16" = None

    idx: "RwUInt16" = None

    invNumRows: "RwReal" = None

    lastRowRendered: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "openglCrowdRenderCB" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    # let's pretend to be a PS2
    _rwOpenGLGetRenderState( rwRENDERSTATEALPHATESTFUNCTION, (void *)&oldAlphaTest )
    _rwOpenGLGetRenderState( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)&oldAlphaRef )

    _rwOpenGLSetRenderState( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATER )
    _rwOpenGLSetRenderState( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)128 )

    numMeshes = resEntryHeader.numMeshes

    # preprocess the meshes to avoid material changes
    for idx in range(0, numMeshes):
        openglCrowdInstanceRenderRow[idx].mesh = instanceData + idx

    invNumRows = (1.0) / openglCrowdNumRows

    qsort( openglCrowdInstanceRenderRow, numMeshes, len(_rpOpenGLCrowdInstanceRow), openglCrowdInstanceMeshMaterialSort )

    # reset the instanceData pointer
    instanceData = openglCrowdInstanceRenderRow[0].mesh

    if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
        RwOpenGLSetTexture( RpMaterialGetTexture( instanceData.material ) )
    else:
        RwOpenGLSetTexture( None )

    idx = 0
    lastRowRendered = 0xFFFF

    # #if defined(RWDEBUG)
    if True:  # scoped block (python does not have those, so here is an if)
        curOpenGLMatrixMode: "GLint" = None


        glGetIntegerv( GL_MATRIX_MODE, curOpenGLMatrixMode )
        RWASSERT( GL_MODELVIEW == curOpenGLMatrixMode )
    # #endif /* defined(RWDEBUG) */

    # change to texture matrix stack
    glMatrixMode( GL_TEXTURE )
    glPushMatrix()

    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            vertexAlphaEnabled = True
        else:
            vertexAlphaEnabled = False
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )

        if False != RwOpenGLIsEnabled( rwGL_LIGHTING ):
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # texture matrix
        if lastRowRendered != openglCrowdInstanceRenderRow[idx].rowIdx:
            # note the difference here between OpenGL and D3D8
            # OpenGL's texture coordinates s, t, r, q are defined such that
            # q = 1 unless the developer explicitly specifies it's value
            # in D3D8, the homogeneous coordinate appears to be the first available
            # thus, in D3D8 the matrix required changes in elements (2,2) and (3,2)
            # whereas OpenGL required changes in elements (2,2) and (4,2) (not yet
            # taking into account the tranposition of the matrices).
            texMatrix[5] = invNumRows
            texMatrix[13] = (openglCrowdInstanceRenderRow[idx].rowIdx) * invNumRows

            glLoadMatrixf( texMatrix )

            lastRowRendered = openglCrowdInstanceRenderRow[idx].rowIdx

        if 0 != instanceData.displayList:
            RWASSERT( GL_FALSE != glIsList( instanceData.displayList ) )

            # execute the display list
            glCallList( instanceData.displayList )
        elif (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
        else:
            # set up client state pointers
            RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

            RwOpenGLVASetNormal( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.normal )

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

            RwOpenGLVASetTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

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

        # next RxOpenGLMeshInstanceData pointer
        idx += 1
        instanceData = openglCrowdInstanceRenderRow[idx].mesh

    glPopMatrix()

    # go back to modelview matrix stack
    glMatrixMode( GL_MODELVIEW )

    # restore previous alpha test
    _rwOpenGLSetRenderState( rwRENDERSTATEALPHATESTFUNCTION, oldAlphaTest )
    _rwOpenGLSetRenderState( rwRENDERSTATEALPHATESTFUNCTIONREF, oldAlphaRef )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rpCrowdOpenGLStaticBBCreate
#
# Purpose : Custom OpenGL instancing of crowds, based on _rpCrowdStaticBBCreate
# but not splitting the crowd textures, and including a tri-sort.
#
# On entry: crowd - Pointer to RpCrowd.
#
# staticBB - Pointer to rpCrowdStaticBB.
#
# numMatPerSeq - RwUInt32 containing the  number of materials
# per sequence.
#
# On exit : Pointer to RpCrowd, or NULL if failed.
# ---------------------------------------------------------------------
static RpCrowd *
_rpCrowdOpenGLStaticBBCreate( RpCrowd *crowd, rpCrowdStaticBB *staticBB, RwUInt32 numMatPerSeq )
    numMaterials: "RwUInt32" = None

    crowdGeom: "RpGeometry" = None

    frame: "RwFrame" = None

    baseFrame: "RwFrame" = None

    numMeshes: "RwUInt32" = None

    mesh: "RpMesh" = None


    RWFUNCTION( RWSTRING( "_rpCrowdOpenGLStaticBBCreate" ) )

    RWASSERT( None != crowd )
    RWASSERT( None != staticBB )

    # initialize
    staticBB.splitTextures = None
    staticBB.materials = None
    staticBB.atomic = None
    staticBB.numMatPerSeq = numMatPerSeq
    numMaterials = numMatPerSeq * rpCROWDANIMATIONNUMSEQ

    # difference from default: no split textures

    # create material array for animation cyling
    staticBB.materials = _rpCrowdStaticBBCreateCrowdMaterials(numMaterials)
    if None == staticBB.materials:
        _rpCrowdStaticBBDestroy( crowd, staticBB )
        RWRETURN( None )

    # Create the crowd atomic and geometry
    staticBB.atomic = RpAtomicCreate()
    if None == staticBB.atomic:
        _rpCrowdStaticBBDestroy( crowd, staticBB )
        RWRETURN( None )

    crowdGeom = _rpCrowdStaticBBCreateCrowdGeometry(crowd)
    if None == crowdGeom:
        _rpCrowdStaticBBDestroy( crowd, staticBB )
        RWRETURN( None )

    # randomly assign materials to the billboards
    _rpCrowdStaticBBAssignCrowdMaterials( staticBB.materials, numMaterials, crowdGeom )

    # now that materials have been assigned we can unlock
    RpGeometryUnlock(crowdGeom)

    # difference from default: triangles sorted
    numMeshes = crowdGeom.mesh.numMeshes
    mesh = (crowdGeom.mesh + 1)
    while numMeshes -= 1:
        qsort( mesh.indices, (mesh.numIndices / 3), (3 * len(RxVertexIndex)), openglCrowdSortTriangles )

    # new billboard atomic needs its own frame
    frame = RwFrameCreate()
    if None == frame:
        RpGeometryDestroy(crowdGeom)
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN( None )

    # copy the LTM from the base geometry
    RWASSERT( None != crowd.param.base )
    baseFrame = RpAtomicGetFrame(crowd.param.base)
    if None != baseFrame:
        *RwFrameGetMatrix(frame) = *RwFrameGetLTM(baseFrame)
    else:
        RwMatrixSetIdentity( RwFrameGetMatrix(frame) )

    # setup atomic
    RwFrameUpdateObjects(frame)
    RpAtomicSetFrame(staticBB.atomic, frame)
    RpAtomicSetGeometry(staticBB.atomic, crowdGeom, 0)
    RpGeometryDestroy(crowdGeom)

    RWRETURN( crowd )


# ---------------------------------------------------------------------
# Function: openglCrowdSortTriangles
#
# Purpose : qsort callback to sort triangles.
#
# On entry: pA - Constant void pointer to the first data to sort.
#
# pB - Constant void pointer to the seconda data to sort.
#
# On exit : Signed integer indicating the need to swap data.
# ---------------------------------------------------------------------
int: "static" = None
openglCrowdSortTriangles( const void *pA, const void *pB )
    sortedIndexA = [None] * 3  # was RwInt32[3]

    sortedIndexB = [None] * 3  # was RwInt32[3]


    RWFUNCTION( RWSTRING( "openglCrowdSortTriangles" ) )

    OPENGLCROWDSORTINDICES( sortedIndexA, pA )
    OPENGLCROWDSORTINDICES( sortedIndexB, pB )

    if sortedIndexA[0] == sortedIndexB[0]:
        if sortedIndexA[1] == sortedIndexB[1]:
            RWRETURN( sortedIndexA[2] - sortedIndexB[2] )

        RWRETURN( sortedIndexA[1] - sortedIndexB[1] )
    else:
        RWRETURN( sortedIndexA[0] - sortedIndexB[0] )


# ---------------------------------------------------------------------
# Function: openglCrowdInstanceMeshMaterialSort
#
# Purpose : qsort callback to sort materials.
#
# On entry: pA - Constant void pointer to the first data to sort.
#
# pB - Constant void pointer to the seconda data to sort.
#
# On exit : Signed integer indicating the need to swap data.
# ---------------------------------------------------------------------
int: "static" = None
openglCrowdInstanceMeshMaterialSort( const void *pA, const void *pB )
    elem1: "_rpOpenGLCrowdInstanceRow" = None

    elem2: "_rpOpenGLCrowdInstanceRow" = None


    RWFUNCTION( RWSTRING( "openglCrowdInstanceMeshMaterialSort" ) )

    elem1 = pA
    elem2 = pB

    # sort by texture
    RWRETURN( (elem1.rowIdx) - (elem2.rowIdx) )


# ---------------------------------------------------------------------
# Function: _rpOpenGLCrowdStaticBBSetTextures
#
# Purpose : Custom OpenGL setting of crowd textured, based on the default
# _rpCrowdStaticBBSetTextures. Does not use the split textures
# and initializes other variables used in the render callback.
#
# On entry: crowd - Pointer to RpCrowd.
#
# staticBB - Pointer to rpCrowdStaticBB.
#
# On exit : Pointer to RpCrowd, or NULL if failed.
# ---------------------------------------------------------------------
static RpCrowd *
_rpOpenGLCrowdStaticBBSetTextures( RpCrowd *crowd, rpCrowdStaticBB *staticBB )
    anim: "RpCrowdAnimation" = None

    cycle: "RwUInt32" = None

    mapping: "RwReal" = None

    i: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rpOpenGLCrowdStaticBBSetTextures" ) )

    RWASSERT( None != crowd )
    RWASSERT( None != staticBB )

    # get current animation
    RWASSERT( None != crowd.param.anims )
    RWASSERT( crowd.currAnim < crowd.param.numAnims )
    anim = crowd.param.anims[crowd.currAnim]
    RWASSERT( None != anim )

    # get current textures
    # difference from default: no split textures
    RWASSERT( crowd.currTexture < crowd.param.numTextures )

    # find the cycle number within the animation sequence
    RWASSERT( crowd.currAnimTime >= 0.0 )
    RWASSERT( crowd.currAnimTime <= anim.duration )
    cycle = RwInt32FromRealMacro( (crowd.currAnimTime / anim.duration) * anim.numSteps )

    # set current textures on all the materials
    mapping = anim.numSteps / staticBB.numMatPerSeq

    for i in range(0, staticBB.numMatPerSeq):
        step: "RwInt32" = None

        j: "RwInt32" = None


        # map to frame index in sequences array
        step = RwInt32FromRealMacro(i * mapping) + cycle
        if step >= anim.numSteps:
            step -= anim.numSteps

        # set material textures for current step of each sequence
        for j in range(0, rpCROWDANIMATIONNUMSEQ):
            iMat: "RwInt32" = None

            iRow: "RwInt32" = None


            iMat = i * rpCROWDANIMATIONNUMSEQ + j

            iRow = anim.sequences[step][j]

            # difference from default
            openglCrowdInstanceRenderRow[iMat].rowIdx = iRow

            RpMaterialSetTexture( staticBB.materials[iMat], crowd.param.textures[crowd.currTexture] )

    # difference from default
    # current number of rows to render
    openglCrowdNumRows = crowd.param.numTexRows

    RWRETURN( crowd )
