# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9instance.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9instance.c` (1455 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import d3d9  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d9instance import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
NUMPRIMTYPES = 7
static const D3DPRIMITIVETYPE _RwD3D9PrimConvTable[NUMPRIMTYPES] =
    (D3DPRIMITIVETYPE)0, /* rwPRIMTYPENAPRIMTYPE */
    D3DPT_LINELIST, /* rwPRIMTYPELINELIST */
    D3DPT_LINESTRIP, /* rwPRIMTYPEPOLYLINE */
    D3DPT_TRIANGLELIST, /* rwPRIMTYPETRILIST */
    D3DPT_TRIANGLESTRIP, /* rwPRIMTYPETRISTRIP */
    D3DPT_TRIANGLEFAN, /* rwPRIMTYPETRIFAN */
    D3DPT_POINTLIST

g_index = -1

def __ClearAddress() -> None:
    cxt: "CONTEXT" = None
    thisThread: "HANDLE" = None

    RWFUNCTION(RWSTRING("__ClearAddress"))

    if g_index != -1:
        thisThread = GetCurrentThread()

        # The only registers we care about are the debug registers
        cxt.ContextFlags = CONTEXT_DEBUG_REGISTERS

        # Read the register values
        if not GetThreadContext(thisThread, cxt):
            RWASSERT(False)

        # Zero out the debug register settings for this breakpoint
        RWASSERT(g_index >= 0 and g_index < 4)  # m_index has bogus value
        __SetBits(cxt.Dr7, g_index*2, 1, 0)

        # Write out the new debug registers
        if not SetThreadContext(thisThread, cxt):
            RWASSERT(False)

        g_index = -1

def __SetBits(dw, lowBit, bits, newValue) -> None:
    mask: "int" = None

    RWFUNCTION(RWSTRING("__SetBits"))

    mask = (1 << bits) - 1  # e.g. 1 becomes 0001, 2 becomes 0011, 3 becomes 0111

    *dw = (*dw & ~(mask << lowBit)) | (newValue << lowBit)

def __SetAddress(address, len, when) -> None:
    cxt: "CONTEXT" = None
    thisThread: "HANDLE" = None

    RWFUNCTION(RWSTRING("__SetAddress"))

    # make sure this breakpoint isn't already set
    RWASSERT(g_index == -1)

    thisThread = GetCurrentThread()

    match len:
        case 1:
            len = 0
            break
        case 2:
            len = 1
            break
        case 4:
            len = 3
            break
        case _:  # invalid length
            RWASSERT(False)

    # The only registers we care about are the debug registers
    cxt.ContextFlags = CONTEXT_DEBUG_REGISTERS

    # Read the register values
    if not GetThreadContext(thisThread, cxt):
        RWASSERT(False)

    # Find an available hardware register
    for g_index in range(0, 4):
        if (cxt.Dr7 & (1 << (g_index*2))) == 0:
            break
    RWASSERT(g_index < 4)  # All hardware breakpoint registers are already being used

    match g_index:
        case 0:
            cxt.Dr0 = address
            break
        case 1:
            cxt.Dr1 = address
            break
        case 2:
            cxt.Dr2 = address
            break
        case 3:
            cxt.Dr3 = address
            break
        case _:  # m_index has bogus value
            RWASSERT(False)

    __SetBits(cxt.Dr7, 16 + (g_index*4), 2, when)
    __SetBits(cxt.Dr7, 18 + (g_index*4), 2, len)
    __SetBits(cxt.Dr7, g_index*2, 1, 1)

    # Write out the new debug registers
    if not SetThreadContext(thisThread, cxt):
        RWASSERT(False)

# ===========================================================================
# --- Functions -------------------------------------------------------*
# ===========================================================================

