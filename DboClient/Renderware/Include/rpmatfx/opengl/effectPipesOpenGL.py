# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/opengl/effectPipesOpenGL.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/opengl/effectPipesOpenGL.c` (2994 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  effectPipesOpenGL.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
import string.h_.__for_memset____.  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from effectPipes import *  # noqa: F403 (it is fine)
from matfxplatform import *  # noqa: F403 (it is fine)


#
# \ingroup rpmatfxopengl
# \page rpmatfxopengloverview OpenGL RpMatFX Overview
#
# The \ref rpmatfx plugin, under OpenGL, mostly uses multi-pass methods to
# achieve the material effects.
#
# In one exception, if the \c GL_ARB_multitexture and
# \c GL_ARB_texture_env_combine extensions are available, and an environment
# map with shinyness parameter set to unity is used \e without fogging,
# multitexturing will be used for improved performance. To use multitexturing
# exclusively for environment mapping, it is suggested that a number of
# environment map textures be used to simulate any required variation in the
# shinyness parameter.
#
# When using the environment map effect with a non-opaque base texture, the
# results observed may not be \e exactly the same as on other platforms.
#
# If the \c GL_ARB_texture_cube_map extension is available, environment map
# texture coordinates are calculated on hardware making use of the
# \c GL_NORMAL_MAP_ARB texgen. Otherwise, a software equivalent is used.
# Also, if the environment map is a cube map raster, the \c GL_REFLECTION_MAP_ARB
# texgen is used to generate the appropriate texture coordinates. There is
# no software equivalent in this case.
#
# Bump mapping now takes care of the type and position of lights.
#
# \see \ref RwOpenGLRasterIsCubeMap
#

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
# typedef void (*openglMatFXEnvMapApplication)( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, const MatFXEnvMapData *envMapData )


# =====================================================================
# Static variables
# =====================================================================
openglMatFXAtomicPipeline = None

openglMatFXWorldSectorPipeline = None

openglBumpMapProcessedFlags = None

openglBumpMapUVData = None
openglBumpMapUVDataVAO = 0

openglEnvMapUVData = None
openglEnvMapUVDataVAO = 0

openglMatFXEnvMapApply = None

openglTextureTransform = [ 1.0, 0.0, 0.0, 0.0,
0.0, 1.0, 0.0, 0.0,
0.0, 0.0, 1.0, 0.0,
0.0, 0.0, 0.0, 1.0 }


# =====================================================================
# Global variables
# =====================================================================
_rpMatFXOpenGLEnvMapRender = None

_rpMatFXOpenGLBumpMapRender = None

_rpMatFXOpenGLDualRender = None

_rpMatFXOpenGLUVAnimRender = None


# =====================================================================
# Static function prototypes
# =====================================================================
static RxPipeline *
openglMatFXWorldSectorPipelineCreate( void )

void: "static" = None
openglMatFXApplyEnvMap( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, const MatFXEnvMapData *envMapData )

void: "static" = None
openglMatFXApplyEnvMapSoft( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, const MatFXEnvMapData *envMapData )

static const RpLight *
openglMatFXFrameGetFirstLight( const RwFrame *frame )

RwBool: "static" = None
openglMatFXCalcBumpUVs( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, const MatFXBumpMapData *bumpMapData )

void: "static" = None
openglMatFXEnvMapRenderMP( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *envMapDataVoid )

void: "static" = None
openglMatFXEnvMapRenderMTCombiner( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *envMapDataVoid )

void: "static" = None
openglMatFXBumpMapRenderMP( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *bumpMapDataVoid, const void *envMapDataVoid )

void: "static" = None
openglMatFXDualRenderMP( RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *dualDataVoid, const void *uvanimDataVoid )

void: "static" = None
openglUVAnimRender( RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *uvanimDataVoid )

void: "static" = None
openglApplyUVTransform( RwMatrix *transform )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpMatFXPipelinesCreate
#
# Purpose : Can't do many multitexturing effects since we lack a multiply-add
# texture combiner.
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpMatFXPipelinesCreate( void )
    RWFUNCTION( RWSTRING( "_rpMatFXPipelinesCreate" ) )

    # MatFX atomic pipeline
    openglMatFXAtomicPipeline = _rpMatFXOpenGLAtomicPipelineCreate()
    RWASSERT( None != openglMatFXAtomicPipeline )

    # MatFX world sector pipeline
    openglMatFXWorldSectorPipeline = openglMatFXWorldSectorPipelineCreate()
    RWASSERT( None != openglMatFXWorldSectorPipeline )

    # environment maps
    _rpMatFXOpenGLEnvMapRender = openglMatFXEnvMapRenderMP
    if (_rwOpenGLExt.MaxTextureUnits >= 2) and (False != _rwOpenGLExt.TextureEnvCombineARB):
        _rpMatFXOpenGLEnvMapRender = openglMatFXEnvMapRenderMTCombiner

    # bump maps
    _rpMatFXOpenGLBumpMapRender = openglMatFXBumpMapRenderMP

    # dual pass
    _rpMatFXOpenGLDualRender = openglMatFXDualRenderMP

    # uv animation
    _rpMatFXOpenGLUVAnimRender = openglUVAnimRender

    # environment map texture coordinate generation
    openglMatFXEnvMapApply = openglMatFXApplyEnvMapSoft
    if False != _rwOpenGLExt.TextureCubeMapARB:
        openglMatFXEnvMapApply = openglMatFXApplyEnvMap

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpMatFXPipelinesDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpMatFXPipelinesDestroy( void )
    RWFUNCTION( RWSTRING( "_rpMatFXPipelinesDestroy" ) )

    if not _rwOpenGLVertexHeapAvailable():
        if None != openglBumpMapUVData:
            RwFree( openglBumpMapUVData )
            openglBumpMapUVData = None

        if None != openglEnvMapUVData:
            RwFree( openglEnvMapUVData )
            openglEnvMapUVData = None

        if None != _rwOpenGLExt.FreeObjectBufferATI:
            if GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglEnvMapUVDataVAO ):
                _rwOpenGLExt.FreeObjectBufferATI( openglEnvMapUVDataVAO )
                openglEnvMapUVDataVAO = 0

            if GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglBumpMapUVDataVAO ):
                _rwOpenGLExt.FreeObjectBufferATI( openglBumpMapUVDataVAO )
                openglBumpMapUVDataVAO = 0

    if None != openglBumpMapProcessedFlags:
        RwFree( openglBumpMapProcessedFlags )
        openglBumpMapProcessedFlags = None

    if None != openglMatFXWorldSectorPipeline:
        RxPipelineDestroy( openglMatFXWorldSectorPipeline )
        openglMatFXWorldSectorPipeline = None

    if None != openglMatFXAtomicPipeline:
        RxPipelineDestroy( openglMatFXAtomicPipeline )
        openglMatFXAtomicPipeline = None

    RWRETURN( True )

