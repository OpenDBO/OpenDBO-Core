# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpltmap/opengl/pipes.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpltmap/opengl/pipes.c` (2826 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  pipes.c
#
# Purpose: Lightmaps OpenGL Implementation
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpltmap import *  # noqa: F403 (it is fine)
from pipes import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================

OPENGLLTMAPATOMICPIPEIDX = (0)
OPENGLLTMAPWORLDSECTORPIPEIDX = (1)

openglLtMapPipeline = lambda _idx: None
(_rpLtMapGlobals.platformPipes[_idx])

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
# typedef void (*openglLtMapRenderLightMapOnlyFn)( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )

# typedef void (*openglLtMapRenderWithLightMapFn)( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )

# typedef void (*openglLtMapRenderWithLightMapVertexColorFn)( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )


# =====================================================================
# Static variables
# =====================================================================
renderLtMapOnlyFn = \
None

renderWithLtMapFn = \
None

renderWithLtMapVertexColorFn = \
None


# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================
static RxPipeline *
openglLtMapPipelineCreate( const RwInt32 type )

void: "static" = None
openglLtMapRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )

void: "static" = None
openglLtMapRenderBaseTextureOnly( RwResEntry *repEntry, const RwUInt8 flags, const RwBool lightingEnabled )

static RwTexture *
openglLtMapGetLightMapTexture( void *object, const RwUInt8 type )

void: "static" = None
openglLtMapRenderLightmapOnlyNoADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )

void: "static" = None
openglLtMapRenderLightmapOnlyADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )

void: "static" = None
openglLtMapRenderWithLightmapMP( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )

void: "static" = None
openglLtMapRenderWithLightmapMT( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )

void: "static" = None
openglLtMapRenderWithLightMapVertexColorMPNoADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )

void: "static" = None
openglLtMapRenderWithLightMapVertexColorMPADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )


void: "static" = None
openglLtMapRenderWithLightMapVertexColorMTADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpLtMapPlatformPipelinesCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpLtMapPlatformPipelinesCreate( void )
    RWFUNCTION( RWSTRING( "_rpLtMapPlatformPipelinesCreate" ) )

    openglLtMapPipeline( OPENGLLTMAPATOMICPIPEIDX ) = openglLtMapPipelineCreate( rpATOMIC )

    openglLtMapPipeline( OPENGLLTMAPWORLDSECTORPIPEIDX ) = openglLtMapPipelineCreate( rwSECTORATOMIC )

    if (None == openglLtMapPipeline( OPENGLLTMAPATOMICPIPEIDX )) or (None == openglLtMapPipeline( OPENGLLTMAPWORLDSECTORPIPEIDX )):
        _rpLtMapPlatformPipelinesDestroy()
        RWRETURN( False )

    # rendering pipeline for lightmaps only
    renderLtMapOnlyFn = openglLtMapRenderLightmapOnlyNoADD
    if False != _rwOpenGLExt.TextureEnvAddARB:
        renderLtMapOnlyFn = openglLtMapRenderLightmapOnlyADD
    RWASSERT( None != renderLtMapOnlyFn )

    # rendering pipeline for with lightmaps
    renderWithLtMapFn = openglLtMapRenderWithLightmapMP
    if _rwOpenGLExt.MaxTextureUnits >= 2:
        renderWithLtMapFn = openglLtMapRenderWithLightmapMT
    RWASSERT( None != renderWithLtMapFn )

    # rendering pipeline for with lightmaps and vertex color
    renderWithLtMapVertexColorFn = openglLtMapRenderWithLightMapVertexColorMPNoADD
    if _rwOpenGLExt.MaxTextureUnits >= 2:
        if False != _rwOpenGLExt.TextureEnvAddARB:
            renderWithLtMapVertexColorFn = openglLtMapRenderWithLightMapVertexColorMTADD
    elif False != _rwOpenGLExt.TextureEnvAddARB:
        renderWithLtMapVertexColorFn = openglLtMapRenderWithLightMapVertexColorMPADD
    RWASSERT( None != renderWithLtMapVertexColorFn )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpLtMapPlatformPipelinesDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpLtMapPlatformPipelinesDestroy( void )
    RWFUNCTION( RWSTRING( "_rpLtMapPlatformPipelinesDestroy" ) )

    if None != openglLtMapPipeline( OPENGLLTMAPATOMICPIPEIDX ):
        RxPipelineDestroy( openglLtMapPipeline( OPENGLLTMAPATOMICPIPEIDX ) )
        openglLtMapPipeline( OPENGLLTMAPATOMICPIPEIDX ) = None

    if None != openglLtMapPipeline( OPENGLLTMAPWORLDSECTORPIPEIDX ):
        RxPipelineDestroy( openglLtMapPipeline( OPENGLLTMAPWORLDSECTORPIPEIDX ) )
        openglLtMapPipeline( OPENGLLTMAPWORLDSECTORPIPEIDX ) = None

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rpLtMapGetPlatformAtomicPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpLtMapGetPlatformAtomicPipeline( void )
    RWFUNCTION( RWSTRING( "_rpLtMapGetPlatformAtomicPipeline" ) )

    RWASSERT( _rpLtMapGlobals.module.numInstances > 0 )

    RWRETURN( openglLtMapPipeline( OPENGLLTMAPATOMICPIPEIDX ) )


