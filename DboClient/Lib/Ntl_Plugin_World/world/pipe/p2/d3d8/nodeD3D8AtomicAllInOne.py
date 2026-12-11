# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/nodeD3D8AtomicAllInOne.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/nodeD3D8AtomicAllInOne.c` (1523 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D8AtomicAllInOne.c                                        *
# *
# purpose:                                                                 *
# *

#
# includes

import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from rpcriter import *  # noqa: F403 (it is fine)

from D3D8pipe import *  # noqa: F403 (it is fine)
from D3D8lights import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)

from D3D8VertexBufferManager import *  # noqa: F403 (it is fine)

from nodeD3D8AtomicAllInOne import *  # noqa: F403 (it is fine)

#
# Global variables

#
# Local defines

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D8AtomicDefaultLightingCallback
#
# Purpose:   Enable lights.  If any lights are present they will be set and
# lighting will be enabled.
#
# On entry:  atomic - Pointer to the atomic to apply lighting to.
# .
# On exit :
void
_rwD3D8AtomicDefaultLightingCallback(void *object)
    atomic: "RpAtomic" = None
    flags: "RpGeometryFlag" = None

    RWFUNCTION(RWSTRING("_rwD3D8AtomicDefaultLightingCallback"))

    atomic = object
    flags = (RpGeometryFlag)
    RpGeometryGetFlags(RpAtomicGetGeometry(atomic))

    if (flags & rxGEOMETRY_LIGHT) and (None != RWSRCGLOBAL(curWorld)):
        world: "RpWorld" = None
        RwLLLink *cur, *end
        lighting = False

        #
        # Global lights, (Directional & Ambient)
        AmbientSaturated.red = 0.
        AmbientSaturated.green = 0.
        AmbientSaturated.blue = 0.
        AmbientSaturated.alpha = 1.

        world = RWSRCGLOBAL(curWorld)

        cur = rwLinkListGetFirstLLLink(world.directionalLightList)
        end = rwLinkListGetTerminator(world.directionalLightList)
        while cur != end:
            light: "RpLight" = None

            light = rwLLLinkGetData(cur, RpLight, inWorld)

            # NB light may actually be a dummyTie from a enclosing ForAll
            if light and (rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS)):
                if RpLightGetType(light) == rpLIGHTDIRECTIONAL:
                    if flags & rxGEOMETRY_NORMALS:
                        _rwD3D8LightDirectionalEnable(light)

                        lighting = True
                else:
                    color: "RwRGBAReal" = None

                    color = RpLightGetColor(light)

                    # Accumulate ambient light color
                    AmbientSaturated.red += color.red
                    AmbientSaturated.green += color.green
                    AmbientSaturated.blue += color.blue

                    lighting = True

            # Next
            cur = rwLLLinkGetNext(cur)

        # Set the global ambient color to white if have lights
        if lighting:
            RwD3D8SetRenderState(D3DRS_AMBIENT, 0xffffffff)
        else:
            RwD3D8SetRenderState(D3DRS_AMBIENT, 0)

        #
        # Local Lights, (Point, Soft & Soft spot)
        if flags & rxGEOMETRY_NORMALS:
            # Increase the marker !
            RWSRCGLOBAL(lightFrame)++

            # For all sectors that this atomic lies in, apply all lights within
            cur = rwLinkListGetFirstLLLink(atomic.llWorldSectorsInAtomic)
            end = rwLinkListGetTerminator(atomic.llWorldSectorsInAtomic)
            while cur != end:
                tpTie = rwLLLinkGetData(cur, RpTie, lWorldSectorInAtomic)
                RwLLLink *curLight, *endLight

                # Lights in the sector
                curLight = rwLinkListGetFirstLLLink(tpTie.worldSector.lightsInWorldSector)
                endLight = rwLinkListGetTerminator(tpTie.worldSector.lightsInWorldSector)

                while curLight != endLight:
                    lightTie: "RpLightTie" = None

                    lightTie = rwLLLinkGetData(curLight, RpLightTie, lightInWorldSector)

                    # NB lightTie may actually be a dummyTie from a enclosing ForAll

                    # Check to see if the light has already been applied and is set to
                    # light atomics
                    if lightTie.light and (lightTie.light.lightFrame != RWSRCGLOBAL(lightFrame)) and (rwObjectTestFlags(lightTie.light, rpLIGHTLIGHTATOMICS)):
                        matrixLight: "RwMatrix" = None
                        pos: "RwV3d" = None
                        sphere: "RwSphere" = None
                        distanceVector: "RwV3d" = None
                        distanceSquare: "RwReal" = None
                        distanceCollision: "RwReal" = None

                        # don't light this atomic with the same light again!
                        lightTie.light.lightFrame = RWSRCGLOBAL(lightFrame)

                        # Does the light intersect the atomics bounding sphere
                        matrixLight = RwFrameGetLTM(RpLightGetFrame(lightTie.light))

                        pos = &(matrixLight.pos)

                        sphere = RpAtomicGetWorldBoundingSphere(atomic)

                        RwV3dSub(distanceVector, &(sphere.center), pos)

                        distanceSquare = RwV3dDotProduct(distanceVector, distanceVector)

                        distanceCollision = (sphere.radius + RpLightGetRadius(lightTie.light))

                        if distanceSquare < (distanceCollision * distanceCollision):
                            lighting |= _rwD3D8LightLocalEnable(lightTie.light)

                    # Next
                    curLight = rwLLLinkGetNext(curLight)

                # Next one
                cur = rwLLLinkGetNext(cur)

        # Disable all unwanted lights and activate lighting if needed
        _rwD3D8LightsEnable(lighting, rpATOMIC)
    else:
        # Disable all lights
        _rwD3D8LightsEnable(False, rpATOMIC)

    RWRETURNVOID()

