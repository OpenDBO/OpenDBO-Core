# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/D3D9pipe.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/D3D9pipe.c` (1490 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : D3D9pipe.c                                                        *
# *
# purpose:                                                                 *
# *

#
# includes

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from D3D9pipe import *  # noqa: F403 (it is fine)

#@{ Jaewon 20040917
TextureOpModulation: "D3DTEXTUREOP" = None
#@} Jaewon

#
# Global variables

#
# local defines

RENDERFLAGS_HAS_TEXTURE = 1
RENDERFLAGS_HAS_TFACTOR = 2

#
# local types

#
# local variables
NUMPRIMTYPES = 7
static const D3DPRIMITIVETYPE _RwD3D9PrimConvTable[NUMPRIMTYPES] =
    (D3DPRIMITIVETYPE)0, /* rwPRIMTYPENAPRIMTYPE */
    D3DPT_LINELIST, /* rwPRIMTYPELINELIST */
    D3DPT_LINESTRIP, /* rwPRIMTYPEPOLYLINE */
    D3DPT_TRIANGLELIST, /* rwPRIMTYPETRILIST */
    D3DPT_TRIANGLESTRIP, /* rwPRIMTYPETRISTRIP */
    D3DPT_TRIANGLEFAN, /* rwPRIMTYPETRIFAN */
    D3DPT_POINTLIST

#
# Functions

#
# _rwD3D9MeshGetNumVerticesMinIndex
#
# Purpose:   Calculates the number of vertices and the min index.
#
# On entry:  indices     - Pointer to an array of indices
# numIndices  - Number of indices
# numVertices - Pointer to the return value for max
# min         - Pointer to the return value for min
#
# On exit :  TRUE on success else FALSE.
void
_rwD3D9MeshGetNumVerticesMinIndex(const RxVertexIndex *indices, RwUInt32 numIndices, RwUInt32 *numVertices, RwUInt32 *min)
    RWFUNCTION(RWSTRING("_rwD3D9MeshGetNumVerticesMinIndex"))

    if numIndices:
        minVert: "RwUInt32" = None
        maxVert: "RwUInt32" = None

        # Find min and max vertex index
        minVert = 0xFFFFFFFF
        maxVert = 0x00000000

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            index = *indices

            minVert = min(minVert, index)
            maxVert = max(maxVert, index)

            indices += 1
        while numIndices -= 1:

            *numVertices = (maxVert - minVert) + 1
        *min = minVert
    else:
        *numVertices = 0
        *min = 0

    RWRETURNVOID()

#
# SortTriangles
#
# Purpose:   Sort the triangles indices.
#
# On entry:  indices     - Pointer to an array of indices
# numIndices  - Number of indices
int: "static" = None
def SortTriangles(pA, pB):
    pTA = pA
    pTB = pB

    sortedIndexA = [None] * 3  # was RwUInt32[3]
    sortedIndexB = [None] * 3  # was RwUInt32[3]
    temp: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "SortTriangles" ) )

    sortedIndexA[0] = pTA[0]
    sortedIndexA[1] = pTA[1]
    sortedIndexA[2] = pTA[2]

    if sortedIndexA[0] > sortedIndexA[1]:
        temp = sortedIndexA[0]
        sortedIndexA[0] = sortedIndexA[1]
        sortedIndexA[1] = temp

    if sortedIndexA[1] > sortedIndexA[2]:
        temp = sortedIndexA[1]
        sortedIndexA[1] = sortedIndexA[2]
        sortedIndexA[2] = temp

        if sortedIndexA[0] > sortedIndexA[1]:
            temp = sortedIndexA[0]
            sortedIndexA[0] = sortedIndexA[1]
            sortedIndexA[1] = temp

    sortedIndexB[0] = pTB[0]
    sortedIndexB[1] = pTB[1]
    sortedIndexB[2] = pTB[2]

    if sortedIndexB[0] > sortedIndexB[1]:
        temp = sortedIndexB[0]
        sortedIndexB[0] = sortedIndexB[1]
        sortedIndexB[1] = temp

    if sortedIndexB[1] > sortedIndexB[2]:
        temp = sortedIndexB[1]
        sortedIndexB[1] = sortedIndexB[2]
        sortedIndexB[2] = temp

        if sortedIndexB[0] > sortedIndexB[1]:
            temp = sortedIndexB[0]
            sortedIndexB[0] = sortedIndexB[1]
            sortedIndexB[1] = temp

    if sortedIndexA[0] == sortedIndexB[0]:
        if sortedIndexA[1] == sortedIndexB[1]:
            RWRETURN( sortedIndexA[2] - sortedIndexB[2] )

        RWRETURN( sortedIndexA[1] - sortedIndexB[1] )

    RWRETURN( sortedIndexA[0] - sortedIndexB[0] )