# ---------------------------------------------------------------------
# Function: _rpMatFXPipelineAtomicSetup
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpAtomic *
_rpMatFXPipelineAtomicSetup( RpAtomic *atomic )
    RWFUNCTION( RWSTRING( "_rpMatFXPipelineAtomicSetup" ) )

    RWASSERT( None != atomic )
    RpAtomicSetPipeline( atomic, openglMatFXAtomicPipeline )

    RWRETURN( atomic )


# ---------------------------------------------------------------------
# Function: _rpMatFXPipelineWorldSectorSetup
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpWorldSector *
_rpMatFXPipelineWorldSectorSetup( RpWorldSector *worldSector )
    RWFUNCTION( RWSTRING( "_rpMatFXPipelineWorldSectorSetup" ) )

    RWASSERT( None != worldSector )
    RpWorldSectorSetPipeline( worldSector, openglMatFXWorldSectorPipeline )

    RWRETURN( worldSector )


# ---------------------------------------------------------------------
# Function: _rpMatFXSetupBumpMapTexture
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwTexture *
_rpMatFXSetupBumpMapTexture( const RwTexture *baseTexture, const RwTexture *effectTexture )
    texture: "RwTexture" = None


    RWFUNCTION( RWSTRING( "_rpMatFXSetupBumpMapTexture" ) )

    # baseTexture can be NULL
    RWASSERT( None != effectTexture )

    texture = _rpMatFXTextureMaskCreate( baseTexture, effectTexture )

    RWRETURN( texture )


# ---------------------------------------------------------------------
# Function: _rpMatFXSetupDualRenderState
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpMatFXSetupDualRenderState( MatFXDualData *dualData __RWUNUSEDRELEASE__, RwRenderState nState __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "_rpMatFXSetupDualRenderState" ) )

    RWASSERT( None != dualData )

    RWRETURN( True )


#
# \ingroup rpmatfxopengl
# \ref RpMatFXGetOpenGLPipeline
#
# Returns one of the \ref rpmatfx OpenGL pipelines.
#
# The \ref rpmatfx plugin must be attached before using this function.
#
# \param openglPipeline Type of the requested pipeline.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
RxPipeline *
def RpMatFXGetOpenGLPipeline(openglPipeline):
    pipeline: "RxPipeline" = None


    RWAPIFUNCTION( RWSTRING( "RpMatFXGetOpenGLPipeline" ) )

    RWASSERT( 0 < MatFXInfo.Module.numInstances )
    RWASSERT( rpNAMATFXOPENGLPIPELINE < openglPipeline )
    RWASSERT( rpMATFXOPENGLPIPELINEMAX > openglPipeline )

    match openglPipeline:
        case rpMATFXOPENGLATOMICPIPELINE:
            pipeline = openglMatFXAtomicPipeline
        break

        case rpMATFXOPENGLWORLDSECTORPIPELINE:
            pipeline = openglMatFXWorldSectorPipeline
        break

        case _:
            pipeline = None

    RWRETURN( pipeline )


# ---------------------------------------------------------------------
# Function: _rpMatFXOpenGLAllInOneRenderCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpMatFXOpenGLAllInOneRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    identityMtx: "RwMatrix" = None

    objectLTM: "RwMatrix" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "_rpMatFXOpenGLAllInOneRenderCB" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    RwMatrixSetIdentity( identityMtx )

    if rpATOMIC == type:
        atomicFrame: "RwFrame" = None


        atomicFrame = RpAtomicGetFrame( object )
        RWASSERT( None != atomicFrame )

        objectLTM = RwFrameGetLTM( atomicFrame )
    else:
        objectLTM = identityMtx

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        matColor: "RwRGBA" = None

        matfxData: "rpMatFXMaterialData" = None

        effectType: "RpMatFXMaterialFlags" = None


        RWASSERT( None != instanceData.material )

        matColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != matColor )

        if (False != instanceData.vertexAlpha) or (0xFF != matColor.alpha):
            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        else:
            _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, False )

        if False != RwOpenGLIsEnabled( rwGL_LIGHTING ):
            # set up the material properties
            RpOpenGLWorldSetMaterialProperties( instanceData.material, flags )
        else:
            RwOpenGLDisable( rwGL_COLOR_MATERIAL )
            if 0 == (flags & rxGEOMETRY_PRELIT):
                # black
                glColor4f( 0.0, 0.0, 0.0, 1.0 )

        matfxData = *MATFXMATERIALGETDATA( instanceData.material )
        if None == matfxData:
            effectType = rpMATFXEFFECTNULL
        else:
            effectType = matfxData.flags

        match effectType:
            case rpMATFXEFFECTBUMPMAP:
                bumpMapData: "MatFXBumpMapData" = None


                bumpMapData = MATFXOPENGLBUMPMAPGETDATA( instanceData.material )
                RWASSERT( None != bumpMapData )

                RWASSERT( None != _rpMatFXOpenGLBumpMapRender )
                _rpMatFXOpenGLBumpMapRender( objectLTM, instanceData, RpMaterialGetTexture(instanceData.material), flags, bumpMapData, None )
            break

            case rpMATFXEFFECTENVMAP:
                envMapData: "MatFXEnvMapData" = None


                envMapData = MATFXOPENGLENVMAPGETDATA( instanceData.material, rpSECONDPASS )
                RWASSERT( None != envMapData )

                RWASSERT( None != _rpMatFXOpenGLEnvMapRender )
                _rpMatFXOpenGLEnvMapRender( objectLTM, instanceData, RpMaterialGetTexture(instanceData.material), flags, envMapData )
            break

            case rpMATFXEFFECTBUMPENVMAP:
                envMapData: "MatFXEnvMapData" = None

                bumpMapData: "MatFXBumpMapData" = None


                envMapData = MATFXOPENGLENVMAPGETDATA( instanceData.material, rpTHIRDPASS )
                RWASSERT( None != envMapData )

                bumpMapData = MATFXOPENGLBUMPMAPGETDATA( instanceData.material )
                RWASSERT( None != bumpMapData )

                _rpMatFXOpenGLBumpMapRender( objectLTM, instanceData, RpMaterialGetTexture(instanceData.material), flags, bumpMapData, envMapData )
            break

            case rpMATFXEFFECTDUAL:
                dualData: "MatFXDualData" = None


                dualData = MATFXOPENGLDUALGETDATA( instanceData.material )
                RWASSERT( None != dualData )

                _rpMatFXOpenGLDualRender( instanceData, RpMaterialGetTexture(instanceData.material), flags, dualData, None )
            break

            case rpMATFXEFFECTUVTRANSFORM:
                uvanimData: "MatFXUVAnimData" = None


                uvanimData = MATFXOPENGLUVANIMGETDATA( instanceData.material )
                RWASSERT( None != uvanimData )

                _rpMatFXOpenGLUVAnimRender( instanceData, RpMaterialGetTexture(instanceData.material), flags, uvanimData )
            break

            case rpMATFXEFFECTDUALUVTRANSFORM:
                dualData: "MatFXDualData" = None

                uvanimData: "MatFXUVAnimData" = None


                dualData = MATFXOPENGLDUALUVANIMGETDUALDATA( instanceData.material )
                RWASSERT( None != dualData )

                uvanimData = MATFXOPENGLUVANIMGETDATA( instanceData.material )
                RWASSERT( None != uvanimData )

                _rpMatFXOpenGLDualRender( instanceData, RpMaterialGetTexture(instanceData.material), flags, dualData, uvanimData )
            break

            case _:
                _rpMatFXOpenGLDefaultRender( instanceData, RpMaterialGetTexture(instanceData.material), flags )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    RWRETURNVOID()