#
# D3D8InstanceDataMorphUpdate
#
# Purpose:   Modifies a vertex buffer to accomidate morph target animation.
# & Update data that has been changed since last lock
#
# On entry:  repEntry    - Pointer to a resource entry
# meshHeader  - Pointer to a mesh header
# geometry    - Pointer to the geometery to update morphs animation
# interp      - Pointer to the interpolator to use.
#
# On exit :  TRUE on success else FALSE.
void: "static" = None
def D3D8InstanceDataMorphUpdate(repEntry, meshHeader, geometry, interp):
    numMeshes: "RwUInt32" = None
    instancedData: "RxD3D8InstanceData" = None
    mesh: "RpMesh" = None
    RwInt32 startMT, endMT
    scale: "RwReal" = None
    flags: "RpGeometryFlag" = None
    numTextureCoords: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8InstanceDataMorphUpdate"))

    startMT = interp.startMorphTarget
    endMT = interp.endMorphTarget

    if (startMT >= geometry.numMorphTargets) or (endMT >= geometry.numMorphTargets):
        # Clamp to in range
        startMT = endMT = 0

    scale = interp.recipTime * interp.position

    flags = (RpGeometryFlag)
    RpGeometryGetFlags(geometry)

    numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)

    # Get the first RxD3D8InstanceData pointer
    instancedData = (((repEntry + 1)) + 2)

    mesh = (meshHeader + 1)
    numMeshes = meshHeader.numMeshes
    while numMeshes -= 1:
        numVertices: "RwUInt32" = None
        vbSize: "RwUInt32" = None
        stride: "RwInt32" = None
        vertexData: "RwUInt8" = None
        data: "RwUInt8" = None
        updateEverything: "RwBool" = None

        stride = instancedData.stride
        vbSize = stride * instancedData.numVertices

        if instancedData.managed:
            updateEverything = False

            IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, vbSize, vertexData, D3DLOCK_NOSYSLOCK)
        else:
            updateEverything = True

            IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, vbSize, vertexData, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)

        # Set the positions
        data = vertexData

        if startMT == endMT or scale == 0.:
            morphTarget: "RpMorphTarget" = None
            vertex: "RwV3d" = None

            morphTarget = geometry.morphTarget[startMT]

            vertex = morphTarget.verts[instancedData.minVert]
            numVertices = instancedData.numVertices

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                normal: "RwV3d" = None

                normal = morphTarget.normals[instancedData.minVert]
                while numVertices -= 1:
                    *(data) = *vertex
                    *((data) + 1) = *normal
                    data += stride
                    vertex += 1
                    normal += 1
            else:
                while numVertices -= 1:
                    *(data) = *vertex
                    data += stride
                    vertex += 1
        else:
            vertex1: "RwV3d" = None
            vertex2: "RwV3d" = None
            vertex: "RwV3d" = None
            normal: "RwV3d" = None

            vertex1 = geometry.morphTarget[startMT].verts[instancedData.minVert]
            vertex2 = geometry.morphTarget[endMT].verts[instancedData.minVert]

            numVertices = instancedData.numVertices

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                normal1: "RwV3d" = None
                normal2: "RwV3d" = None

                normal1 = geometry.morphTarget[startMT].normals[instancedData.minVert]
                normal2 = geometry.morphTarget[endMT].normals[instancedData.minVert]

                while numVertices -= 1:
                    vertex = (data)
                    normal = (data) + 1

                    vertex.x = vertex1.x + (vertex2.x - vertex1.x) * scale
                    vertex.y = vertex1.y + (vertex2.y - vertex1.y) * scale
                    vertex.z = vertex1.z + (vertex2.z - vertex1.z) * scale

                    normal.x = normal1.x + (normal2.x - normal1.x) * scale
                    normal.y = normal1.y + (normal2.y - normal1.y) * scale
                    normal.z = normal1.z + (normal2.z - normal1.z) * scale

                    data += stride

                    vertex1 += 1
                    vertex2 += 1
                    normal1 += 1
                    normal2 += 1
            else:
                while numVertices -= 1:
                    vertex = (data)

                    vertex.x = vertex1.x + (vertex2.x - vertex1.x) * scale
                    vertex.y = vertex1.y + (vertex2.y - vertex1.y) * scale
                    vertex.z = vertex1.z + (vertex2.z - vertex1.z) * scale

                    data += stride

                    vertex1 += 1
                    vertex2 += 1

        # update rest of the dirty information
        if (geometry.lockedSinceLastInst & rpGEOMETRYLOCKPRELIGHT) or (updateEverything and (flags & rxGEOMETRY_PRELIT)):
            offset: "RwInt32" = None
            color: "RwRGBA" = None
            matColor: "RwRGBA" = None
            vertexBuffer: "RwUInt8" = None
            alpha: "RwInt32" = None

            offset = len(RwV3d)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset += len(RwV3d)

            color = (((geometry.preLitLum[instancedData.minVert])))
            matColor = RpMaterialGetColor(instancedData.material)

            vertexBuffer = vertexData + offset
            numVertices = instancedData.numVertices

            alpha = 0xff

            if (rpGEOMETRYMODULATEMATERIALCOLOR & RpGeometryGetFlags(geometry)) and (*(matColor) != 0xffffffff):
                while numVertices -= 1:
                    *(vertexBuffer) =
                    (((color.alpha * (matColor.alpha + 1)) & 0xff00) << (24-8)) |
                    (((color.red * (matColor.red + 1)) & 0xff00) << (16-8)) |
                    (((color.green * (matColor.green + 1)) & 0xff00) << (8-8)) |
                    ((color.blue * (matColor.blue + 1)) >> 8)

                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    vertexBuffer += instancedData.stride
                    color += 1
            else:
                while numVertices -= 1:
                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    *(vertexBuffer) = ((color.alpha << 24) |
                    (color.red << 16) |
                    (color.green << 8) |
                    (color.blue))

                    vertexBuffer += instancedData.stride
                    color += 1

            instancedData.vertexAlpha = (alpha != 0xff)
        else:
            instancedData.vertexAlpha = False

        # Texture coordinates
        if numTextureCoords and ((geometry.lockedSinceLastInst & rpGEOMETRYLOCKTEXCOORDSALL) or updateEverything):
            offset: "RwUInt32" = None
            texCoord: "RwTexCoords" = None
            i: "RwUInt32" = None
            vertexBuffer: "RwUInt8" = None

            offset = len(RwV3d)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset += len(RwV3d)

            if rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry):
                offset += len(RwRGBA)

            for i in range(0, numTextureCoords):
                if (geometry.lockedSinceLastInst & (rpGEOMETRYLOCKTEXCOORDS1 << i)) or updateEverything:
                    texCoord = (((geometry.texCoords[i][instancedData.minVert])))

                    vertexBuffer = vertexData + offset
                    numVertices = instancedData.numVertices
                    while numVertices -= 1:
                        *(vertexBuffer) = *texCoord
                        vertexBuffer += instancedData.stride
                        texCoord += 1

                offset += len(RwTexCoords)

        # Unlock the vertex buffer
        IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

        # Move onto the next instancedData & mesh
        instancedData += 1
        mesh += 1

    RWRETURNVOID()