void
_rwD3D9SortTriListIndices(RxVertexIndex *indices, RwUInt32 numIndices)
    RWFUNCTION(RWSTRING("_rwD3D9SortTriListIndices"))

    qsort(indices, (numIndices / 3), (3 * len(RxVertexIndex)), SortTriangles)

    RWRETURNVOID()

#
# _rwD3D9ConvertToTriList
#
# Purpose:   Converts a triangle strip to a triangle list
RwUInt32
_rwD3D9ConvertToTriList(RxVertexIndex *indexDst, const RxVertexIndex *indexSrc, RwUInt32 numIndices, RwUInt32 minVert)
    RwUInt32 n, maxindex

    RWFUNCTION(RWSTRING("_rwD3D9ConvertToTriList"))

    maxindex = numIndices - 2
    numIndices = 0

    # Convert tri strip to tri list
    if minVert:
        for n in range(0, maxindex):
            if indexSrc[0] != indexSrc[1] and indexSrc[0] != indexSrc[2] and indexSrc[1] != indexSrc[2]:
                if n & 0x1:
                    indexDst[2] = (indexSrc[0] - minVert)
                    indexDst[1] = (indexSrc[1] - minVert)
                    indexDst[0] = (indexSrc[2] - minVert)
                else:
                    indexDst[0] = (indexSrc[0] - minVert)
                    indexDst[1] = (indexSrc[1] - minVert)
                    indexDst[2] = (indexSrc[2] - minVert)

                indexDst += 3
                numIndices += 3

            indexSrc += 1
    else:
        for n in range(0, maxindex):
            if indexSrc[0] != indexSrc[1] and indexSrc[0] != indexSrc[2] and indexSrc[1] != indexSrc[2]:
                if n & 0x1:
                    indexDst[2] = indexSrc[0]
                    indexDst[1] = indexSrc[1]
                    indexDst[0] = indexSrc[2]
                else:
                    indexDst[0] = indexSrc[0]
                    indexDst[1] = indexSrc[1]
                    indexDst[2] = indexSrc[2]

                indexDst += 3
                numIndices += 3

            indexSrc += 1

    RWRETURN(numIndices)

