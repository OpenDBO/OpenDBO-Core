# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/native.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/native.c` (1082 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# module : native.c                                                        *
# *
# purpose: Write/Read native data                                          *
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from D3D9pipe import *  # noqa: F403 (it is fine)

from native import *  # noqa: F403 (it is fine)

_RwD3D9DeviceCaps: "D3DCAPS9" = None

#
# Local defines

#
# Local types

#
# Externed globals

#
# Local variables

Id = rwID_PCD3D9

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# GEOMETRY
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

RwStream *
_rpGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry)
    RWFUNCTION(RWSTRING("_rpGeometryNativeWrite"))
    RWASSERT(stream)
    RWASSERT(geometry)

    if rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry):
        resEntryHeader: "RxD3D9ResEntryHeader" = None
        declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
        numElements: "RwUInt32" = None
        instancedData: "RxD3D9InstanceData" = None
        numMeshes: "RwInt32" = None
        RwUInt32 size, n

        RWASSERT(geometry.repEntry)

        # Calculate total size
        size = len(RwPlatformID) + len(RwInt32) + geometry.repEntry.size

        resEntryHeader = (geometry.repEntry + 1)

        IDirect3DVertexDeclaration9_GetDeclaration(resEntryHeader.vertexDeclaration, declaration, numElements)

        RWASSERT(numElements < 20)
        size += len(RwUInt32)
        size += numElements * len(D3DVERTEXELEMENT9)

        if resEntryHeader.indexBuffer != None:
            size += (resEntryHeader.totalNumIndex) * len(RxVertexIndex)

        for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
            size += len(RxD3D9VertexStream)
            if resEntryHeader.vertexStream[n].vertexBuffer != None:
                size += (resEntryHeader.totalNumVertex) * (resEntryHeader.vertexStream[n].stride)

        # Convert the material pointers to index for serialization
        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            instancedData.material = (RpMaterial *)
            _rpMaterialListFindMaterialIndex(geometry.matList, instancedData.material)
            instancedData += 1

        # Write a chunk header so we get a VERSION NUMBER
        if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, size):
            RWRETURN(None)

        # Write a platform unique identifier
        if not RwStreamWrite(stream, (const void *) Id, len(RwPlatformID)):
            RWRETURN(None)

        # Write header size
        if not RwStreamWrite(stream, (void *) &(geometry.repEntry.size), len(RwInt32)):
            RWRETURN(None)

        # Write header
        if not RwStreamWrite(stream, (geometry.repEntry + 1), geometry.repEntry.size):
            RWRETURN(None)

        # Write vertex declaration
        if not RwStreamWrite(stream, (void *) numElements, len(RwUInt32)):
            RWRETURN(None)

        if not RwStreamWrite(stream, declaration, numElements * len(D3DVERTEXELEMENT9)):
            RWRETURN(None)

        # write index data
        if resEntryHeader.indexBuffer != None:
            indexBuffer = None
            rv = None

            IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)

            # Write index information
            if indexBuffer != None:
                rv = RwStreamWrite(stream, indexBuffer, (resEntryHeader.totalNumIndex) * len(RxVertexIndex))

                IDirect3DIndexBuffer9_Unlock(resEntryHeader.indexBuffer)

            if rv == None:
                RWRETURN(None)

        # Write vertex information
        for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
            vertexStream: "RxD3D9VertexStream" = None
            vertexBuffer: "RwUInt8" = None
            rv: "void" = None

            vertexStream = &(resEntryHeader.vertexStream[n])

            rv = RwStreamWrite(stream, vertexStream, len(RxD3D9VertexStream))
            if not rv:
                RWRETURN(None)

            if vertexStream.vertexBuffer != None:
                if D3D_OK == IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, (resEntryHeader.totalNumVertex) * (vertexStream.stride), vertexBuffer, D3DLOCK_NOSYSLOCK):
                    rv = RwStreamWrite(stream, vertexBuffer, (resEntryHeader.totalNumVertex) * (vertexStream.stride))

                    IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

                    if not rv:
                        RWRETURN(None)
                else:
                    RWRETURN(None)

        # Patch the material pointers back
        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            instancedData.material =
            _rpMaterialListGetMaterial(geometry.matList, (instancedData.material))
            instancedData += 1

    RWRETURN(stream)

