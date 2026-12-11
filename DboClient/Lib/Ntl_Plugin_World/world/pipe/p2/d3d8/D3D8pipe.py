# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/D3D8pipe.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/D3D8pipe.c` (1032 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : D3D8pipe.c                                                        *
# *
# purpose:                                                                 *
# *

#
# includes

import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from D3D8VertexBufferManager import *  # noqa: F403 (it is fine)

from D3D8pipe import *  # noqa: F403 (it is fine)


#
# Global variables

#
# local defines

#
# local types

#
# local variables
NUMPRIMTYPES = 7
static const D3DPRIMITIVETYPE _RwD3D8PrimConvTable[NUMPRIMTYPES] =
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
# _rwD3D8MeshGetNumVerticesMinIndex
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
_rwD3D8MeshGetNumVerticesMinIndex(RxVertexIndex *indices, RwUInt32 numIndices, RwInt32 *numVertices, RwUInt32 *min)
    RWFUNCTION(RWSTRING("_rwD3D8MeshGetNumVerticesMinIndex"))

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
# _rwD3D8SortTriListIndices
#
# Purpose:   Sort the triangles indices.
#
# On entry:  indices     - Pointer to an array of indices
# numIndices  - Number of indices
int: "static" = None
def SortTriangles(pA, pB):
    pTA = pA
    pTB = pB

    sortedIndexA = [None] * 3  # was RwInt32[3]
    sortedIndexB = [None] * 3  # was RwInt32[3]
    temp: "RwInt32" = None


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
_rwD3D8SortTriListIndices(RxVertexIndex *indices, RwUInt32 numIndices)
    RWFUNCTION(RWSTRING("_rwD3D8SortTriListIndices"))

    if indices[0] != 0 and indices[1] != 0 and indices[2] != 0:
        qsort(indices, (numIndices / 3), (3 * len(RxVertexIndex)), SortTriangles)

    RWRETURNVOID()

#
# _rwD3D8ResourceEntryInstanceDataDestroy
#
# Purpose:   Destroys the vertex and index buffers created by
# _rwD3D8InstanceDataCreate
#
# on entry:
# on exit :
void
_rwD3D8ResourceEntryInstanceDataDestroy(RwResEntry *repEntry)
    numMeshes: "RwUInt16" = None
    instancedData: "RxD3D8InstanceData" = None
    resEntryHeader: "RxD3D8ResEntryHeader" = None

    RWFUNCTION(RWSTRING("_rwD3D8ResourceEntryInstanceDataDestroy"))

    resEntryHeader = (repEntry + 1)

    # Get the instanced data structures
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        # Destroy the index buffer
        if instancedData.indexBuffer != None:
            IDirect3DIndexBuffer8_Release(instancedData.indexBuffer)

            instancedData.indexBuffer = None

        # Destroy the vertex buffer
        if instancedData.vertexBuffer != None:
            if instancedData.managed:
                if instancedData.vertexShader & D3DFVF_RESERVED0:
                    _rxD3D8VertexBufferManagerDestroyNoFVF(instancedData.stride, instancedData.stride * instancedData.numVertices, instancedData.vertexBuffer, instancedData.baseIndex)
                else:
                    _rxD3D8VertexBufferManagerDestroy(instancedData.vertexShader, instancedData.stride * instancedData.numVertices, instancedData.vertexBuffer, instancedData.baseIndex)
            else:
                RwD3D8DynamicVertexBufferDestroy(instancedData.vertexBuffer)

            instancedData.vertexBuffer = None

        # On to the next RxD3D8InstanceData
        instancedData += 1

    RWRETURNVOID()