#
# D3D8AtomicDefaultInstanceCallback
#
# Purpose:   To write vertex data into a locked vertex buffer
#
# On entry:
#
# On exit :
RwBool: "static" = None
def D3D8AtomicDefaultInstanceCallback(object, instancedData, reinstance):
    indexBuffer = None
    pRemapTable = None
    n: "RwInt32" = None
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    flags: "RpGeometryFlag" = None
    numVertices: "RwInt32" = None
    numTextureCoords: "RwUInt32" = None
    vbSize: "RwUInt32" = None
    stride: "RwUInt32" = None
    lockedVertexBuffer: "RwUInt8" = None
    vertexBuffer: "RwUInt8" = None

    RWFUNCTION(RWSTRING("D3D8AtomicDefaultInstanceCallback"))

    atomic = object
    geometry = RpAtomicGetGeometry(atomic)
    flags = RpGeometryGetFlags(geometry)

    # Check max num of vertices and build remap table
    if geometry.numMorphTargets == 1 and instancedData.indexBuffer != None:
        if (not reinstance and instancedData.numIndices <= instancedData.numVertices) or instancedData.remapped:
            if SUCCEEDED(IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)):
                pOld2NewTable = RwMalloc(instancedData.numVertices * len(RxVertexIndex), rwMEMHINTDUR_FUNCTION | rwID_WORLDPIPEMODULE)
                maxVertex = 0

                memset(pOld2NewTable, 0xff, instancedData.numVertices * len(RxVertexIndex))

                for n in range(0, instancedData.numIndices):
                    index = indexBuffer[n]

                    if pOld2NewTable[index] > maxVertex:
                        pOld2NewTable[index] = maxVertex

                        maxVertex += 1

                if maxVertex < instancedData.numVertices:
                    instancedData.numVertices = maxVertex

                    instancedData.remapped = True

                    pRemapTable = RwMalloc(instancedData.numVertices * len(RxVertexIndex), rwMEMHINTDUR_FUNCTION | rwID_WORLDPIPEMODULE)

                    for n in range(0, instancedData.numIndices):
                        index = indexBuffer[n]

                        indexBuffer[n] = pOld2NewTable[index]

                        pRemapTable[indexBuffer[n]] = index
                else:
                    instancedData.remapped = False

                RwFree(pOld2NewTable)

                IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

    # Get number of texture coordinates
    numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)

    #
    # Calculate the stride of the vertex
    if not reinstance:
        usage: "RwUInt32" = None

        # Positions
        instancedData.stride = len(RwV3d)
        instancedData.vertexShader = D3DFVF_XYZ

        # Normals
        if flags & rxGEOMETRY_NORMALS:
            instancedData.stride += len(RwV3d)
            instancedData.vertexShader |= D3DFVF_NORMAL

        # Pre-lighting
        if flags & rxGEOMETRY_PRELIT:
            instancedData.stride += len(RwRGBA)
            instancedData.vertexShader |= D3DFVF_DIFFUSE

        # Texture coordinates
        match numTextureCoords:
            case 1:
                instancedData.stride += 1 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX1
            break
            case 2:
                instancedData.stride += 2 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX2
            break
            case 3:
                instancedData.stride += 3 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX3
            break
            case 4:
                instancedData.stride += 4 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX4
            break
            case 5:
                instancedData.stride += 5 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX5
            break
            case 6:
                instancedData.stride += 6 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX6
            break
            case 7:
                instancedData.stride += 7 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX7
            break
            case 8:
                instancedData.stride += 8 * len(RwTexCoords)
            instancedData.vertexShader |= D3DFVF_TEX8
            break

        #
        # Create the vertex buffer
        vbSize = instancedData.stride * instancedData.numVertices

        if instancedData.vertexBuffer != None:
            if instancedData.managed:
                _rxD3D8VertexBufferManagerDestroy(instancedData.vertexShader, vbSize, instancedData.vertexBuffer, instancedData.baseIndex)
            else:
                RwD3D8DynamicVertexBufferDestroy(instancedData.vertexBuffer)

            instancedData.vertexBuffer = None

        usage = D3DUSAGE_WRITEONLY

        if geometry.numMorphTargets > 1 and (_RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0 and (atomic.pipeline == None or atomic.pipeline.pluginId != rwID_TOONPLUGIN):
            instancedData.managed = False

            if False == RwD3D8DynamicVertexBufferCreate(instancedData.vertexShader, vbSize, &(instancedData.vertexBuffer)):
                if pRemapTable != None:
                    RwFree(pRemapTable)
                    pRemapTable = None

                RWRETURN(False)
        else:
            instancedData.managed = True

            if False == _rxD3D8VertexBufferManagerCreate(instancedData.vertexShader, vbSize, &(instancedData.vertexBuffer), &(instancedData.baseIndex)):
                if pRemapTable != None:
                    RwFree(pRemapTable)
                    pRemapTable = None

                RWRETURN(False)
    else:
        vbSize = instancedData.stride * instancedData.numVertices

    stride = instancedData.stride

    #
    # Lock the vertex buffer
    if instancedData.managed or not reinstance:
        IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * stride, vbSize, lockedVertexBuffer, D3DLOCK_NOSYSLOCK)
    else:
        reinstance = False

        IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * stride, vbSize, lockedVertexBuffer, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)

    if pRemapTable == None:
        RwInt32 startMT, endMT
        scale: "RwReal" = None

        if geometry.numMorphTargets != 1:
            interp = &atomic.interpolator

            startMT = interp.startMorphTarget
            endMT = interp.endMorphTarget

            if (startMT >= geometry.numMorphTargets) or (endMT >= geometry.numMorphTargets):
                # Clamp to in range
                startMT = endMT = 0

            scale = interp.recipTime * interp.position
        else:
            startMT = endMT = 0
            scale = 0.

        if startMT == endMT or scale == 0.:
            # Positions
            if (geometry.lockedSinceLastInst & rpGEOMETRYLOCKVERTICES) or not reinstance:
                pos: "RwV3d" = None

                pos = geometry.morphTarget[startMT].verts[instancedData.minVert]

                vertexBuffer = lockedVertexBuffer
                numVertices = instancedData.numVertices
                while numVertices -= 1:
                    *(vertexBuffer) = *pos
                    vertexBuffer += stride
                    pos += 1

            # Normals
            if (flags & rxGEOMETRY_NORMALS) and ((geometry.lockedSinceLastInst & rpGEOMETRYLOCKNORMALS) or not reinstance):
                offset: "RwUInt32" = None
                normal: "RwV3d" = None

                offset = len(RwV3d)

                normal = geometry.morphTarget[startMT].normals[instancedData.minVert]

                vertexBuffer = lockedVertexBuffer + offset
                numVertices = instancedData.numVertices
                while numVertices -= 1:
                    *(vertexBuffer) = *normal
                    vertexBuffer += stride
                    normal += 1
        else:
            vertex1: "RwV3d" = None
            vertex2: "RwV3d" = None
            vertex: "RwV3d" = None
            normal: "RwV3d" = None

            vertex1 = geometry.morphTarget[startMT].verts[instancedData.minVert]
            vertex2 = geometry.morphTarget[endMT].verts[instancedData.minVert]

            vertexBuffer = lockedVertexBuffer
            numVertices = instancedData.numVertices

            if flags & rxGEOMETRY_NORMALS:
                normal1: "RwV3d" = None
                normal2: "RwV3d" = None

                normal1 = geometry.morphTarget[startMT].normals[instancedData.minVert]
                normal2 = geometry.morphTarget[endMT].normals[instancedData.minVert]

                while numVertices -= 1:
                    vertex = (vertexBuffer)
                    normal = (vertexBuffer) + 1

                    vertex.x = vertex1.x + (vertex2.x - vertex1.x) * scale
                    vertex.y = vertex1.y + (vertex2.y - vertex1.y) * scale
                    vertex.z = vertex1.z + (vertex2.z - vertex1.z) * scale

                    normal.x = normal1.x + (normal2.x - normal1.x) * scale
                    normal.y = normal1.y + (normal2.y - normal1.y) * scale
                    normal.z = normal1.z + (normal2.z - normal1.z) * scale

                    vertexBuffer += stride

                    vertex1 += 1
                    vertex2 += 1
                    normal1 += 1
                    normal2 += 1
            else:
                while numVertices -= 1:
                    vertex = (vertexBuffer)

                    vertex.x = vertex1.x + (vertex2.x - vertex1.x) * scale
                    vertex.y = vertex1.y + (vertex2.y - vertex1.y) * scale
                    vertex.z = vertex1.z + (vertex2.z - vertex1.z) * scale

                    vertexBuffer += stride

                    vertex1 += 1
                    vertex2 += 1

        # Pre-lighting
        if (flags & rxGEOMETRY_PRELIT) and ((geometry.lockedSinceLastInst & rpGEOMETRYLOCKPRELIGHT) or not reinstance):
            offset: "RwUInt32" = None
            color: "RwRGBA" = None
            matColor: "RwRGBA" = None
            alpha: "RwInt32" = None

            offset = len(RwV3d)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset += len(RwV3d)

            color = (((geometry.preLitLum[instancedData.minVert])))
            matColor = RpMaterialGetColor(instancedData.material)

            vertexBuffer = lockedVertexBuffer + offset
            numVertices = instancedData.numVertices

            alpha = 0xff

            if (flags & rxGEOMETRY_MODULATE) != 0 and (*(matColor) != 0xffffffff):
                while numVertices -= 1:
                    *(vertexBuffer) =
                    (((color.alpha * (matColor.alpha + 1)) & 0xff00) << (24-8)) |
                    (((color.red * (matColor.red + 1)) & 0xff00) << (16-8)) |
                    (((color.green * (matColor.green + 1)) & 0xff00) << (8-8)) |
                    ((color.blue * (matColor.blue + 1)) >> 8)

                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    vertexBuffer += stride
                    color += 1
            else:
                while numVertices -= 1:
                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    *(vertexBuffer) = ((color.alpha << 24) |
                    (color.red << 16) |
                    (color.green << 8) |
                    (color.blue))

                    vertexBuffer += stride
                    color += 1

            instancedData.vertexAlpha = (alpha != 0xff)
        else:
            instancedData.vertexAlpha = False

        # Texture coordinates
        if numTextureCoords and ((geometry.lockedSinceLastInst & rpGEOMETRYLOCKTEXCOORDSALL) or not reinstance):
            offset: "RwUInt32" = None
            texCoord: "RwTexCoords" = None
            i: "RwUInt32" = None

            offset = len(RwV3d)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset += len(RwV3d)

            if rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry):
                offset += len(RwRGBA)

            for i in range(0, numTextureCoords):
                if (geometry.lockedSinceLastInst & (rpGEOMETRYLOCKTEXCOORDS1 << i)) or not reinstance:
                    texCoord = (((geometry.texCoords[i][instancedData.minVert])))

                    vertexBuffer = lockedVertexBuffer + offset
                    numVertices = instancedData.numVertices
                    while numVertices -= 1:
                        *(vertexBuffer) = *texCoord
                        vertexBuffer += stride
                        texCoord += 1

                offset += len(RwTexCoords)
    else:
        #
        # move used vertex to reduce space

        # Positions
        if (geometry.lockedSinceLastInst & rpGEOMETRYLOCKVERTICES) or not reinstance:
            pos: "RwV3d" = None

            pos = geometry.morphTarget[0].verts[instancedData.minVert]

            vertexBuffer = lockedVertexBuffer
            numVertices = instancedData.numVertices
            for n in range(0, numVertices):
                *(vertexBuffer) = pos[pRemapTable[n]]
                vertexBuffer += stride

        # Normals
        if (flags & rxGEOMETRY_NORMALS) and ((geometry.lockedSinceLastInst & rpGEOMETRYLOCKNORMALS) or not reinstance):
            offset: "RwUInt32" = None
            normal: "RwV3d" = None

            offset = len(RwV3d)

            normal = (((geometry.morphTarget[0].normals[instancedData.minVert])))

            vertexBuffer = lockedVertexBuffer + offset
            numVertices = instancedData.numVertices
            for n in range(0, numVertices):
                *(vertexBuffer) = normal[pRemapTable[n]]
                vertexBuffer += stride

        # Pre-lighting
        if (flags & rxGEOMETRY_PRELIT) and ((geometry.lockedSinceLastInst & rpGEOMETRYLOCKPRELIGHT) or not reinstance):
            offset: "RwUInt32" = None
            colorSrc: "RwRGBA" = None
            matColor: "RwRGBA" = None
            alpha: "RwInt32" = None

            offset = len(RwV3d)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset += len(RwV3d)

            colorSrc = (((geometry.preLitLum[instancedData.minVert])))
            matColor = RpMaterialGetColor(instancedData.material)

            vertexBuffer = lockedVertexBuffer + offset
            numVertices = instancedData.numVertices

            alpha = 0xff

            if (flags & rxGEOMETRY_MODULATE) != 0 and (*(matColor) != 0xffffffff):
                for n in range(0, numVertices):
                    color = &(colorSrc[pRemapTable[n]])

                    *(vertexBuffer) =
                    (((color.alpha * (matColor.alpha + 1)) & 0xff00) << (24-8)) |
                    (((color.red * (matColor.red + 1)) & 0xff00) << (16-8)) |
                    (((color.green * (matColor.green + 1)) & 0xff00) << (8-8)) |
                    ((color.blue * (matColor.blue + 1)) >> 8)

                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    vertexBuffer += stride
            else:
                for n in range(0, numVertices):
                    color = &(colorSrc[pRemapTable[n]])

                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    *(vertexBuffer) = ((color.alpha << 24) |
                    (color.red << 16) |
                    (color.green << 8) |
                    (color.blue))

                    vertexBuffer += stride

            instancedData.vertexAlpha = (alpha != 0xff)
        else:
            instancedData.vertexAlpha = False

        # Texture coordinates
        if numTextureCoords and ((geometry.lockedSinceLastInst & rpGEOMETRYLOCKTEXCOORDSALL) or not reinstance):
            offset: "RwUInt32" = None
            texCoord: "RwTexCoords" = None
            i: "RwUInt32" = None

            offset = len(RwV3d)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset += len(RwV3d)

            if rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry):
                offset += len(RwRGBA)

            for i in range(0, numTextureCoords):
                if (geometry.lockedSinceLastInst & (rpGEOMETRYLOCKTEXCOORDS1 << i)) or not reinstance:
                    texCoord = (((geometry.texCoords[i][instancedData.minVert])))

                    vertexBuffer = lockedVertexBuffer + offset
                    numVertices = instancedData.numVertices
                    for n in range(0, numVertices):
                        *(vertexBuffer) = texCoord[pRemapTable[n]]
                        vertexBuffer += stride

                offset += len(RwTexCoords)

    #
    # Unlock the vertex buffer
    IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

    # Release remap table
    if pRemapTable != None:
        RwFree(pRemapTable)
        pRemapTable = None

    RWRETURN(True)