RpGeometry *
_rpGeometryNativeRead(RwStream *stream __RWUNUSEDRELEASE__, RpGeometry *geometry)
    version: "RwUInt32" = None
    RwUInt32 size, n
    headerSize: "RwUInt32" = None
    id: "RwPlatformID" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
    numElements: "RwUInt32" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    error: "RwBool" = None
    numStreams: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpGeometryNativeRead"))
    RWASSERT(stream)
    RWASSERT(geometry)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    # Read the platform unique identifier
    if RwStreamRead(stream, (void *) id, len(RwPlatformID)) != len(RwPlatformID):
        RWRETURN(None)

    # Remove ID from size
    size -= len(RwPlatformID)

    # Check this data is funky for this platfrom
    if rwID_PCD3D9 != id:
        RWASSERT(rwID_PCD3D9 == id)

        RWRETURN(None)

    # Read the header size
    if RwStreamRead(stream, (void *) headerSize, len(RwInt32)) != len(RwInt32):
        RWRETURN(None)

    # Remove header size from size
    size -= len(RwInt32)

    geometry.repEntry = RwMalloc(len(RwResEntry) + headerSize, rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)
    RWASSERT(None != geometry.repEntry)

    # We have an entry
    geometry.repEntry.link.next = None
    geometry.repEntry.link.prev = None
    geometry.repEntry.owner = geometry
    geometry.repEntry.size = headerSize
    geometry.repEntry.ownerRef = geometry.repEntry
    geometry.repEntry.destroyNotify = _rwD3D9ResourceEntryInstanceDataDestroy

    # Read some native data
    if RwStreamRead(stream, (geometry.repEntry + 1), headerSize) != headerSize:
        RWRETURN(None)

    # Remove header from size
    size -= headerSize

    # Fix wrong pointers
    resEntryHeader = (geometry.repEntry + 1)

    resEntryHeader.indexBuffer = None

    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        resEntryHeader.vertexStream[n].vertexBuffer = None

    resEntryHeader.vertexDeclaration = None

    # Read vertex declaration
    if RwStreamRead(stream, (void *) numElements, len(RwUInt32)) != len(RwUInt32):
        RWRETURN(None)
    else:
        size -= len(RwUInt32)

    if RwStreamRead(stream, declaration, numElements * len(D3DVERTEXELEMENT9)) != (numElements * len(D3DVERTEXELEMENT9)):
        RWRETURN(None)
    else:
        size -= numElements * len(D3DVERTEXELEMENT9)

    RwD3D9CreateVertexDeclaration(declaration, &(resEntryHeader.vertexDeclaration))

    # Create index buffer
    if resEntryHeader.totalNumIndex:
        if RwD3D9IndexBufferCreate(resEntryHeader.totalNumIndex, &(resEntryHeader.indexBuffer)) == False:
            _rwD3D9ResourceEntryInstanceDataDestroy(geometry.repEntry)

            RWRETURN(None)

    if resEntryHeader.indexBuffer != None:
        indexBuffer = None
        bytesRead = 0
        ibSize: "RwUInt32" = None

        IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)

        # read index data
        ibSize = (resEntryHeader.totalNumIndex) * len(RxVertexIndex)

        if indexBuffer != None:
            bytesRead = RwStreamRead(stream, indexBuffer, ibSize)

            IDirect3DIndexBuffer9_Unlock(resEntryHeader.indexBuffer)

        if bytesRead == ibSize:
            size -= bytesRead
        else:
            _rwD3D9ResourceEntryInstanceDataDestroy(geometry.repEntry)

            RWRETURN(None)

    # read vertex data
    error = True
    numStreams = 0

    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        vertexStream: "RxD3D9VertexStream" = None
        vbSize: "RwUInt32" = None
        vertexBuffer: "RwUInt8" = None
        bytesRead: "RwUInt32" = None

        vertexStream = &(resEntryHeader.vertexStream[n])

        bytesRead = RwStreamRead(stream, vertexStream, len(RxD3D9VertexStream))

        if bytesRead != len(RxD3D9VertexStream):
            error = True
            break
        else:
            size -= bytesRead

        if vertexStream.vertexBuffer != None:
            numStreams += 1

            vbSize = (resEntryHeader.totalNumVertex) * (vertexStream.stride)

            if geometry.numMorphTargets > 1:
                vertexStream.managed = False

                if RwD3D9DynamicVertexBufferCreate(vbSize, &(vertexStream.vertexBuffer)):
                    error = False
            else:
                vertexStream.managed = True

                if RwD3D9CreateVertexBuffer(vertexStream.stride, vbSize, vertexStream.vertexBuffer, vertexStream.offset):
                    error = False

            if not error:
                error = True

                if vertexStream.managed:
                    IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, vertexBuffer, D3DLOCK_NOSYSLOCK)
                else:
                    IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, vertexBuffer, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)

                bytesRead = RwStreamRead(stream, vertexBuffer, vbSize)

                IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

                if bytesRead == vbSize:
                    size -= bytesRead

                    error = False

    if error:
        _rwD3D9ResourceEntryInstanceDataDestroy(geometry.repEntry)

        RWRETURN(None)

    # Fix base index
    if numStreams > 1:
        if _RwD3D9DeviceCaps.DevCaps2 & D3DDEVCAPS2_STREAMOFFSET:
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

        # Patch the material pointers back
        instancedData = (resEntryHeader + 1)
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        instancedData.material =
        _rpMaterialListGetMaterial(geometry.matList, (instancedData.material))
        instancedData += 1

    RWASSERT(size == 0)

    RWRETURN(geometry)

