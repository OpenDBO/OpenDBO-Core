# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/opengl/nodeOpenGLWorldSectorAllInOne.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/opengl/nodeOpenGLWorldSectorAllInOne.c` (783 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  nodeOpenGLWorldSectorAllInOne.c
#
# Purpose: OpenGL All-In-One world sector pipelines
#

# =====================================================================
# Includes
# =====================================================================
from baworld import *  # noqa: F403 (it is fine)

from openglpipe import *  # noqa: F403 (it is fine)
from openglpipepriv import *  # noqa: F403 (it is fine)
from opengllights import *  # noqa: F403 (it is fine)
from nodeOpenGLWorldSectorAllInOne import *  # noqa: F403 (it is fine)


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


# =====================================================================
# Static function prototypes
# =====================================================================
RwBool: "static" = None
openglWorldSectorAllInOnePipelineInit( RxPipelineNode *node )

RwBool: "static" = None
openglWorldSectorAllInOneNode( RxPipelineNode * self, const RxPipelineNodeParam *params )

RwBool: "static" = None
openglDefaultWorldSectorInstanceCB( void *object, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA, const RwBool reinstance )

void: "static" = None
openglDefaultWorldSectorLightingCB( void *object )

void: "static" = None
openglAllInOneWorldSectorInstanceVertexArray( RxOpenGLMeshInstanceData *instanceData, const RpWorldSector *sector, RpWorldFlag worldFlags, RwInt32 numTexCoords, RwUInt8 *baseVertexMem )


# =====================================================================
# Global function definitions
# =====================================================================

#
# \ingroup worldextensionsopengl
# \ref RxNodeDefinitionGetOpenGLWorldSectorAllInOne returns an
# \ref RxNodeDefinition that can be used as a fragment in a custom OpenGL
# world sector pipeline.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \return \ref RxNodeDefinition for the OpenGL world sector All-In-One node.
#
# \see RxPipelineCreate
# \see RxPipelineDestroy
# \see RxPipelineLock
# \see RxLockedPipeUnlock
# \see RxLockedPipeAddFragment
# \see RxPipelineFindNodeByName
RxNodeDefinition *
def RxNodeDefinitionGetOpenGLWorldSectorAllInOne():
    static RwChar openglWorldSectorAllInOne_csl[] =
    RWSTRING( "OpenGLWorldSectorAllInOne.csl" )

    static RxNodeDefinition nodeOpenGLWorldSectorAllInOneCSL =
        openglWorldSectorAllInOne_csl, /* name */

        # node methods
        if True:  # scoped block (python does not have those, so here is an if)
            openglWorldSectorAllInOneNode, /* +node -= 1 body */
            None, /* +node -= 1 init */
            None, /* +node -= 1 term */
            openglWorldSectorAllInOnePipelineInit, /* +pipeline -= 1 node init */
            _rxOpenGLAllInOnePipelineTerm, /* +pipeline -= 1 node term */
            None, /* +pipeline -= 1 node config */
            None /* +config -= 1 message handler */
        ,

        # IO
        if True:  # scoped block (python does not have those, so here is an if)
            0, /* +num -= 1 clusters of interest */
            None, /* +clusters -= 1 of interest */
            None, /* +requirements -= 1 of input clusters */
            0, /* +num -= 1 outputs */
            None /* +output -= 1 specifications */
        ,

        len(_rxOpenGLAllInOnePrivateData), /* +size -= 1 of private data */
        rxNODEDEFCONST, /* +editable -= 1? */
        0 /* +unlocked -= 1 pipe count */

    RWAPIFUNCTION( RWSTRING( "RxNodeDefinitionGetOpenGLWorldSectorAllInOne" ) )

    RWRETURN( nodeOpenGLWorldSectorAllInOneCSL )



# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglWorldSectorAllInOnePipelineInit
#
# Purpose : Initialize the world sector all-in-one pipeline node.
#
# On entry: node - Pointer to RxPipelineNode.
#
# On exit : RwBool, TRUE if successfully initialized the pipeline node
# or FALSE if failed.
# ---------------------------------------------------------------------
RwBool: "static" = None
openglWorldSectorAllInOnePipelineInit( RxPipelineNode *node )
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWFUNCTION( RWSTRING( "openglWorldSectorAllInOnePipelineInit" ) )

    RWASSERT( None != node )

    # common all-in-one pipeline initialization
    if False == _rxOpenGLAllInOnePipelineInit(node):
        RWRETURN( False )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    # set the default callbacks for the world sector pipeline
    privateData.instanceDLandVA = True
    /* don't instance both display lists
    and vertex buffers by default */
    privateData.instanceCB = openglDefaultWorldSectorInstanceCB
    privateData.reinstanceCB = None
    /* worlds do not get reinstanced */
    privateData.lightingCB = openglDefaultWorldSectorLightingCB
    privateData.renderCB = _rxOpenGLDefaultAllInOneRenderCB

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglWorldSectorAllInOneNode
#
# Purpose : OpenGL world sector All-In-One node body.
#
# On entry: self - Pointer to RxPipelineNode.
#
# params - Pointer to constant RxPipelineNodeParam.
#
# On exit : RwBool, TRUE if successful, FALSE if not.
# ---------------------------------------------------------------------
RwBool: "static" = None
openglWorldSectorAllInOneNode( RxPipelineNode * self, const RxPipelineNodeParam *params )
    sector: "RpWorldSector" = None

    meshHeader: "RpMeshHeader" = None

    resEntry: "RwResEntry" = None

    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWFUNCTION( RWSTRING( "openglWorldSectorAllInOneNode" ) )

    RWASSERT( None != self )
    RWASSERT( None != params )

    sector = RxPipelineNodeParamGetData( params )
    RWASSERT( None != sector )

    # early out if there are no vertices
    if sector.numVertices <= 0:
        RWRETURN( True )

    meshHeader = sector.mesh

    # early out if there are no meshes
    if meshHeader.numMeshes <= 0:
        RWRETURN( True )

    # if the meshes have changed, we should re-instance
    resEntry = sector.repEntry
    if None != resEntry:
        resEntryHeader: "RxOpenGLResEntryHeader" = None


        resEntryHeader = (resEntry + 1)

        if resEntryHeader.serialNumber != meshHeader.serialNum:
            RwResourcesFreeResEntry( resEntry )
            resEntry = None

    privateData = self.privateData

    # does the resource entry already exist?
    if None != resEntry:
        # we have a resource entry, so use it
        RwResourcesUseResEntry( resEntry )
    else:
        resEntry = _rxOpenGLInstance( sector, sector, &(sector.repEntry), meshHeader, privateData.instanceDLandVA, privateData.instanceCB )

        if None == resEntry:
            RWRETURN( False )

    # set up lights
    if None != privateData.lightingCB:
        privateData.lightingCB( sector )

    # disable normal normalization
    RwOpenGLDisable( rwGL_NORMALIZE )

    # render
    if None != privateData.renderCB:
        worldFlags: "RwUInt32" = None


        worldFlags = RpWorldGetFlags( RWSRCGLOBAL(curWorld) )

        privateData.renderCB( resEntry, sector, rwSECTORATOMIC, worldFlags )

    RwOpenGLDisable( rwGL_LIGHTING )

    # #if defined(RWMETRICS)  (preprocessor? i barely know her)
    RWSRCGLOBAL(metrics).numVertices += RpWorldSectorGetNumVertices(sector)
    RWSRCGLOBAL(metrics).numTriangles += RpWorldSectorGetNumTriangles(sector)
    # #endif /* defined(RWMETRICS) */

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglDefaultWorldSectorInstanceCB
#
# Purpose : Default OpenGL world sector Instance Callback.
#
# On entry: object - Void pointer to the object.
#
# instanceData - Pointer to RxOpenGLMeshInstanceData.
#
# instanceDLandVA - Constant RwBool, TRUE if to instance both display
# lists and vertex arrays, FALSE to choose the best
# sort.
#
# reinstance - Constant RwBool, TRUE to reinstance, FALSE to instance.
#
# On exit : RwBool, TRUE if successfully instanced, FALSE if not.
# ---------------------------------------------------------------------
RwBool: "static" = None
openglDefaultWorldSectorInstanceCB( void *object, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA, const RwBool reinstance __RWUNUSEDRELEASE__ )
    sector: "RpWorldSector" = None

    worldFlags: "RwUInt32" = None

    numTexCoords: "RwInt32" = None


    RWFUNCTION( RWSTRING( "openglDefaultWorldSectorInstanceCB" ) )

    RWASSERT( None != object )
    RWASSERT( None != instanceData )
    RWASSERT( False == reinstance ); /* we don't reinstance world sectors */

    sector = object

    worldFlags = RpWorldGetFlags( RWSRCGLOBAL(curWorld) )

    # get the vertex descriptor
    instanceData.vertexDesc = worldFlags

    RWASSERT( GL_FALSE == glIsList( instanceData.displayList ) )

    numTexCoords = 0
    if 0 != (worldFlags & rpWORLDTEXTURED):
        numTexCoords = 1
    if 0 != (worldFlags & rpWORLDTEXTURED2):
        numTexCoords = 2

    # when NVIDIA VAR or ATI VAO is available, it's always better to
    # use vertex arrays
    if not _rwOpenGLVertexHeapAvailable() and (None == _rwOpenGLExt.NewObjectBufferATI):
        # generate a display list
        instanceData.displayList = glGenLists( 1 )
        RWASSERT( 0 != instanceData.displayList )

        # compile the display list
        _rxOpenGLInstanceDisplayList( instanceData, worldFlags, rwSECTORATOMIC, numTexCoords, ((0 == numTexCoords) ? None : sector.texCoords), ((0 == (worldFlags & rpWORLDPRELIT)) ? None : sector.preLitLum), ((0 == (worldFlags & rpWORLDNORMALS)) ? None : sector.normals), sector.vertices )

    # check if the display list instancing completed successfully
    # or if this pipeline requires both a display list and vertex array
    # instancing for special effects
    if (GL_FALSE == glIsList( instanceData.displayList )) or (False != instanceDLandVA):
        baseVertexMem: "RwUInt8" = None


        # position
        instanceData.vertexStride = len(RwV3d)

        # normals
        if 0 != (worldFlags & rxGEOMETRY_NORMALS):
            instanceData.vertexStride += len(RwV3d)

        # prelight
        if 0 != (worldFlags & rxGEOMETRY_PRELIT):
            instanceData.vertexStride += len(RwRGBA)

        # texture coordinates
        instanceData.vertexStride += numTexCoords * len(RwTexCoords)

        instanceData.vertexDataSize = instanceData.numVertices * instanceData.vertexStride

        # allocate the vertex memory, either in system or video memory with the latter preferred
        if _rwOpenGLVertexHeapAvailable():
            RWASSERT( None == instanceData.sysMemVertexData )

            instanceData.vidMemVertexData = _rwOpenGLVertexHeapStaticMalloc( instanceData.vertexDataSize )
            RWASSERT( None != instanceData.vidMemVertexData )
            if None == instanceData.vidMemVertexData:
                RWERROR( (E_RW_NOMEM, instanceData.vertexDataSize) )
                RWRETURN( False )

            instanceData.vidMemDataIsStatic = True
            baseVertexMem = instanceData.vidMemVertexData
        else:
            RWASSERT( None == instanceData.vidMemVertexData )

            instanceData.sysMemVertexData = RwMalloc( instanceData.vertexDataSize, rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)
            RWASSERT( None != instanceData.sysMemVertexData )
            if None == instanceData.sysMemVertexData:
                RWERROR( (E_RW_NOMEM, instanceData.vertexDataSize) )
                RWRETURN( False )

            baseVertexMem = instanceData.sysMemVertexData

        openglAllInOneWorldSectorInstanceVertexArray( instanceData, sector, worldFlags, numTexCoords, baseVertexMem )

        # ATI Vertex Array Object
        if None != _rwOpenGLExt.NewObjectBufferATI:
            offset: "RwUInt8" = None

            idx: "RwInt32" = None


            instanceData.vaoName = _rwOpenGLExt.NewObjectBufferATI( instanceData.vertexDataSize, instanceData.sysMemVertexData, GL_STATIC_ATI )
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

            offset = 0

            instanceData.position = offset
            offset += len(RwV3d)

            # normals
            if 0 != (worldFlags & rxGEOMETRY_NORMALS):
                instanceData.normal = offset
                offset += len(RwV3d)

            # prelight
            if 0 != (worldFlags & rxGEOMETRY_PRELIT):
                instanceData.color = offset
                offset += len(RwRGBA)

            # texture coordinates
            for idx in range(0, numTexCoords):
                instanceData.texCoord[idx] = offset
                offset += len(RwTexCoords)
        else:
            offset: "RwUInt8" = None

            idx: "RwInt32" = None


            offset = baseVertexMem

            instanceData.position = offset
            offset += len(RwV3d)

            # normals
            if 0 != (worldFlags & rxGEOMETRY_NORMALS):
                instanceData.normal = offset
                offset += len(RwV3d)

            # prelight
            if 0 != (worldFlags & rxGEOMETRY_PRELIT):
                instanceData.color = offset
                offset += len(RwRGBA)

            # texture coordinates
            for idx in range(0, numTexCoords):
                instanceData.texCoord[idx] = offset
                offset += len(RwTexCoords)

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglDefaultWorldSectorLightingCB
#
# Purpose : Default OpenGL world sector Lighting Callback.
#
# On entry: object - Void pointer to the object.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglDefaultWorldSectorLightingCB( void *object )
    worldFlags: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglDefaultWorldSectorLightingCB" ) )

    RWASSERT( None != object )

    worldFlags = RpWorldGetFlags( RWSRCGLOBAL(curWorld) )

    if 0 != (worldFlags & rxGEOMETRY_LIGHT):
        sector: "RpWorldSector" = None

        lightingEnabled: "RwBool" = None

        curLight: "RwLLLink" = None

        endLight: "RwLLLink" = None


        sector = object

        # assume lighting is disabled until we have enumerated
        # all possible light sources
        lightingEnabled = False

        # global lights (ambient & directional)
        lightingEnabled |= _rwOpenGLLightsGlobalLightsEnable(rpLIGHTLIGHTWORLD,True)

        # local lights (point, spot & soft spot)

        # increase the marker
        RWSRCGLOBAL(lightFrame) += 1

        # lights in the sector
        curLight = rwLinkListGetFirstLLLink( sector.lightsInWorldSector )
        endLight = rwLinkListGetTerminator( sector.lightsInWorldSector )

        while curLight != endLight:
            lightTie: "RpLightTie" = None


            lightTie = rwLLLinkGetData( curLight, RpLightTie, lightInWorldSector )

            # lightTie may actually be a dummyTie from an enclosing ForAll

            # check to see if the light has already been applied and is set to
            # light atomics
            if (None != lightTie.light) and (0 != rwObjectTestFlags( lightTie.light, rpLIGHTLIGHTWORLD )):
                lightingEnabled |= _rwOpenGLLightsLocalLightEnable( lightTie.light )

            # next light
            curLight = rwLLLinkGetNext( curLight )

        # now enable the lights required
        _rwOpenGLLightsEnable( lightingEnabled )
    else:
        # disable all lights
        _rwOpenGLLightsEnable( False )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglAllInOneWorldSectorInstanceVertexArray
