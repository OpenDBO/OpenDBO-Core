# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/native.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/native.c` (823 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from D3D8pipe import *  # noqa: F403 (it is fine)
from D3D8VertexBufferManager import *  # noqa: F403 (it is fine)

from native import *  # noqa: F403 (it is fine)

#
# Local defines

#
# Local types

#
# Externed globals

#
# Local variables

Id = rwID_PCD3D8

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
        resEntryHeader: "RxD3D8ResEntryHeader" = None
        instancedData: "RxD3D8InstanceData" = None
        numMeshes: "RwInt32" = None
        size: "RwUInt32" = None

        RWASSERT(geometry.repEntry)

        # Calculate total size
        size = len(RwPlatformID) + len(RwInt32) + geometry.repEntry.size

        resEntryHeader = (geometry.repEntry + 1)

        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            size += instancedData.numIndices * len(RxVertexIndex)
            size += instancedData.numVertices * instancedData.stride

            instancedData += 1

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

        # Write native mesh info
        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            indexBuffer: "RxVertexIndex" = None
            vertexBuffer: "RwUInt8" = None

            # Write index information
            if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                rv: "void" = None

                rv = RwStreamWrite(stream, indexBuffer, instancedData.numIndices * len(RxVertexIndex))

                IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

                if not rv:
                    RWRETURN(None)

            # Write vertex information
            if D3D_OK == IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, instancedData.numVertices * instancedData.stride, vertexBuffer, D3DLOCK_NOSYSLOCK):
                rv: "void" = None

                rv = RwStreamWrite(stream, vertexBuffer, instancedData.numVertices * instancedData.stride)

                IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

                if not rv:
                    RWRETURN(None)

            instancedData += 1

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
    size: "RwUInt32" = None
    headerSize: "RwUInt32" = None
    id: "RwPlatformID" = None
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    error: "RwBool" = None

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
    if rwID_PCD3D8 != id:
        RWASSERT(rwID_PCD3D8 == id)

        RWRETURN(None)

    # Read the header size
    if RwStreamRead(stream, (void *) headerSize, len(RwInt32)) != len(RwInt32):
        RWRETURN(None)

    # Remove header size from size
    size -= len(RwInt32)

    geometry.repEntry = RwMalloc(len(RwResEntry) + headerSize, rwID_WORLDPIPEMODULE | rwMEMHINTDUR_EVENT)
    RWASSERT(None != geometry.repEntry)

    # We have an entry
    geometry.repEntry.link.next = None
    geometry.repEntry.link.prev = None
    geometry.repEntry.owner = geometry
    geometry.repEntry.size = headerSize
    geometry.repEntry.ownerRef = geometry.repEntry
    geometry.repEntry.destroyNotify = _rwD3D8ResourceEntryInstanceDataDestroy

    # Read some native data
    if RwStreamRead(stream, (geometry.repEntry + 1), headerSize) != headerSize:
        RWRETURN(None)

    # Remove header from size
    size -= headerSize

    # Fix wrong pointers
    resEntryHeader = (geometry.repEntry + 1)

    instancedData = (resEntryHeader + 1)
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        instancedData.indexBuffer = None
        instancedData.vertexBuffer = None

        instancedData += 1

    # Load index and vertex data
    error = False

    instancedData = (resEntryHeader + 1)
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1 and not error:
        bytesRead: "RwUInt32" = None

        error = True

        # read index data
        if RwD3D8IndexBufferCreate(instancedData.numIndices, &(instancedData.indexBuffer)):
            ibSize: "RwUInt32" = None
            indexBuffer: "RxVertexIndex" = None

            ibSize = instancedData.numIndices * len(RxVertexIndex)

            if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                bytesRead = RwStreamRead(stream, indexBuffer, ibSize)

                IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

                if bytesRead == ibSize:
                    size -= bytesRead

                    error = False

        # read vertex data
        if not error:
            vbSize: "RwUInt32" = None
            vertexBuffer: "RwUInt8" = None

            error = True

            vbSize = instancedData.numVertices * instancedData.stride

            if geometry.numMorphTargets > 1:
                instancedData.managed = False

                if RwD3D8DynamicVertexBufferCreate(instancedData.vertexShader, vbSize, &(instancedData.vertexBuffer)):
                    error = False
            else:
                instancedData.managed = True

                if _rxD3D8VertexBufferManagerCreate(instancedData.vertexShader, vbSize, instancedData.vertexBuffer, instancedData.baseIndex):
                    error = False

            if not error:
                error = True

                if instancedData.managed:
                    IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, vbSize, vertexBuffer, D3DLOCK_NOSYSLOCK)
                else:
                    IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, vbSize, vertexBuffer, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)

                bytesRead = RwStreamRead(stream, vertexBuffer, vbSize)

                IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

                if bytesRead == vbSize:
                    size -= bytesRead

                    error = False

        instancedData += 1

    if error:
        _rwD3D8ResourceEntryInstanceDataDestroy(geometry.repEntry)

        RWRETURN(None)

    # Patch the material pointers back
    instancedData = (resEntryHeader + 1)
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        instancedData.material =
        _rpMaterialListGetMaterial(geometry.matList, (instancedData.material))
        instancedData += 1

    RWRETURN(geometry)