RwInt32
_rpGeometryNativeSize(const RpGeometry *geometry)
    size = 0

    RWFUNCTION(RWSTRING("_rpGeometryNativeSize"))
    RWASSERT(geometry)

    # Calculate the native data size
    if rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry):
        resEntryHeader: "RxD3D9ResEntryHeader" = None
        declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
        RwUInt32 numElements, n

        # Chunk header + resource entry size
        RWASSERT(geometry.repEntry)

        RWASSERT(geometry.repEntry)

        # Calculate total size
        size = len(RwPlatformID) + rwCHUNKHEADERSIZE + len(RwInt32) + geometry.repEntry.size

        resEntryHeader = (geometry.repEntry + 1)

        IDirect3DVertexDeclaration9_GetDeclaration(resEntryHeader.vertexDeclaration, declaration, numElements)

        RWASSERT(numElements < 20)
        size += len(RwUInt32)
        size += numElements * len(D3DVERTEXELEMENT9)

        size += resEntryHeader.totalNumIndex * len(RxVertexIndex)

        for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
            size += len(RxD3D9VertexStream)
            if resEntryHeader.vertexStream[n].vertexBuffer != None:
                size += (resEntryHeader.totalNumVertex) * (resEntryHeader.vertexStream[n].stride)

    RWRETURN(size)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# WORLD SECTOR
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