#
# D3D8AtomicDefaultReinstanceCallback
#
# Purpose:   To update vertex data into a locked vertex buffer
#
# On entry:
#
# On exit :
RwBool: "static" = None
def D3D8AtomicDefaultReinstanceCallback(object, resEntry, meshHeader, instanceCallback):
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("D3D8AtomicDefaultReinstanceCallback"))
    RWASSERT(None != object)
    RWASSERT(None != meshHeader)
    RWASSERT(None != resEntry)

    atomic = object

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    # If were a morpth target, morph if were dirty
    if (RpGeometryGetNumMorphTargets(geometry) != 1):
        interp = &(atomic.interpolator)

        if (interp.flags & rpINTERPOLATORDIRTYINSTANCE) or (geometry.lockedSinceLastInst):
            D3D8InstanceDataMorphUpdate(resEntry, meshHeader, geometry, interp)
    else:
        instancedData: "RxD3D8InstanceData" = None

        # Get the first RxD3D8InstanceData pointer
        instancedData = (((resEntry + 1)) + 1)

        if not _rxD3D8Reinstance(object, meshHeader, instancedData, instanceCallback):
            RWRETURN(False)

    RWRETURN(True)

#
# D3D8AtomicAllInOneNode
RwBool: "static" = None
def D3D8AtomicAllInOneNode(self, params):
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    resEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    geomFlags: "RwUInt32" = None
    privateData: "_rxD3D8InstanceNodeData" = None
    matrix: "RwMatrix" = None
    lighting: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8AtomicAllInOneNode"))
    RWASSERT(None != self)
    RWASSERT(None != params)

    atomic = RxPipelineNodeParamGetData(params)
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    privateData = self.privateData

    # If there ain't vertices, we cain't make packets...
    if geometry.numVertices <= 0:
        # Don't execute the rest of the pipeline
        RWRETURN(True)

    meshHeader = geometry.mesh

    # Early out if no meshes
    if meshHeader.numMeshes <= 0:
        # If the app wants to use plugin data to make packets, it
        # should use its own instancing function. If we have verts
        # here, we need meshes too in order to build a packet.
        RWRETURN(True)

    geomFlags = RpGeometryGetFlags(geometry)

    # if we have native data, don't even look at instancing
    if not (rpGEOMETRYNATIVE & geomFlags):
        # If the geometry has more than one morph target the resEntry in the
        # atomic is used else the resEntry in the geometry
        if RpGeometryGetNumMorphTargets(geometry) != 1:
            resEntry = atomic.repEntry
        else:
            resEntry = geometry.repEntry

        # If the meshes have changed we should re-instance
        if resEntry:
            resEntryHeader: "RxD3D8ResEntryHeader" = None

            resEntryHeader = (resEntry + 1)
            if resEntryHeader.serialNumber != meshHeader.serialNum:
                # Destroy resources to force reinstance
                RwResourcesFreeResEntry(resEntry)
                resEntry = None

        # Check to see if a resource entry already exists
        if resEntry:
            if geometry.lockedSinceLastInst or (RpGeometryGetNumMorphTargets(geometry) != 1):
                if privateData.reinstanceCallback:
                    if not privateData.reinstanceCallback(atomic, resEntry, meshHeader, privateData.instanceCallback):
                        # Destroy resource entry
                        RwResourcesFreeResEntry(resEntry)

                        RWRETURN(False)

                # Just make sure the interpolator is no longer dirty
                atomic.interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE

                # The geometry is up to date
                geometry.lockedSinceLastInst = 0

            # We have a resEntry so use it
            RwResourcesUseResEntry(resEntry)
        else:
            resEntryPointer: "RwResEntry" = None
            owner: "void" = None

            meshHeader = geometry.mesh

            if RpGeometryGetNumMorphTargets(geometry) != 1:
                owner = atomic
                resEntryPointer = atomic.repEntry
            else:
                owner = geometry
                resEntryPointer = geometry.repEntry

            #
            # Create vertex buffers and instance
            resEntry = _rxD3D8Instance(atomic, owner, resEntryPointer, meshHeader, privateData.instanceCallback, (rpGEOMETRYNATIVEINSTANCE & geomFlags) != 0)
            if not resEntry:
                RWRETURN(False)

            # The geometry is up to date
            geometry.lockedSinceLastInst = 0
    else:
        resEntry = geometry.repEntry

    #
    # Early out of rendering if we're really preinstancing
    # - might be doing this on a loading screen for example...
    if rpGEOMETRYNATIVEINSTANCE & geomFlags:
        RWRETURN(True)

    #
    # Set up lights
    if privateData.lightingCallback:
        privateData.lightingCallback(atomic)

    #
    # Set the world transform
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    RwD3D8SetTransformWorld(matrix)

    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting and not rwMatrixTestFlags(matrix, (rwMATRIXTYPENORMAL | rwMATRIXINTERNALIDENTITY)):
        minlimit = 0.9
        maxlimit = 1.1
        length: "RwReal" = None

        length = RwV3dDotProduct(&(matrix.right), &(matrix.right))

        if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
            RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, True)
        else:
            length = RwV3dDotProduct(&(matrix.up), &(matrix.up))

            if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, True)
            else:
                length = RwV3dDotProduct(&(matrix.at), &(matrix.at))

                if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                    RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, True)
                else:
                    RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)
    else:
        RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)

    #
    # Render
    if privateData.renderCallback:
        privateData.renderCallback(resEntry, atomic, rpATOMIC, geomFlags)

    # #ifdef RWMETRICS  (preprocessor? i barely know her)
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
    # #endif

    RWRETURN(True)

