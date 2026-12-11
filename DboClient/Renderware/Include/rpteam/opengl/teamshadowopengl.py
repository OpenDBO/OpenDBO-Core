# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamshadowopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamshadowopengl.c` (697 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamshadowopengl.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpteam import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)
from teampipes import *  # noqa: F403 (it is fine)
from teamshadow import *  # noqa: F403 (it is fine)
from teamplayer import *  # noqa: F403 (it is fine)

from teamopengl import *  # noqa: F403 (it is fine)
from teamskinopengl import *  # noqa: F403 (it is fine)
from teamshadowopengl import *  # noqa: F403 (it is fine)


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


# =====================================================================
# Static variables
# =====================================================================
openglTeamStaticShadowPipeIdx = TEAMPIPENULL

openglTeamSkinShadowPipeIdx = TEAMPIPENULL


# =====================================================================
# Global variables
# =====================================================================
RwBool: "extern" = None
_rwOpenGLSetRenderState( RwRenderState state, void *param )


# =====================================================================
# Static function prototypes
# =====================================================================
static RxPipeline *
openglTeamCreateStaticShadowPipeline( void )

void: "static" = None
openglTeamStaticShadowRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpTeamShadowPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpTeamShadowPipelineCreate( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpTeamShadowPipelineCreate" ) )

    pipe = openglTeamCreateStaticShadowPipeline()
    if None != pipe:
        openglTeamStaticShadowPipeIdx = _rpTeamPipeAddPipeDefinition( pipe, None, None )

        _rpTeamOpenGLSetRenderPipeline( pipe, TEAMOPENGLPIPEID_STATIC_SHADOW )

    pipe = _rpSkinOpenGLPipelineCreate( rpSKINTYPEGENERIC, _rpTeamOpenGLSkinAllInOneRenderCB )
    if None != pipe:
        allinoneNodeDef: "RxNodeDefinition" = None

        pipeNode: "RxPipelineNode" = None


        allinoneNodeDef = RxNodeDefinitionGetOpenGLAtomicAllInOne()
        RWASSERT( None != allinoneNodeDef )

        pipeNode = RxPipelineFindNodeByName( pipe, allinoneNodeDef.name, None, None )
        RWASSERT( None != pipeNode )

        # overload the skin reinstance callback
        if None == _rpTeamOpenGLSkinDefaultReinstanceCB:
            _rpTeamOpenGLSkinDefaultReinstanceCB = RxOpenGLAllInOneGetReinstanceCallBack( pipeNode )
        RxOpenGLAllInOneSetReinstanceCallBack( pipeNode, _rpTeamOpenGLSkinAllInOneAtomicReinstanceCB )

        # shadows aren't lit
        RxOpenGLAllInOneSetLightingCallBack(pipeNode,None)

        # replace the render callback
        RxOpenGLAllInOneSetRenderCallBack( pipeNode, _rpTeamOpenGLSkinShadowRenderCB )

        openglTeamSkinShadowPipeIdx = _rpTeamPipeAddPipeDefinition( pipe, None, None )

        _rpTeamOpenGLSetRenderPipeline( pipe, TEAMOPENGLPIPEID_SKINNED_SHADOW )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpTeamShadowPipelineDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpTeamShadowPipelineDestroy( void )
    RWFUNCTION( RWSTRING( "_rpTeamShadowPipelineDestroy" ) )

    if TEAMPIPENULL != openglTeamStaticShadowPipeIdx:
        _rpTeamPipeRemovePipeDefinition( openglTeamStaticShadowPipeIdx )
        openglTeamStaticShadowPipeIdx = TEAMPIPENULL

        _rpTeamOpenGLSetRenderPipeline( None, TEAMOPENGLPIPEID_STATIC_SHADOW )

    if TEAMPIPENULL != openglTeamSkinShadowPipeIdx:
        _rpTeamPipeRemovePipeDefinition( openglTeamSkinShadowPipeIdx )
        openglTeamSkinShadowPipeIdx = TEAMPIPENULL

        _rpTeamOpenGLSetRenderPipeline( None, TEAMOPENGLPIPEID_SKINNED_SHADOW )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rpTeamShadowGetPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpTeamShadowGetPipeline( RpTeamElementType type, RwBool __RWUNUSED__ allInOne )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpTeamShadowGetPipeline" ) )

    pipe = None
    if rpTEAMELEMENTSTATIC == type:
        pipe = _rpTeamPipeGetPipeline( openglTeamStaticShadowPipeIdx )
    elif rpTEAMELEMENTSKINNED == type:
        pipe = _rpTeamPipeGetPipeline( openglTeamSkinShadowPipeIdx )

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: _rpTeamOpenGLSkinShadowRenderCB
#
# Purpose :
#
# On entry: repEntry - Pointer to RwResEntry.
#
# object - Void pointer to the object.
#
# type - Constant RwUInt32 containing rpATOMIC or rwSECTORATOMIC.
#
# flags - Constant RwUInt32 containing RpGeometryFlag's or RpWorldFlag's.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rpTeamOpenGLSkinShadowRenderCB( RwResEntry *repEntry, void *object __RWUNUSEDRELEASE__, const RwUInt8 type __RWUNUSED__, const RwUInt32 flags )
    shadowData: "RpTeamShadowRenderData" = None

    numShadows: "RwUInt32" = None

    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    player: "RpTeamPlayer" = None

    shadowMatrix: "RwMatrix" = None

    shadowRight: "RwV3d" = None

    shadowUp: "RwV3d" = None

    shadowAt: "RwV3d" = None

    shadowPos: "RwV3d" = None

    projPlaneNormal: "RwV3d" = None

    projPlaneD: "RwReal" = None

    idx: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rpTeamOpenGLSkinShadowRenderCB" ) )

    RWASSERT( None != repEntry )
    RWASSERT( None != object )

    shadowData = _rpTeamShadowGetCurrentShadowData()
    RWASSERT( None != shadowData )

    numShadows = shadowData.renderNumShadows
    if 0 == numShadows:
        RWRETURNVOID()

    # get the res entry header
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    RwOpenGLDisable( rwGL_LIGHTING )
    RwOpenGLDisable( rwGL_COLOR_MATERIAL )
    RwOpenGLSetTexture( None )
    _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )

    # enable the stencil buffer
    _rwOpenGLSetRenderState( rwRENDERSTATESTENCILENABLE, True )
    _rwOpenGLSetRenderState( rwRENDERSTATESTENCILPASS, rwSTENCILOPERATIONREPLACE )
    _rwOpenGLSetRenderState( rwRENDERSTATESTENCILFUNCTION, rwSTENCILFUNCTIONNOTEQUAL )
    _rwOpenGLSetRenderState( rwRENDERSTATESTENCILFUNCTIONREF, (void *)1 )

    # get some data for the shadows
    player = _rpTeamPlayerGetCurrentPlayer()
    RWASSERT( None != player )

    shadowRight = RwMatrixGetRight( shadowMatrix )
    RWASSERT( None != shadowRight )

    shadowUp = RwMatrixGetUp( shadowMatrix )
    RWASSERT( None != shadowUp )

    shadowAt = RwMatrixGetAt( shadowMatrix )
    RWASSERT( None != shadowAt )

    shadowPos = RwMatrixGetPos( shadowMatrix )
    RWASSERT( None != shadowPos )

    projPlaneNormal = &(shadowData.localPlaneNormal.v3d.v)

    projPlaneD = RwV3dDotProduct( projPlaneNormal, &(shadowData.localPlanePos.v3d.v) )

    for idx in range(0, numShadows):
        projShad: "RwV3d" = None

        numMeshes: "RwUInt16" = None


        # calculate the shadow transform matrix
        projShad = &(shadowData.localProjection[idx].v3d.v)

        shadowRight.x = 1.0 - projPlaneNormal.x * projShad.x
        shadowRight.y = - projPlaneNormal.x * projShad.y
        shadowRight.z = - projPlaneNormal.x * projShad.z
        shadowUp.x = - projPlaneNormal.y * projShad.x
        shadowUp.y = 1.0 - projPlaneNormal.y * projShad.y
        shadowUp.z = - projPlaneNormal.y * projShad.z
        shadowAt.x = - projPlaneNormal.z * projShad.x
        shadowAt.y = - projPlaneNormal.z * projShad.y
        shadowAt.z = 1.0 - projPlaneNormal.z * projShad.z
        shadowPos.x = projPlaneD * projShad.x
        shadowPos.y = projPlaneD * projShad.y
        shadowPos.z = projPlaneD * projShad.z

        RwMatrixUpdate( shadowMatrix )

        glPushMatrix()
        _rwOpenGLApplyRwMatrix( shadowMatrix )

        glColor4f( 0.0, 0.0, 0.0, shadowData.renderValues[idx] )

        # get the instanced data
        instanceData = (resEntryHeader + 1)
        RWASSERT( None != instanceData )

        numMeshes = resEntryHeader.numMeshes
        while numMeshes -= 1:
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

                RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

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
            instanceData += 1

        glPopMatrix()

    # disable the stencil buffer
    _rwOpenGLSetRenderState( rwRENDERSTATESTENCILENABLE, False )

    RWRETURNVOID()



# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglTeamCreateStaticShadowPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RxPipeline *
openglTeamCreateStaticShadowPipeline( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "openglTeamCreateStaticShadowPipeline" ) )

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

                RxOpenGLAllInOneSetLightingCallBack( pipeNode, None )

                RxOpenGLAllInOneSetRenderCallBack( pipeNode, openglTeamStaticShadowRenderCB )

                RWRETURN( pipe )

        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: openglTeamStaticShadowRenderCB
#
# Purpose :
#
# On entry: repEntry - Pointer to RwResEntry.
#
# object - Void pointer to the object.
#
# type - Constant RwUInt32 containing rpATOMIC or rwSECTORATOMIC.
#
# flags - Constant RwUInt32 containing RpGeometryFlag's or RpWorldFlag's.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
openglTeamStaticShadowRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )
    shadowData: "RpTeamShadowRenderData" = None

    numShadows: "RwUInt32" = None

    atomic: "RpAtomic" = None

    atomicFrame: "RwFrame" = None

    atomicLTM: "RwMatrix" = None

    invAtomicLTM: "RwMatrix" = None

    savedLocalNormal: "RwV3d" = None

    savedLocalPosition: "RwV3d" = None

    savedLocalProj = [None] * rpTEAMMAXNUMSHADOWS  # was RwV3d[rpTEAMMAXNUMSHADOWS]

    idx: "RwUInt32" = None

    matrixOtho: "RwMatrix" = None

    invOrtho: "RwMatrix" = None

    inverseLTM: "RwMatrix" = None


    RWFUNCTION( RWSTRING( "openglTeamStaticShadowRenderCB" ) )

    RWASSERT( None != repEntry )
    RWASSERT( None != object )

    shadowData = _rpTeamShadowGetCurrentShadowData()
    RWASSERT( None != shadowData )

    numShadows = shadowData.renderNumShadows
    if 0 == numShadows:
        RWRETURNVOID()

    # The Team plugin doesn't compute shadows correctly for the static case.
    # Reproject from world to local space, write it into the RpTeamShadowRenderData
    # struct for rendering (so we can share the skinning render callback) and then
    # restore the old local projection data in case it is used elsewhere.
    atomic = object

    atomicFrame = RpAtomicGetFrame( atomic )
    RWASSERT( None != atomicFrame )

    atomicLTM = TeamFrameGetLTM( atomicFrame )
    RWASSERT( None != atomicLTM )

    TeamMatrixInvert( invAtomicLTM, atomicLTM )

    # if the LTM is not orthonormal...
    if 0 == ( rwMATRIXTYPEORTHONORMAL & rwMatrixGetFlags(atomicLTM) ):
        RwMatrixOrthoNormalize(matrixOtho, atomicLTM)

        TeamMatrixInvert(invOrtho, matrixOtho)

        inverseLTM = invOrtho
    else:
        inverseLTM = invAtomicLTM

    # local normals...
    savedLocalNormal = shadowData.localPlaneNormal.v3d.v

    TeamV3dTransformVectors( &(shadowData.localPlaneNormal.v3d.v), &(shadowData.worldPlaneNormal.v3d.v), invAtomicLTM )

    TeamV3dNormalize( &(shadowData.localPlaneNormal.v3d.v), &(shadowData.localPlaneNormal.v3d.v) )

    # local positions...
    savedLocalPosition = shadowData.localPlanePos.v3d.v

    TeamV3dTransformPoints( &(shadowData.localPlanePos.v3d.v), &(shadowData.worldPlanePos.v3d.v), invAtomicLTM )

    # local projections...
    for idx in range(0, shadowData.renderNumShadows):
        savedLocalProj[idx] = shadowData.localProjection[idx].v3d.v

        TeamV3dTransformVectors( &(shadowData.localProjection[idx].v3d.v), &(shadowData.worldProjection[idx].v3d.v), inverseLTM )

    # static projection complete... now we can use the skinning shadow callback
    _rpTeamOpenGLSkinShadowRenderCB( repEntry, object, type, flags )

    # restore the saved local projection data
    shadowData.localPlaneNormal.v3d.v = savedLocalNormal
    shadowData.localPlanePos.v3d.v = savedLocalPosition
    for idx in range(0, shadowData.renderNumShadows):
        shadowData.localProjection[idx].v3d.v = savedLocalProj[idx]

    RWRETURNVOID()
