# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamskinopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamskinopengl.c` (536 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamskinopengl.c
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

from teamskinopengl import *  # noqa: F403 (it is fine)
from teamshadowopengl import *  # noqa: F403 (it is fine)
from teamrenderopengl import *  # noqa: F403 (it is fine)

from ........rpskin2..skin import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================
openglTeamSkinPipeIdx = \
TEAMPIPENULL


# =====================================================================
# Global variables
# =====================================================================
_rpTeamOpenGLSkinDefaultReinstanceCB = \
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
# Function: _rpTeamSkinCustomPipelineCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpTeamSkinCustomPipelineCreate( void )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpTeamSkinCustomPipelineCreate" ) )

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

        # we want Team to handle all the lighting
        RxOpenGLAllInOneSetLightingCallBack(pipeNode,_rwOpenGLTeamLightingCB)

        openglTeamSkinPipeIdx = _rpTeamPipeAddPipeDefinition( pipe, None, None )

        _rpTeamOpenGLSetRenderPipeline( pipe, TEAMOPENGLPIPEID_SKINNED )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpTeamSkinCustomPipelineDestroy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpTeamSkinCustomPipelineDestroy( void )
    RWFUNCTION( RWSTRING( "_rpTeamSkinCustomPipelineDestroy" ) )

    if TEAMPIPENULL != openglTeamSkinPipeIdx:
        _rpTeamPipeRemovePipeDefinition( openglTeamSkinPipeIdx )
        openglTeamSkinPipeIdx = TEAMPIPENULL

        _rpTeamOpenGLSetRenderPipeline( None, TEAMOPENGLPIPEID_SKINNED )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rpTeamSkinGetCustomPipeline
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RxPipeline *
_rpTeamSkinGetCustomPipeline( void )
    RWFUNCTION( RWSTRING( "_rpTeamSkinGetCustomPipeline" ) )

    RWRETURN( _rpTeamPipeGetPipeline( openglTeamSkinPipeIdx ) )


# ---------------------------------------------------------------------
# Function: _rpTeamSkinMatBlendUpdating
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwMatrix *
_rpTeamSkinMatBlendUpdating( RpSkin *skin, RwFrame *frame, RpHAnimHierarchy *hierarchy, RwMatrix *matrixArray )
    RWFUNCTION(RWSTRING("_rpTeamSkinMatBlendUpdating"))

    if None != hierarchy:
        i: "RwInt32" = None

        skinToBone: "RwMatrix" = None

        matrixArray = _rpSkinGlobals.matrixCache.aligned

        # get the bone information
        skinToBone = RpSkinGetSkinToBoneMatrices(skin)
        RWASSERT( None != skinToBone )

        if 0 != (hierarchy.flags & rpHANIMHIERARCHYNOMATRICES):
            ltm: "RwMatrix" = None

            inverseAtomicLTM: "RwMatrix" = None

            temmatrix: "RwMatrix" = None

            i: "RwInt32" = None


            ltm = RwFrameGetLTM(frame)
            RWASSERT(None != ltm)

            RwMatrixInvert(inverseAtomicLTM, ltm)

            for i in range(0, hierarchy.numNodes):
                node: "RwFrame" = None
                ltm: "RwMatrix" = None

                node = hierarchy.pNodeInfo[i].pFrame
                RWASSERT(None != node)
                ltm = RwFrameGetLTM(node)
                RWASSERT(None != ltm)

                RwMatrixMultiply( temmatrix, skinToBone[i], ltm )
                RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )
        elif 0 != (hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES):
            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( matrixArray[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
        else:
            inverseAtomicLTM: "RwMatrix" = None

            temmatrix: "RwMatrix" = None


            RwMatrixInvert(inverseAtomicLTM, RwFrameGetLTM(frame))

            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )
                RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )

    RWRETURN( matrixArray )


# ---------------------------------------------------------------------
# Function: _rpTeamOpenGLSkinAllInOneAtomicReinstanceCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpTeamOpenGLSkinAllInOneAtomicReinstanceCB( void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )
    atomic: "RpAtomic" = None

    savedSkinMatrixArray: "RwMatrix" = None

    hierarchy: "RpHAnimHierarchy" = None

    returnVal: "RwBool" = None


    RWFUNCTION( RWSTRING( "_rpTeamOpenGLSkinAllInOneAtomicReinstanceCB" ) )

    RWASSERT( None != object )
    RWASSERT( None != resEntry )
    RWASSERT( None != meshHeader )

    atomic = object

    # save the global matrix cache
    savedSkinMatrixArray = _rpSkinGlobals.matrixCache.aligned

    hierarchy = RpHAnimFrameGetHierarchy( _rpTeamPlayerGetCurrentPlayer().frame )
    RPSKINATOMICGETDATA( atomic ).hierarchy = hierarchy

    # force to use the already calculated matrix array
    _rpSkinGlobals.matrixCache.aligned = _rpTeamSkinGetCurrentMatrixCache()

    # normal skinning re-instance function
    return Val = _rpTeamOpenGLSkinDefaultReinstanceCB( object, resEntry, meshHeader, instanceDLandVA, instanceCB )

    # restore the saved global matrix cache
    _rpSkinGlobals.matrixCache.aligned = savedSkinMatrixArray

    RWRETURN( returnVal )


# ---------------------------------------------------------------------
# Function: _rpTeamOpenGLSkinAllInOneRenderCB
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rpTeamOpenGLSkinAllInOneRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    lightingEnabled: "RwBool" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "_rpTeamOpenGLSkinAllInOneRenderCB" ) )

    # get the instanced data
    resEntryHeader = (repEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    lightingEnabled = RwOpenGLIsEnabled( rwGL_LIGHTING )

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        savedMatColor: "RwRGBA" = None

        playerMatColor: "RwRGBA" = None

        matColor: "RwRGBA" = None

        vertexAlphaEnabled: "RwBool" = None


        RWASSERT( None != instanceData.material )

        savedMatColor = *(RpMaterialGetColor( instanceData.material ))

        playerMatColor = *RpTeamMaterialGetPlayerColor( instanceData.material, _rpTeamPlayerGetCurrentPlayer() )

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
            playerTexture: "RwTexture" = None


            playerTexture = RpTeamMaterialGetPlayerTexture( instanceData.material, _rpTeamPlayerGetCurrentPlayer() )

            RwOpenGLSetTexture( playerTexture )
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
