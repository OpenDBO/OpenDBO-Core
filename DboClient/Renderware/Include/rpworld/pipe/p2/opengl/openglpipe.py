# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/opengl/openglpipe.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/opengl/openglpipe.c` (1417 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  openglpipe.c
#
# Purpose: OpenGL World Pipes
#

# =====================================================================
# Includes
# =====================================================================
import string.h_.__for_memset____.  # surely this is on PyPI

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

from baworld import *  # noqa: F403 (it is fine)
from openglpipe import *  # noqa: F403 (it is fine)
from openglpipepriv import *  # noqa: F403 (it is fine)
from opengllights import *  # noqa: F403 (it is fine)

# #if defined(macintosh)
min = lambda _a,_b: ( ((_a) <= (_b)) ? (_a) : (_b) )
max = lambda _a,_b: ( ((_a) > (_b)) ? (_a) : (_b) )
# #endif /* defined(macintosh) */


# =====================================================================
# Defines
# =====================================================================
# #if defined(RWMETRICS)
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
#
# \ingroup worldextensionsrestrictionsopengl
# \page openglgeneralrestrictions Restrictions of OpenGL RenderWare Graphics
#
# In this section we describe the known restrictions of OpenGL RenderWare Graphics
# for retained mode use.
#
# \li Any non-opaque prelight alpha in vertex data is honoured when there is no
# dynamic lighting in a world that holds the geometry. However, when dynamic lights
# are used, all prelight alpha is rendered opaque. OpenGL only supports alpha
# in the diffuse material component when dynamic lighting is enabled.
#
# \li \ref RpAtomicInstance and \ref RpWorldInstance are not supported.
#

openglAllInOneInitRefCount = 0


# =====================================================================
# Global variables
# =====================================================================
RwUInt32 _rwOpenGLPrimConvTbl[ rwPRIMTYPELINELIST |
rwPRIMTYPEPOLYLINE |
rwPRIMTYPETRILIST |
rwPRIMTYPETRISTRIP |
rwPRIMTYPETRIFAN ]


# =====================================================================
# Static function prototypes
# =====================================================================
void: "static" = None
openglResEntryDestructor( RwResEntry *resEntry )

