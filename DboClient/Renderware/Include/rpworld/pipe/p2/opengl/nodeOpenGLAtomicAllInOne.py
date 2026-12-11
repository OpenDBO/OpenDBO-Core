# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/opengl/nodeOpenGLAtomicAllInOne.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/opengl/nodeOpenGLAtomicAllInOne.c` (1619 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  nodeOpenGLAtomicAllInOne.c
#
# Purpose: OpenGL All-In-One world atomic pipelines
#

# =====================================================================
# Includes
# =====================================================================

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

from baworld import *  # noqa: F403 (it is fine)
from openglpipe import *  # noqa: F403 (it is fine)
from openglpipepriv import *  # noqa: F403 (it is fine)
from opengllights import *  # noqa: F403 (it is fine)
from nodeOpenGLAtomicAllInOne import *  # noqa: F403 (it is fine)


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

# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================
RwBool: "static" = None
openglAtomicAllInOnePipelineInit( RxPipelineNode *node )

RwBool: "static" = None
openglDefaultAtomicInstanceCB( void *object, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA, const RwBool reinstance )

RwBool: "static" = None
openglDefaultAtomicReinstanceCB( void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )

void: "static" = None
openglUpdateMorphInstance( RwResEntry *resEntry, const RpMeshHeader *meshHeader, RpAtomic *atomic, RpGeometry *geometry, const RpInterpolator *interp, RxOpenGLMeshInstanceData *instanceData )


# =====================================================================
# Global function definitions
# =====================================================================

#
# \ingroup worldextensionsopengl
# \ref RxNodeDefinitionGetOpenGLAtomicAllInOne returns an
# \ref RxNodeDefinition that can be used as a fragment in a custom OpenGL
# atomic pipeline.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \return \ref RxNodeDefinition for the OpenGL atomic All-In-One node.
#
# \see RxPipelineCreate
# \see RxPipelineDestroy
# \see RxPipelineLock
# \see RxLockedPipeUnlock
# \see RxLockedPipeAddFragment
# \see RxPipelineFindNodeByName
RxNodeDefinition *
def RxNodeDefinitionGetOpenGLAtomicAllInOne():
    openglAtomicAllInOne_csl = RWSTRING( "OpenGLAtomicAllInOne.csl" )

    static RxNodeDefinition nodeOpenGLAtomicAllInOneCSL =
        openglAtomicAllInOne_csl, /* name */

        # node methods
        if True:  # scoped block (python does not have those, so here is an if)
            _rxOpenGLDefaultAtomicAllInOneNode, /* +node -= 1 body */
            None, /* +node -= 1 init */
            None, /* +node -= 1 term */
            openglAtomicAllInOnePipelineInit, /* +pipeline -= 1 node init */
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

    RWAPIFUNCTION( RWSTRING( "RxNodeDefinitionGetOpenGLAtomicAllInOne" ) )

    RWRETURN( nodeOpenGLAtomicAllInOneCSL )