#
# _rxD3D9SkinInstance
#
# Purpose:   To instance.
#
# On entry:
#
# On exit :
RwResEntry *
_rxD3D9SkinInstance(const RpAtomic *atomic, void *owner, RwResEntry **resEntryPointer, RpMeshHeader *meshHeader)
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    resEntry: "RwResEntry" = None
    mesh: "RpMesh" = None
    RwInt16 numMeshes, n
    size: "RwUInt32" = None
    startIndex: "RwUInt32" = None
    indexBuffer: "RxVertexIndex" = None
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None
    hierarchy: "RpHAnimHierarchy" = None
    geometryLockFlags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rxD3D9SkinInstance"))

    #
    # Calculate the amount of memory to allocate

    # RxD3D9ResEntryHeader, stores serialNumber & numMeshes
    size = len(RxD3D9ResEntryHeader)

    # RxD3D9InstanceData structures, one for each mesh
    size += len(RxD3D9InstanceData) * meshHeader.numMeshes

    #
    # Allocate the resource entry
    resEntry = RwResourcesAllocateResEntry(owner, resEntryPointer, size, _rwD3D9ResourceEntryInstanceDataDestroy)
    RWASSERT(None != resEntry)

    # Blank the RxD3D9ResEntryHeader & RxD3D9InstanceData's to '0'
    memset((resEntry + 1), 0, size)

    #
    # Initialize the RxD3D9ResEntryHeader
    resEntryHeader = (resEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # Initialize ResEntry Lock
    CS_RESENTRYHEADER_INITLOCK( resEntryHeader )
    #@} DDonSS

    #. 2006. 7. 28. Nonstopdj
    CS_RESENTRYHEADER_LOCK(resEntryHeader)

    # Set the serial number
    resEntryHeader.serialNumber = meshHeader.serialNum

    # Set the number of meshes
    resEntryHeader.numMeshes = meshHeader.numMeshes

    #
    # Create the index buffer if needed
    indexBuffer = None

    resEntryHeader.indexBuffer = None
    resEntryHeader.totalNumIndex = 0

    # Calculate total num indices
    mesh = (meshHeader + 1)
    numMeshes = meshHeader.numMeshes
    while numMeshes -= 1:
        resEntryHeader.totalNumIndex += mesh.numIndices

        mesh += 1

    # Initialize the index buffers pointers
    if resEntryHeader.totalNumIndex:
        if RwD3D9IndexBufferCreate(resEntryHeader.totalNumIndex, &(resEntryHeader.indexBuffer)):
            IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)

    # Primitive type
    resEntryHeader.primType = _RwD3D9PrimConvTable[RpMeshHeaderGetPrimType(meshHeader)]

    # Initialize the vertex buffers pointers
    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        resEntryHeader.vertexStream[n].vertexBuffer = None
        resEntryHeader.vertexStream[n].offset = 0
        resEntryHeader.vertexStream[n].stride = 0
        resEntryHeader.vertexStream[n].managed = False
        resEntryHeader.vertexStream[n].geometryFlags = 0

    # Vertex declaration
    resEntryHeader.vertexDeclaration = None

    # Get the first RxD3D9InstanceData pointer
    instancedData = (resEntryHeader + 1)

    startIndex = 0

    mesh = (meshHeader + 1)
    numMeshes = meshHeader.numMeshes
    while numMeshes -= 1:
        numIndices = mesh.numIndices

        #
        # Number of vertices and Min vertex index,
        # (needed for instancing & reinstancing)
        _rwD3D9MeshGetNumVerticesMinIndex(mesh.indices, numIndices, instancedData.numVertices, instancedData.minVert)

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

        # Material
        instancedData.material = mesh.material

        # Vertex shader
        instancedData.vertexShader = None

        # Initialize vertex buffer managed to FALSE
        instancedData.baseIndex = 0

        # Initialize vertex alpha to FALSE
        instancedData.vertexAlpha = False

        #
        # copy indices if needed
        if indexBuffer != None:
            instancedData.numIndex = numIndices
            instancedData.startIndex = startIndex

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

            if resEntryHeader.primType == D3DPT_TRIANGLELIST:
                _rwD3D9SortTriListIndices(indexBuffer, numIndices)

            indexBuffer += numIndices
            startIndex += numIndices
        else:
            instancedData.numIndex = 0
            instancedData.startIndex = 0

        instancedData += 1
        mesh += 1

    if indexBuffer != None:
        IDirect3DIndexBuffer9_Unlock(resEntryHeader.indexBuffer)

    #
    # Instance
    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    hierarchy = RPSKINATOMICGETCONSTDATA(atomic).hierarchy

    # Check if we can use Vertex Shaders
    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if skin != None:
        if skin.skinSplitData.meshRLECount != None:
            skin.platformData.maxNumBones = skin.skinSplitData.boneLimit
        else:
            skin.platformData.maxNumBones = skin.boneData.numUsedBones

        if hierarchy != None:
            skin.platformData.useVertexShader = False  #_rwD3D9SkinUseVertexShader(atomic);
        else:
            skin.platformData.useVertexShader = False

    # Create vertex buffer
    resEntryHeader.totalNumVertex = geometry.numVertices

    _rpD3D9SkinAtomicCreateVertexBuffer(atomic, resEntryHeader, (hierarchy != None))

    if skin != None and skin.platformData.useVertexShader == 0:
        idx: "RwInt32" = None


        # always want to instance positions
        geometryLockFlags = rpGEOMETRYLOCKVERTICES

        if rpGEOMETRYNORMALS == (RpGeometryGetFlags(geometry) & rpGEOMETRYNORMALS):
            geometryLockFlags |= rpGEOMETRYLOCKNORMALS
        if rpGEOMETRYPRELIT == (RpGeometryGetFlags(geometry) & rpGEOMETRYPRELIT):
            geometryLockFlags |= rpGEOMETRYLOCKPRELIGHT
        for idx in range(0, RpGeometryGetNumTexCoordSets(geometry)):
            geometryLockFlags |= (rpGEOMETRYLOCKTEXCOORDS1 << idx)

        if resEntryHeader.vertexStream[0].managed == False:
            geometryLockFlags &= ~(resEntryHeader.vertexStream[0].geometryFlags)
    else:
        geometryLockFlags = rpGEOMETRYLOCKALL

    _rpD3D9SkinGeometryReinstance(atomic, resEntryHeader, hierarchy, geometryLockFlags)

    # 2005.3.31 gemani
    resEntryHeader.isLive = 1

    #. 2006. 7. 28. Nonstopdj
    #. UNLOCK추가.
    CS_RESENTRYHEADER_UNLOCK(resEntryHeader)

    RWRETURN(resEntry)