RwInt32
_rpGeometryNativeSize(const RpGeometry *geometry)
    size = 0

    RWFUNCTION(RWSTRING("_rpGeometryNativeSize"))
    RWASSERT(geometry)

    # Calculate the native data size
    if rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry):
        resEntryHeader: "RxD3D8ResEntryHeader" = None
        instancedData: "RxD3D8InstanceData" = None
        numMeshes: "RwInt32" = None

        # Chunk header + resource entry size
        RWASSERT(geometry.repEntry)

        RWASSERT(geometry.repEntry)

        # Calculate total size
        size = len(RwPlatformID) + rwCHUNKHEADERSIZE + len(RwInt32) + geometry.repEntry.size

        resEntryHeader = (geometry.repEntry + 1)

        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            size += instancedData.numIndices * len(RxVertexIndex)
            size += instancedData.numVertices * instancedData.stride

            instancedData += 1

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
        resEntryHeader: "RxD3D8ResEntryHeader" = None
        instancedData: "RxD3D8InstanceData" = None
        numMeshes: "RwInt32" = None
        size: "RwUInt32" = None

        RWASSERT(sector.repEntry)

        # Calculate total size
        size = len(RwPlatformID) + len(RwInt32) + sector.repEntry.size

        resEntryHeader = (sector.repEntry + 1)

        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            size += instancedData.numIndices * len(RxVertexIndex)
            size += instancedData.numVertices * instancedData.stride

            instancedData += 1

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

        # Write native mesh info
        instancedData = (resEntryHeader + 1)
        numMeshes = resEntryHeader.numMeshes

        while numMeshes -= 1:
            indexBuffer: "RxVertexIndex" = None
            vertexBuffer: "RwUInt8" = None

            # Write index information
            if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                rv: "void" = None

                rv = RwStreamWrite(stream, indexBuffer, instancedData.numIndices * len(RxVertexIndex))

                IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

                if not rv:
                    RWRETURN(None)

            # Write vertex information
            if D3D_OK == IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, instancedData.numVertices * instancedData.stride, vertexBuffer, D3DLOCK_NOSYSLOCK):
                rv: "void" = None

                rv = RwStreamWrite(stream, vertexBuffer, instancedData.numVertices * instancedData.stride)

                IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

                if not rv:
                    RWRETURN(None)

            instancedData += 1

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
    size: "RwUInt32" = None
    headerSize: "RwUInt32" = None
    id: "RwPlatformID" = None
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    error: "RwBool" = None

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
    if rwID_PCD3D8 != id:
        RWASSERT(rwID_PCD3D8 == id)

        RWRETURN(None)

    # Read the header size
    if RwStreamRead(stream, (void *) headerSize, len(RwInt32)) != len(RwInt32):
        RWRETURN(None)

    # Remove header size from size
    size -= len(RwInt32)

    sector.repEntry = RwMalloc(len(RwResEntry) + headerSize, rwID_WORLDPIPEMODULE | rwMEMHINTDUR_EVENT)
    RWASSERT(None != sector.repEntry)

    # We have an entry
    sector.repEntry.link.next = None
    sector.repEntry.link.prev = None
    sector.repEntry.owner = sector
    sector.repEntry.size = headerSize
    sector.repEntry.ownerRef = sector.repEntry
    sector.repEntry.destroyNotify = _rwD3D8ResourceEntryInstanceDataDestroy

    # Read some native data
    if RwStreamRead(stream, (sector.repEntry + 1), headerSize) != headerSize:
        RWRETURN(None)

    # Remove header from size
    size -= headerSize

    # Fix wrong pointers
    resEntryHeader = (sector.repEntry + 1)

    instancedData = (resEntryHeader + 1)
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        instancedData.indexBuffer = None
        instancedData.vertexBuffer = None

        instancedData += 1

    # Load index and vertex data
    error = False

    instancedData = (resEntryHeader + 1)
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1 and not error:
        bytesRead: "RwUInt32" = None

        error = True

        # read index data
        if RwD3D8IndexBufferCreate(instancedData.numIndices, &(instancedData.indexBuffer)):
            ibSize: "RwUInt32" = None
            indexBuffer: "RxVertexIndex" = None

            ibSize = instancedData.numIndices * len(RxVertexIndex)

            if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                bytesRead = RwStreamRead(stream, indexBuffer, ibSize)

                IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

                if bytesRead == ibSize:
                    size -= bytesRead

                    error = False

        # read vertex data
        if not error:
            vbSize: "RwUInt32" = None
            vertexBuffer: "RwUInt8" = None

            error = True

            vbSize = instancedData.numVertices * instancedData.stride

            instancedData.managed = True

            if _rxD3D8VertexBufferManagerCreate(instancedData.vertexShader, vbSize, instancedData.vertexBuffer, instancedData.baseIndex):
                error = False

            if not error:
                error = True

                IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, vbSize, vertexBuffer, D3DLOCK_NOSYSLOCK)

                bytesRead = RwStreamRead(stream, vertexBuffer, vbSize)

                IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

                if bytesRead == vbSize:
                    size -= bytesRead

                    error = False

        instancedData += 1

    if error:
        _rwD3D8ResourceEntryInstanceDataDestroy(sector.repEntry)

        RWRETURN(None)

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

    if None != sector.repEntry:
        world: "RpWorld" = None

        world = RpWorldSectorGetWorld(sector)

        if rpWORLDNATIVE & RpWorldGetFlags(world):
            resEntryHeader: "RxD3D8ResEntryHeader" = None
            instancedData: "RxD3D8InstanceData" = None
            numMeshes: "RwInt32" = None

            # Calculate total size

            # Chunk header + resource entry size
            size = len(RwPlatformID) + rwCHUNKHEADERSIZE + len(RwInt32) + sector.repEntry.size

            resEntryHeader = (sector.repEntry + 1)

            instancedData = (resEntryHeader + 1)
            numMeshes = resEntryHeader.numMeshes

            while numMeshes -= 1:
                size += instancedData.numIndices * len(RxVertexIndex)
                size += instancedData.numVertices * instancedData.stride

                instancedData += 1

    RWRETURN(size)