#
# _rwD3D9ResourceEntryInstanceDataDestroy
#
# Purpose:   Destroys the vertex and index buffers created by
# _rwD3D9InstanceDataCreate
#
# on entry:
# on exit :
void
_rwD3D9ResourceEntryInstanceDataDestroy(RwResEntry *repEntry)
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    vertexStream: "RxD3D9VertexStream" = None
    n: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D9ResourceEntryInstanceDataDestroy"))

    resEntryHeader = (repEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #@{ Jaewon 20050428
    # A temporary expedient...--
    if repEntry.owner != None and not IsBadReadPtr(repEntry.owner, len(RwUInt8)) and not RWD9DOBJECTISWORLDSECTOR(repEntry.owner):
        # Check if dynamic
        for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
            if resEntryHeader.vertexStream[n].managed == False:
                if RWD9DOBJECTISGEOMETRY(repEntry.owner):
                    _rpD3D9RemoveDynamicGeometry(repEntry.owner)
                elif RWD9DOBJECTISATOMIC(repEntry.owner):
                    atomic = repEntry.owner

                    #@{ Jaewon 20050415
                    # At here the geometry can be null...(why?--;)
                    # So check it.
                    geometry = RpAtomicGetGeometry(atomic)
                    if geometry:
                        _rpD3D9RemoveDynamicGeometry(geometry)
                    #@} Jaewon

                break

    # Destroy the index buffer
    if resEntryHeader.indexBuffer != None:
        IDirect3DIndexBuffer9_Release(resEntryHeader.indexBuffer)

        resEntryHeader.indexBuffer = None

    # Destroy vertex declaration
    if resEntryHeader.vertexDeclaration != None:
        RwD3D9DeleteVertexDeclaration(resEntryHeader.vertexDeclaration)

        resEntryHeader.vertexDeclaration = None

    # Destroy the vertex buffer
    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        vertexStream = &(resEntryHeader.vertexStream[n])

        if vertexStream.vertexBuffer != None:
            if vertexStream.managed:
                stride = vertexStream.stride

                RwD3D9DestroyVertexBuffer(stride, stride * (resEntryHeader.totalNumVertex), vertexStream.vertexBuffer, vertexStream.offset)
            else:
                # If offset not zero, assume it was a DynamicLock
                if vertexStream.offset == 0 and vertexStream.dynamicLock == False:
                    RwD3D9DynamicVertexBufferDestroy(vertexStream.vertexBuffer)

            vertexStream.vertexBuffer = None

        vertexStream.offset = 0
        vertexStream.stride = 0
        vertexStream.geometryFlags = 0
        vertexStream.managed = False
        vertexStream.dynamicLock = False

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )

    # Delete ResEntry Lock
    CS_RESENTRYHEADER_DELLOCK( resEntryHeader )
    #@} DDonSS

    # 2005.3.31 gemani
    resEntryHeader.isLive = 0

    RWRETURNVOID()