#
# _rpD3D9SkinGeometryReinstance
#
# Purpose:   Fill the vertex buffer
# On entry:
# On exit :
void
_rpD3D9SkinGeometryReinstance(const RpAtomic *atomic, RxD3D9ResEntryHeader *resEntryHeader, const RpHAnimHierarchy *hierarchy, RwUInt32 lockedSinceLastInst)
    geometry: "RpGeometry" = None
    usageFlags: "RpD3D9GeometryUsageFlag" = None
    skin: "RpSkin" = None
    numTextureCoords: "RwUInt32" = None
    declaration = [None] * 18  # was D3DVERTEXELEMENT9[18]
    RwUInt32 n, numStreams
    lockedVertexBuffer = [None] * RWD3D9_MAX_VERTEX_STREAMS  # was RwUInt8[RWD3D9_MAX_VERTEX_STREAMS]
    RwUInt32 declarationIndex, stream

    RWFUNCTION(RWSTRING("_rpD3D9SkinGeometryReinstance"))

    geometry = atomic.geometry

    usageFlags = RpD3D9GeometryGetUsageFlags(geometry)

    skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

    # Get number of texture coordinates
    numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)

    IDirect3DVertexDeclaration9_GetDeclaration(resEntryHeader.vertexDeclaration, declaration, n)

    RWASSERT(n < 18)

    numStreams = 0
    n = 0
    while declaration[n].Type != D3DDECLTYPE_UNUSED:
        if declaration[n].Stream >= numStreams:
            numStreams = declaration[n].Stream + 1

        n += 1

    RWASSERT(numStreams > 0 and numStreams <= RWD3D9_MAX_VERTEX_STREAMS)

    #
    # Lock the vertex buffer
    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        lockedVertexBuffer[n] = None

    for n in range(0, numStreams):
        vertexStream = &(resEntryHeader.vertexStream[n])

        if rpGEOMETRYLOCKALL == lockedSinceLastInst or (vertexStream.geometryFlags & lockedSinceLastInst) != 0:
            vbSize = (vertexStream.stride) * (resEntryHeader.totalNumVertex)

            if vertexStream.managed or vertexStream.offset != 0:
                #@{ Jaewon 20050401
                if vertexStream.vertexBuffer:
                    pass  # TODO(snake): port the rest of this
                    #@} Jaewon
                if True:  # scoped block (python does not have those, so here is an if)
                    IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, &(lockedVertexBuffer[n]), D3DLOCK_NOSYSLOCK)
            else:
                lockedSinceLastInst |= vertexStream.geometryFlags

                #@{ Jaewon 20050401
                if vertexStream.vertexBuffer:
                    pass  # TODO(snake): port the rest of this
                    #@} Jaewon
                if True:  # scoped block (python does not have those, so here is an if)
                    IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, 0, 0, &(lockedVertexBuffer[n]), D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)

    # Positions
    if lockedSinceLastInst & rpGEOMETRYLOCKVERTICES:
        pos: "RwV3d" = None

        declarationIndex = 0
        while declaration[declarationIndex].Usage != D3DDECLUSAGE_POSITION or declaration[declarationIndex].UsageIndex != 0:
            declarationIndex += 1

        RWASSERT(declarationIndex < 18)

        stream = declaration[declarationIndex].Stream

        pos = geometry.morphTarget[0].verts[0]

        _rpD3D9VertexDeclarationInstV3d(declaration[declarationIndex].Type, lockedVertexBuffer[stream] + declaration[declarationIndex].Offset, pos, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[stream].stride)

    if skin != None and skin.platformData.useVertexShader and lockedSinceLastInst == rpGEOMETRYLOCKALL:
        numUsedBones = skin.boneData.numUsedBones
        usedBones: "RwUInt8" = None
        usedToIndex = [None] * 0xff  # was RwUInt8[0xff]

        # Weights
        if skin.vertexMaps.maxWeights > 1:
            weights: "RwMatrixWeights" = None

            declarationIndex = 0
            while declaration[declarationIndex].Usage != D3DDECLUSAGE_BLENDWEIGHT or declaration[declarationIndex].UsageIndex != 0:
                declarationIndex += 1

            stream = declaration[declarationIndex].Stream

            weights = skin.vertexMaps.matrixWeights

            # Fix vertex weights
            for n in range(0, resEntryHeader.totalNumVertex):
                if weights[n].w0 > 1.0:
                    weights[n].w0 = 1.0
                    weights[n].w1 = 0.0
                    weights[n].w2 = 0.0
                    weights[n].w3 = 0.0

            _rpD3D9VertexDeclarationInstWeights(declaration[declarationIndex].Type, lockedVertexBuffer[stream] + declaration[declarationIndex].Offset, weights, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[stream].stride)

        # Indices
        declarationIndex = 0
        while declaration[declarationIndex].Usage != D3DDECLUSAGE_BLENDINDICES or declaration[declarationIndex].UsageIndex != 0:
            declarationIndex += 1

        stream = declaration[declarationIndex].Stream

        memset(usedToIndex, 0, 0xff * len(RwUInt8))

        if skin.skinSplitData.meshRLECount != None:
            if skin.skinSplitData.matrixRemapIndices[0] >= hierarchy.numNodes:
                skin.skinSplitData.matrixRemapIndices[0] = 0

            usedBones = skin.skinSplitData.matrixRemapIndices

            for n in range(0, hierarchy.numNodes):
                if usedBones[n] < 0xff:
                    usedToIndex[n] = usedBones[n] * 3
        else:
            if hierarchy.numNodes <= _rpSkinGlobals.platform.maxNumBones:
                for n in range(0, hierarchy.numNodes):
                    usedToIndex[n] = n * 3
            else:
                RWASSERT(numUsedBones <= _rpSkinGlobals.platform.maxNumBones)

                usedToIndex[0] = 0
                /* Used for 1 weight vertex */

                usedBones = skin.boneData.usedBoneList

                for n in range(0, numUsedBones):
                    usedToIndex[usedBones[n]] = n * 3

        _rpD3D9VertexDeclarationInstIndicesRemap(declaration[declarationIndex].Type, lockedVertexBuffer[stream] + declaration[declarationIndex].Offset, skin.vertexMaps.matrixIndices, usedToIndex, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[stream].stride)

    # Normals
    if (rxGEOMETRY_NORMALS & RpGeometryGetFlags(geometry)) != 0:
        if lockedSinceLastInst & rpGEOMETRYLOCKNORMALS:
            normal: "RwV3d" = None

            declarationIndex = 0
            while declaration[declarationIndex].Usage != D3DDECLUSAGE_NORMAL or declaration[declarationIndex].UsageIndex != 0:
                declarationIndex += 1

            stream = declaration[declarationIndex].Stream

            normal = geometry.morphTarget[0].normals[0]

            _rpD3D9VertexDeclarationInstV3d(declaration[declarationIndex].Type, lockedVertexBuffer[stream] + declaration[declarationIndex].Offset, normal, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[stream].stride)

    if usageFlags & rpD3D9GEOMETRYUSAGE_CREATETANGENTS:
        if lockedSinceLastInst & (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKTEXCOORDSALL):
            RwUInt32 offset, stride
            pos: "RwV3d" = None
            normal: "RwV3d" = None
            texCoord: "RwTexCoords" = None

            # Find tangents
            declarationIndex = 0
            while declaration[declarationIndex].Usage != D3DDECLUSAGE_TANGENT or declaration[declarationIndex].UsageIndex != 0:
                declarationIndex += 1

            RWASSERT(declarationIndex < 18)

            stream = declaration[declarationIndex].Stream
            offset = declaration[declarationIndex].Offset
            stride = resEntryHeader.vertexStream[stream].stride

            pos = geometry.morphTarget[0].verts

            normal = geometry.morphTarget[0].normals

            texCoord = (geometry.texCoords[numTextureCoords - 1])

            stream = declaration[declarationIndex].Stream

            # 2006. 5. 18. nonstopdj
            if texCoord:
                _rpD3D9VertexDeclarationInstTangent(declaration[declarationIndex].Type, lockedVertexBuffer[stream] + offset, pos, normal, None, texCoord, resEntryHeader, stride , geometry.mesh )

        declarationIndex += 1

    # Texture coordinates
    if numTextureCoords and (lockedSinceLastInst & rpGEOMETRYLOCKTEXCOORDSALL) != 0:
        texCoord: "RwV2d" = None
        i: "RwUInt32" = None

        for i in range(0, numTextureCoords):
            if lockedSinceLastInst & (rpGEOMETRYLOCKTEXCOORDS1 << i):
                declarationIndex = 0
                while declaration[declarationIndex].Usage != D3DDECLUSAGE_TEXCOORD or declaration[declarationIndex].UsageIndex != i:
                    declarationIndex += 1

                RWASSERT(declarationIndex < 18)

                stream = declaration[declarationIndex].Stream

                texCoord = (((geometry.texCoords[i][0])))

                _rpD3D9VertexDeclarationInstV2d(declaration[declarationIndex].Type, lockedVertexBuffer[stream] + declaration[declarationIndex].Offset, texCoord, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[stream].stride)

    #
    # PreLight need to be done per mesh
    if (rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry)) != 0 and (lockedSinceLastInst & rpGEOMETRYLOCKPRELIGHT) != 0:
        RwUInt32 numMeshes, offset, stride
        instancedData: "RxD3D9InstanceData" = None

        # Find prelit
        declarationIndex = 0
        while declaration[declarationIndex].Usage != D3DDECLUSAGE_COLOR or declaration[declarationIndex].UsageIndex != 0:
            declarationIndex += 1

        RWASSERT(declarationIndex < 18)

        stream = declaration[declarationIndex].Stream
        offset = declaration[declarationIndex].Offset
        stride = resEntryHeader.vertexStream[stream].stride

        # Get the number of meshes
        numMeshes = resEntryHeader.numMeshes

        # Get the first instanced data structures
        instancedData = (resEntryHeader + 1)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            color: "RwRGBA" = None

            color = (((geometry.preLitLum[instancedData.minVert])))

            instancedData.vertexAlpha =
            _rpD3D9VertexDeclarationInstColor(lockedVertexBuffer[stream] + offset + ((instancedData.minVert) * stride), color, instancedData.numVertices, stride)

            instancedData += 1
        while numMeshes -= 1:
            pass  # TODO(snake): port the rest of this

        #
        # Unlock the vertex buffer
        for n in range(0, numStreams):
            if lockedVertexBuffer[n] != None:
                #@{ Jaewon 20050330
                if resEntryHeader.vertexStream[n].vertexBuffer:
                    pass  # TODO(snake): port the rest of this
                    #@} Jaewon
                if True:  # scoped block (python does not have those, so here is an if)
                    IDirect3DVertexBuffer9_Unlock((resEntryHeader.vertexStream[n].vertexBuffer))

    RWRETURNVOID()