RwStream *
_rpWorldSectorNativeWrite(RwStream *stream, const RpWorldSector *sector)
    world: "RpWorld" = None

    RWFUNCTION(RWSTRING("_rpWorldSectorNativeWrite"))
    RWASSERT(None != stream)
    RWASSERT(None != sector)

    world = RpWorldSectorGetWorld(sector)

    # Write some native data
    if rpWORLDNATIVE & RpWorldGetFlags(world):
        resEntryHeader: "RxD3D9ResEntryHeader" = None
        declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
        numElements: "RwUInt32" = None
        instancedData: "RxD3D9InstanceData" = None
        numMeshes: "RwInt32" = None
        RwUInt32 size, n

        RWASSERT(sector.repEntry)

        # Calculate total size
        size = len(RwPlatformID) + len(RwInt32) + sector.repEntry.size

        resEntryHeader = (sector.repEntry + 1)

        IDirect3DVertexDeclaration9_GetDeclaration(resEntryHeader.vertexDeclaration, declaration, numElements)

        RWASSERT(numElements < 20)
        size += len(RwUInt32)
        size += numElements * len(D3DVERTEXELEMENT9)

        if resEntryHeader.indexBuffer != None:
            size += (resEntryHeader.totalNumIndex) * len(RxVertexIndex)

        for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
            size += len(RxD3D9VertexStream)
            if resEntryHeader.vertexStream[n].vertexBuffer != None:
                size += (resEntryHeader.totalNumVertex) * (resEntryHeader.vertexStream[n].stride)

        # Convert the material pointers to index for serialization
        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            instancedData.material = (RpMaterial *)
            _rpMaterialListFindMaterialIndex(world.matList, instancedData.material)
            instancedData += 1

        # Write a chunk header so we get a VERSION NUMBER
        if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, size):
            RWRETURN(None)

        # Write a platform unique identifier
        if not RwStreamWrite(stream, (const void *) Id, len(RwPlatformID)):
            RWRETURN(None)

        # Write header size
        if not RwStreamWrite(stream, (void *) &(sector.repEntry.size), len(RwInt32)):
            RWRETURN(None)

        # Write header
        if not RwStreamWrite(stream, (sector.repEntry + 1), sector.repEntry.size):
            RWRETURN(None)

        # Write vertex declaration
        if not RwStreamWrite(stream, (void *) numElements, len(RwUInt32)):
            RWRETURN(None)

        if not RwStreamWrite(stream, declaration, numElements * len(D3DVERTEXELEMENT9)):
            RWRETURN(None)

        # write index buffer
        if resEntryHeader.indexBuffer != None:
            indexBuffer = None
            rv = None

            IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)


            if indexBuffer != None:
                rv = RwStreamWrite(stream, indexBuffer, (resEntryHeader.totalNumIndex) * len(RxVertexIndex))

            IDirect3DIndexBuffer9_Unlock(resEntryHeader.indexBuffer)

            if rv == None:
                RWRETURN(None)

        # Write vertex information
        for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
            vertexStream: "RxD3D9VertexStream" = None
            vertexBuffer: "RwUInt8" = None
            rv: "void" = None

            vertexStream = &(resEntryHeader.vertexStream[n])

            rv = RwStreamWrite(stream, vertexStream, len(RxD3D9VertexStream))
            if not rv:
                RWRETURN(None)

            if vertexStream.vertexBuffer != None:
                if D3D_OK == IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, (resEntryHeader.totalNumVertex) * (vertexStream.stride), vertexBuffer, D3DLOCK_NOSYSLOCK):
                    rv = RwStreamWrite(stream, vertexBuffer, (resEntryHeader.totalNumVertex) * (vertexStream.stride))

                    IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

                    if not rv:
                        RWRETURN(None)

        # Patch the material pointers back
        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            instancedData.material =
            _rpMaterialListGetMaterial(world.matList, (instancedData.material))
            instancedData += 1

    RWRETURN(stream)