#
# _rxD3D9Instance
#
# Purpose:   To instance.
#
# On entry:
#
# On exit :
RwResEntry *
_rxD3D9Instance(void *object, void *owner, RwUInt8 type, RwResEntry **resEntryPointer, RpMeshHeader *meshHeader, RxD3D9AllInOneInstanceCallBack instanceCallback, RwBool allocateNative)
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    resEntry: "RwResEntry" = None
    mesh: "RpMesh" = None
    numMeshes: "RwInt32" = None
    RwUInt32 size, n
    RwUInt32 firstVert, startIndex
    /* Only for non-indexed geometries */
    indexBuffer: "RxVertexIndex" = None
    convertToTriList = False

    RWFUNCTION(RWSTRING("_rxD3D9Instance"))

    #
    # Calculate the amount of memory to allocate

    # RxD3D9ResEntryHeader, stores serialNumber & numMeshes
    size = len(RxD3D9ResEntryHeader)

    # RxD3D9InstanceData structures, one for each mesh
    size += len(RxD3D9InstanceData) * meshHeader.numMeshes

    #
    # Allocate the resource entry
    if allocateNative:
        resEntry = RwMalloc(len(RwResEntry) + size, rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)
        *resEntryPointer = resEntry

        # Show its not in the arena lists
        resEntry.link.next = None
        resEntry.link.prev = None
        resEntry.size = size
        resEntry.owner = None
        resEntry.ownerRef = None
        resEntry.destroyNotify = _rwD3D9ResourceEntryInstanceDataDestroy
    else:
        resEntry = RwResourcesAllocateResEntry(owner, resEntryPointer, size, _rwD3D9ResourceEntryInstanceDataDestroy)

    RWASSERT(None != resEntry)

    # Blank the RxD3D9ResEntryHeader & RxD3D9InstanceData's to '0'
    memset((resEntry + 1), 0, size)

    #
    # Initialize the RxD3D9ResEntryHeader
    resEntryHeader = (resEntry + 1)

    # Set the serial number
    resEntryHeader.serialNumber = meshHeader.serialNum

    # Set the number of meshes
    resEntryHeader.numMeshes = meshHeader.numMeshes

    #
    # Create the index buffer if needed
    indexBuffer = None

    resEntryHeader.indexBuffer = None
    resEntryHeader.totalNumIndex = 0

    if (meshHeader.flags & rpMESHHEADERUNINDEXED) == 0:
        # Calculate total num indices
        mesh = (meshHeader + 1)
        numMeshes = meshHeader.numMeshes
        while numMeshes -= 1:
            resEntryHeader.totalNumIndex += mesh.numIndices

            mesh += 1

        # Initialize the index buffers pointers
        if resEntryHeader.totalNumIndex:
            # check for inefficient triangle strips
            if RpMeshHeaderGetPrimType(meshHeader) == rwPRIMTYPETRISTRIP:
                numTriangles = 0xffffffff / 3

                RWASSERT(object != None)

                if type == rwSECTORATOMIC:
                    sector = object

                    numTriangles = RpWorldSectorGetNumTriangles(sector)
                elif type == rpATOMIC:
                    atomic = object
                    geometry = RpAtomicGetGeometry(atomic)

                    numTriangles = RpGeometryGetNumTriangles(geometry)

                if resEntryHeader.totalNumIndex > 3 * numTriangles:
                    # #ifdef RWDEBUG  (preprocessor? i barely know her)
                    buff = [None] * 256  # was RwChar[256]

                    rwsprintf(buff, "Detected inefficient triangle strip, converting to triangle list. Saved %d indices.", (resEntryHeader.totalNumIndex - (3 * numTriangles)))

                    RwDebugSendMessage(rwDEBUGMESSAGE, "_rxD3D9Instance", buff)
                    # #endif

                    convertToTriList = True

                    resEntryHeader.totalNumIndex = 3 * numTriangles

            # Create index buffer
            if RwD3D9IndexBufferCreate(resEntryHeader.totalNumIndex, &(resEntryHeader.indexBuffer)):
                IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)

    # Primitive type
    if convertToTriList:
        resEntryHeader.primType = D3DPT_TRIANGLELIST
    else:
        resEntryHeader.primType = _RwD3D9PrimConvTable[RpMeshHeaderGetPrimType(meshHeader)]

    # Initialize the vertex buffers pointers
    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        resEntryHeader.vertexStream[n].vertexBuffer = None
        resEntryHeader.vertexStream[n].offset = 0
        resEntryHeader.vertexStream[n].stride = 0
        resEntryHeader.vertexStream[n].geometryFlags = False
        resEntryHeader.vertexStream[n].managed = False
        resEntryHeader.vertexStream[n].dynamicLock = False

    # Vertex declaration
    resEntryHeader.vertexDeclaration = None

    # Get the first RxD3D9InstanceData pointer
    instancedData = (resEntryHeader + 1)

    firstVert = 0
    startIndex = 0

    mesh = (meshHeader + 1)
    numMeshes = meshHeader.numMeshes
    while numMeshes -= 1:
        numIndices = mesh.numIndices

        #
        # Number of vertices and Min vertex index,
        # (needed for instancing & reinstancing)
        if meshHeader.flags & rpMESHHEADERUNINDEXED:
            instancedData.numVertices = numIndices
            instancedData.minVert = firstVert

            firstVert += instancedData.numVertices
        else:
            _rwD3D9MeshGetNumVerticesMinIndex(mesh.indices, numIndices, instancedData.numVertices, instancedData.minVert)

        # Material
        instancedData.material = mesh.material

        # Vertex shader
        instancedData.vertexShader = None

        # Initialize vertex alpha to FALSE
        instancedData.vertexAlpha = False

        #
        # copy indices if needed
        if indexBuffer != None:
            instancedData.startIndex = startIndex

            if convertToTriList:
                numIndices = _rwD3D9ConvertToTriList(indexBuffer, mesh.indices, numIndices, instancedData.minVert)
            else:
                if instancedData.minVert:
                    indexSrc: "RxVertexIndex" = None
                    indexDst: "RxVertexIndex" = None
                    n: "RwUInt32" = None

                    indexSrc = mesh.indices
                    indexDst = indexBuffer

                    n = numIndices
                    while n -= 1:
                        *indexDst = ((*indexSrc) - instancedData.minVert)

                        indexSrc += 1
                        indexDst += 1
                else:
                    memcpy(indexBuffer, mesh.indices, len(RxVertexIndex) * numIndices)

            instancedData.numIndex = numIndices

            if resEntryHeader.primType == D3DPT_TRIANGLELIST:
                _rwD3D9SortTriListIndices(indexBuffer, numIndices)

            indexBuffer += numIndices
            startIndex += numIndices
        else:
            instancedData.numIndex = 0
            instancedData.startIndex = 0

        # The number of primitives
        match resEntryHeader.primType:
            case D3DPT_LINELIST:
                RWASSERT(numIndices > 1)
                instancedData.numPrimitives = numIndices / 2
                break

            case D3DPT_LINESTRIP:
                RWASSERT(numIndices > 1)
                instancedData.numPrimitives = numIndices - 1
                break

            case D3DPT_TRIANGLELIST:
                RWASSERT(numIndices > 2)
                instancedData.numPrimitives = numIndices / 3
                break

            case D3DPT_TRIANGLESTRIP:
                RWASSERT(numIndices > 2)
                instancedData.numPrimitives = numIndices - 2
                break

            case D3DPT_TRIANGLEFAN:
                RWASSERT(numIndices > 2)
                instancedData.numPrimitives = numIndices - 2
                break

            case _:
                RWASSERT(False and "Unknown primitive tipe.")
            instancedData.numPrimitives = 0
            break

        instancedData.baseIndex = 0

        instancedData += 1
        mesh += 1

    if indexBuffer != None:
        IDirect3DIndexBuffer9_Unlock(resEntryHeader.indexBuffer)

        RWASSERT(resEntryHeader.totalNumIndex == startIndex)

    #@{ 20050513 DDonSS : Threadsafe
    # Initialize ResEntry Lock
    CS_RESENTRYHEADER_INITLOCK( resEntryHeader )
    #@} DDonSS

    #
    # Call the instance callback
    if instanceCallback:
        if not instanceCallback(object, resEntryHeader, False):
            # Destroy resource entry
            if allocateNative:
                #@{ 20050513 DDonSS : Threadsafe
                # Delete ResEntry Lock
                CS_RESENTRYHEADER_DELLOCK( resEntryHeader )
                #@} DDonSS

                RwFree(resEntry)
            else:
                RwResourcesFreeResEntry(resEntry)

            RWRETURN(None)

    # 2005.3.31 gemani
    resEntryHeader.isLive = 1

    RWRETURN(resEntry)