# ---------------------------------------------------------------------
# Function: _rxOpenGLAllInOneAtomicInstanceVertexArray
#
# Purpose : Instance atomic geometry into an OpenGL vertex array.
#
# On entry:
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rxOpenGLAllInOneAtomicInstanceVertexArray( RxOpenGLMeshInstanceData *instanceData, RpAtomic *atomic, const RpGeometry *geometry, RpGeometryFlag geomFlags, RwInt32 numTexCoords, const RwBool reinstance, RxVertexIndex *remapTable, RwUInt8 *baseVertexMem )
    interp: "RpInterpolator" = None

    startMT: "RwInt32" = None

    endMT: "RwInt32" = None

    offset: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rxOpenGLAllInOneAtomicInstanceVertexArray" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != atomic )
    RWASSERT( None != geometry )
    RWASSERT( None != baseVertexMem )

    interp = RpAtomicGetInterpolator( atomic )
    RWASSERT( None != interp )

    startMT = RpInterpolatorGetStartMorphTarget( interp )
    endMT = RpInterpolatorGetEndMorphTarget( interp )

    # instance positions and normals using morph targets where available
    if startMT == endMT:
        # positions
        if (0 != (geometry.lockedSinceLastInst & rpGEOMETRYLOCKVERTICES)) or (False == reinstance):
            position: "RwV3d" = None

            vertexData: "RwUInt8" = None

            numVertices: "RwUInt32" = None


            position = &(geometry.morphTarget[startMT].verts[instanceData.minVertexIdx])
            vertexData = baseVertexMem
            numVertices = instanceData.numVertices

            # have we remapped vertex data to reduce vertex array usage?
            if None == remapTable:
                RWASSERT( False == instanceData.remapVertexData )

                while numVertices -= 1:
                    *(vertexData) = *position

                    vertexData += instanceData.vertexStride

                    position += 1
            else:
                idx: "RwUInt32" = None


                RWASSERT( False != instanceData.remapVertexData )

                for idx in range(0, numVertices):
                    *( vertexData ) = position[ remapTable[idx] ]
                    vertexData += instanceData.vertexStride

        # normals
        if (0 != (geomFlags & rxGEOMETRY_NORMALS)) and ((0 != (geometry.lockedSinceLastInst & rpGEOMETRYLOCKNORMALS)) or (False == reinstance)):
            normal: "RwV3d" = None

            vertexData: "RwUInt8" = None

            numVertices: "RwUInt32" = None


            normal = &(geometry.morphTarget[startMT].normals[instanceData.minVertexIdx])
            vertexData = baseVertexMem + len(RwV3d)
            numVertices = instanceData.numVertices

            # have we remapped vertex data to reduce vertex array usage?
            if None == remapTable:
                RWASSERT( False == instanceData.remapVertexData )

                while numVertices -= 1:
                    *(vertexData) = *normal

                    vertexData += instanceData.vertexStride

                    normal += 1
            else:
                idx: "RwUInt32" = None


                RWASSERT( False != instanceData.remapVertexData )

                for idx in range(0, numVertices):
                    *( vertexData ) = normal[ remapTable[idx] ]
                    vertexData += instanceData.vertexStride
    else:
        morphScale: "RwReal" = None

        vertex1: "RwV3d" = None

        vertex2: "RwV3d" = None

        vertexData: "RwUInt8" = None

        numVertices: "RwUInt32" = None


        RWASSERT( None == remapTable )
        RWASSERT( False == instanceData.remapVertexData )

        morphScale = interp.recipTime * interp.position

        vertex1 = &(geometry.morphTarget[startMT].verts[instanceData.minVertexIdx])
        RWASSERT( None != vertex1)

        vertex2 = &(geometry.morphTarget[endMT].verts[instanceData.minVertexIdx])
        RWASSERT( None != vertex2 )

        vertexData = baseVertexMem
        numVertices = instanceData.numVertices

        if 0 != (geomFlags & rxGEOMETRY_NORMALS):
            normal1: "RwV3d" = None

            normal2: "RwV3d" = None


            normal1 = &(geometry.morphTarget[startMT].normals[instanceData.minVertexIdx])
            RWASSERT( None != normal1)

            normal2 = &(geometry.morphTarget[endMT].normals[instanceData.minVertexIdx])
            RWASSERT( None != normal2 )

            while numVertices -= 1:
                vertex: "RwV3d" = None

                normal: "RwV3d" = None


                vertex = vertexData

                # positions
                vertex.x = vertex1.x + (vertex2.x - vertex1.x) * morphScale
                vertex.y = vertex1.y + (vertex2.y - vertex1.y) * morphScale
                vertex.z = vertex1.z + (vertex2.z - vertex1.z) * morphScale

                vertex1 += 1
                vertex2 += 1

                normal = vertex + 1

                # normals
                normal.x = normal1.x + (normal2.x - normal1.x) * morphScale
                normal.y = normal1.y + (normal2.y - normal1.y) * morphScale
                normal.z = normal1.z + (normal2.z - normal1.z) * morphScale

                normal1 += 1
                normal2 += 1

                vertexData += instanceData.vertexStride
        else:
            while numVertices -= 1:
                vertex: "RwV3d" = None


                vertex = vertexData

                # positions
                vertex.x = vertex1.x + (vertex2.x - vertex1.x) * morphScale
                vertex.y = vertex1.y + (vertex2.y - vertex1.y) * morphScale
                vertex.z = vertex1.z + (vertex2.z - vertex1.z) * morphScale

                vertex1 += 1
                vertex2 += 1

                vertexData += instanceData.vertexStride

    offset = len(RwV3d)
    if 0 != (geomFlags & rxGEOMETRY_NORMALS):
        offset += len(RwV3d)

    # instance prelight
    if (0 != (geomFlags & rxGEOMETRY_PRELIT)) and ((0 != (geometry.lockedSinceLastInst & rpGEOMETRYLOCKPRELIGHT)) or (False == reinstance)):
        color: "RwRGBA" = None

        materialColor: "RwRGBA" = None

        vertexData: "RwUInt8" = None

        numVertices: "RwUInt32" = None

        alpha: "RwUInt8" = None


        color = ( (&(geometry.preLitLum[instanceData.minVertexIdx])) )
        RWASSERT( None != color )

        materialColor = RpMaterialGetColor( instanceData.material )
        RWASSERT( None != materialColor )

        vertexData = baseVertexMem + offset
        numVertices = instanceData.numVertices

        # assume opaque
        alpha = 0xFF

        if (0 != (geomFlags & rxGEOMETRY_MODULATE)) and (0xFFFFFFFF != *(materialColor)):
            # have we remapped vertex data to reduce vertex array usage?
            if None == remapTable:
                RWASSERT( False == instanceData.remapVertexData )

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
                idx: "RwUInt32" = None


                RWASSERT( False != instanceData.remapVertexData )

                for idx in range(0, numVertices):
                    remapColor = color[ remapTable[idx] ]


                    # bits     info
                    # --------------
                    # 24-31    alpha
                    # 16-23    blue
                    # 8-15     green
                    # 0-7      red
                    *(vertexData) =
                    ( ((remapColor.alpha * (materialColor.alpha + 1)) & 0xFF00) << 16) |
                    ( ((remapColor.blue * (materialColor.blue + 1)) & 0xFF00) << 8 ) |
                    ( ((remapColor.green * (materialColor.green + 1)) & 0xFF00) ) |
                    ( ((remapColor.red * (materialColor.red + 1)) & 0xFF00) >> 8 )

                    alpha &= remapColor.alpha

                    vertexData += instanceData.vertexStride
        else:
            if None == remapTable:
                RWASSERT( False == instanceData.remapVertexData )

                while numVertices -= 1:
                    *(vertexData) = *color

                    alpha &= color.alpha

                    color += 1

                    vertexData += instanceData.vertexStride
            else:
                idx: "RwUInt32" = None


                RWASSERT( False != instanceData.remapVertexData )

                for idx in range(0, numVertices):
                    *(vertexData) = color[ remapTable[ idx] ]

                    alpha &= color.alpha

                    vertexData += instanceData.vertexStride

        instanceData.vertexAlpha = (alpha != 0xFF)
    else:
        instanceData.vertexAlpha = False

    if 0 != (geomFlags & rxGEOMETRY_PRELIT):
        offset += len(RwRGBA)

    # instance texture coordinates
    if (0 != numTexCoords) and ((0 != (geometry.lockedSinceLastInst & rpGEOMETRYLOCKTEXCOORDSALL)) or (False == reinstance)):
        idx: "RwInt32" = None


        for idx in range(0, numTexCoords):
            if (0 != (geometry.lockedSinceLastInst & (rpGEOMETRYLOCKTEXCOORDS1 << idx))) or (False == reinstance):
                texCoord: "RwTexCoords" = None

                vertexData: "RwUInt8" = None

                numVertices: "RwUInt32" = None


                texCoord = ( &(geometry.texCoords[idx][instanceData.minVertexIdx]) )

                vertexData = baseVertexMem + offset
                numVertices = instanceData.numVertices

                # have we remapped vertex data to reduce vertex array usage?
                if None == remapTable:
                    RWASSERT( False == instanceData.remapVertexData )

                    while numVertices -= 1:
                        *(vertexData) = *texCoord

                        texCoord += 1

                        vertexData += instanceData.vertexStride
                else:
                    idx: "RwUInt32" = None


                    RWASSERT( False != instanceData.remapVertexData )

                    for idx in range(0, numVertices):
                        *(vertexData) = texCoord[ remapTable[idx] ]

                        vertexData += instanceData.vertexStride

            offset += len(RwTexCoords)

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rxOpenGLDefaultAllInOneAtomicLightingCB
#
# Purpose : Default OpenGL Atomic Lighting Callback.
#
# On entry: object - Void pointer to the object.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rxOpenGLDefaultAllInOneAtomicLightingCB( void *object )
    atomic: "RpAtomic" = None

    geometry: "RpGeometry" = None

    geomFlags: "RpGeometryFlag" = None


    RWFUNCTION( RWSTRING( "_rxOpenGLDefaultAllInOneAtomicLightingCB" ) )

    RWASSERT( None != object )

    atomic = object

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT( None != geometry )

    geomFlags = RpGeometryGetFlags(geometry)

    if (0 != (geomFlags & rxGEOMETRY_LIGHT)) and (None != RWSRCGLOBAL(curWorld)):
        lightingEnabled: "RwBool" = None

        curSector: "RwLLLink" = None

        endSector: "RwLLLink" = None


        # assume lighting is disabled until we have enumerated
        # all possible light sources
        lightingEnabled = False

        # global lights (ambient & directional)
        lightingEnabled |= _rwOpenGLLightsGlobalLightsEnable(rpLIGHTLIGHTATOMICS,True)

        # local lights (point, spot & soft spot)

        # increase the marker
        RWSRCGLOBAL(lightFrame) += 1

        # for all sectors that this atomic lies in, apply all applicable lights
        curSector = rwLinkListGetFirstLLLink( &(atomic.llWorldSectorsInAtomic) )
        endSector = rwLinkListGetTerminator( &(atomic.llWorldSectorsInAtomic) )
        while curSector != endSector:
            tie: "RpTie" = None

            curLight: "RwLLLink" = None

            endLight: "RwLLLink" = None


            tie = rwLLLinkGetData( curSector, RpTie, lWorldSectorInAtomic )

            # lights in the sector
            curLight = rwLinkListGetFirstLLLink( tie.worldSector.lightsInWorldSector )
            endLight = rwLinkListGetTerminator( tie.worldSector.lightsInWorldSector )

            while curLight != endLight:
                lightTie: "RpLightTie" = None


                lightTie = rwLLLinkGetData( curLight, RpLightTie, lightInWorldSector )

                # lightTie may actually be a dummyTie from an enclosing ForAll

                # check to see if the light has already been applied and is set to
                # light atomics
                if (None != lightTie.light) and (lightTie.light.lightFrame != RWSRCGLOBAL(lightFrame)) and (0 != rwObjectTestFlags( lightTie.light, rpLIGHTLIGHTATOMICS )):
                    lightFrame: "RwFrame" = None

                    lightLTM: "RwMatrix" = None

                    lightPos: "RwV3d" = None

                    atomicWorldBSphere: "RwSphere" = None

                    lightToAtomicVector: "RwV3d" = None

                    lightToAtomicDistSq: "RwReal" = None

                    atomicLightRadius: "RwReal" = None


                    # don't light this atomic with the same light again!
                    lightTie.light.lightFrame = RWSRCGLOBAL(lightFrame)

                    # does the light intersect the atomic's bounding sphere in world space?
                    lightFrame = RpLightGetFrame( lightTie.light )
                    RWASSERT( None != lightFrame )

                    lightLTM = RwFrameGetLTM( lightFrame )
                    RWASSERT( None != lightLTM )

                    lightPos = &(lightLTM.pos)

                    atomicWorldBSphere = RpAtomicGetWorldBoundingSphere( atomic )
                    RWASSERT( None != atomicWorldBSphere )

                    RwV3dSub( lightToAtomicVector, &(atomicWorldBSphere.center), lightPos )
                    lightToAtomicDistSq = RwV3dDotProduct( lightToAtomicVector, lightToAtomicVector )

                    atomicLightRadius = atomicWorldBSphere.radius + RpLightGetRadius(lightTie.light)

                    # only add the light if it is close enough to the atomic to affect it
                    if lightToAtomicDistSq < (atomicLightRadius * atomicLightRadius):
                        lightingEnabled |= _rwOpenGLLightsLocalLightEnable( lightTie.light )

                # next light
                curLight = rwLLLinkGetNext( curLight )

            # next sector
            curSector = rwLLLinkGetNext( curSector )

        # now enable the lights required
        _rwOpenGLLightsEnable( lightingEnabled )
    else:
        # disable all lights
        _rwOpenGLLightsEnable( False )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rxOpenGLDefaultAtomicAllInOneNode