# ---------------------------------------------------------------------
# Function: _rpLtMapGetPlatformWorldSectorPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpLtMapGetPlatformWorldSectorPipeline( void )
    RWFUNCTION( RWSTRING( "_rpLtMapGetPlatformWorldSectorPipeline" ) )

    RWASSERT( _rpLtMapGlobals.module.numInstances > 0 )

    RWRETURN( openglLtMapPipeline( OPENGLLTMAPWORLDSECTORPIPEIDX ) )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglLtMapPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RxPipeline *
openglLtMapPipelineCreate( const RwInt32 type )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "openglLtMapPipelineCreate" ) )

    pipe = RxPipelineCreate()
    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_LTMAPPLUGIN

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

                RxOpenGLAllInOneSetRenderCallBack( pipeNode, openglLtMapRenderCB )

                # we want to instance to both display lists and vertex arrays since
                # we need vertex arrays for some render styles
                RxOpenGLAllInOneSetInstanceDLandVA( pipeNode, True )

                RWRETURN( pipe )

        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: openglLtMapRenderCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )
    lightingEnabled: "RwBool" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderCB" ) )

    lightingEnabled = RwOpenGLIsEnabled( rwGL_LIGHTING )

    if 0 != (_rpLtMapGlobals.renderStyle & rpLTMAPSTYLERENDERLIGHTMAP):
        if 0 != (_rpLtMapGlobals.renderStyle & rpLTMAPSTYLERENDERBASE):
            if (False != lightingEnabled) or (0 != (flags & rxGEOMETRY_PRELIT)):
                RWASSERT( None != renderWithLtMapVertexColorFn )
                renderWithLtMapVertexColorFn( repEntry, object, type, flags, lightingEnabled )
            else:
                RWASSERT( None != renderWithLtMapFn )
                renderWithLtMapFn( repEntry, object, type, flags, lightingEnabled )
        else:
            renderLtMapOnlyFn( repEntry, object, type, flags, lightingEnabled )
    else:
        openglLtMapRenderBaseTextureOnly( repEntry, flags, lightingEnabled )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapRenderBaseTextureOnly
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderBaseTextureOnly( RwResEntry *repEntry, const RwUInt8 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderBaseTextureOnly" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    numMeshes = resEntryHeader.numMeshes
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

        if False != lightingEnabled:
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

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapGetLightMapTexture
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RwTexture *
openglLtMapGetLightMapTexture( void *object, const RwUInt8 type )
    lightMap: "RwTexture" = None


    RWFUNCTION( RWSTRING( "openglLtMapGetLightMapTexture" ) )

    RWASSERT( None != object )

    if rpATOMIC == type:
        lightMap = RpLtMapAtomicGetLightMap( object )
    else:
        lightMap = RpLtMapWorldSectorGetLightMap( object )

    RWRETURN( lightMap )


# ---------------------------------------------------------------------
# Function: openglLtMapRenderLightmapOnlyNoADD
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderLightmapOnlyNoADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None

    ltMapTexture: "RwTexture" = None

    srcBlend: "RwBlendFunction" = None

    destBlend: "RwBlendFunction" = None

    zWriteEnabled: "RwBool" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderLightmapOnlyNoADD" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    # first pass - lighting, diffuse, no texturing
    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    RwOpenGLSetTexture( None )

    numMeshes = resEntryHeader.numMeshes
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

        if False != lightingEnabled:
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # must use the vertex array instancing here since the texture coordinates
        # required are set two
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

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

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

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

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    # second pass - enable texturing, disable lighting and diffuse coloring
    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    ltMapTexture = openglLtMapGetLightMapTexture( object, type )
    if None != ltMapTexture:
        RwOpenGLSetTexture( ltMapTexture )
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_DECAL )
    else:
        RwOpenGLSetTexture( None )

    # disable diffuse, normals, and lighting
    RwOpenGLVADisableColor()
    RwOpenGLVADisableNormal()
    RwOpenGLDisable( rwGL_LIGHTING )
    RwOpenGLDisable( rwGL_COLOR_MATERIAL )

    _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
    _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&destBlend )
    _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )

    _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
    _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDONE )
    _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDONE )
    _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        # must use the vertex array instancing here since the texture coordinates
        # required are set two
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetTexCoordATI( (None != ltMapTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )

            # render
            if None != instanceData.indexData:
                glDrawElements( instanceData.primType, instanceData.numIndices, GL_UNSIGNED_INT, (instanceData.indexData) )
            else:
                glDrawArrays( instanceData.primType, instanceData.minVertexIdx, instanceData.numVertices )
        else:
            # set up client state pointers
            RwOpenGLVASetPosition( 3, GL_FLOAT, instanceData.vertexStride, instanceData.position )

            RwOpenGLVASetTexCoord( (None != ltMapTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )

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

    _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
    _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, destBlend )
    _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )

    if None != ltMapTexture:
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapRenderLightmapOnlyADD
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderLightmapOnlyADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    ltMapTexture: "RwTexture" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderLightmapOnlyADD" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    ltMapTexture = openglLtMapGetLightMapTexture( object, type )
    if None != ltMapTexture:
        RwOpenGLSetTexture( ltMapTexture )

        # additive texture environment
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_ADD )
    else:
        RwOpenGLSetTexture( None )

    numMeshes = resEntryHeader.numMeshes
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

        if False != lightingEnabled:
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # must use the vertex array instancing here since the texture coordinates
        # required are set two
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( (None != ltMapTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )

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

            RwOpenGLVASetTexCoord( (None != ltMapTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )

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

    if None != ltMapTexture:
        # reset texture environment
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapRenderWithLightmapMP
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderWithLightmapMP( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None

    ltMapTexture: "RwTexture" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderWithLightmapMP" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    ltMapTexture = openglLtMapGetLightMapTexture( object, type )

    glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_DECAL )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None

        baseTexture: "RwTexture" = None

        srcBlend: "RwBlendFunction" = None

        destBlend: "RwBlendFunction" = None

        zWriteEnabled: "RwBool" = None

        fogEnabled: "RwBool" = None

        fogColor: "RwUInt32" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            vertexAlphaEnabled = True
        else:
            vertexAlphaEnabled = False
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )

        if False != lightingEnabled:
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # first pass - texturing and lighting only, ignore diffuse
        baseTexture = RpMaterialGetTexture( instanceData.material )
        if None != baseTexture:
            RwOpenGLSetTexture( baseTexture )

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

        # second pass - disable lighting and modulate lightmap
        RwOpenGLSetTexture( ltMapTexture )

        RwOpenGLDisable( rwGL_LIGHTING )

        _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&destBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )
        _rwOpenGLGetRenderState( rwRENDERSTATEFOGENABLE, (void *)&fogEnabled )
        _rwOpenGLGetRenderState( rwRENDERSTATEFOGCOLOR, (void *)&fogColor )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDZERO )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDSRCCOLOR )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )
        if False != fogEnabled:
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, (void *)0xFFFFFFFF )

        # can't use a display list since we need the second set of texture coordinates
        # in the first texture unit
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( (None != ltMapTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )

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

            RwOpenGLVASetTexCoord( (None != ltMapTexture), 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )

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

        if False != fogEnabled:
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, fogColor )

        if False != lightingEnabled:
            RwOpenGLEnable( rwGL_LIGHTING )

        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, destBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapRenderWithLightmapMT
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderWithLightmapMT( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    ltMapTexture: "RwTexture" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderWithLightmapMT" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    # lightmap texture
    RwOpenGLSetActiveTextureUnit( 1 )
    ltMapTexture = openglLtMapGetLightMapTexture( object, type )
    RwOpenGLSetTexture( ltMapTexture )

    RwOpenGLSetActiveTextureUnit( 0 )
    glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_REPLACE )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None

        baseTexture: "RwTexture" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            vertexAlphaEnabled = True
        else:
            vertexAlphaEnabled = False
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )

        if False != lightingEnabled:
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # base texture
        baseTexture = RpMaterialGetTexture( instanceData.material )
        RwOpenGLSetTexture( baseTexture )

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

            # base texture coords
            RwOpenGLVASetMultiTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )
            # lightmap texture coords
            RwOpenGLVASetMultiTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 1, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )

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

            # base texture coords
            RwOpenGLVASetMultiTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

            # lightmap texture coords
            RwOpenGLVASetMultiTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 1, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )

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

    RwOpenGLSetActiveTextureUnit( 1 )
    RwOpenGLSetTexture( None )
    RwOpenGLSetActiveTextureUnit( 0 )
    glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )
    RwOpenGLSetTexture( None )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapRenderWithLightMapVertexColorMPNoADD
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderWithLightMapVertexColorMPNoADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    ltMapTexture: "RwTexture" = None

    numMeshes: "RwUInt16" = None

    fogEnabled: "RwBool" = None

    textureRaster: "RwRaster" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderWithLightMapVertexColorMPNoADD" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    ltMapTexture = openglLtMapGetLightMapTexture( object, type )
    RWASSERT( None != ltMapTexture )

    _rwOpenGLGetRenderState( rwRENDERSTATEFOGENABLE, (void *)&fogEnabled )

    _rwOpenGLGetRenderState( rwRENDERSTATETEXTURERASTER, (void *)&textureRaster )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None

        srcBlend: "RwBlendFunction" = None

        destBlend: "RwBlendFunction" = None

        zWriteEnabled: "RwBool" = None

        baseTexture: "RwTexture" = None

        fogColor: "RwUInt32" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            vertexAlphaEnabled = True
        else:
            vertexAlphaEnabled = False
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )

        if False != lightingEnabled:
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # ---- first pass, diffuse only, no fog
        RwOpenGLSetTexture( None )
        _rwOpenGLSetRenderState( rwRENDERSTATEFOGENABLE, False )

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

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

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

        # --- second pass, additive blending, fog, no lights, using lightmap texture
        if False != fogEnabled:
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGENABLE, True )

        RwOpenGLDisable( rwGL_LIGHTING )

        _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&destBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDONE )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDONE )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )

        RwOpenGLSetTexture( ltMapTexture )

        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_DECAL )

        # can't call a display list since we're skipping texture coordinates
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )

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

            RwOpenGLVASetTexCoord( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )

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

        # --- third pass, modulate base texture, fogging set to white
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDZERO )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDSRCCOLOR )

        baseTexture = RpMaterialGetTexture( instanceData.material )
        RwOpenGLSetTexture( baseTexture )

        if False != fogEnabled:
            _rwOpenGLGetRenderState( rwRENDERSTATEFOGCOLOR, (void *)&fogColor )
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, (void *)0xFFFFFFFF )

        if GL_FALSE != glIsList( instanceData.displayList ):
            # execute the display list
            glCallList( instanceData.displayList )
        elif (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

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

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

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

        if False != lightingEnabled:
            RwOpenGLEnable( rwGL_LIGHTING )

        if False != fogEnabled:
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, fogColor )

        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, destBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )

        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    _rwOpenGLSetRenderState( rwRENDERSTATETEXTURERASTER, textureRaster )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapRenderWithLightMapVertexColorMPADD
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderWithLightMapVertexColorMPADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    ltMapTexture: "RwTexture" = None

    numMeshes: "RwUInt16" = None

    fogEnabled: "RwBool" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderWithLightMapVertexColorMPADD" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    ltMapTexture = openglLtMapGetLightMapTexture( object, type )
    RWASSERT( None != ltMapTexture )

    _rwOpenGLGetRenderState( rwRENDERSTATEFOGENABLE, (void *)&fogEnabled )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None

        srcBlend: "RwBlendFunction" = None

        destBlend: "RwBlendFunction" = None

        zWriteEnabled: "RwBool" = None

        baseTexture: "RwTexture" = None

        fogColor: "RwUInt32" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            vertexAlphaEnabled = True
        else:
            vertexAlphaEnabled = False
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )

        if False != lightingEnabled:
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # ---- first pass, diffuse + lightmap
        RwOpenGLSetTexture( ltMapTexture )
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_ADD )

        # can't use display lists since we have to choose the second texture coordinate set
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetTexCoordATI( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )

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

            RwOpenGLVASetTexCoord( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )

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

        # --- second pass, modulate base texture, fogging set to white
        RwOpenGLDisable( rwGL_LIGHTING )

        _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&destBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDZERO )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDSRCCOLOR )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )

        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_DECAL )

        baseTexture = RpMaterialGetTexture( instanceData.material )
        RwOpenGLSetTexture( baseTexture )

        if False != fogEnabled:
            _rwOpenGLGetRenderState( rwRENDERSTATEFOGCOLOR, (void *)&fogColor )
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, (void *)0xFFFFFFFF )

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

            RwOpenGLVASetColor( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.color )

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

        if False != lightingEnabled:
            RwOpenGLEnable( rwGL_LIGHTING )

        if False != fogEnabled:
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, fogColor )

        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, destBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )

        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglLtMapRenderWithLightMapVertexColorMTADD
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglLtMapRenderWithLightMapVertexColorMTADD( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags, const RwBool lightingEnabled )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    ltMapTexture: "RwTexture" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "openglLtMapRenderWithLightMapVertexColorMTADD" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    # lightmap texture
    RwOpenGLSetActiveTextureUnit( 0 )
    ltMapTexture = openglLtMapGetLightMapTexture( object, type )
    if None != ltMapTexture:
        RwOpenGLSetTexture( ltMapTexture )

        # additive texture environment
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_ADD )
    else:
        RwOpenGLSetTexture( None )

    RwOpenGLSetActiveTextureUnit( 1 )
    glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None

        baseTexture: "RwTexture" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            vertexAlphaEnabled = True
        else:
            vertexAlphaEnabled = False
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )

        if False != lightingEnabled:
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        # base texture
        baseTexture = RpMaterialGetTexture( instanceData.material )
        RwOpenGLSetTexture( baseTexture )

        # can't use display lists
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), ((False == vertexAlphaEnabled) ? 3 : 4), GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            # base texture coords
            RwOpenGLVASetMultiTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))) or (None != baseTexture) or (None != ltMapTexture), 1, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

            # lightmap texture coords
            RwOpenGLVASetMultiTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))) or (None != baseTexture) or (None != ltMapTexture), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )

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

            # base texture coords
            RwOpenGLVASetMultiTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))) or (None != baseTexture) or (None != ltMapTexture), 1, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[0] )

            # lightmap texture coords
            RwOpenGLVASetMultiTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))) or (None != baseTexture) or (None != ltMapTexture), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )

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

    RwOpenGLSetTexture( None )

    RwOpenGLSetActiveTextureUnit( 0 )
    glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )
    RwOpenGLSetTexture( None )

    RWRETURNVOID()