#
# _rxD3D8Instance
#
# Purpose:   To instance.
#
# On entry:
#
# On exit :
RwResEntry *
_rxD3D8Instance(void *object, void *owner, RwResEntry **resEntryPointer, RpMeshHeader *meshHeader, RxD3D8AllInOneInstanceCallBack instanceCallback, RwBool allocateNative)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    resEntry: "RwResEntry" = None
    mesh: "RpMesh" = None
    numMeshes: "RwInt16" = None
    size: "RwUInt32" = None
    firstVert: "RwUInt32" = None
    /* Only for non-indexed geometries */

    RWFUNCTION(RWSTRING("_rxD3D8Instance"))

    #
    # Calculate the amount of memory to allocate

    # RxD3D8ResEntryHeader, stores serialNumber & numMeshes
    size = len(RxD3D8ResEntryHeader)

    # RxD3D8InstanceData structures, one for each mesh
    size += len(RxD3D8InstanceData) * meshHeader.numMeshes

    #
    # Allocate the resource entry
    if allocateNative:
        resEntry = RwMalloc(len(RwResEntry) + size, rwID_WORLDPIPEMODULE | rwMEMHINTDUR_EVENT)
        *resEntryPointer = resEntry

        # Show its not in the arena lists
        resEntry.link.next = None
        resEntry.link.prev = None
        resEntry.size = size
        resEntry.owner = None
        resEntry.ownerRef = None
        resEntry.destroyNotify = _rwD3D8ResourceEntryInstanceDataDestroy
    else:
        resEntry = RwResourcesAllocateResEntry(owner, resEntryPointer, size, _rwD3D8ResourceEntryInstanceDataDestroy)

    RWASSERT(None != resEntry)

    # Blank the RxD3D8ResEntryHeader & RxD3D8InstanceData's to '0'
    memset((resEntry + 1), 0, size)

    #
    # Initialize the RxD3D8ResEntryHeader
    resEntryHeader = (resEntry + 1)

    # Set the serial number
    resEntryHeader.serialNumber = meshHeader.serialNum

    # Set the number of meshes
    resEntryHeader.numMeshes = meshHeader.numMeshes

    # Get the first RxD3D8InstanceData pointer
    instancedData = (resEntryHeader + 1)

    firstVert = 0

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
            _rwD3D8MeshGetNumVerticesMinIndex(mesh.indices, numIndices, instancedData.numVertices, instancedData.minVert)

        # Primitive type
        instancedData.primType = _RwD3D8PrimConvTable[RpMeshHeaderGetPrimType(meshHeader)]

        # The number of indices
        instancedData.numIndices = numIndices

        # Material
        instancedData.material = mesh.material

        # Vertex shader
        instancedData.vertexShader = 0

        # The vertex format stride
        instancedData.stride = 0

        # Initialize the vertex buffers pointers
        instancedData.vertexBuffer = None

        # Initialize vertex buffer managed to FALSE
        instancedData.baseIndex = 0

        # Initialize vertex alpha to FALSE
        instancedData.vertexAlpha = False

        # Initialize to not managed
        instancedData.managed = False

        # Initialize to not remapped
        instancedData.remapped = False

        #
        # Create the index buffer if needed
        if meshHeader.flags & rpMESHHEADERUNINDEXED:
            instancedData.indexBuffer = None
        else:
            # Initialize the index buffers pointers
            if RwD3D8IndexBufferCreate(numIndices, &(instancedData.indexBuffer)):
                indexBuffer: "RxVertexIndex" = None

                if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                    if instancedData.minVert:
                        indexSrc: "RxVertexIndex" = None
                        indexDst: "RxVertexIndex" = None

                        indexSrc = mesh.indices
                        indexDst = indexBuffer

                        while numIndices -= 1:
                            *indexDst = ((*indexSrc) - instancedData.minVert)

                            indexSrc += 1
                            indexDst += 1
                    else:
                        memcpy(indexBuffer, mesh.indices, len(RxVertexIndex) * numIndices)

                    if instancedData.primType == D3DPT_TRIANGLELIST:
                        _rwD3D8SortTriListIndices(indexBuffer, instancedData.numIndices)

                    IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

        #
        # Call the instance callback
        if instanceCallback:
            if not instanceCallback(object, instancedData, False):
                # Destroy resource entry
                if allocateNative:
                    RwFree(resEntry)
                else:
                    RwResourcesFreeResEntry(resEntry)

                RWRETURN(None)

        instancedData += 1
        mesh += 1

    RWRETURN(resEntry)

