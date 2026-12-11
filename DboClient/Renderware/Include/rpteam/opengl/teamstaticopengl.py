# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamstaticopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamstaticopengl.c` (470 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamstaticopengl.c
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
from teampipes import *  # noqa: F403 (it is fine)
from teamstatic import *  # noqa: F403 (it is fine)
from teamplayer import *  # noqa: F403 (it is fine)

from teamopengl import *  # noqa: F403 (it is fine)
from teamstaticopengl import *  # noqa: F403 (it is fine)
from teamrenderopengl import *  # noqa: F403 (it is fine)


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
openglTeamStaticPipeIdx = TEAMPIPENULL


# =====================================================================
# Global variables
# =====================================================================
RwBool: "extern" = None
_rwOpenGLSetRenderState( RwRenderState state, void *param )


# =====================================================================
# Static function prototypes
# =====================================================================
static RxPipeline *
openglTeamCreateStaticPipeline( void )

void: "static" = None
openglTeamAllInOneStaticRenderCB( RwResEntry *repEntry, void *object __RWUNUSED__, const RwUInt8 type __RWUNUSED__, const RwUInt32 flags )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpTeamStaticCustomPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpTeamStaticCustomPipelineCreate( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpTeamStaticCustomPipelineCreate" ) )

    pipe = openglTeamCreateStaticPipeline()
    if None != pipe:
        openglTeamStaticPipeIdx = _rpTeamPipeAddPipeDefinition( pipe, None, None )

        _rpTeamOpenGLSetRenderPipeline( pipe, TEAMOPENGLPIPEID_STATIC )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpTeamStaticCustomPipelineDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpTeamStaticCustomPipelineDestroy( void )
    RWFUNCTION( RWSTRING( "_rpTeamStaticCustomPipelineDestroy" ) )

    if TEAMPIPENULL != openglTeamStaticPipeIdx:
        _rpTeamPipeRemovePipeDefinition( openglTeamStaticPipeIdx )
        openglTeamStaticPipeIdx = TEAMPIPENULL

        _rpTeamOpenGLSetRenderPipeline( None, TEAMOPENGLPIPEID_STATIC )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rpTeamStaticGetCustomPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpTeamStaticGetCustomPipeline( void )
    RWFUNCTION( RWSTRING( "_rpTeamStaticGetCustomPipeline" ) )

    RWRETURN( _rpTeamPipeGetPipeline( openglTeamStaticPipeIdx ) )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglTeamCreateStaticPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RxPipeline *
openglTeamCreateStaticPipeline( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "openglTeamCreateStaticPipeline" ) )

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
                if None != pipeNode:
                    # we want Team to handle all the lighting
                    RxOpenGLAllInOneSetLightingCallBack(pipeNode,_rwOpenGLTeamLightingCB)

                    RxOpenGLAllInOneSetRenderCallBack( pipeNode, openglTeamAllInOneStaticRenderCB )

                    RWRETURN( pipe )

        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: openglTeamAllInOneStaticRenderCB
#
# Purpose : Team all-in-one static geometry render callback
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
void: "static" = None
openglTeamAllInOneStaticRenderCB( RwResEntry *repEntry, void *object __RWUNUSED__, const RwUInt8 type __RWUNUSED__, const RwUInt32 flags )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "openglTeamAllInOneStaticRenderCB" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        savedMatColor: "RwRGBA" = None

        playerMatColor: "RwRGBA" = None

        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None


        RWASSERT( None != instanceData.material )

        savedMatColor = *(RpMaterialGetColor( instanceData.material ))

        playerMatColor = *RpTeamMaterialGetPlayerColor( instanceData.material, _rpTeamPlayerGetCurrentPlayer())

        matColor = playerMatColor
        RWASSERT( None != matColor )

        RpMaterialSetColor( instanceData.material, matColor )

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

        # bind or unbind textures
        if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
            RwOpenGLSetTexture( RpMaterialGetTexture( instanceData.material ) )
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

        RpMaterialSetColor( instanceData.material, savedMatColor )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    RWRETURNVOID()