void: "static" = None
openglInstanceDataDestructor( RxOpenGLMeshInstanceData *instanceData )


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rxOpenGLInstance
#
# Purpose : OpenGL instancing.
#
# On entry: object - Void pointer to the object to instance.
#
# owner - Void pointer to the owner of the object.
#
# resEntryPtr - Double pointer to RwResEntry.
#
# meshHeader - Pointer to RpMeshHeader.
#
# instanceDLandVA - Constant RwBool.
#
# instanceCB - RxOpenGLAllInOneInstanceCallBack function callback.
#
# On exit : Pointer to RwResEntry or NULL if failed.
# ---------------------------------------------------------------------
RwResEntry *
_rxOpenGLInstance( void *object, void *owner, RwResEntry **resEntryPtr, RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )
    size: "RwUInt32" = None

    resEntry: "RwResEntry" = None

    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None

    currentMesh: "RpMesh" = None

    unindexedFirstVertex: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rxOpenGLInstance" ) )

    RWASSERT( None != meshHeader )

    # calculate the size of the resource entry
    size = len(RxOpenGLResEntryHeader)
    size += len(RxOpenGLMeshInstanceData) * meshHeader.numMeshes

    # allocate the resource entry
    resEntry = RwResourcesAllocateResEntry( owner, resEntryPtr, size, openglResEntryDestructor )
    if None == resEntry:
        RWRETURN( resEntry )

    resEntryHeader = (resEntry + 1)

    # set up the resource entry header
    resEntryHeader.serialNumber = meshHeader.serialNum
    resEntryHeader.numMeshes = meshHeader.numMeshes

    # get the first RxOpenGLMeshInstanceData pointer
    instanceData = (resEntryHeader + 1)

    numMeshes = meshHeader.numMeshes
    currentMesh = (meshHeader + 1)

    unindexedFirstVertex = 0

    while numMeshes -= 1:
        idx: "RwInt32" = None


        # initialize the instance data to something sensible
        instanceData.primType = _rwOpenGLPrimConvTbl[RpMeshHeaderGetPrimType(meshHeader)]
        instanceData.vertexDesc = 0
        instanceData.vertexStride = 0
        instanceData.numVertices = 0
        instanceData.vertexDataSize = 0
        instanceData.sysMemVertexData = None
        instanceData.vidMemVertexData = None
        instanceData.displayList = 0
        instanceData.vaoName = 0
        instanceData.minVertexIdx = 0
        instanceData.numIndices = 0
        instanceData.indexData = None
        instanceData.remapVertexData = False
        instanceData.material = currentMesh.material
        instanceData.vertexAlpha = False
        instanceData.position = None
        instanceData.normal = None
        instanceData.color = None
        for idx in range(0, rwMAXTEXTURECOORDS):
            instanceData.texCoord[idx] = None

        # allocate index memory and fill
        if 0 != (meshHeader.flags & rpMESHHEADERUNINDEXED):
            RWASSERT( 0 == currentMesh.numIndices )

            instanceData.numIndices = 0
            instanceData.indexData = None

            instanceData.numVertices = currentMesh.numIndices
            instanceData.minVertexIdx = unindexedFirstVertex

            unindexedFirstVertex += instanceData.numVertices
        else:
            instanceData.numIndices = currentMesh.numIndices

            _rxOpenGLMeshGetNumVerticesAndMinIndex( currentMesh.indices, currentMesh.numIndices, instanceData.numVertices, instanceData.minVertexIdx )

            instanceData.indexData = RwMalloc( len(RxVertexIndex) * instanceData.numIndices, rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)
            RWASSERT( None != instanceData.indexData )
            if None == instanceData.indexData:
                RWERROR( (E_RW_NOMEM, len(RxVertexIndex) * instanceData.numIndices) )

                # destroy the resource entry
                RwResourcesFreeResEntry( resEntry )
                resEntry = None

                RWRETURN( resEntry )

            if 0 == instanceData.minVertexIdx:
                memcpy( instanceData.indexData, currentMesh.indices, len(RxVertexIndex) * instanceData.numIndices )
            else:
                srcIndex: "RxVertexIndex" = None

                dstIndex: "RxVertexIndex" = None

                numIndices: "RwUInt32" = None


                srcIndex = currentMesh.indices
                dstIndex = instanceData.indexData

                numIndices = instanceData.numIndices

                while numIndices -= 1:
                    *dstIndex = (*srcIndex - instanceData.minVertexIdx)

                    srcIndex += 1
                    dstIndex += 1

        # call the instance callback
        if None != instanceCB:
            if False == instanceCB( object, instanceData, instanceDLandVA, False ):
                # destroy the resource entry
                RwResourcesFreeResEntry( resEntry )
                resEntry = None

                RWRETURN( resEntry )

        # next RpMesh and RxOpenGLMeshInstanceData pointers
        currentMesh += 1
        instanceData += 1

    RWRETURN( resEntry )