#
# _rxD3D8Reinstance
#
# Purpose:   To instance.
#
# On entry:
#
# On exit :
RwBool
_rxD3D8Reinstance( void *object, const RpMeshHeader *meshHeader, RxD3D8InstanceData *instancedData, RxD3D8AllInOneInstanceCallBack instanceCallback)
    RWFUNCTION(RWSTRING("_rxD3D8Reinstance"))

    if instanceCallback:
        numMeshes = meshHeader.numMeshes

        while numMeshes -= 1:
            #
            # Call the instance callback
            if not instanceCallback(object, instancedData, True):
                RWRETURN(False)

            instancedData += 1

    RWRETURN(True)

#
# _rxD3D8DefaultRenderCallback
#
# Purpose:
#
# On entry:
#
# On exit :
void
_rxD3D8DefaultRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    vertexAlphaBlend: "RwBool" = None
    forceBlack: "RwBool" = None
    ditherEnable: "RwUInt32" = None
    shadeMode: "RwUInt32" = None
    lastVertexBuffer: "void" = None

    RWFUNCTION(RWSTRING("_rxD3D8DefaultRenderCallback"))

    # Get lighting state
    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    forceBlack = False

    if lighting:
        if flags & rxGEOMETRY_PRELIT:
            # Emmisive color from the vertex colors
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, True)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
        else:
            # Emmisive color from material, set to black in the submit node
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, False)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)
    else:
        if (flags & rxGEOMETRY_PRELIT) == 0:
            forceBlack = True

            RwD3D8GetRenderState(D3DRS_DITHERENABLE, ditherEnable)
            RwD3D8GetRenderState(D3DRS_SHADEMODE, shadeMode)

            RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)
            RwD3D8SetRenderState(D3DRS_DITHERENABLE, False)
            RwD3D8SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)

    # Enable clipping
    if type == rpATOMIC:
        atomic: "RpAtomic" = None
        cam: "RwCamera" = None

        atomic = object

        cam = RwCameraGetCurrentCamera()
        RWASSERT(cam)

        if RwD3D8CameraIsSphereFullyInsideFrustum(cam, RpAtomicGetWorldBoundingSphere(atomic)):
            RwD3D8SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)
    else:
        worldSector: "RpWorldSector" = None
        cam: "RwCamera" = None

        worldSector = object

        cam = RwCameraGetCurrentCamera()
        RWASSERT(cam)

        if RwD3D8CameraIsBBoxFullyInsideFrustum(cam, RpWorldSectorGetTightBBox(worldSector)):
            RwD3D8SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)

    # Set texture to NULL if hasn't any texture flags
    if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)) == 0:
        RwD3D8SetTexture(None, 0)

        if forceBlack:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

            RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    # Get vertex alpha Blend state
    vertexAlphaBlend = _rwD3D8RenderStateIsVertexAlphaEnable()

    # Set Last vertex buffer to force the call
    lastVertexBuffer = (void *)0xffffffff

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    #
    # Data shared between meshes

    #
    # Set the Default Pixel shader
    RwD3D8SetPixelShader(0)

    #
    # Vertex shader
    RwD3D8SetVertexShader(instancedData.vertexShader)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        RWASSERT(instancedData.material != None)

        if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
            RwD3D8SetTexture(instancedData.material.texture, 0)

            if forceBlack:
                # Only change the colorop, we need to use the texture alpha channel
                RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            if not vertexAlphaBlend:
                vertexAlphaBlend = True

                _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            if vertexAlphaBlend:
                vertexAlphaBlend = False

                _rwD3D8RenderStateVertexAlphaEnable(False)

        if lighting:
            if instancedData.vertexAlpha:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
            else:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

            RwD3D8SetSurfaceProperties(instancedData.material.color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))

        #
        # Render

        # Set the stream source
        if lastVertexBuffer != instancedData.vertexBuffer:
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            lastVertexBuffer = instancedData.vertexBuffer

        # Set the Index buffer
        if instancedData.indexBuffer != None:
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
        else:
            RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        # Move onto the next instancedData
        instancedData += 1

    if forceBlack:
        RwD3D8SetRenderState(D3DRS_DITHERENABLE, ditherEnable)
        RwD3D8SetRenderState(D3DRS_SHADEMODE, shadeMode)

        if _rwD3D8RWGetRasterStage(0):
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
        else:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RWRETURNVOID()

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneSetInstanceCallBack sets a callback
# that will be called to instance.
#
# The callback is called once for the object being rendered.
#
# \param node The pipeline node to set the callback for.
# \param callback The callback function.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# \see RxD3D8AllInOneSetLightingCallBack
# \see RxD3D8AllInOneSetRenderCallBack
void
def RxD3D8AllInOneSetInstanceCallBack(node, callback):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneSetInstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.instanceCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneGetInstanceCallBack gets the currently set instance callback.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return An \ref RxD3D8AllInOneInstanceCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
#
RxD3D8AllInOneInstanceCallBack
def RxD3D8AllInOneGetInstanceCallBack(node):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneGetInstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.instanceCallback)

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneSetReinstanceCallBack sets a callback
# that will be called to reinstance.
#
# The callback is called each time the geometry of the current
# atomic has been changed.
#
# \param node The pipeline node to set the callback for.
# \param callback The callback function.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# \see RxD3D8AllInOneSetLightingCallBack
# \see RxD3D8AllInOneSetRenderCallBack
void
def RxD3D8AllInOneSetReinstanceCallBack(node, callback):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneSetReinstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.reinstanceCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneGetReinstanceCallBack gets the currently set reinstance
# callback.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return An \ref RxD3D8AllInOneReinstanceCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
#
RxD3D8AllInOneReinstanceCallBack
def RxD3D8AllInOneGetReinstanceCallBack(node):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneGetReinstanceCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.reinstanceCallback)

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneSetLightingCallBack sets a callback
# that will be called to set up lighting.
#
# The callback is called once for the object being rendered.
#
# \param node The \ref RxPipelineNode to set the callback for.
# \param callback The \ref RxD3D8AllInOneLightingCallBack function.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# \see RxD3D8AllInOneSetInstanceCallBack
# \see RxD3D8AllInOneSetRenderCallBack
# \ref RxD3D8AllInOneGetLightingCallBack
void
def RxD3D8AllInOneSetLightingCallBack(node, callback):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneSetLightingCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.lightingCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneGetLightingCallBack gets the currently
# set lighting callback. Useful if you plan to overload the
# RenderWare lighting pipeline with your own.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return A \ref RxD3D8AllInOneLightingCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# \see RxD3D8AllInOneSetLightingCallBack
# \see RxD3D8AllInOneSetRenderCallBack
# \see RxD3D8AllInOneGetRenderCallBack
#
RxD3D8AllInOneLightingCallBack
def RxD3D8AllInOneGetLightingCallBack(node):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneGetLightingCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.lightingCallback)

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneSetRenderCallBack sets a callback that
# will be called to dispatch vertices for rendering for every
# material in the given object.
#
# \param node The \ref RxPipelineNode to set the callback for.
# \param callback The \ref RxD3D8AllInOneRenderCallBack function.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# \see RxD3D8AllInOneSetInstanceCallBack
# \see RxD3D8AllInOneSetLightingCallBack
# \ref RxD3D8AllInOneGetRenderCallBack
void
def RxD3D8AllInOneSetRenderCallBack(node, callback):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneSetRenderCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.renderCallback = callback

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d8
# \ref RxD3D8AllInOneGetRenderCallBack gets the currently set
# render callback. Useful if you plan to overload the default
# RenderWare render callback.
#
# \param node The \ref RxPipelineNode to get the callback for.
#
# \return A \ref RxD3D8AllInOneRenderCallBack function pointer.
#
# \see RxNodeDefinitionGetD3D8AtomicAllInOne
# \see RxNodeDefinitionGetD3D8WorldSectorAllInOne
# \see RxD3D8AllInOneSetInstanceCallBack
# \see RxD3D8AllInOneSetLightingCallBack
# \ref RxD3D8AllInOneSetRenderCallBack
RxD3D8AllInOneRenderCallBack
def RxD3D8AllInOneGetRenderCallBack(node):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWAPIFUNCTION(RWSTRING("RxD3D8AllInOneGetRenderCallBack"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    RWRETURN(instanceData.renderCallback)