#
# D3D8AtomicAllInOnePipelineInit
RwBool: "static" = None
def D3D8AtomicAllInOnePipelineInit(node):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWFUNCTION(RWSTRING("D3D8AtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    # Default instance callback
    instanceData.instanceCallback = D3D8AtomicDefaultInstanceCallback

    # Default reinstance callback
    instanceData.reinstanceCallback = D3D8AtomicDefaultReinstanceCallback

    # Default lighting callback
    instanceData.lightingCallback = (_rwD3D8AtomicDefaultLightingCallback)

    # Default render callback
    instanceData.renderCallback = _rxD3D8DefaultRenderCallback

    RWRETURN(True)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup worldextensionsd3d8
# \ref RxNodeDefinitionGetD3D8AtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Atomic version of PowerPipe. This is especially
# useful if you overload the default pipeline with your
# own.
#
# \return The \ref RxNodeDefinition pointer.
#
# \see RxD3D8AllInOneSetLightingCallBack
# \see RxD3D8AllInOneGetLightingCallBack
# \see RxD3D8AllInOneSetRenderCallBack
# \see RxD3D8AllInOneGetRenderCallBack
#
RxNodeDefinition *
def RxNodeDefinitionGetD3D8AtomicAllInOne():

    _AtomicInstance_csl = "nodeD3D8AtomicAllInOne.csl"

    nodeD3D8AtomicAllInOneCSL = [ /* */
    _AtomicInstance_csl, /* Name */
    { /* Nodemethods */
    D3D8AtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D8AtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
    None, /* +pipelineNodeTerm -= 1 */
    None, /* +pipelineNodeConfig -= 1 */
    None, /* +configMsgHandler -= 1 */
,
{ /* Io */
NUMCLUSTERSOFINTEREST, /* +NumClustersOfInterest -= 1 */
None, /* +ClustersOfInterest -= 1 */
None, /* +InputRequirements -= 1 */
NUMOUTPUTS, /* +NumOutputs -= 1 */
None /* +Outputs -= 1 */
,
len(_rxD3D8InstanceNodeData), /* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWAPIFUNCTION(RxNodeDefinitionGetD3D8AtomicAllInOne): ...

def RWRETURN(nodeD3D8AtomicAllInOneCSL): ...