#
# _rpD3D9SkinAtomicCreateVertexBuffer
#
# Purpose:   Just create the vertex buffer
# On entry:
# On exit :
RwBool
_rpD3D9SkinAtomicCreateVertexBuffer(const RpAtomic *atomic, RxD3D9ResEntryHeader *resEntryHeader, RwBool hasHierarchy)
    d3dCaps: "D3DCAPS9" = None
    declaration = [None] * 18  # was D3DVERTEXELEMENT9[18]
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None
    flags: "RpGeometryFlag" = None
    usageFlags: "RpD3D9GeometryUsageFlag" = None
    numTextureCoords: "RwUInt32" = None
    vertexStream: "RxD3D9VertexStream" = None
    RwUInt32 numStreams, stream
    declarationIndex: "RwUInt32" = None
    vbSize: "RwUInt32" = None
    RwUInt32 n, numMeshes
    instancedData: "RxD3D9InstanceData" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinAtomicCreateVertexBuffer"))

    d3dCaps = RwD3D9GetCaps()

    geometry = RpAtomicGetGeometry(atomic)

    skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

    flags = RpGeometryGetFlags(geometry)

    usageFlags = RpD3D9GeometryGetUsageFlags(geometry)

    # Get number of texture coordinates
    numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)

    # Destroy previous vertex buffers
    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        vertexStream = &(resEntryHeader.vertexStream[n])

        if vertexStream.vertexBuffer != None:
            if resEntryHeader.vertexStream[n].managed:
                RwD3D9DestroyVertexBuffer(vertexStream.stride, vertexStream.stride * (resEntryHeader.totalNumVertex), vertexStream.vertexBuffer, vertexStream.offset)
            else:
                if vertexStream.offset == 0 and vertexStream.dynamicLock == False:
                    RwD3D9DynamicVertexBufferDestroy(vertexStream.vertexBuffer)

            vertexStream.vertexBuffer = None

        vertexStream.offset = 0
        vertexStream.stride = 0
        vertexStream.geometryFlags = 0
        vertexStream.managed = False
        vertexStream.dynamicLock = False

    #
    # Calculate the stride of the vertex
    vertexStream = resEntryHeader.vertexStream

    if (usageFlags & rpD3D9GEOMETRYUSAGE_DYNAMICMASK) == 0 and (skin == None or skin.platformData.useVertexShader or hasHierarchy == False or _rwD3D9SkinNeedsAManagedVertexBuffer(atomic, resEntryHeader)):
        numStreams = 1

        vertexStream[0].managed = True
    else:
        numStreams = 2

        vertexStream[0].managed = False
        vertexStream[1].managed = True

        _rpD3D9AddDynamicGeometry(geometry)

    declarationIndex = 0

    if skin != None and skin.platformData.useVertexShader:
        # Positions
        if usageFlags & rpD3D9GEOMETRYUSAGE_DYNAMICPOSITIONS:
            stream = 0
        else:
            stream = (numStreams - 1)

        declaration[declarationIndex].Stream = stream
        declaration[declarationIndex].Offset = vertexStream[stream].stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        vertexStream[stream].stride = len(RwV3d)
        vertexStream[stream].geometryFlags = rpGEOMETRYLOCKVERTICES

        # Normals
        if flags & rxGEOMETRY_NORMALS:
            if usageFlags & rpD3D9GEOMETRYUSAGE_DYNAMICNORMALS:
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride

            if d3dCaps.DeclTypes & D3DDTCAPS_DEC3N:
                declaration[declarationIndex].Type = D3DDECLTYPE_DEC3N
                vertexStream[stream].stride += len(RwUInt32)
            else:
                declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
                vertexStream[stream].stride += len(RwV3d)

            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_NORMAL
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1
            vertexStream[stream].geometryFlags |= rpGEOMETRYLOCKNORMALS

        # Tangents
        if usageFlags & rpD3D9GEOMETRYUSAGE_CREATETANGENTS:
            if usageFlags & (rpD3D9GEOMETRYUSAGE_DYNAMICPOSITIONS | rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDSALL):
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride

            if d3dCaps.DeclTypes & D3DDTCAPS_DEC3N:
                declaration[declarationIndex].Type = D3DDECLTYPE_DEC3N
                vertexStream[stream].stride += len(RwUInt32)
            else:
                declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
                vertexStream[stream].stride += len(RwV3d)

            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_TANGENT
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1

        # Pre-lighting
        if flags & rxGEOMETRY_PRELIT:
            if usageFlags & rpD3D9GEOMETRYUSAGE_DYNAMICPRELIT:
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride
            declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1
            vertexStream[stream].stride += len(RwRGBA)
            vertexStream[stream].geometryFlags |= rpGEOMETRYLOCKPRELIGHT

        # Texture coordinates
        for n in range(0, numTextureCoords):
            if usageFlags & (rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS1 << n):
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride

            # Compress texture coordinates if possible
            declaration[declarationIndex].Type =
            _rpD3D9FindFormatV2d((((geometry.texCoords[n][0]))), resEntryHeader.totalNumVertex)

            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
            declaration[declarationIndex].UsageIndex = n

            vertexStream[stream].stride +=
            _rpD3D9VertexDeclarationGetSize(declaration[declarationIndex].Type)

            vertexStream[stream].geometryFlags |= (rpGEOMETRYLOCKTEXCOORDS1 << n)

            declarationIndex += 1

        # Weights and indices are static info
        stream = (numStreams - 1)

        # Weights
        if skin.vertexMaps.maxWeights > 1:
            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride

            if skin.vertexMaps.maxWeights >= 4:
                if d3dCaps.DeclTypes & D3DDTCAPS_USHORT4N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_USHORT4N
                    vertexStream[stream].stride += 4 * len(RwUInt16)
                elif d3dCaps.DeclTypes & D3DDTCAPS_SHORT4N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_SHORT4N
                    vertexStream[stream].stride += 4 * len(RwUInt16)
                elif d3dCaps.DeclTypes & D3DDTCAPS_UBYTE4N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_UBYTE4N
                    vertexStream[stream].stride += 4 * len(RwUInt8)
                else:
                    declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
                    vertexStream[stream].stride += len(RwUInt32)
            elif skin.vertexMaps.maxWeights >= 3:
                if d3dCaps.DeclTypes & D3DDTCAPS_DEC3N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_DEC3N
                    vertexStream[stream].stride += len(RwUInt32)
                elif d3dCaps.DeclTypes & D3DDTCAPS_USHORT4N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_USHORT4N
                    vertexStream[stream].stride += 4 * len(RwUInt16)
                elif d3dCaps.DeclTypes & D3DDTCAPS_SHORT4N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_SHORT4N
                    vertexStream[stream].stride += 4 * len(RwUInt16)
                elif d3dCaps.DeclTypes & D3DDTCAPS_UBYTE4N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_UBYTE4N
                    vertexStream[stream].stride += 4 * len(RwUInt8)
                else:
                    declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
                    vertexStream[stream].stride += len(RwUInt32)
            else:
                if d3dCaps.DeclTypes & D3DDTCAPS_USHORT2N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_USHORT2N
                    vertexStream[stream].stride += 2 * len(RwUInt16)
                elif d3dCaps.DeclTypes & D3DDTCAPS_SHORT2N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_SHORT2N
                    vertexStream[stream].stride += 2 * len(RwUInt16)
                elif d3dCaps.DeclTypes & D3DDTCAPS_DEC3N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_DEC3N
                    vertexStream[stream].stride += len(RwUInt32)
                elif d3dCaps.DeclTypes & D3DDTCAPS_UBYTE4N:
                    declaration[declarationIndex].Type = D3DDECLTYPE_UBYTE4N
                    vertexStream[stream].stride += 4 * len(RwUInt8)
                else:
                    declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
                    vertexStream[stream].stride += len(RwUInt32)

            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_BLENDWEIGHT
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1

        # Indices
        declaration[declarationIndex].Stream = stream
        declaration[declarationIndex].Offset = vertexStream[stream].stride

        if skin.vertexMaps.maxWeights >= 3:
            if d3dCaps.DeclTypes & D3DDTCAPS_UBYTE4:
                declaration[declarationIndex].Type = D3DDECLTYPE_UBYTE4
                vertexStream[stream].stride += 4 * len(RwUInt8)
            else:
                declaration[declarationIndex].Type = D3DDECLTYPE_SHORT4
                vertexStream[stream].stride += 4 * len(RwUInt16)
        else:
            declaration[declarationIndex].Type = D3DDECLTYPE_SHORT2
            vertexStream[stream].stride += 2 * len(RwUInt16)

        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_BLENDINDICES
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
    else:
        # Positions
        stream = 0
        /* Always dinamic if possible */

        declaration[declarationIndex].Stream = stream
        declaration[declarationIndex].Offset = vertexStream[stream].stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        vertexStream[stream].stride = len(RwV3d)
        vertexStream[stream].geometryFlags = rpGEOMETRYLOCKVERTICES

        # Normals
        if flags & rxGEOMETRY_NORMALS:
            stream = 0
            /* Always dinamic if possible */

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride
            declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_NORMAL
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1
            vertexStream[stream].stride += len(RwV3d)
            vertexStream[stream].geometryFlags |= rpGEOMETRYLOCKNORMALS

        #@{ Jaewon 20041007
        # Tangents
        if usageFlags & rpD3D9GEOMETRYUSAGE_CREATETANGENTS:
            if usageFlags & (rpD3D9GEOMETRYUSAGE_DYNAMICPOSITIONS | rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDSALL):
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride
            declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
            vertexStream[stream].stride += len(RwV3d)
            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_TANGENT
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1
        #@} Jaewon

        # Pre-lighting
        if flags & rxGEOMETRY_PRELIT:
            if usageFlags & rpD3D9GEOMETRYUSAGE_DYNAMICPRELIT:
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride
            declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1
            vertexStream[stream].stride += len(RwRGBA)
            vertexStream[stream].geometryFlags |= rpGEOMETRYLOCKPRELIGHT

        # Texture coordinates
        for n in range(0, numTextureCoords):
            if usageFlags & (rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDS1 << n):
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride
            declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT2
            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
            declaration[declarationIndex].UsageIndex = n
            declarationIndex += 1
            vertexStream[stream].stride += len(RwV2d)
            vertexStream[stream].geometryFlags |= (rpGEOMETRYLOCKTEXCOORDS1 << n)

    # End declaration
    declaration[declarationIndex].Stream = 0xFF
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
    declaration[declarationIndex].Method = 0
    declaration[declarationIndex].Usage = 0
    declaration[declarationIndex].UsageIndex = 0

    RwD3D9CreateVertexDeclaration(declaration, &(resEntryHeader.vertexDeclaration))

    # remove unused streams
    while numStreams > 1 and vertexStream[numStreams - 1].stride == 0:
        numStreams -= 1

    RWASSERT(numStreams > 0 and numStreams <= RWD3D9_MAX_VERTEX_STREAMS)

    #
    # Create the vertex buffer
    if numStreams == 1 and vertexStream[0].managed:
        vbSize = (vertexStream[0].stride) * (resEntryHeader.totalNumVertex)

        if False == RwD3D9CreateVertexBuffer(vertexStream[0].stride, vbSize, &(vertexStream[0].vertexBuffer), &(vertexStream[0].offset)):
            RWRETURN(False)
    else:
        for n in range(0, numStreams):
            vertexStream = &(resEntryHeader.vertexStream[n])

            vbSize = (vertexStream.stride) * (resEntryHeader.totalNumVertex)

            if vertexStream.managed and (d3dCaps.DevCaps2 & D3DDEVCAPS2_STREAMOFFSET) != 0:
                if False == RwD3D9CreateVertexBuffer(vertexStream.stride, vbSize, &(vertexStream.vertexBuffer), &(vertexStream.offset)):
                    RWRETURN(False)
            else:
                if skin.platformData.useVertexShader == False and ((d3dCaps.DevCaps2 & D3DDEVCAPS2_STREAMOFFSET) != 0 or numStreams == 1):
                    vertexStream.dynamicLock = True
                else:
                    if False == RwD3D9DynamicVertexBufferCreate(vbSize, &(vertexStream.vertexBuffer)):
                        RWRETURN(False)

                vertexStream.managed = False

                vertexStream.offset = 0

    # Fix base index
    if numStreams > 1:
        if d3dCaps.DevCaps2 & D3DDEVCAPS2_STREAMOFFSET:
            resEntryHeader.useOffsets = True

        numMeshes = resEntryHeader.numMeshes
        instancedData = (resEntryHeader + 1)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            instancedData.baseIndex = instancedData.minVert

            instancedData += 1
        while numMeshes -= 1:
            pass  # TODO(snake): port the rest of this
        else:
            resEntryHeader.useOffsets = False

            numMeshes = resEntryHeader.numMeshes
            instancedData = (resEntryHeader + 1)

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                instancedData.baseIndex = instancedData.minVert +
                (resEntryHeader.vertexStream[0].offset / resEntryHeader.vertexStream[0].stride)

                instancedData += 1
            while numMeshes -= 1:
                pass  # TODO(snake): port the rest of this

        RWRETURN(True)
