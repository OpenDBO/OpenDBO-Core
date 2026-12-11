# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teammatfxopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teammatfxopengl.c` (473 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teammatfxopengl.c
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
from teamplayer import *  # noqa: F403 (it is fine)
from teammatfx import *  # noqa: F403 (it is fine)

from teamopengl import *  # noqa: F403 (it is fine)
from teamskinopengl import *  # noqa: F403 (it is fine)
from teammatfxopengl import *  # noqa: F403 (it is fine)
from teamshadowopengl import *  # noqa: F403 (it is fine)
from teamrenderopengl import *  # noqa: F403 (it is fine)

from ........rpmatfx..effectPipes import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================
openglTeamMatFXPipeIdx = TEAMPIPENULL

openglTeamSkinMatFXPipeIdx = TEAMPIPENULL


# =====================================================================
# Global variables
# =====================================================================
openglTeamMatFXDefaultRenderCB = \
None

RwBool: "extern" = None
_rwOpenGLSetRenderState( RwRenderState state, void *param )


# =====================================================================
# Static function prototypes
# =====================================================================


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpTeamMatFXPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpTeamMatFXPipelineCreate( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpTeamMatFXPipelineCreate" ) )

    pipe = _rpMatFXOpenGLAtomicPipelineCreate()
    if None != pipe:
        openglTeamMatFXPipeIdx = _rpTeamPipeAddPipeDefinition( pipe, None, None )

        _rpTeamOpenGLSetRenderPipeline( pipe, TEAMOPENGLPIPEID_STATIC_MATFX )

    pipe = _rpSkinOpenGLPipelineCreate( rpSKINTYPEMATFX, _rpMatFXOpenGLAllInOneRenderCB )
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

        # overload the matfx render callback
        if None == openglTeamMatFXDefaultRenderCB:
            openglTeamMatFXDefaultRenderCB = RxOpenGLAllInOneGetRenderCallBack( pipeNode )
        RxOpenGLAllInOneSetRenderCallBack( pipeNode, _rpTeamOpenGLMatFXRenderCB )

        # we want Team to handle all the lighting
        RxOpenGLAllInOneSetLightingCallBack(pipeNode,_rwOpenGLTeamLightingCB)

        openglTeamSkinMatFXPipeIdx = _rpTeamPipeAddPipeDefinition( pipe, None, None )

        _rpTeamOpenGLSetRenderPipeline( pipe, TEAMOPENGLPIPEID_SKINNED_MATFX )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpTeamMatFXPipelineDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpTeamMatFXPipelineDestroy( void )
    RWFUNCTION( RWSTRING( "_rpTeamMatFXPipelineDestroy" ) )

    if TEAMPIPENULL != openglTeamMatFXPipeIdx:
        _rpTeamPipeRemovePipeDefinition( openglTeamMatFXPipeIdx )
        openglTeamMatFXPipeIdx = TEAMPIPENULL

        _rpTeamOpenGLSetRenderPipeline( None, TEAMOPENGLPIPEID_STATIC_MATFX )

    if TEAMPIPENULL != openglTeamSkinMatFXPipeIdx:
        _rpTeamPipeRemovePipeDefinition( openglTeamSkinMatFXPipeIdx )
        openglTeamSkinMatFXPipeIdx = TEAMPIPENULL

        _rpTeamOpenGLSetRenderPipeline( None, TEAMOPENGLPIPEID_SKINNED_MATFX )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rpTeamMatFXGetPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpTeamMatFXGetPipeline( RpTeamElementType type, RwBool __RWUNUSED__ uv2 )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpTeamMatFXGetPipeline" ) )

    pipe = None
    if rpTEAMELEMENTSTATIC == type:
        pipe = _rpTeamPipeGetPipeline( openglTeamMatFXPipeIdx )
    elif rpTEAMELEMENTSKINNED == type:
        pipe = _rpTeamPipeGetPipeline( openglTeamSkinMatFXPipeIdx )

    RWRETURN( pipe )


# ---------------------------------------------------------------------
# Function: _rpTeamOpenGLMatFXRenderCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpTeamOpenGLMatFXRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    lightingEnabled: "RwBool" = None

    identityMtx: "RwMatrix" = None

    objectLTM: "RwMatrix" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "_rpTeamOpenGLMatFXRenderCB" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    lightingEnabled = RwOpenGLIsEnabled( rwGL_LIGHTING )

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
        savedMatColor: "RwRGBA" = None

        playerMatColor: "RwRGBA" = None

        matColor: "RwRGBA" = None

        matfxData: "rpMatFXMaterialData" = None

        effectType: "RpMatFXMaterialFlags" = None

        playerTexture: "RwTexture" = None


        RWASSERT( None != instanceData.material )

        savedMatColor = *(RpMaterialGetColor( instanceData.material ))

        playerMatColor = *RpTeamMaterialGetPlayerColor( instanceData.material, _rpTeamPlayerGetCurrentPlayer())

        matColor = playerMatColor
        RWASSERT( None != matColor )

        RpMaterialSetColor( instanceData.material, matColor )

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

        playerTexture = RpTeamMaterialGetPlayerTexture( instanceData.material, _rpTeamPlayerGetCurrentPlayer() )

        match effectType:
            case rpMATFXEFFECTBUMPMAP:
                bumpMapData: "MatFXBumpMapData" = None


                bumpMapData = MATFXOPENGLBUMPMAPGETDATA( instanceData.material )
                RWASSERT( None != bumpMapData )

                RWASSERT( None != _rpMatFXOpenGLBumpMapRender )
                _rpMatFXOpenGLBumpMapRender( objectLTM, instanceData, playerTexture, flags, bumpMapData, None )
            break

            case rpMATFXEFFECTENVMAP:
                envMapData: "MatFXEnvMapData" = None


                envMapData = MATFXOPENGLENVMAPGETDATA( instanceData.material, rpSECONDPASS )
                RWASSERT( None != envMapData )

                RWASSERT( None != _rpMatFXOpenGLEnvMapRender )
                _rpMatFXOpenGLEnvMapRender( objectLTM, instanceData, playerTexture, flags, envMapData )
            break

            case rpMATFXEFFECTBUMPENVMAP:
                envMapData: "MatFXEnvMapData" = None

                bumpMapData: "MatFXBumpMapData" = None


                envMapData = MATFXOPENGLENVMAPGETDATA( instanceData.material, rpTHIRDPASS )
                RWASSERT( None != envMapData )

                bumpMapData = MATFXOPENGLBUMPMAPGETDATA( instanceData.material )
                RWASSERT( None != bumpMapData )

                _rpMatFXOpenGLBumpMapRender( objectLTM, instanceData, playerTexture, flags, bumpMapData, envMapData )
            break

            case rpMATFXEFFECTDUAL:
                dualData: "MatFXDualData" = None


                dualData = MATFXOPENGLDUALGETDATA( instanceData.material )
                RWASSERT( None != dualData )

                _rpMatFXOpenGLDualRender( instanceData, playerTexture, flags, dualData, None )
            break

            case rpMATFXEFFECTUVTRANSFORM:
                uvanimData: "MatFXUVAnimData" = None


                uvanimData = MATFXOPENGLUVANIMGETDATA( instanceData.material )
                RWASSERT( None != uvanimData )

                _rpMatFXOpenGLUVAnimRender( instanceData, playerTexture, flags, uvanimData )
            break

            case rpMATFXEFFECTDUALUVTRANSFORM:
                dualData: "MatFXDualData" = None

                uvanimData: "MatFXUVAnimData" = None


                dualData = MATFXOPENGLDUALUVANIMGETDUALDATA( instanceData.material )
                RWASSERT( None != dualData )

                uvanimData = MATFXOPENGLUVANIMGETDATA( instanceData.material )
                RWASSERT( None != uvanimData )

                _rpMatFXOpenGLDualRender( instanceData, playerTexture, flags, dualData, uvanimData )
            break

            case _:
                _rpMatFXOpenGLDefaultRender( instanceData, playerTexture, flags )

        RpMaterialSetColor( instanceData.material, savedMatColor )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    # #if defined(TEAMSHADOWALLINONE)  (preprocessor? i barely know her)
    _rpTeamOpenGLSkinShadowRenderCB( repEntry, object, type, flags )
    # #endif /* defined(TEAMSHADOWALLINONE) */

    RWRETURNVOID()



# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function:
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