# ---------------------------------------------------------------------
# Function: _rpMatFXOpenGLAtomicPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpMatFXOpenGLAtomicPipelineCreate( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpMatFXOpenGLAtomicPipelineCreate" ) )

    pipe = RxPipelineCreate()
    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_MATERIALEFFECTSPLUGIN

        lockedPipe = RxPipelineLock( pipe )
        if None != lockedPipe:
            allinoneNodeDef: "RxNodeDefinition" = None

            allinonePipeNode: "RxPipelineNode" = None


            allinoneNodeDef = RxNodeDefinitionGetOpenGLAtomicAllInOne()
            RWASSERT( None != allinoneNodeDef )

            lockedPipe = RxLockedPipeAddFragment( lockedPipe, None, allinoneNodeDef, None )
            RWASSERT( None != lockedPipe )

            lockedPipe = RxLockedPipeUnlock( lockedPipe )

            RWASSERT( lockedPipe == pipe )

            allinonePipeNode = RxPipelineFindNodeByName( pipe, allinoneNodeDef.name, None, None )
            RWASSERT( None != allinonePipeNode )

            RxOpenGLAllInOneSetRenderCallBack( allinonePipeNode, _rpMatFXOpenGLAllInOneRenderCB )

            # we want both display lists and vertex array instancing
            RxOpenGLAllInOneSetInstanceDLandVA( allinonePipeNode, True )

            RWRETURN( pipe )


        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: _rpMatFXOpenGLDefaultRender
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpMatFXOpenGLDefaultRender( RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags )
    RWFUNCTION( RWSTRING( "_rpMatFXOpenGLDefaultRender" ) )

    RWASSERT( None != instanceData )

    # bind or unbind textures
    if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
        RwOpenGLSetTexture( baseTexture )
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

    RWRETURNVOID()


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglMatFXWorldSectorPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static RxPipeline *
openglMatFXWorldSectorPipelineCreate( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "openglMatFXWorldSectorPipelineCreate" ) )

    pipe = RxPipelineCreate()
    if None != pipe:
        lockedPipe: "RxLockedPipe" = None


        pipe.pluginId = rwID_MATERIALEFFECTSPLUGIN

        lockedPipe = RxPipelineLock( pipe )
        if None != lockedPipe:
            allinoneNodeDef: "RxNodeDefinition" = None

            allinonePipeNode: "RxPipelineNode" = None


            allinoneNodeDef = RxNodeDefinitionGetOpenGLWorldSectorAllInOne()
            RWASSERT( None != allinoneNodeDef )

            lockedPipe = RxLockedPipeAddFragment( lockedPipe, None, allinoneNodeDef, None )
            RWASSERT( None != lockedPipe )

            lockedPipe = RxLockedPipeUnlock( lockedPipe )

            RWASSERT( lockedPipe == pipe )

            allinoneNodeDef = RxNodeDefinitionGetOpenGLWorldSectorAllInOne()
            RWASSERT( None != allinoneNodeDef )

            allinonePipeNode = RxPipelineFindNodeByName( pipe, allinoneNodeDef.name, None, None )
            RWASSERT( None != allinonePipeNode )

            RxOpenGLAllInOneSetRenderCallBack( allinonePipeNode, _rpMatFXOpenGLAllInOneRenderCB )

            # we want both display lists and vertex array instancing
            RxOpenGLAllInOneSetInstanceDLandVA( allinonePipeNode, True )

            RWRETURN( pipe )


        RxPipelineDestroy( pipe )
        pipe = None

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: openglMatFXApplyEnvMap
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglMatFXApplyEnvMap( RwMatrix *objectLTM __RWUNUSED__, RxOpenGLMeshInstanceData *instanceData __RWUNUSED__, const MatFXEnvMapData *envMapData )
    static RwMatrix texMat =

    envMapTexture: "RwTexture" = None

    activeTexUnit = RwOpenGLGetActiveTextureUnit()


    RWFUNCTION( RWSTRING( "openglMatFXApplyEnvMap" ) )

    envMapTexture = envMapData.texture

    RwOpenGLSetTexture( envMapTexture )

    RwOpenGLEnable( rwGL_TEXTURE0_GEN_S + activeTexUnit )
    RwOpenGLEnable( rwGL_TEXTURE0_GEN_T + activeTexUnit )
    RwOpenGLEnable( rwGL_TEXTURE0_GEN_R + activeTexUnit )

    glMatrixMode( GL_TEXTURE )
    glPushMatrix()
    glLoadIdentity()

    if False != RwOpenGLRasterIsCubeMap( RwTextureGetRaster( envMapTexture ) ):
        camera: "RwCamera" = None

        camFrame: "RwFrame" = None

        camLTM: "RwMatrix" = None

        tmpMatrix: "RwMatrix" = None


        glTexGeni( GL_S, GL_TEXTURE_GEN_MODE, GL_REFLECTION_MAP_ARB )
        glTexGeni( GL_T, GL_TEXTURE_GEN_MODE, GL_REFLECTION_MAP_ARB )
        glTexGeni( GL_R, GL_TEXTURE_GEN_MODE, GL_REFLECTION_MAP_ARB )

        camera = RwCameraGetCurrentCamera()
        RWASSERT( None != camera )

        camFrame = RwCameraGetFrame( camera )
        RWASSERT( None != camFrame )

        camLTM = RwFrameGetLTM( camFrame )
        RWASSERT( None != camLTM )

        tmpMatrix.right.x = -camLTM.right.x
        tmpMatrix.right.y = -camLTM.right.y
        tmpMatrix.right.z = -camLTM.right.z

        tmpMatrix.up.x = camLTM.up.x
        tmpMatrix.up.y = camLTM.up.y
        tmpMatrix.up.z = camLTM.up.z

        tmpMatrix.at.x = -camLTM.at.x
        tmpMatrix.at.y = -camLTM.at.y
        tmpMatrix.at.z = -camLTM.at.z

        tmpMatrix.pos.x = 0.0
        tmpMatrix.pos.y = 0.0
        tmpMatrix.pos.z = 0.0

        _rwOpenGLApplyRwMatrix( tmpMatrix )
    else:
        glTexGeni( GL_S, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )
        glTexGeni( GL_T, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )
        glTexGeni( GL_R, GL_TEXTURE_GEN_MODE, GL_NORMAL_MAP_ARB )

        if None != envMapData.frame:
            camera: "RwCamera" = None

            camFrame: "RwFrame" = None

            camLTM: "RwMatrix" = None

            envLTM: "RwMatrix" = None

            invMatrix: "RwMatrix" = None

            tmpMatrix: "RwMatrix" = None

            result: "RwMatrix" = None


            # transform the normals back into world space
            camera = RwCameraGetCurrentCamera()
            RWASSERT( None != camera )

            camFrame = RwCameraGetFrame( camera )
            RWASSERT( None != camFrame )

            camLTM = RwFrameGetLTM( camFrame )
            RWASSERT( None != camLTM )

            # transform the normals by the inverse of the env maps frame
            envLTM = RwFrameGetLTM( envMapData.frame )
            RWASSERT( None != envLTM )

            RwMatrixInvert( invMatrix, envLTM )

            RwMatrixMultiply( tmpMatrix, invMatrix, camLTM )

            tmpMatrix.right.x = -tmpMatrix.right.x
            tmpMatrix.right.y = -tmpMatrix.right.y
            tmpMatrix.right.z = -tmpMatrix.right.z

            tmpMatrix.at.x = -tmpMatrix.at.x
            tmpMatrix.at.y = -tmpMatrix.at.y
            tmpMatrix.at.z = -tmpMatrix.at.z

            tmpMatrix.flags = 0

            tmpMatrix.pos.x = 0.0
            tmpMatrix.pos.y = 0.0
            tmpMatrix.pos.z = 0.0

            RwMatrixUpdate( tmpMatrix )

            RwMatrixMultiply( result, tmpMatrix, texMat )

            _rwOpenGLApplyRwMatrix( result )
        else:
            _rwOpenGLApplyRwMatrix( (RwMatrix *)&texMat )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglMatFXApplyEnvMapSoft
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglMatFXApplyEnvMapSoft( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, const MatFXEnvMapData *envMapData )
    envMapTexture: "RwTexture" = None

    envMapFrame: "RwFrame" = None

    invEnvMapFrameLTM: "RwMatrix" = None

    envMapTransformMtx: "RwMatrix" = None

    lastEnvMapUVSize = 0

    baseVertexMem: "RwUInt8" = None

    localEnvMapUVData: "RwTexCoords" = None

    i: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglMatFXApplyEnvMapSoft" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != envMapData )

    envMapTexture = envMapData.texture

    RwOpenGLSetTexture( envMapTexture )

    envMapFrame = envMapData.frame

    if None != envMapFrame:
        envMapFrameLTM: "RwMatrix" = None


        envMapFrameLTM = RwFrameGetLTM( envMapFrame )
        RWASSERT( None != envMapFrameLTM )

        RwMatrixInvert( invEnvMapFrameLTM, envMapFrameLTM )
    else:
        currentCamera: "RwCamera" = None

        cameraFrame: "RwFrame" = None

        cameraFrameMatrix: "RwMatrix" = None


        currentCamera = RwCameraGetCurrentCamera()
        RWASSERT( None != currentCamera )

        cameraFrame = RwCameraGetFrame( currentCamera )
        RWASSERT( None != cameraFrame )

        cameraFrameMatrix = RwFrameGetLTM( cameraFrame )
        RWASSERT( None != cameraFrameMatrix )

        RwMatrixInvert( invEnvMapFrameLTM, cameraFrameMatrix )

    RwMatrixMultiply( envMapTransformMtx, objectLTM, invEnvMapFrameLTM )

    # allocate some storage for the env map texture coords
    if _rwOpenGLVertexHeapAvailable():
        if None != openglEnvMapUVData:
            _rwOpenGLVertexHeapDynamicDiscard( openglEnvMapUVData )
        openglEnvMapUVData = _rwOpenGLVertexHeapDynamicMalloc( len(RwTexCoords) * instanceData.numVertices, True )
        RWASSERT( None != openglEnvMapUVData )
    elif instanceData.numVertices > lastEnvMapUVSize:
        if None != openglEnvMapUVData:
            RwFree( openglEnvMapUVData )

        if None != _rwOpenGLExt.NewObjectBufferATI:
            if GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglEnvMapUVDataVAO ):
                _rwOpenGLExt.FreeObjectBufferATI( openglEnvMapUVDataVAO )

            openglEnvMapUVDataVAO = _rwOpenGLExt.NewObjectBufferATI( len(RwTexCoords) * instanceData.numVertices, None, GL_DYNAMIC_ATI )
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglEnvMapUVDataVAO ) )

        openglEnvMapUVData = RwMalloc( len(RwTexCoords) * instanceData.numVertices, rwID_MATERIALEFFECTSPLUGIN | rwMEMHINTDUR_EVENT )
        RWASSERT( None != openglEnvMapUVData )

        lastEnvMapUVSize = instanceData.numVertices

    baseVertexMem = instanceData.vidMemVertexData
    if None == baseVertexMem:
        baseVertexMem = instanceData.sysMemVertexData
    RWASSERT( None != baseVertexMem )

    localEnvMapUVData = openglEnvMapUVData
    for i in range(0, instanceData.numVertices):
        normal: "RwV3d" = None


        RwV3dAssign( normal, (baseVertexMem + len(RwV3d)) )

        RwV3dTransformVector( normal, normal, envMapTransformMtx )

        openglEnvMapUVData.u = 0.5 * (1.0 + normal.x)
        openglEnvMapUVData.v = -0.5 * (1.0 + normal.y)

        baseVertexMem += instanceData.vertexStride
        openglEnvMapUVData += 1
    openglEnvMapUVData = localEnvMapUVData

    if None != _rwOpenGLExt.UpdateObjectBufferATI:
        RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglEnvMapUVDataVAO ) )
        _rwOpenGLExt.UpdateObjectBufferATI( openglEnvMapUVDataVAO, 0, len(RwTexCoords) * instanceData.numVertices, openglEnvMapUVData, GL_DISCARD_ATI )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglMatFXFrameGetFirstLight
#
# Purpose : Find and return the first light that owns the frame
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static const RpLight *
openglMatFXFrameGetFirstLight( const RwFrame *frame )
    light = None

    current: "RwLLLink" = None

    next: "RwLLLink" = None

    end: "RwLLLink" = None

    objcount = 0


    RWFUNCTION( RWSTRING( "openglMatFXFrameGetFirstLight" ) )

    current = rwLinkListGetFirstLLLink(frame.objectList)
    end = rwLinkListGetTerminator(frame.objectList)

    while current != end:
        object: "RwObject" = None


        next = rwLLLinkGetNext(current)
        object = (const RwObject *)
        rwLLLinkGetConstData(current,RwObjectHasFrame, lFrame)

        if RwObjectGetType(object) == rpLIGHT:
            light = object

            break

        objcount += 1
        current = next

    RWRETURN( light )


# ---------------------------------------------------------------------
# Function: openglMatFXCalcBumpUVs
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool: "static" = None
openglMatFXCalcBumpUVs( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, const MatFXBumpMapData *bumpMapData )
    numVerts: "RwUInt32" = None

    material: "RpMaterial" = None

    inds: "RxVertexIndex" = None

    texCoordsOffset: "RwUInt32" = None

    lastBumpUVDataSize = 0


    RWFUNCTION( RWSTRING( "openglMatFXCalcBumpUVs" ) )

    numVerts = instanceData.numVertices

    material = instanceData.material

    inds = instanceData.indexData

    # calculate the offset in bytes to the texture coordinates in this mesh
    texCoordsOffset = len(RwV3d)
    if 0 != (instanceData.vertexDesc & rxGEOMETRY_NORMALS):
        texCoordsOffset += len(RwV3d)
    if 0 != (instanceData.vertexDesc & rxGEOMETRY_PRELIT):
        texCoordsOffset += len(RwRGBA)

    # allocate some memory for the bump UVs
    if _rwOpenGLVertexHeapAvailable():
        if None != openglBumpMapUVData:
            _rwOpenGLVertexHeapDynamicDiscard( openglBumpMapUVData )
        openglBumpMapUVData = _rwOpenGLVertexHeapDynamicMalloc( len(RwTexCoords) * numVerts, True )
        RWASSERT( None != openglBumpMapUVData )
    elif numVerts > lastBumpUVDataSize:
        if None != openglBumpMapUVData:
            RwFree( openglBumpMapUVData )

        if None != _rwOpenGLExt.NewObjectBufferATI:
            if GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglBumpMapUVDataVAO ):
                _rwOpenGLExt.FreeObjectBufferATI( openglBumpMapUVDataVAO )

            openglBumpMapUVDataVAO = _rwOpenGLExt.NewObjectBufferATI( len(RwTexCoords) * numVerts, None, GL_DYNAMIC_ATI )
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglBumpMapUVDataVAO ) )

        openglBumpMapUVData = RwMalloc( len(RwTexCoords) * numVerts, rwID_MATERIALEFFECTSPLUGIN | rwMEMHINTDUR_EVENT )
        RWASSERT( None != openglBumpMapUVData )

        lastBumpUVDataSize = numVerts

    if None != inds:
        sizeProcessedFlags = 0

        factor: "RwReal" = None

        bumpFrame: "RwFrame" = None

        bumpLTM: "RwMatrix" = None

        worldToObj: "RwMatrix" = None

        firstLight: "RpLight" = None

        lightPosObj: "RwV3d" = None

        i: "RwUInt32" = None

        baseVertexMem: "RwUInt8" = None


        if len(RwBool) * numVerts > sizeProcessedFlags:
            if None != openglBumpMapProcessedFlags:
                RwFree( openglBumpMapProcessedFlags )

            sizeProcessedFlags = len(RwBool) * numVerts

            openglBumpMapProcessedFlags = RwMalloc( sizeProcessedFlags, rwID_MATERIALEFFECTSPLUGIN | rwMEMHINTDUR_EVENT )
        RWASSERT( None != openglBumpMapProcessedFlags )

        memset( openglBumpMapProcessedFlags, 0, sizeProcessedFlags )

        factor = bumpMapData.coef * bumpMapData.invBumpWidth

        bumpFrame = bumpMapData.frame
        if None == bumpFrame:
            bumpFrame = RwCameraGetFrame( RwCameraGetCurrentCamera() )
        RWASSERT( None != bumpFrame )

        bumpLTM = RwFrameGetLTM( bumpFrame )
        RWASSERT( None != bumpLTM )

        # invert objectLTM
        RwMatrixInvert( worldToObj, objectLTM )

        firstLight = openglMatFXFrameGetFirstLight(bumpFrame)

        if (None != firstLight) and ( (rpLIGHTDIRECTIONAL == RpLightGetType(firstLight)) or (rpLIGHTSPOT == RpLightGetType(firstLight)) or (rpLIGHTSPOTSOFT == RpLightGetType(firstLight)) ):
            lightAt: "RwV3d" = None

            lightAtInv: "RwV3d" = None


            lightAt = RwMatrixGetAt( bumpLTM )

            lightAtInv.x = -lightAt.x
            lightAtInv.y = -lightAt.y
            lightAtInv.z = -lightAt.z

            RwV3dTransformVector( lightPosObj, lightAtInv, worldToObj )
        else:
            lightPos: "RwV3d" = None


            lightPos = RwMatrixGetPos( bumpLTM )

            RwV3dTransformPoint( lightPosObj, lightPos, worldToObj )

        baseVertexMem = instanceData.vidMemVertexData
        if None == baseVertexMem:
            baseVertexMem = instanceData.sysMemVertexData
        RWASSERT( None != baseVertexMem )

        for i in range(0, instanceData.numIndices):
            if False == openglBumpMapProcessedFlags[inds[i]]:
                vert1: "RwUInt8" = None

                vert2: "RwUInt8" = None

                vert3: "RwUInt8" = None

                pos1: "RwV3d" = None

                pos2: "RwV3d" = None

                pos3: "RwV3d" = None

                b: "RwV3d" = None

                t: "RwV3d" = None

                n: "RwV3d" = None

                temp1: "RwV3d" = None

                temp2: "RwV3d" = None

                l: "RwV3d" = None


                if GL_TRIANGLES == instanceData.primType:
                    vert1 = baseVertexMem + instanceData.vertexStride * inds[i]
                    vert2 = baseVertexMem + instanceData.vertexStride * inds[((i/3)*3) + (i+1)%3]
                    vert3 = baseVertexMem + instanceData.vertexStride * inds[((i/3)*3) + (i+2)%3]
                elif GL_TRIANGLE_STRIP == instanceData.primType:
                    i1: "RwInt32" = None

                    i2: "RwInt32" = None

                    i3: "RwInt32" = None


                    i1 = i

                    if i < 2:
                        if 0 != (i % 2):
                            i2 = i + 2
                            i3 = i + 1
                        else:
                            i2 = i + 1
                            i3 = i + 2
                    else:
                        if 0 != (i % 2):
                            i2 = i - 1
                            i3 = i - 2
                        else:
                            i2 = i - 2
                            i3 = i - 1

                    vert1 = baseVertexMem + instanceData.vertexStride * inds[i1]
                    vert2 = baseVertexMem + instanceData.vertexStride * inds[i2]
                    vert3 = baseVertexMem + instanceData.vertexStride * inds[i3]
                else:
                    vert1 = None
                    vert2 = None
                    vert3 = None

                RWASSERT( None != vert1 )
                RWASSERT( None != vert2 )
                RWASSERT( None != vert3 )

                RwV3dAssign( pos1, (vert1) )
                RwV3dAssign( n, (vert1 + len(RwV3d)) )

                RwV3dSub( l, lightPosObj, pos1 )
                RwV3dNormalize( l, l )

                # Check to see whether the light is behind the triangle
                if 1:
                    /* RwV3dDotProduct(l, n) > 0.0) */
                    unused: "RwReal" = None

                    shift: "RwV2d" = None



                    RwV3dAssign( pos2, (vert2) )
                    RwV3dAssign( pos3, (vert3) )

                    # a nice little algorithm to find the tangent vector
                    RwV3dSub( temp1, pos2, pos1 )
                    RwV3dSub( temp2, pos3, pos1 )

                    RwV3dScale( temp1, temp1, ((vert3 + texCoordsOffset)).v - ((vert1 + texCoordsOffset)).v )
                    RwV3dScale( temp2, temp2, ((vert2 + texCoordsOffset)).v - ((vert1 + texCoordsOffset)).v )

                    RwV3dSub( t, temp1, temp2 )
                    _rwV3dNormalizeMacro( unused, t, t )
                    RwV3dCrossProduct( b, t, n )

                    #
                    # So now that we have b, t and n, we have the tangent
                    # space coordinate system axes.
                    shift.x = RwV3dDotProduct( t, l )
                    shift.y = RwV3dDotProduct( b, l )

                    openglBumpMapUVData[inds[i]].u = ((vert1 + texCoordsOffset)).u - (shift.x * factor)
                    openglBumpMapUVData[inds[i]].v = ((vert1 + texCoordsOffset)).v - (shift.y * factor)

                openglBumpMapProcessedFlags[inds[i]] = True

    if None != _rwOpenGLExt.UpdateObjectBufferATI:
        RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglBumpMapUVDataVAO ) )
        _rwOpenGLExt.UpdateObjectBufferATI( openglBumpMapUVDataVAO, 0, len(RwTexCoords) * numVerts, openglBumpMapUVData, GL_DISCARD_ATI )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglMatFXEnvMapRenderMP
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglMatFXEnvMapRenderMP( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *envMapDataVoid )
    envMapData: "MatFXEnvMapData" = None

    envMapTexture: "RwTexture" = None

    envMapCoeff: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglMatFXEnvMapRenderMP" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != envMapDataVoid )

    envMapData = envMapDataVoid

    envMapTexture = envMapData.texture

    envMapCoeff = (RwFastRealToUInt32(envMapData.coef * 255) & 0xFF)

    if (None != envMapTexture) and (0 != envMapCoeff):
        srcBlend: "RwBlendFunction" = None

        dstBlend: "RwBlendFunction" = None

        zWriteEnabled: "RwBool" = None

        fogEnabled: "RwBool" = None

        fogColor: "RwUInt32" = None


        # FIRST PASS: render with the base texture
        if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
            RwOpenGLSetTexture( baseTexture )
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

        # SECOND PASS: render with the env.map texture and modulate the shinyness
        _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&dstBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )

        openglMatFXEnvMapApply( objectLTM, instanceData, envMapData )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )

        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDONE )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )

        _rwOpenGLGetRenderState( rwRENDERSTATEFOGENABLE, (void *)&fogEnabled )
        if False != fogEnabled:
            _rwOpenGLGetRenderState( rwRENDERSTATEFOGCOLOR, (void *)&fogColor )
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, (void *)0 )

        RwOpenGLDisable( rwGL_LIGHTING )
        RwOpenGLVADisableColor()

        glColor4ub( 255, 255, 255, envMapCoeff )

        # can't use display lists here since we modify texture coordinates
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            if openglMatFXApplyEnvMapSoft == openglMatFXEnvMapApply:
                RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglEnvMapUVDataVAO ) )
                RwOpenGLVASetTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 2, GL_FLOAT, len(RwTexCoords), openglEnvMapUVDataVAO, 0 )
            else:
                # tex coords have been texgen'd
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

            if openglMatFXApplyEnvMapSoft == openglMatFXEnvMapApply:
                RwOpenGLVASetTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 2, GL_FLOAT, len(RwTexCoords), openglEnvMapUVData )
            else:
                # tex coords have been texgen'd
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

        if False != fogEnabled:
            _rwOpenGLSetRenderState( rwRENDERSTATEFOGCOLOR, fogColor )

        if openglMatFXApplyEnvMapSoft != openglMatFXEnvMapApply:
            glPopMatrix()
            glMatrixMode( GL_MODELVIEW )

            RwOpenGLDisable( rwGL_TEXTURE0_GEN_S )
            RwOpenGLDisable( rwGL_TEXTURE0_GEN_T )
            RwOpenGLDisable( rwGL_TEXTURE0_GEN_R )

        RwOpenGLEnable( rwGL_LIGHTING )

        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, dstBlend )
    else:
        _rpMatFXOpenGLDefaultRender( instanceData, baseTexture, flags )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglMatFXEnvMapRenderMTCombiner
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglMatFXEnvMapRenderMTCombiner( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *envMapDataVoid )
    envMapData: "MatFXEnvMapData" = None

    envMapTexture: "RwTexture" = None

    envMapCoeff: "RwUInt32" = None

    fogEnabled: "RwBool" = None


    RWFUNCTION( RWSTRING( "openglMatFXEnvMapRenderMTCombiner" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != envMapDataVoid )

    envMapData = envMapDataVoid

    envMapTexture = envMapData.texture

    envMapCoeff = (RwFastRealToUInt32(envMapData.coef * 255) & 0xFF)

    RwRenderStateGet( rwRENDERSTATEFOGENABLE, (void *)&fogEnabled )

    # special case for shinyness == 1 - we can't do general shinyness values
    # since OpenGL lacks a multipy-add texture environment mode, nor can we
    # use multitexturing when fogging is enabled
    if (255 == envMapCoeff) and (None != envMapTexture) and (False == fogEnabled):
        # bind or unbind the base texture
        RwOpenGLSetActiveTextureUnit( 0 )
        if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
            RwOpenGLSetTexture( baseTexture )
        else:
            RwOpenGLSetTexture( None )

        # bind the environment map
        RwOpenGLSetActiveTextureUnit( 1 )
        openglMatFXEnvMapApply( objectLTM, instanceData, envMapData )
        # we want to add the RGB but take the base texture alpha value
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_COMBINE_ARB )
        glTexEnvi( GL_TEXTURE_ENV, GL_COMBINE_RGB_ARB, GL_ADD )
        glTexEnvi( GL_TEXTURE_ENV, GL_SOURCE0_RGB_ARB, GL_PREVIOUS_ARB )
        glTexEnvi( GL_TEXTURE_ENV, GL_SOURCE1_RGB_ARB, GL_TEXTURE )
        glTexEnvi( GL_TEXTURE_ENV, GL_COMBINE_ALPHA_ARB, GL_REPLACE )
        glTexEnvi( GL_TEXTURE_ENV, GL_SOURCE0_ALPHA_ARB, GL_PREVIOUS_ARB )

        # can't use display lists here since we're modifying texture coordinates
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RwOpenGLVASetMultiTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 0, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[0] )

            if openglMatFXApplyEnvMapSoft == openglMatFXEnvMapApply:
                RwOpenGLVASetMultiTexCoordATI( True, 1, 2, GL_FLOAT, len(RwTexCoords), openglEnvMapUVDataVAO, 0 )
            else:
                # texture coords are auto-generated
                RwOpenGLVADisableTexCoord( 1 )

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

            if openglMatFXApplyEnvMapSoft == openglMatFXEnvMapApply:
                RwOpenGLVASetMultiTexCoord( True, 1, 2, GL_FLOAT, len(RwTexCoords), openglEnvMapUVData )
            else:
                # texture coords are auto-generated
                RwOpenGLVADisableTexCoord( 1 )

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

        RwOpenGLSetActiveTextureUnit( 1 )
        glTexEnvi( GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE )
        RwOpenGLSetTexture( None )

        if openglMatFXApplyEnvMapSoft != openglMatFXEnvMapApply:
            glPopMatrix()
            glMatrixMode( GL_MODELVIEW )

            RwOpenGLDisable( rwGL_TEXTURE1_GEN_S )
            RwOpenGLDisable( rwGL_TEXTURE1_GEN_T )
            RwOpenGLDisable( rwGL_TEXTURE1_GEN_R )

        RwOpenGLSetActiveTextureUnit( 0 )
        RwOpenGLSetTexture( None )
    else:
        openglMatFXEnvMapRenderMP( objectLTM, instanceData, baseTexture, flags, envMapDataVoid )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglMatFXBumpMapRenderMP
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglMatFXBumpMapRenderMP( RwMatrix *objectLTM, RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *bumpMapDataVoid, const void *envMapDataVoid )
    bumpMapData: "MatFXBumpMapData" = None

    envMapData: "MatFXEnvMapData" = None

    bumpTexture: "RwTexture" = None

    envMapTexture: "RwTexture" = None

    envMapCoeff: "RwUInt32" = None

    vertexAlphaEnabled: "RwBool" = None

    srcBlend: "RwBlendFunction" = None

    destBlend: "RwBlendFunction" = None

    zWriteEnabled: "RwBool" = None

    alphaTestEnabled: "GLboolean" = None



    RWFUNCTION( RWSTRING( "openglMatFXBumpMapRenderMP" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != bumpMapDataVoid )

    bumpMapData = bumpMapDataVoid

    bumpTexture = bumpMapData.texture
    if None != bumpTexture:
        # bind the bump texture
        RwOpenGLSetTexture( bumpTexture )

        _rwOpenGLGetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, (void *)&vertexAlphaEnabled )
        _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&destBlend )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDINVSRCALPHA )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDZERO )

        alphaTestEnabled = RwOpenGLIsEnabled( rwGL_ALPHA_TEST )
        RwOpenGLDisable( rwGL_ALPHA_TEST )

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

        _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )

        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, rwBLENDONE )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )

        if GL_FALSE != alphaTestEnabled:
            RwOpenGLEnable( rwGL_ALPHA_TEST )

        # calculate the perturbed UVs for this mesh
        openglMatFXCalcBumpUVs( objectLTM, instanceData, bumpMapData )

        # can't use display lists since we're adjusting the texture coordinates
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglBumpMapUVDataVAO ) )
            RwOpenGLVASetTexCoordATI( True, 2, GL_FLOAT, len(RwTexCoords), openglBumpMapUVDataVAO, 0 )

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

            RwOpenGLVASetTexCoord( True, 2, GL_FLOAT, len(RwTexCoords), openglBumpMapUVData )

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

        envMapData = envMapDataVoid
        if None != envMapData:
            envMapTexture = envMapData.texture

            envMapCoeff = (RwFastRealToUInt32(envMapData.coef * 255) & 0xFF)
        else:
            envMapTexture = None

        if (None != envMapData) and (0 != envMapCoeff):
            openglMatFXEnvMapApply( objectLTM, instanceData, envMapData )

            RwOpenGLDisable( rwGL_LIGHTING )

            glColor4ub( 255, 255, 255, envMapCoeff )

            # we can't call a display list here since we're modifying the texture coordinates
            if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
                RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

                # set up client state pointers
                RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

                RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

                RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

                if openglMatFXApplyEnvMapSoft == openglMatFXEnvMapApply:
                    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( openglEnvMapUVDataVAO ) )

                    RwOpenGLVASetTexCoordATI( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 2, GL_FLOAT, len(RwTexCoords), openglEnvMapUVDataVAO, 0 )
                else:
                    # tex coords have been texgen'd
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

                if openglMatFXApplyEnvMapSoft == openglMatFXEnvMapApply:
                    RwOpenGLVASetTexCoord( (0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2))), 2, GL_FLOAT, len(RwTexCoords), openglEnvMapUVData )
                else:
                    # tex coords have been texgen'd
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

            if openglMatFXApplyEnvMapSoft != openglMatFXEnvMapApply:
                glPopMatrix()
                glMatrixMode( GL_MODELVIEW )

                RwOpenGLDisable( rwGL_TEXTURE0_GEN_S )
                RwOpenGLDisable( rwGL_TEXTURE0_GEN_T )
                RwOpenGLDisable( rwGL_TEXTURE0_GEN_R )

            RwOpenGLEnable( rwGL_LIGHTING )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, destBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )
    else:
        _rpMatFXOpenGLDefaultRender( instanceData, baseTexture, flags )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglMatFXDualRenderMP
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglMatFXDualRenderMP( RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *dualDataVoid, const void *uvanimDataVoid )
    dualData: "MatFXDualData" = None

    uvanimData: "MatFXUVAnimData" = None

    dualTexture: "RwTexture" = None

    dualUVTransformIdentity: "RwBool" = None


    RWFUNCTION( RWSTRING( "openglMatFXDualRenderMP" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != dualDataVoid )

    dualData = dualDataVoid

    dualUVTransformIdentity = True
    if None != uvanimDataVoid:
        uvanimData = uvanimDataVoid

        if (None != uvanimData.baseTransform) and (False == rwMatrixTestFlags(uvanimData.baseTransform, rwMATRIXINTERNALIDENTITY)):
            glMatrixMode( GL_TEXTURE )
            glPushMatrix()

            openglApplyUVTransform( uvanimData.baseTransform )

            _rpMatFXOpenGLDefaultRender( instanceData, baseTexture, flags )

            glPopMatrix()
            glMatrixMode( GL_MODELVIEW )
        else:
            _rpMatFXOpenGLDefaultRender( instanceData, baseTexture, flags )
    else:
        uvanimData = None
        _rpMatFXOpenGLDefaultRender( instanceData, baseTexture, flags )

    dualTexture = dualData.texture
    if None != dualTexture:
        vertexAlphaEnabled: "RwBool" = None

        srcBlend: "RwBlendFunction" = None

        destBlend: "RwBlendFunction" = None

        zWriteEnabled: "RwBool" = None


        _rwOpenGLGetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, (void *)&vertexAlphaEnabled )
        _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&destBlend )
        _rwOpenGLGetRenderState( rwRENDERSTATEZWRITEENABLE, (void *)&zWriteEnabled )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, (dualData.srcBlendMode) )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, (dualData.dstBlendMode) )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, False )

        # bind or unbind dual texture
        if 0 != (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
            RwOpenGLSetTexture( dualTexture )
        else:
            RwOpenGLSetTexture( None )

        if None != uvanimData:
            if None != uvanimData.dualTransform:
                dualUVTransformIdentity = rwMatrixTestFlags(uvanimData.dualTransform, rwMATRIXINTERNALIDENTITY)
                if False == dualUVTransformIdentity:
                    glMatrixMode( GL_TEXTURE )
                    glPushMatrix()

                    openglApplyUVTransform( uvanimData.dualTransform )

        # can't call the display list since we're changing the texture coordinates
        if (None != _rwOpenGLExt.ArrayObjectATI) and (GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName )):
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            # set up client state pointers
            RwOpenGLVASetPositionATI( 3, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.position )

            RwOpenGLVASetNormalATI( (0 != (flags & rxGEOMETRY_NORMALS)), GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.normal )

            RwOpenGLVASetColorATI( (0 != (flags & rxGEOMETRY_PRELIT)), 4, GL_UNSIGNED_BYTE, instanceData.vertexStride, instanceData.vaoName, instanceData.color )

            # if a second set of texture coordinates exist, use them
            # otherwise, fall back to reusing the first set
            if 0 != (flags & rpGEOMETRYTEXTURED2):
                RwOpenGLVASetTexCoordATI( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.vaoName, instanceData.texCoord[1] )
            else:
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

            # if a second set of texture coordinates exist, use them
            # otherwise, fall back to reusing the first set
            if 0 != (flags & rpGEOMETRYTEXTURED2):
                RwOpenGLVASetTexCoord( True, 2, GL_FLOAT, instanceData.vertexStride, instanceData.texCoord[1] )
            else:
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

        if (None != uvanimData) and (False == dualUVTransformIdentity):
            glPopMatrix()
            glMatrixMode( GL_MODELVIEW )

        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, vertexAlphaEnabled )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, destBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEZWRITEENABLE, zWriteEnabled )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglUVAnimRender
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglUVAnimRender( RxOpenGLMeshInstanceData *instanceData, RwTexture *baseTexture, const RwUInt32 flags, const void *uvanimDataVoid )
    uvanimData: "MatFXUVAnimData" = None


    RWFUNCTION( RWSTRING( "openglUVAnimRender" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != uvanimDataVoid )

    uvanimData = uvanimDataVoid

    if (None != uvanimData.baseTransform) and (False == rwMatrixTestFlags(uvanimData.baseTransform, rwMATRIXINTERNALIDENTITY)):
        glMatrixMode( GL_TEXTURE )
        glPushMatrix()

        openglApplyUVTransform( uvanimData.baseTransform )

        _rpMatFXOpenGLDefaultRender( instanceData, baseTexture, flags )

        glPopMatrix()
        glMatrixMode( GL_MODELVIEW )
    else:
        _rpMatFXOpenGLDefaultRender( instanceData, baseTexture, flags )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglApplyUVTransform
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglApplyUVTransform( RwMatrix *transform )
    RWFUNCTION( RWSTRING( "openglApplyUVTransform" ) )

    RWASSERT( None != transform )

    openglTextureTransform[0] = transform.right.x
    openglTextureTransform[1] = transform.right.y

    openglTextureTransform[4] = transform.up.x
    openglTextureTransform[5] = transform.up.y

    openglTextureTransform[12] = transform.pos.x
    openglTextureTransform[13] = transform.pos.y

    glMultMatrixf( openglTextureTransform )

    RWRETURNVOID()