#
# _rwD3D9EnableClippingIfNeeded
# Purpose:
# On entry:
# On exit :
void
_rwD3D9EnableClippingIfNeeded(void *object, RwUInt32 type)
    camera: "RwCamera" = None
    fullyInsideFrustum: "RwBool" = None

    RWFUNCTION(RWSTRING("_rwD3D9EnableClippingIfNeeded"))
    RWASSERT(object != None)

    camera = RwCameraGetCurrentCamera()
    RWASSERT(camera != None)

    if type == rpATOMIC:
        atomic: "RpAtomic" = None

        atomic = object

        fullyInsideFrustum =
        RwD3D9CameraIsSphereFullyInsideFrustum(camera, RpAtomicGetWorldBoundingSphere(atomic))
    else:
        worldSector: "RpWorldSector" = None

        RWASSERT(type == (rwSECTORATOMIC))

        worldSector = object

        fullyInsideFrustum =
        RwD3D9CameraIsBBoxFullyInsideFrustum(camera, RpWorldSectorGetTightBBox(worldSector))

    RwD3D9SetRenderState(D3DRS_CLIPPING, (fullyInsideFrustum == False))

    RWRETURNVOID()

#
# D3D9DefaultRenderBlack
# Purpose:
# On entry:
# On exit :
void: "static" = None
def D3D9DefaultRenderBlack(resEntryHeader, hasTextureCoordinates):
    instancedData: "RxD3D9InstanceData" = None
    ditherEnable: "RwUInt32" = None
    shadeMode: "RwUInt32" = None
    useAlphaTexture: "RwBool" = None
    numMeshes: "RwInt32" = None

    RWFUNCTION(RWSTRING("D3D9DefaultRenderBlack"))

    # Save some renderstates
    RwD3D9GetRenderState(D3DRS_DITHERENABLE, ditherEnable)
    RwD3D9GetRenderState(D3DRS_SHADEMODE, shadeMode)

    # No dither, No Gouraud, No vertex alpha
    _rwD3D9RenderStateVertexAlphaEnable(False)
    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, False)
    RwD3D9SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)

    # Always black color (only alpha channel may change)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    RwD3D9SetTexture(None, 0)

    # force refresh
    useAlphaTexture = False

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #>@ 2005.3.31 gemani
    if not resEntryHeader.isLive:
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURNVOID()
    #<@

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        RWASSERT(instancedData.material != None)

        # this function check internally for alpha channel
        if hasTextureCoordinates and instancedData.material.texture and _rwD3D9TextureHasAlpha(instancedData.material.texture):
            RwD3D9SetTexture(instancedData.material.texture, 0)

            if useAlphaTexture == False:
                useAlphaTexture = True

                # We only use the alpha channel from the texture
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        else:
            if useAlphaTexture:
                useAlphaTexture = False

                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)

                RwD3D9SetTexture(None, 0)

        #
        # Vertex shader
        RwD3D9SetVertexShader(instancedData.vertexShader)

        #
        # Render
        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    # Restore some renderstates
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, ditherEnable)
    RwD3D9SetRenderState(D3DRS_SHADEMODE, shadeMode)

    RWRETURNVOID()