#
# Purpose : Instance world sector geometry into an OpenGL vertex array.
#
# On entry:
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglAllInOneWorldSectorInstanceVertexArray( RxOpenGLMeshInstanceData *instanceData, const RpWorldSector *sector, RpWorldFlag worldFlags, RwInt32 numTexCoords, RwUInt8 *baseVertexMem )
    offset: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglAllInOneWorldSectorInstanceVertexArray" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != sector )
    RWASSERT( None != baseVertexMem )

    # positions
    if True:  # scoped block (python does not have those, so here is an if)
        position: "RwV3d" = None

        vertexData: "RwUInt8" = None

        numVertices: "RwUInt32" = None


        position = &(sector.vertices[instanceData.minVertexIdx])
        vertexData = baseVertexMem
        numVertices = instanceData.numVertices

        while numVertices -= 1:
            *(vertexData) = *position

            vertexData += instanceData.vertexStride

            position += 1

    offset = len(RwV3d)

    # normals
    if 0 != (worldFlags & rpWORLDNORMALS):
        normal: "RpVertexNormal" = None

        vertexData: "RwUInt8" = None

        numVertices: "RwUInt32" = None


        normal = &(sector.normals[instanceData.minVertexIdx])
        vertexData = baseVertexMem + offset
        numVertices = instanceData.numVertices

        while numVertices -= 1:
            RPV3DFROMVERTEXNORMAL( *(vertexData), *normal )

            vertexData += instanceData.vertexStride

            normal += 1

        offset += len(RwV3d)

    # instance prelight
    if 0 != (worldFlags & rpWORLDPRELIT):
        color: "RwRGBA" = None

        materialColor: "RwRGBA" = None

        vertexData: "RwUInt8" = None

        numVertices: "RwUInt32" = None

        alpha: "RwUInt8" = None


        color = ( (&(sector.preLitLum[instanceData.minVertexIdx])) )
        RWASSERT( None != color )

        materialColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != materialColor )

        vertexData = baseVertexMem + offset
        numVertices = instanceData.numVertices

        # assume opaque
        alpha = 0xFF

        if (0 != (worldFlags & rpWORLDMODULATEMATERIALCOLOR)) and (0xFFFFFFFF != *(materialColor)):
            while numVertices -= 1:
                # bits     info
                # --------------
                # 24-31    alpha
                # 16-23    blue
                # 8-15     green
                # 0-7      red
                *(vertexData) =
                ( ((color.alpha * (materialColor.alpha + 1)) & 0xFF00) << 16) |
                ( ((color.blue * (materialColor.blue + 1)) & 0xFF00) << 8 ) |
                ( ((color.green * (materialColor.green + 1)) & 0xFF00) ) |
                ( ((color.red * (materialColor.red + 1)) & 0xFF00) >> 8 )

                alpha &= color.alpha

                color += 1

                vertexData += instanceData.vertexStride
        else:
            while numVertices -= 1:
                *(vertexData) = *color

                alpha &= color.alpha

                color += 1

                vertexData += instanceData.vertexStride

        instanceData.vertexAlpha = (alpha != 0xFF)

        offset += len(RwRGBA)
    else:
        instanceData.vertexAlpha = False

    # instance texture coordinates
    if 0 != numTexCoords:
        idx: "RwInt32" = None


        RWASSERT( 0 != ((worldFlags & rpWORLDTEXTURED) or (worldFlags & rpWORLDTEXTURED2)) )

        for idx in range(0, numTexCoords):
            texCoord: "RwTexCoords" = None

            vertexData: "RwUInt8" = None

            numVertices: "RwUInt32" = None


            texCoord = ( &(sector.texCoords[idx][instanceData.minVertexIdx]) )

            vertexData = baseVertexMem + offset
            numVertices = instanceData.numVertices

            while numVertices -= 1:
                *(vertexData) = *texCoord

                texCoord += 1

                vertexData += instanceData.vertexStride

            offset += len(RwTexCoords)

    RWRETURNVOID()