# ---------------------------------------------------------------------
# Function: _rxOpenGLReinstance
#
# Purpose : OpenGL reinstancing.
#
# On entry: object - Void pointer to the object to instance.
#
# meshHeader - Pointer to constant RpMeshHeader.
#
# instanceData - Pointer to RxOpenGLMeshInstanceData.
#
# instanceDLandVA - Constant RwBool
#
# instanceCB - RxOpenGLAllInOneInstanceCallBack function callback.
#
# On exit : RwBool, TRUE if successfully reinstanced, FALSE if not.
# ---------------------------------------------------------------------
RwBool
_rxOpenGLReinstance( void *object, const RpMeshHeader *meshHeader, RxOpenGLMeshInstanceData *instanceData, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )
    RWFUNCTION( RWSTRING( "_rxOpenGLReinstance" ) )

    if None != instanceCB:
        numMeshes: "RwUInt16" = None


        numMeshes = meshHeader.numMeshes

        while numMeshes -= 1:
            if False == instanceCB( object, instanceData, instanceDLandVA, True ):
                RWRETURN( False )

            # next RxOpenGLMeshInstanceData pointer
            instanceData += 1

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rxOpenGLDefaultAllInOneRenderCB
#
# Purpose : Default OpenGL render callback.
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
_rxOpenGLDefaultAllInOneRenderCB( RwResEntry *repEntry, void *object __RWUNUSED__, const RwUInt8 type __RWUNUSED__, const RwUInt32 flags )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "_rxOpenGLDefaultAllInOneRenderCB" ) )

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

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rxOpenGLMeshGetNumVerticesAndMinIndex
#
# Purpose : Calculates the number of vertices and the minimum index
# from an RpMesh.
#
# On entry: indices     - Pointer to RxVertexIndex array.
#
# numIndices  - RwUInt32, containing the number of indices.
#
# numVertices - Pointer to RwUInt32 referring to the return
# value for the number of vertices.
#
# minIndex    - Pointer to RwUInt32 referring to the return
# value for the minimum index.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rxOpenGLMeshGetNumVerticesAndMinIndex( RxVertexIndex *indices, RwUInt32 numIndices, RwUInt32 *numVertices, RwUInt32 *minIndex )
    RWFUNCTION( RWSTRING( "_rxOpenGLMeshGetNumVerticesAndMinIndex" ) )

    RWASSERT( None != numVertices )
    RWASSERT( None != minIndex )

    *numVertices = 0
    *minIndex = 0

    if 0 != numIndices:
        minVertIdx: "RwUInt32" = None

        maxVertIdx: "RwUInt32" = None


        RWASSERT( None != indices )

        # set extreme values
        minVertIdx = 0xFFFFFFFF
        maxVertIdx = 0x00000000

        while numIndices -= 1:
            index = *indices

            minVertIdx = min(minVertIdx, index)
            maxVertIdx = max(maxVertIdx, index)

            indices += 1

        *numVertices = (maxVertIdx - minVertIdx) + 1
        *minIndex = minVertIdx

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rxOpenGLInstanceDisplayList
#
# Purpose : Instance static geometry into an OpenGL display list.
#
# On entry:
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rxOpenGLInstanceDisplayList( RxOpenGLMeshInstanceData *instanceData, RpGeometryFlag geomFlags, const RwUInt32 type, RwInt32 numTexCoords, RwTexCoords **srcTexCoord, RwRGBA *srcColor, void *srcNormal, RwV3d *srcPosition )
    materialColor: "RwRGBA" = None

    modulateMaterial: "RwBool" = None

    alpha: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rxOpenGLInstanceDisplayList" ) )

    RWASSERT( None != instanceData )
    RWASSERT( None != srcPosition )

    # if we want to use more texture coordinates than we have
    # texture units, we can't use display lists as we can dynamically
    # set texture coordinate sets to texture units
    if numTexCoords > _rwOpenGLExt.MaxTextureUnits:
        glDeleteLists( instanceData.displayList, 1 )
        instanceData.displayList = 0

        RWRETURNVOID()

    # #if defined(RWDEBUG)
    if numTexCoords > 1:
        RWASSERT( None != _rwOpenGLExt.MultiTexCoord2fvARB )
    # #endif

    # compile the display list
    glNewList( instanceData.displayList, GL_COMPILE )

    glBegin( instanceData.primType )

    materialColor = RpMaterialGetColor( instanceData.material )
    RWASSERT( None != materialColor )

    modulateMaterial = (0 != (geomFlags & rxGEOMETRY_MODULATE)) and
    (0xFFFFFFFF != *(materialColor))

    alpha = 0xFF

    # is the geometry indexed or non-indexed?
    if None == instanceData.indexData:
        vertexIdx: "RwUInt32" = None


        for vertexIdx in range(0, instanceData.numVertices):
            # texture coordinates
            if None != srcTexCoord:
                if 1 == numTexCoords:
                    glTexCoord2fv( ((RwTexCoords *)&(srcTexCoord[0][instanceData.minVertexIdx]) + vertexIdx) )
                else:
                    idx: "RwInt32" = None


                    for idx in range(0, numTexCoords):
                        _rwOpenGLExt.MultiTexCoord2fvARB( GL_TEXTURE0_ARB + idx, ((RwTexCoords *)&(srcTexCoord[idx][instanceData.minVertexIdx]) + vertexIdx) )

            # colors
            if None != srcColor:
                color: "RwRGBA" = None


                color = (RwRGBA *)&(srcColor[instanceData.minVertexIdx]) + vertexIdx
                RWASSERT( None != color )

                if False != modulateMaterial:
                    modulatedColor: "RwUInt32" = None


                    # bits     info
                    # --------------
                    # 24-31    alpha
                    # 16-23    blue
                    # 8-15     green
                    # 0-7      red
                    modulatedColor =
                    ( ((color.alpha * (materialColor.alpha + 1)) & 0xFF00) << 16) |
                    ( ((color.blue * (materialColor.blue + 1)) & 0xFF00) << 8 ) |
                    ( ((color.green * (materialColor.green + 1)) & 0xFF00) ) |
                    ( ((color.red * (materialColor.red + 1)) & 0xFF00) >> 8 )

                    alpha &= color.alpha

                    glColor4ubv( (const GLubyte *)&modulatedColor )
                else:
                    glColor4ubv( color )

                    alpha &= color.alpha

            # normals
            if None != srcNormal:
                if rpATOMIC == type:
                    glNormal3fv( ((RwV3d *)&((srcNormal)[instanceData.minVertexIdx]) + vertexIdx) )
                else:
                    sectorNormal: "RwV3d" = None


                    RPV3DFROMVERTEXNORMAL( *((RwV3d *)&sectorNormal), *((RpVertexNormal *)&((srcNormal)[instanceData.minVertexIdx]) + vertexIdx) )

                    glNormal3fv( (const GLfloat *)&sectorNormal )

            # positions
            glVertex3fv( ((RwV3d *)&(srcPosition[instanceData.minVertexIdx]) + vertexIdx) )
    else:
        index: "RwUInt32" = None

        resolvedIndex: "RxVertexIndex" = None


        for index in range(0, instanceData.numIndices):
            resolvedIndex = instanceData.indexData[index]

            # texture coordinates
            if None != srcTexCoord:
                if 1 == numTexCoords:
                    glTexCoord2fv( ((RwTexCoords *)&(srcTexCoord[0][instanceData.minVertexIdx]) + resolvedIndex) )
                else:
                    idx: "RwInt32" = None


                    for idx in range(0, numTexCoords):
                        _rwOpenGLExt.MultiTexCoord2fvARB( GL_TEXTURE0_ARB + idx, ((RwTexCoords *)&(srcTexCoord[idx][instanceData.minVertexIdx]) + resolvedIndex) )

            # colors
            if None != srcColor:
                color: "RwRGBA" = None


                color = (RwRGBA *)&(srcColor[instanceData.minVertexIdx]) + resolvedIndex
                RWASSERT( None != color )

                if False != modulateMaterial:
                    modulatedColor: "RwUInt32" = None


                    # bits     info
                    # --------------
                    # 24-31    alpha
                    # 16-23    blue
                    # 8-15     green
                    # 0-7      red
                    modulatedColor =
                    ( ((color.alpha * (materialColor.alpha + 1)) & 0xFF00) << 16) |
                    ( ((color.blue * (materialColor.blue + 1)) & 0xFF00) << 8 ) |
                    ( ((color.green * (materialColor.green + 1)) & 0xFF00) ) |
                    ( ((color.red * (materialColor.red + 1)) & 0xFF00) >> 8 )

                    alpha &= color.alpha

                    glColor4ubv( (const GLubyte *)&modulatedColor )
                else:
                    glColor4ubv( color )

                    alpha &= color.alpha

            # normals
            if None != srcNormal:
                if rpATOMIC == type:
                    glNormal3fv( (&((srcNormal)[instanceData.minVertexIdx]) + resolvedIndex) )
                else:
                    sectorNormal: "RwV3d" = None


                    RPV3DFROMVERTEXNORMAL( *((RwV3d *)&sectorNormal), *((RpVertexNormal *)&((srcNormal)[instanceData.minVertexIdx]) + resolvedIndex) )

                    glNormal3fv( (const GLfloat *)&sectorNormal )

            # positions
            glVertex3fv( (&(srcPosition[instanceData.minVertexIdx]) + resolvedIndex) )

    instanceData.vertexAlpha = (alpha != 0xFF)

    glEnd()

    # end the display list
    glEndList()

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rxOpenGLAllInOnePipelineInit
#
# Purpose : Common OpenGL All-In-One pipeline initialization.
#
# On entry: node - Pointer to RxPipelineNode.
#
# On exit : RwBool, TRUE if successfully initialized the pipeline node
# or FALSE if failed.
# ---------------------------------------------------------------------
RwBool
_rxOpenGLAllInOnePipelineInit( RxPipelineNode *node __RWUNUSEDRELEASE__ )
    RWFUNCTION( RWSTRING( "_rxOpenGLAllInOnePipelineInit" ) )

    RWASSERT( None != node )

    if 0 == openglAllInOneInitRefCount:
        # initialize primitive conversion table
        memset( _rwOpenGLPrimConvTbl, 0, len(_rwOpenGLPrimConvTbl) )
        _rwOpenGLPrimConvTbl[rwPRIMTYPELINELIST] = GL_LINES
        _rwOpenGLPrimConvTbl[rwPRIMTYPEPOLYLINE] = GL_LINE_STRIP
        _rwOpenGLPrimConvTbl[rwPRIMTYPETRILIST] = GL_TRIANGLES
        _rwOpenGLPrimConvTbl[rwPRIMTYPETRISTRIP] = GL_TRIANGLE_STRIP
        _rwOpenGLPrimConvTbl[rwPRIMTYPETRIFAN] = GL_TRIANGLE_FAN

    openglAllInOneInitRefCount += 1

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rxOpenGLAllInOnePipelineTerm
#
# Purpose : Common OpenGL All-In-One pipeline termination.
#
# On entry: node - Pointer to RxPipelineNode.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rxOpenGLAllInOnePipelineTerm( RxPipelineNode *node __RWUNUSEDRELEASE__ )
    RWFUNCTION( RWSTRING( "_rxOpenGLAllInOnePipelineTerm" ) )

    RWASSERT( None != node )

    openglAllInOneInitRefCount -= 1

    if 0 == openglAllInOneInitRefCount:
        RwOpenGLDisable( rwGL_COLOR_MATERIAL )

        RwOpenGLDisable( rwGL_LIGHTING )

    RWRETURNVOID()


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneSetInstanceCallBack allows the default instance
# callback for an OpenGL All-In-One pipeline to be customized.
#
# \param node Pointer to \ref RxPipelineNode to configure the instance
# callback for.
#
# \param instanceCB The \ref RxOpenGLAllInOneInstanceCallBack instance callback
# to use in the pipeline.
#
# \see \ref RxOpenGLAllInOneInstanceCallBack
# \see RxOpenGLAllInOneGetInstanceCallBack
void
def RxOpenGLAllInOneSetInstanceCallBack(node, instanceCB):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneSetInstanceCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    privateData.instanceCB = instanceCB

    RWRETURNVOID()


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneGetInstanceCallBack gets the currently configured
# \ref RxOpenGLAllInOneInstanceCallBack instancing callback from an OpenGL
# All-In-One pipeline.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to get the instance
# callback from.
#
# \return The currently used \ref RxOpenGLAllInOneInstanceCallBack
# in the pipeline.
#
# \see \ref RxOpenGLAllInOneInstanceCallBack
# \see RxOpenGLAllInOneSetInstanceCallBack
RxOpenGLAllInOneInstanceCallBack
def RxOpenGLAllInOneGetInstanceCallBack(node):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneGetInstanceCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    RWRETURN( privateData.instanceCB )


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneSetReinstanceCallBack allows the default reinstance
# callback for an OpenGL All-In-One pipeline to be customized.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to configure the reinstance
# callback for.
#
# \param reinstanceCB The \ref RxOpenGLAllInOneReinstanceCallBack reinstance
# callback to use in the pipeline.
#
# \see \ref RxOpenGLAllInOneReinstanceCallBack
# \see RxOpenGLAllInOneGetReinstanceCallBack
void
def RxOpenGLAllInOneSetReinstanceCallBack(node, reinstanceCB):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneSetReinstanceCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    privateData.reinstanceCB = reinstanceCB

    RWRETURNVOID()


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneGetReinstanceCallBack gets the currently configured
# \ref RxOpenGLAllInOneReinstanceCallBack reinstancing callback from an OpenGL
# All-In-One pipeline.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to get the instance
# callback from.
#
# \return The currently used \ref RxOpenGLAllInOneReinstanceCallBack
# in the pipeline.
#
# \see \ref RxOpenGLAllInOneReinstanceCallBack
# \see RxOpenGLAllInOneSetReinstanceCallBack
RxOpenGLAllInOneReinstanceCallBack
def RxOpenGLAllInOneGetReinstanceCallBack(node):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneGetReinstanceCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    RWRETURN( privateData.reinstanceCB )


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneSetLightingCallBack allows the default lighting
# callback for an OpenGL All-In-One pipeline to be customized.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to configure the lighting
# callback for.
#
# \param lightingCB The \ref RxOpenGLAllInOneLightingCallBack lighting callback
# to use in the pipeline.
#
# \see \ref RxOpenGLAllInOneLightingCallBack
# \see RxOpenGLAllInOneGetLightingCallBack
void
def RxOpenGLAllInOneSetLightingCallBack(node, lightingCB):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneSetLightingCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    privateData.lightingCB = lightingCB

    RWRETURNVOID()


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneGetLightingCallBack gets the currently configured
# \ref RxOpenGLAllInOneLightingCallBack lighting callback from an OpenGL
# All-In-One pipeline.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to get the lighting
# callback from.
#
# \return The currently used \ref RxOpenGLAllInOneLightingCallBack
# in the pipeline.
#
# \see \ref RxOpenGLAllInOneLightingCallBack
# \see RxOpenGLAllInOneSetLightingCallBack
RxOpenGLAllInOneLightingCallBack
def RxOpenGLAllInOneGetLightingCallBack(node):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneGetLightingCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    RWRETURN( privateData.lightingCB )


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneSetRenderCallBack allows the default render callback
# for an OpenGL All-In-One pipeline to be customized.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to configure the render
# callback for.
#
# \param renderCB The \ref RxOpenGLAllInOneRenderCallBack render callback
# to use in the pipeline.
#
# \see \ref RxOpenGLAllInOneRenderCallBack
# \see RxOpenGLAllInOneGetRenderCallBack
void
def RxOpenGLAllInOneSetRenderCallBack(node, renderCB):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneSetRenderCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    privateData.renderCB = renderCB

    RWRETURNVOID()


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneGetRenderCallBack gets the currently configured
# \ref RxOpenGLAllInOneRenderCallBack render callback from an OpenGL
# All-In-One pipeline.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to get the render
# callback from.
#
# \return The currently used \ref RxOpenGLAllInOneRenderCallBack
# in the pipeline.
#
# \see \ref RxOpenGLAllInOneRenderCallBack
# \see RxOpenGLAllInOneSetRenderCallBack
RxOpenGLAllInOneRenderCallBack
def RxOpenGLAllInOneGetRenderCallBack(node):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneGetRenderCallBack" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    RWRETURN( privateData.renderCB )


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneSetInstanceDLandVA allows the default instancing method
# for an OpenGL All-In-One pipeline to be customized. If the \e instanceDLandVA
# parameter is TRUE then (potentially) both display lists and vertex arrays
# are used to instance objects. If FALSE then the system determines which
# instancing method to use based on the type of object and the system
# capabilities.
#
# Note that it may be the case that display lists are not used to instance due to
# the restraints that that method places on what the geometry is used for.
# Also, if server side vertex array support is provided by the host system,
# display lists are \e not used.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to configure the instancing method for.
#
# \param instanceDLandVA Constant \ref RwBool used to set the instancing method.
#
# \see RxOpenGLAllInOneGetInstanceDLandVA
void
def RxOpenGLAllInOneSetInstanceDLandVA(node, instanceDLandVA):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneSetInstanceDLandVA" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    privateData.instanceDLandVA = instanceDLandVA

    RWRETURNVOID()