#
# _rxD3D9DefaultRenderCallback
# Purpose:
# On entry:
# On exit :
void
_rxD3D9DefaultRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    vertexAlphaBlend: "RwBool" = None
    lastRenderFlags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rxD3D9DefaultRenderCallback"))

    #
    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    resEntryHeader = (repEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #>@ 2005.3.31 gemani
    if not resEntryHeader.isLive:
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURNVOID()
    #<@

    #
    # Data shared between meshes
    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    # Set the stream sources
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    #
    # Vertex Declaration
    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # check lighting
    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting == False:
        if (flags & rxGEOMETRY_PRELIT) == 0:
            #@{ 2006/07/21 burumal
            CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
            #@}

            D3D9DefaultRenderBlack(resEntryHeader, (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0)

            #@{ 20050513 DDonSS : Threadsafe
            # ResEntry Unlock
            #@{ 2006/07/21 burumal
            #CS_RESENTRYHEADER_UNLOCK( resEntryHeader );
            #@}
            #@} DDonSS

            RWRETURNVOID()

    # Get vertex alpha Blend state
    vertexAlphaBlend = _rwD3D9RenderStateIsVertexAlphaEnable()

    # force refresh
    lastRenderFlags = 0x80000000

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        material: "RpMaterial" = None
        matcolor: "RwRGBA" = None
        currentRenderFlags = 0

        RWASSERT(instancedData.material != None)

        material = instancedData.material

        matcolor = &(material.color)

        if (0xFF != matcolor.alpha) or instancedData.vertexAlpha:
            if vertexAlphaBlend == False:
                vertexAlphaBlend = True

                _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            if vertexAlphaBlend != False:
                vertexAlphaBlend = False

                _rwD3D9RenderStateVertexAlphaEnable(False)

        if lighting:
            RwD3D9SetSurfaceProperties(&(material.surfaceProps), matcolor, flags)
        else:
            if flags & rxGEOMETRY_MODULATE:
                if *(matcolor) != 0xffffffff:
                    tFactor: "RwUInt32" = None

                    currentRenderFlags |= RENDERFLAGS_HAS_TFACTOR

                    tFactor =
                    (((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue))

                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, tFactor)

        if material.texture != None and (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0:
            currentRenderFlags |= RENDERFLAGS_HAS_TEXTURE

            RwD3D9SetTexture(material.texture, 0)
        else:
            RwD3D9SetTexture(None, 0)

        if currentRenderFlags != lastRenderFlags:
            if currentRenderFlags & RENDERFLAGS_HAS_TEXTURE:
                if (lastRenderFlags & RENDERFLAGS_HAS_TEXTURE) == 0:
                    #@{ Jaewon 20040917
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, TextureOpModulation)
                    #@} Jaewon
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                if currentRenderFlags & RENDERFLAGS_HAS_TFACTOR:
                    #@{ Jaewon 20040917
                    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, TextureOpModulation)
                    #@} Jaewon
                    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
                else:
                    if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
                        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
            else:
                if currentRenderFlags & RENDERFLAGS_HAS_TFACTOR:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
                else:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
                    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

            lastRenderFlags = currentRenderFlags

        #
        # Vertex shader
        RwD3D9SetVertexShader(instancedData.vertexShader)

        #
        # Render
        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RWRETURNVOID()

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneSetInstanceCallBack sets a callback
# that will be called to instance.
#
# The callback is called once for the object being rendered.
#
# \param node The pipeline node to set the callback for.
# \param callback The callback function.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# \see RxD3D9AllInOneSetLightingCallBack
# \see RxD3D9AllInOneSetRenderCallBack
void
def RxD3D9AllInOneSetInstanceCallBack(node, callback):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneSetInstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.instanceCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneGetInstanceCallBack gets the currently set instance callback.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return An \ref RxD3D9AllInOneInstanceCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
#
RxD3D9AllInOneInstanceCallBack
def RxD3D9AllInOneGetInstanceCallBack(node):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneGetInstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.instanceCallback)

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneSetReinstanceCallBack sets a callback
# that will be called to reinstance.
#
# The callback is called each time the geometry of the current
# atomic has been changed.
#
# \param node The pipeline node to set the callback for.
# \param callback The callback function.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# \see RxD3D9AllInOneSetLightingCallBack
# \see RxD3D9AllInOneSetRenderCallBack
void
def RxD3D9AllInOneSetReinstanceCallBack(node, callback):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneSetReinstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.reinstanceCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneGetReinstanceCallBack gets the currently set reinstance
# callback.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return An \ref RxD3D9AllInOneReinstanceCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
#
RxD3D9AllInOneReinstanceCallBack
def RxD3D9AllInOneGetReinstanceCallBack(node):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneGetReinstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.reinstanceCallback)

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneSetLightingCallBack sets a callback
# that will be called to set up lighting.
#
# The callback is called once for the object being rendered.
#
# \param node The \ref RxPipelineNode to set the callback for.
# \param callback The \ref RxD3D9AllInOneLightingCallBack function.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# \see RxD3D9AllInOneSetInstanceCallBack
# \see RxD3D9AllInOneSetRenderCallBack
# \ref RxD3D9AllInOneGetLightingCallBack
void
def RxD3D9AllInOneSetLightingCallBack(node, callback):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneSetLightingCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.lightingCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneGetLightingCallBack gets the currently
# set lighting callback. Useful if you plan to overload the
# RenderWare lighting pipeline with your own.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return A \ref RxD3D9AllInOneLightingCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# \see RxD3D9AllInOneSetLightingCallBack
# \see RxD3D9AllInOneSetRenderCallBack
# \see RxD3D9AllInOneGetRenderCallBack
#
RxD3D9AllInOneLightingCallBack
def RxD3D9AllInOneGetLightingCallBack(node):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneGetLightingCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.lightingCallback)

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneSetRenderCallBack sets a callback that
# will be called to dispatch vertices for rendering for every
# material in the given object.
#
# \param node The \ref RxPipelineNode to set the callback for.
# \param callback The \ref RxD3D9AllInOneRenderCallBack function.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# \see RxD3D9AllInOneSetInstanceCallBack
# \see RxD3D9AllInOneSetLightingCallBack
# \ref RxD3D9AllInOneGetRenderCallBack
void
def RxD3D9AllInOneSetRenderCallBack(node, callback):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneSetRenderCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.renderCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d9
# \ref RxD3D9AllInOneGetRenderCallBack gets the currently set
# render callback. Useful if you plan to overload the default
# RenderWare render callback.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return A \ref RxD3D9AllInOneRenderCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D9AtomicAllInOne
# \see RxNodeDefinitionGetD3D9WorldSectorAllInOne
# \see RxD3D9AllInOneSetInstanceCallBack
# \see RxD3D9AllInOneSetLightingCallBack
# \ref RxD3D9AllInOneSetRenderCallBack
RxD3D9AllInOneRenderCallBack
def RxD3D9AllInOneGetRenderCallBack(node):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D9AllInOneGetRenderCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.renderCallback)