RpWorldSector *
_rpWorldSectorNativeRead(RwStream *stream, RpWorldSector *sector)
    world: "RpWorld" = None
    version: "RwUInt32" = None
    RwUInt32 size, n
    headerSize: "RwUInt32" = None
    id: "RwPlatformID" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
    numElements: "RwUInt32" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    error: "RwBool" = None
    numStreams: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpWorldSectorNativeRead"))
    RWASSERT(stream)
    RWASSERT(sector)

    world = RpWorldSectorGetWorld(sector)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    # Read the platform unique identifier
    if RwStreamRead(stream, (void *) id, len(RwPlatformID)) != len(RwPlatformID):
        RWRETURN(None)

    # Remove ID from size
    size -= len(RwPlatformID)

    # Check this data is funky for this platfrom
    if rwID_PCD3D9 != id:
        RWASSERT(rwID_PCD3D9 == id)

        RWRETURN(None)

    # Read the header size
    if RwStreamRead(stream, (void *) headerSize, len(RwInt32)) != len(RwInt32):
        RWRETURN(None)

    # Remove header size from size
    size -= len(RwInt32)

    sector.repEntry = RwMalloc(len(RwResEntry) + headerSize, rwMEMHINTDUR_EVENT | rwID_WORLDPIPEMODULE)
    RWASSERT(None != sector.repEntry)

    # We have an entry
    sector.repEntry.link.next = None
    sector.repEntry.link.prev = None
    sector.repEntry.owner = sector
    sector.repEntry.size = headerSize
    sector.repEntry.ownerRef = sector.repEntry
    sector.repEntry.destroyNotify = _rwD3D9ResourceEntryInstanceDataDestroy

    # Read some native data
    if RwStreamRead(stream, (sector.repEntry + 1), headerSize) != headerSize:
        RWRETURN(None)

    # Remove header from size
    size -= headerSize

    # Fix wrong pointers
    resEntryHeader = (sector.repEntry + 1)

    resEntryHeader.indexBuffer = None

    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        resEntryHeader.vertexStream[n].vertexBuffer = None

    resEntryHeader.vertexDeclaration = None

    # Read vertex declaration
    if RwStreamRead(stream, (void *) numElements, len(RwUInt32)) != len(RwUInt32):
        RWRETURN(None)
    else:
        size -= len(RwUInt32)

    if RwStreamRead(stream, declaration, numElements * len(D3DVERTEXELEMENT9)) != (numElements * len(D3DVERTEXELEMENT9)):
        RWRETURN(None)
    else:
        size -= numElements * len(D3DVERTEXELEMENT9)

    RwD3D9CreateVertexDeclaration(declaration, &(resEntryHeader.vertexDeclaration))

    # Create index buffer
    if resEntryHeader.totalNumIndex:
        if RwD3D9IndexBufferCreate(resEntryHeader.totalNumIndex, &(resEntryHeader.indexBuffer)) == False:
            _rwD3D9ResourceEntryInstanceDataDestroy(sector.repEntry)

            RWRETURN(None)

    if resEntryHeader.indexBuffer != None:
        indexBuffer = None
        bytesRead = 0
        ibSize: "RwUInt32" = None

        IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)

        ibSize = (resEntryHeader.totalNumIndex) * len(RxVertexIndex)

        if indexBuffer != None:
            bytesRead = RwStreamRead(stream, indexBuffer, ibSize)

            IDirect3DIndexBuffer9_Unlock(resEntryHeader.indexBuffer)

        if bytesRead == ibSize:
            size -= bytesRead
        else:
            _rwD3D9ResourceEntryInstanceDataDestroy(sector.repEntry)

            RWRETURN(None)

    # read vertex data
    error = True
    numStreams = 0

    for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
        vertexStream: "RxD3D9VertexStream" = None
        bytesRead: "RwUInt32" = None
        vbSize: "RwUInt32" = None
        vertexBuffer: "RwUInt8" = None

        vertexStream = &(resEntryHeader.vertexStream[n])

        bytesRead = RwStreamRead(stream, vertexStream, len(RxD3D9VertexStream))

        if bytesRead != len(RxD3D9VertexStream):
            error = True
            break

        if vertexStream.vertexBuffer != None:
            numStreams += 1

            vbSize = (resEntryHeader.totalNumVertex) * (vertexStream.stride)

            vertexStream.managed = True

            if RwD3D9CreateVertexBuffer(vertexStream.stride, vbSize, vertexStream.vertexBuffer, vertexStream.offset):
                error = False

            if not error:
                error = True

                IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, vertexBuffer, D3DLOCK_NOSYSLOCK)

                bytesRead = RwStreamRead(stream, vertexBuffer, vbSize)

                IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

                if bytesRead == vbSize:
                    size -= bytesRead

                    error = False

    if error:
        _rwD3D9ResourceEntryInstanceDataDestroy(sector.repEntry)

        RWRETURN(None)

    # Fix base index
    if numStreams > 1:
        if _RwD3D9DeviceCaps.DevCaps2 & D3DDEVCAPS2_STREAMOFFSET:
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

        # Patch the material pointers back
        instancedData = (resEntryHeader + 1)
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        instancedData.material =
        _rpMaterialListGetMaterial(world.matList, (instancedData.material))
        instancedData += 1

    RWRETURN(sector)

RwInt32
_rpWorldSectorNativeSize(const RpWorldSector *sector)
    size = 0

    RWFUNCTION(RWSTRING("_rpWorldSectorNativeSize"))
    RWASSERT(None != sector)

    #
    # Calculate the native data size
    if None != sector.repEntry:
        world: "RpWorld" = None

        world = RpWorldSectorGetWorld(sector)

        if rpWORLDNATIVE & RpWorldGetFlags(world):
            resEntryHeader: "RxD3D9ResEntryHeader" = None
            declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
            RwUInt32 numElements, n

            # Calculate total size

            # Chunk header + resource entry size
            size = len(RwPlatformID) + rwCHUNKHEADERSIZE + len(RwInt32) + sector.repEntry.size

            resEntryHeader = (sector.repEntry + 1)

            IDirect3DVertexDeclaration9_GetDeclaration(resEntryHeader.vertexDeclaration, declaration, numElements)

            RWASSERT(numElements < 20)
            size += len(RwUInt32)
            size += numElements * len(D3DVERTEXELEMENT9)

            size += resEntryHeader.totalNumIndex * len(RxVertexIndex)

            for n in range(0, RWD3D9_MAX_VERTEX_STREAMS):
                size += len(RxD3D9VertexStream)
                if resEntryHeader.vertexStream[n].vertexBuffer != None:
                    size += (resEntryHeader.totalNumVertex) * (resEntryHeader.vertexStream[n].stride)

    RWRETURN(size)