#
# \ingroup worldextensionsopengl
# \ref RxOpenGLAllInOneGetInstanceDLandVA gets the currently configured
# instancing method from an OpenGL All-In-One pipeline.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param node Pointer to \ref RxPipelineNode to get the instancing
# method from.
#
# \return \ref RwBool, TRUE if both display lists and vertex arrays
# are (potentially) instanced, FALSE if a best choice is made.
#
# \see RxOpenGLAllInOneSetInstanceDLandVA
RwBool
def RxOpenGLAllInOneGetInstanceDLandVA(node):
    privateData: "_rxOpenGLAllInOnePrivateData" = None


    RWAPIFUNCTION( RWSTRING( "RxOpenGLAllInOneGetInstanceDLandVA" ) )

    RWASSERT( None != node )

    privateData = (node.privateData)
    RWASSERT( None != privateData )

    RWRETURN( privateData.instanceDLandVA )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglResEntryDestructor
#
# Purpose : OpenGL RwResEntry destructor.
#
# On entry: resEntry - Pointer to RwResEntry to destroy.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglResEntryDestructor( RwResEntry *resEntry )
    resEntryHeader: "RxOpenGLResEntryHeader" = None

    instanceData: "RxOpenGLMeshInstanceData" = None

    numMeshes: "RwUInt16" = None


    RWFUNCTION( RWSTRING( "openglResEntryDestructor" ) )

    RWASSERT( None != resEntry )

    resEntryHeader = (resEntry + 1)
    RWASSERT( None != resEntryHeader )

    instanceData = (resEntryHeader + 1)
    RWASSERT( None != instanceData )

    # get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        openglInstanceDataDestructor( instanceData )

        # next RxOpenGLMeshInstanceData pointer
        instanceData += 1

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglInstanceDataDestructor
#
# Purpose : OpenGL instance data destructor.
#
# On entry: instanceData - Pointer to RxOpenGLMeshInstanceData to destroy.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglInstanceDataDestructor( RxOpenGLMeshInstanceData *instanceData )
    RWFUNCTION( RWSTRING( "openglInstanceDataDestructor" ) )

    RWASSERT( None != instanceData )

    if None != instanceData.sysMemVertexData:
        RwFree( instanceData.sysMemVertexData )
        instanceData.sysMemVertexData = None

    if None != instanceData.vidMemVertexData:
        if _rwOpenGLVertexHeapAvailable():
            if False != instanceData.vidMemDataIsStatic:
                _rwOpenGLVertexHeapStaticFree( instanceData.vidMemVertexData )
            else:
                _rwOpenGLVertexHeapDynamicFree( instanceData.vidMemVertexData )

        instanceData.vidMemVertexData = None

    if None != instanceData.indexData:
        RwFree( instanceData.indexData )
        instanceData.indexData = None

    if GL_FALSE != glIsList( instanceData.displayList ):
        glDeleteLists( instanceData.displayList, 1 )
        instanceData.displayList = 0

    if None != _rwOpenGLExt.IsObjectBufferATI:
        if GL_FALSE != _rwOpenGLExt.IsObjectBufferATI( instanceData.vaoName ):
            _rwOpenGLExt.FreeObjectBufferATI( instanceData.vaoName )
            instanceData.vaoName = 0

    RWRETURNVOID()