#
# Purpose : OpenGL Atomic All-In-One node body.
#
# On entry: self - Pointer to RxPipelineNode.
#
# params - Pointer to constant RxPipelineNodeParam.
#
# On exit : RwBool, TRUE if successful, FALSE if not.
# ---------------------------------------------------------------------
RwBool
_rxOpenGLDefaultAtomicAllInOneNode( RxPipelineNode * self, const RxPipelineNodeParam *params )
    atomic: "RpAtomic" = None

    geometry: "RpGeometry" = None

    meshHeader: "RpMeshHeader" = None

    numMorphTargets: "RwInt32" = None

    resEntry: "RwResEntry" = None

    privateData: "_rxOpenGLAllInOnePrivateData" = None

    atomicFrame: "RwFrame" = None

    atomicLTM: "RwMatrix" = None

    atomicLTMIsIdentity: "RwBool" = None


    RWFUNCTION( RWSTRING( "_rxOpenGLDefaultAtomicAllInOneNode" ) )

    RWASSERT( None != self )
    RWASSERT( None != params )

    atomic = RxPipelineNodeParamGetData( params )
    RWASSERT( None != atomic )

    geometry = RpAtomicGetGeometry( atomic )
    RWASSERT( None != geometry )

    # early out if there are no vertices
    if geometry.numVertices <= 0:
        RWRETURN( True )

    meshHeader = geometry.mesh

    # early out if there are no meshes
    if meshHeader.numMeshes <= 0:
        RWRETURN( True )

    numMorphTargets = RpGeometryGetNumMorphTargets(geometry)
    if 1 == numMorphTargets:
        resEntry = geometry.repEntry
    else:
        resEntry = atomic.repEntry

    # if the meshes have changed, we should re-instance
    if None != resEntry:
        resEntryHeader: "RxOpenGLResEntryHeader" = None


        resEntryHeader = (resEntry + 1)

        if resEntryHeader.serialNumber != meshHeader.serialNum:
            RwResourcesFreeResEntry( resEntry )
            resEntry = None

    privateData = self.privateData

    # does the resource entry already exist?
    if None != resEntry:
        if None != privateData.reinstanceCB:
            # call the reinstance callback
            if False == privateData.reinstanceCB( atomic, resEntry, meshHeader, privateData.instanceDLandVA, privateData.instanceCB ):
                RwResourcesFreeResEntry( resEntry )
                RWRETURN( False )

        # we have a resource entry, so use it
        RwResourcesUseResEntry( resEntry )
    else:
        owner: "void" = None

        resEntryPtr: "RwResEntry" = None


        if 1 == numMorphTargets:
            owner = geometry
            resEntryPtr = (RwResEntry **)&(geometry.repEntry)
        else:
            owner = atomic
            resEntryPtr = (RwResEntry **)&(atomic.repEntry)

        resEntry = _rxOpenGLInstance( atomic, owner, resEntryPtr, meshHeader, privateData.instanceDLandVA, privateData.instanceCB )
        if None == resEntry:
            RWRETURN( False )

        # the geometry is up to date
        geometry.lockedSinceLastInst = 0

    # set up lights
    if None != privateData.lightingCB:
        privateData.lightingCB( atomic )

    # model view transformation
    atomicFrame = RpAtomicGetFrame( atomic )
    RWASSERT( None != atomicFrame )

    atomicLTM = RwFrameGetLTM( atomicFrame )
    RWASSERT( None != atomicLTM )

    atomicLTMIsIdentity = rwMatrixTestFlags(atomicLTM, rwMATRIXINTERNALIDENTITY)
    if False == atomicLTMIsIdentity:
        # #if defined(RWDEBUG)
        curOpenGLMatrixMode: "GLint" = None


        glGetIntegerv( GL_MATRIX_MODE, curOpenGLMatrixMode )
        RWASSERT( GL_MODELVIEW == curOpenGLMatrixMode )
        # #endif /* defined(RWDEBUG) */

        glPushMatrix()
        _rwOpenGLApplyRwMatrix( atomicLTM )

        # do we need to normalize the normals
        if (False != RwOpenGLIsEnabled( rwGL_LIGHTING )) and (False == rwMatrixTestFlags(atomicLTM, rwMATRIXTYPENORMAL)):
            length: "RwReal" = None

            minLimit = 0.9

            maxLimit = 1.1


            length = RwV3dDotProduct( &(atomicLTM.right), &(atomicLTM.right) )

            if (FLOATASINT(length) > FLOATASINT(maxLimit)) or (FLOATASINT(length) < FLOATASINT(minLimit)):
                RwOpenGLEnable( rwGL_NORMALIZE )
            else:
                length = RwV3dDotProduct( &(atomicLTM.up), &(atomicLTM.up) )

                if (FLOATASINT(length) > FLOATASINT(maxLimit)) or (FLOATASINT(length) < FLOATASINT(minLimit)):
                    RwOpenGLEnable( rwGL_NORMALIZE )
                else:
                    length = RwV3dDotProduct( &(atomicLTM.at), &(atomicLTM.at) )

                    if (FLOATASINT(length) > FLOATASINT(maxLimit)) or (FLOATASINT(length) < FLOATASINT(minLimit)):
                        RwOpenGLEnable( rwGL_NORMALIZE )
                    else:
                        RwOpenGLDisable( rwGL_NORMALIZE )
        else:
            RwOpenGLDisable( rwGL_NORMALIZE )
    else:
        RwOpenGLDisable( rwGL_NORMALIZE )

    # render
    if None != privateData.renderCB:
        geomFlags: "RwUInt32" = None


        geomFlags = RpGeometryGetFlags(geometry)
        privateData.renderCB( resEntry, atomic, rpATOMIC, geomFlags )

    # restore the model view matrix
    if False == atomicLTMIsIdentity:
        glPopMatrix()

    RwOpenGLDisable( rwGL_LIGHTING )

    # #if defined(RWMETRICS)
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
    # #endif /* defined(RWMETRICS) */

    RWRETURN( True )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglAtomicAllInOnePipelineInit
#
# Purpose : Initialize the atomic all-in-one pipeline node.
#
# On entry: node - Pointer to RxPipelineNode.
#
# On exit : RwBool, TRUE if successfully initialized the pipeline node
# or FALSE if failed.
# ---------------------------------------------------------------------
RwBool: "static" = None
openglAtomicAllInOnePipelineInit( RxPipelineNode *node )
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWFUNCTION( RWSTRING( "openglAtomicAllInOnePipelineInit" ) )

    RWASSERT( None != node )

    # common all-in-one pipeline initialization
    if False == _rxOpenGLAllInOnePipelineInit(node):
        RWRETURN( False )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    # set the default callbacks for the atomic pipeline
    privateData.instanceDLandVA = False
    /* don't instance both display lists and
    vertex buffers by default */
    privateData.instanceCB = openglDefaultAtomicInstanceCB
    privateData.reinstanceCB = openglDefaultAtomicReinstanceCB
    privateData.lightingCB = _rxOpenGLDefaultAllInOneAtomicLightingCB
    privateData.renderCB = _rxOpenGLDefaultAllInOneRenderCB

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglDefaultAtomicInstanceCB
#
# Purpose : Default OpenGL Atomic Instance Callback.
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
openglDefaultAtomicInstanceCB( void *object, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA, const RwBool reinstance )
    atomic: "RpAtomic" = None

    geometry: "RpGeometry" = None

    numTexCoords: "RwInt32" = None

    geomFlags: "RpGeometryFlag" = None

    numMorphTargets: "RwInt32" = None

    tryDisplayList: "RwBool" = None

    remapTable: "RxVertexIndex" = None

    startMT: "RwInt32" = None

    endMT: "RwInt32" = None

    morphScale: "RwReal" = None


    RWFUNCTION( RWSTRING( "openglDefaultAtomicInstanceCB" ) )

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

    # display lists are good for non-dynamic geometry
    if 1 == numMorphTargets:
        tryDisplayList = True

        # when NVIDIA VAR or ATI VAO is available, it's always better to
        # use vertex arrays
        if (_rwOpenGLVertexHeapAvailable()) or (None != _rwOpenGLExt.NewObjectBufferATI):
            tryDisplayList = False
    else:
        tryDisplayList = False

    remapTable = None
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

        if (False == reinstance) and (False == tryDisplayList) and (instanceData.numIndices <= instanceData.numVertices):
            usedVertexIndices: "RxVertexIndex" = None

            maxVertex: "RwUInt32" = None

            idx: "RwUInt32" = None


            usedVertexIndices = RwMalloc( instanceData.numVertices * len(RxVertexIndex), rwMEMHINTDUR_FUNCTION | rwID_WORLDPIPEMODULE )
            RWASSERT( None != usedVertexIndices )
            if None == usedVertexIndices:
                RWERROR( (E_RW_NOMEM, (instanceData.numVertices * len(RxVertexIndex))) )
                RWRETURN( False )

            maxVertex = 0

            # clear index data
            memset( usedVertexIndices, 0xFF, instanceData.numVertices * len(RxVertexIndex) )

            # record a list of all vertex indices uses (and unrepeated)
            for idx in range(0, instanceData.numIndices):
                curIndex = instanceData.indexData[idx]


                if usedVertexIndices[curIndex] > maxVertex:
                    usedVertexIndices[curIndex] = maxVertex

                    maxVertex += 1

            # is it worth remapping?
            if maxVertex < instanceData.numVertices:
                remapTable = RwMalloc( instanceData.numVertices * len(RxVertexIndex), rwMEMHINTDUR_FUNCTION | rwID_WORLDPIPEMODULE )
                RWASSERT( None != remapTable )
                if None == remapTable:
                    RWERROR( (E_RW_NOMEM, instanceData.numVertices * len(RxVertexIndex)) )
                    RWRETURN( False )

                RWMESSAGE( (RWSTRING( "Remapping from %d to %d vertices." ), instanceData.numVertices, maxVertex) )

                instanceData.numVertices = maxVertex

                instanceData.remapVertexData = True

                # clear index data
                memset( remapTable, 0xFF, instanceData.numVertices * len(RxVertexIndex) )

                for idx in range(0, instanceData.numIndices):
                    index = instanceData.indexData[idx]


                    instanceData.indexData[idx] = usedVertexIndices[index]
                    remapTable[ instanceData.indexData[idx] ] = index

            RwFree( usedVertexIndices )

    # if anything has changed, we have to instance our geometry
    if (0 != (geometry.lockedSinceLastInst & rpGEOMETRYLOCKALL)) or (False == reinstance):
        # if a display list is possible, try instancing to that
        if False != tryDisplayList:
            # there's no morph targets, so we're going to use a display list
            if False == reinstance:
                RWASSERT( GL_FALSE == glIsList( instanceData.displayList ) )

                # generate a display list
                instanceData.displayList = glGenLists( 1 )
                RWASSERT( 0 != instanceData.displayList )

            # if we have to reinstance a display list, we have to instance EVERYTHING
            # so don't bother to check the geometry lock settings
            # this isn't very efficient so we don't want to be doing this often
            _rxOpenGLInstanceDisplayList( instanceData, geomFlags, rpATOMIC, numTexCoords, ((0 == numTexCoords) ? None : geometry.texCoords), ((0 == (geomFlags & rxGEOMETRY_PRELIT)) ? None : geometry.preLitLum), ((0 == (geomFlags & rxGEOMETRY_NORMALS)) ? None : (geometry.morphTarget[0].normals)), geometry.morphTarget[0].verts )

        # if a display list wasn't possible, or the display list instancing failed
        # e.g. multiple texture coordinates are required but multitexturing isn't available,
        # or if we want both display lists and vertex arrays instanced for special effects,
        # instance into vertex arrays
        if (False == tryDisplayList) or (False != instanceDLandVA ) or (GL_FALSE == glIsList( instanceData.displayList )):
            baseVertexMem: "RwUInt8" = None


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

                # allocate the vertex memory, either in system or video memory with the latter preferred
                if _rwOpenGLVertexHeapAvailable():
                    RWASSERT( None == instanceData.sysMemVertexData )

                    if None != instanceData.vidMemVertexData:
                        _rwOpenGLVertexHeapDynamicDiscard( instanceData.vidMemVertexData )
                    # generate a fence on this block
                    instanceData.vidMemVertexData = _rwOpenGLVertexHeapDynamicMalloc( instanceData.vertexDataSize, True )
                    RWASSERT( None != instanceData.vidMemVertexData )
                    if None == instanceData.vidMemVertexData:
                        RWERROR( (E_RW_NOMEM, instanceData.vertexDataSize) )
                        RWRETURN( False )

                    instanceData.vidMemDataIsStatic = False
                    baseVertexMem = instanceData.vidMemVertexData
                else:
                    RWASSERT( None == instanceData.vidMemVertexData )

                    instanceData.sysMemVertexData = RwMalloc( instanceData.vertexDataSize, rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)
                    RWASSERT( None != instanceData.sysMemVertexData )
                    if None == instanceData.sysMemVertexData:
                        RWERROR( (E_RW_NOMEM, instanceData.vertexDataSize) )
                        RWRETURN( False )

                    baseVertexMem = instanceData.sysMemVertexData
            else:
                baseVertexMem = instanceData.vidMemVertexData
                if None == baseVertexMem:
                    baseVertexMem = instanceData.sysMemVertexData
                else:
                    if _rwOpenGLVertexHeapAvailable():
                        # if we're using nVIDIAs vertex array range extension
                        # then ensure that the previous render has finished
                        _rwOpenGLVertexHeapFinishNVFence( baseVertexMem )
            RWASSERT( None != baseVertexMem )

            _rxOpenGLAllInOneAtomicInstanceVertexArray( instanceData, atomic, geometry, geomFlags, numTexCoords, reinstance, remapTable, baseVertexMem )

            # ATI Vertex Array Object
            if None != _rwOpenGLExt.NewObjectBufferATI:
                if False == reinstance:
                    offset: "RwUInt8" = None

                    idx: "RwInt32" = None


                    instanceData.vaoName = _rwOpenGLExt.NewObjectBufferATI( instanceData.vertexDataSize, instanceData.sysMemVertexData, GL_DYNAMIC_ATI )
                    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )

                    offset = 0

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
                else:
                    RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )
                    _rwOpenGLExt.UpdateObjectBufferATI( instanceData.vaoName, 0, instanceData.vertexDataSize, instanceData.sysMemVertexData, GL_DISCARD_ATI )
            else:
                if False == reinstance:
                    offset: "RwUInt8" = None

                    idx: "RwInt32" = None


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

    if None != remapTable:
        RwFree( remapTable )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglDefaultAtomicReinstanceCB
#
# Purpose : Default OpenGL Atomic Reinstance Callback.
#
# On entry: object - Void pointer to the object.
#
#
# On exit : Nothing.
# ---------------------------------------------------------------------
RwBool: "static" = None
openglDefaultAtomicReinstanceCB( void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )
    atomic: "RpAtomic" = None

    geometry: "RpGeometry" = None

    resEntryHdr: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None


    RWFUNCTION( RWSTRING( "openglDefaultAtomicReinstanceCB" ) )

    RWASSERT( None != object )
    RWASSERT( None != resEntry )
    RWASSERT( None != meshHeader )

    atomic = object

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT( None != geometry )

    resEntryHdr = (resEntry + 1)
    RWASSERT( None != resEntryHdr )

    instanceData = (resEntryHdr + 1)
    RWASSERT( None != instanceData )

    # has anything changed in the last frame?
    if 0 != geometry.lockedSinceLastInst:
        if False == _rxOpenGLReinstance( object, meshHeader, instanceData, instanceDLandVA, instanceCB ):
            RWRETURN( False )

        geometry.lockedSinceLastInst = 0

    # if there are morph targets, morph if dirty
    if 1 != RpGeometryGetNumMorphTargets(geometry):
        interp: "RpInterpolator" = None


        interp = (const RpInterpolator *)&(atomic.interpolator)
        RWASSERT( None != interp )

        if 0 != (interp.flags & rpINTERPOLATORDIRTYINSTANCE):
            openglUpdateMorphInstance( resEntry, meshHeader, atomic, geometry, interp, instanceData )

            # interpolator is no longer dirty
            atomic.interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglUpdateMorphInstance
#
# Purpose :
#
# On entry:
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglUpdateMorphInstance( RwResEntry *resEntry __RWUNUSEDRELEASE__, const RpMeshHeader *meshHeader, RpAtomic *atomic, RpGeometry *geometry, const RpInterpolator *interp, RxOpenGLMeshInstanceData *instanceData )
    numMorphTargets: "RwInt32" = None

    startMT: "RwInt32" = None

    endMT: "RwInt32" = None

    morphScale: "RwReal" = None

    geomFlags: "RpGeometryFlag" = None

    numTexCoords: "RwInt32" = None

    numMeshes: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglUpdateMorphInstance" ) )

    RWASSERT( None != resEntry )
    RWASSERT( None != meshHeader )
    RWASSERT( None != geometry )
    RWASSERT( None != interp )
    RWASSERT( None != instanceData )

    numMorphTargets = RpGeometryGetNumMorphTargets(geometry)

    startMT = interp.startMorphTarget
    endMT = interp.endMorphTarget

    if (startMT >= numMorphTargets) or (endMT >= numMorphTargets):
        # clamp to range
        startMT = endMT = 0

    morphScale = interp.recipTime * interp.position

    geomFlags = RpGeometryGetFlags( geometry )

    numTexCoords = RpGeometryGetNumTexCoordSets( geometry )

    numMeshes = meshHeader.numMeshes
    while numMeshes -= 1:
        baseVertexMem: "RwUInt8" = None


        # ensure we don't have a display list
        RWASSERT( GL_FALSE == glIsList( instanceData.displayList ) )

        baseVertexMem = instanceData.vidMemVertexData
        if None == baseVertexMem:
            baseVertexMem = instanceData.sysMemVertexData
        else:
            if False == instanceData.vidMemDataIsStatic:
                if _rwOpenGLVertexHeapAvailable():
                    # if we're using nVIDIAs vertex array range extension
                    # then ensure that the previous render has finished
                    _rwOpenGLVertexHeapFinishNVFence( baseVertexMem )
        RWASSERT( None != baseVertexMem )

        _rxOpenGLAllInOneAtomicInstanceVertexArray( instanceData, atomic, geometry, geomFlags, numTexCoords, True, None, baseVertexMem )

        # ATI Vertex Array Object
        if None != _rwOpenGLExt.UpdateObjectBufferATI:
            RWASSERT( GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ) )
            _rwOpenGLExt.UpdateObjectBufferATI( instanceData.vaoName, 0, instanceData.vertexDataSize, instanceData.sysMemVertexData, GL_DISCARD_ATI )

        # next RxOpenGLMeshInstanceData
        instanceData += 1

    RWRETURNVOID()
