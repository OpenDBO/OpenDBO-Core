# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/nodeD3D9AtomicAllInOne.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/nodeD3D9AtomicAllInOne.c` (2050 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D9AtomicAllInOne.c                                        *
# *
# purpose:                                                                 *
# *

#
# includes

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from rpcriter import *  # noqa: F403 (it is fine)

from D3D9pipe import *  # noqa: F403 (it is fine)
from D3D9lights import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)

from d3d9vertexdeclaration import *  # noqa: F403 (it is fine)
from d3d9usage import *  # noqa: F403 (it is fine)
from d3d9vertexshader import *  # noqa: F403 (it is fine)
from d3d9vertexshaderutils import *  # noqa: F403 (it is fine)

from nodeD3D9AtomicAllInOne import *  # noqa: F403 (it is fine)

#
# Global variables

#
# Local defines

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

#@{ Jaewon 20040923
#@{ Jaewon 20050418
# Max number of local lights : 2 -> 8
getAtomicLocalLightsCB: "RpWorldGetAtomicLocalLightsCallBack" = None
#@} Jaewon
#@} Jaewon

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D9AtomicDefaultLightingCallback
#
# Purpose:   Enable lights.  If any lights are present they will be set and
# lighting will be enabled.
#
# On entry:  atomic - Pointer to the atomic to apply lighting to.
# .
# On exit :
void
_rwD3D9AtomicDefaultLightingCallback(void *object)
    atomic: "RpAtomic" = None
    flags: "RpGeometryFlag" = None

    RWFUNCTION(RWSTRING("_rwD3D9AtomicDefaultLightingCallback"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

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
                        _rwD3D9LightDirectionalEnable(light)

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
        if lighting == False:
            RwD3D9SetRenderState(D3DRS_AMBIENT, 0)

        #
        # Local Lights, (Point, Soft & Soft spot)
        if flags & rxGEOMETRY_NORMALS:
            #@{ Jaewon 20040923
            #@{ Jaewon 20050418
            # Max number of local lights : 2 -> 8
            if getAtomicLocalLightsCB:
                pLight = [None] * 8  # was RpLight[8]
                RwUInt32 nLights, i
                nLights = getAtomicLocalLightsCB(atomic, pLight)
                for i in range(0, nLights):
                    matrixLight: "RwMatrix" = None
                    pos: "RwV3d" = None
                    sphere: "RwSphere" = None
                    distanceVector: "RwV3d" = None
                    distanceSquare: "RwReal" = None
                    distanceCollision: "RwReal" = None

                    # Does the light intersect the atomics bounding sphere
                    matrixLight = RwFrameGetLTM(RpLightGetFrame(pLight[i]))

                    pos = &(matrixLight.pos)

                    sphere = RpAtomicGetWorldBoundingSphere(atomic)

                    RwV3dSub(distanceVector, &(sphere.center), pos)

                    distanceSquare = RwV3dDotProduct(distanceVector, distanceVector)

                    distanceCollision = (sphere.radius + RpLightGetRadius(pLight[i]))

                    if distanceSquare < (distanceCollision * distanceCollision):
                        lighting |= _rwD3D9LightLocalEnable(pLight[i])
            #@} Jaewon
            else:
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
                                lighting |= _rwD3D9LightLocalEnable(lightTie.light)

                        # Next
                        curLight = rwLLLinkGetNext(curLight)

                    # Next one
                    cur = rwLLLinkGetNext(cur)
            #@} Jaewon

        # Disable all unwanted lights and activate lighting if needed
        _rwD3D9LightsEnable(lighting, rpATOMIC)
    else:
        # Disable all lights
        _rwD3D9LightsEnable(False, rpATOMIC)

    RWRETURNVOID()

#
# D3D9VertexElementSortCB
int: "static" = None
def D3D9VertexElementSortCB(data1, data2):
    elem1: "D3DVERTEXELEMENT9" = None
    elem2: "D3DVERTEXELEMENT9" = None
    value: "int" = None

    RWFUNCTION(RWSTRING("D3D9VertexElementSortCB"))

    elem1 = data1
    elem2 = data2

    # Sort by Stream
    value = ( (elem1.Stream) - (elem2.Stream) )

    if not value:
        # Sort by Offset
        value = ( (elem1.Offset) - (elem2.Offset) )

    RWRETURN(value)

#
# D3D9AtomicDefaultInstanceCallback
#
# Purpose:   To write vertex data into a locked vertex buffer
#
# On entry:
#
# On exit :
RwBool: "static" = None
def D3D9AtomicDefaultInstanceCallback(object, resEntryHeader, reinstance):
    declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    flags: "RpGeometryFlag" = None
    usageFlags: "RpD3D9GeometryUsageFlag" = None
    numTextureCoords: "RwUInt32" = None
    vertexStream: "RxD3D9VertexStream" = None
    RwUInt32 numStreams, stream
    vbSize: "RwUInt32" = None
    lockedVertexBuffer = [None] * RWD3D9_MAX_VERTEX_STREAMS  # was RwUInt8[RWD3D9_MAX_VERTEX_STREAMS]
    RwInt32 startMT, endMT
    scale: "RwReal" = None
    RwUInt32 declarationIndex, n
    lockedSinceLastInst: "RwUInt32" = None
    numMeshes: "RwUInt32" = None
    instancedData: "RxD3D9InstanceData" = None

    RWFUNCTION(RWSTRING("D3D9AtomicDefaultInstanceCallback"))

    atomic = object
    geometry = RpAtomicGetGeometry(atomic)
    flags = RpGeometryGetFlags(geometry)
    usageFlags = RpD3D9GeometryGetUsageFlags(geometry)

    # Get number of texture coordinates
    numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    # 2005.3.31 gemani
    resEntryHeader.isLive = 0

    #
    # Calculate the stride of the vertex
    if not reinstance:
        useDinamic: "RwBool" = None

        resEntryHeader.totalNumVertex = geometry.numVertices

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

        # Currently, we only support 2 streams: 1 dinamic and 1 static
        if (geometry.numMorphTargets > 1 or (usageFlags & rpD3D9GEOMETRYUSAGE_DYNAMICMASK) != 0) and (_RwD3D9DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0 and (atomic.pipeline == None or atomic.pipeline.pluginId != rwID_TOONPLUGIN):
            if geometry.numMorphTargets > 1:
                usageFlags |= rpD3D9GEOMETRYUSAGE_DYNAMICPOSITIONS |
                rpD3D9GEOMETRYUSAGE_DYNAMICNORMALS

            useDinamic = True
            numStreams = 2

            _rpD3D9AddDynamicGeometry(geometry)
        else:
            useDinamic = False
            numStreams = 1

        # Set declarations elements
        declarationIndex = 0
        vertexStream = resEntryHeader.vertexStream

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
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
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

        # Tangents
        if (usageFlags & rpD3D9WORLDSECTORUSAGE_CREATETANGENTS) != 0 and numTextureCoords > 0:
            if usageFlags & (rpD3D9GEOMETRYUSAGE_DYNAMICPOSITIONS | rpD3D9GEOMETRYUSAGE_DYNAMICTEXCOORDSALL):
                stream = 0
            else:
                stream = (numStreams - 1)

            declaration[declarationIndex].Stream = stream
            declaration[declarationIndex].Offset = vertexStream[stream].stride
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
                declaration[declarationIndex].Type = D3DDECLTYPE_DEC3N
                vertexStream[stream].stride += len(RwUInt32)
            else:
                declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
                vertexStream[stream].stride += len(RwV3d)

            declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
            declaration[declarationIndex].Usage = D3DDECLUSAGE_TANGENT
            declaration[declarationIndex].UsageIndex = 0
            declarationIndex += 1

        while numStreams > 1 and vertexStream[numStreams - 1].stride == 0:
            numStreams -= 1

        RWASSERT(numStreams > 0)

        # Sort by Stream
        qsort(declaration, declarationIndex, len(D3DVERTEXELEMENT9), D3D9VertexElementSortCB)

        # End of declaration
        declaration[declarationIndex].Stream = 0xFF
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
        declaration[declarationIndex].Method = 0
        declaration[declarationIndex].Usage = 0
        declaration[declarationIndex].UsageIndex = 0

        RwD3D9CreateVertexDeclaration(declaration, &(resEntryHeader.vertexDeclaration))

        #
        # Create the vertex buffers
        RWASSERT(numStreams > 0 and numStreams <= RWD3D9_MAX_VERTEX_STREAMS)

        for n in range(0, numStreams):
            vertexStream = &(resEntryHeader.vertexStream[n])

            vbSize = (vertexStream.stride) * (resEntryHeader.totalNumVertex)

            if useDinamic == False:
                vertexStream.managed = True

                if False == RwD3D9CreateVertexBuffer(vertexStream.stride, vbSize, &(vertexStream.vertexBuffer), &(vertexStream.offset)):
                    #@{ 20050513 DDonSS : Threadsafe
                    # ResEntry Unlock
                    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
                    #@} DDonSS

                    RWRETURN(False)
            elif n == 0:
                vertexStream.managed = False

                if False == RwD3D9DynamicVertexBufferCreate(vbSize, &(vertexStream.vertexBuffer)):
                    #@{ 20050513 DDonSS : Threadsafe
                    # ResEntry Unlock
                    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
                    #@} DDonSS

                    RWRETURN(False)
            else:
                if _RwD3D9DeviceCaps.DevCaps2 & D3DDEVCAPS2_STREAMOFFSET:
                    vertexStream.managed = True

                    if False == RwD3D9CreateVertexBuffer(vertexStream.stride, vbSize, &(vertexStream.vertexBuffer), &(vertexStream.offset)):
                        #@{ 20050513 DDonSS : Threadsafe
                        # ResEntry Unlock
                        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
                        #@} DDonSS

                        RWRETURN(False)
                else:
                    vertexStream.managed = False

                    if False == RwD3D9DynamicVertexBufferCreate(vbSize, &(vertexStream.vertexBuffer)):
                        #@{ 20050513 DDonSS : Threadsafe
                        # ResEntry Unlock
                        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
                        #@} DDonSS

                        RWRETURN(False)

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
        else:
            IDirect3DVertexDeclaration9_GetDeclaration(resEntryHeader.vertexDeclaration, declaration, n)

            RWASSERT(n < 20)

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

    if not reinstance:
        lockedSinceLastInst = rpGEOMETRYLOCKALL

        for n in range(0, numStreams):
            vertexStream = &(resEntryHeader.vertexStream[n])

            vbSize = vertexStream.stride * (resEntryHeader.totalNumVertex)

            IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, &(lockedVertexBuffer[n]), D3DLOCK_NOSYSLOCK)
    else:
        lockedSinceLastInst = geometry.lockedSinceLastInst

        for n in range(0, numStreams):
            vertexStream = &(resEntryHeader.vertexStream[n])

            if rpGEOMETRYLOCKALL == lockedSinceLastInst or (lockedSinceLastInst & vertexStream.geometryFlags) != 0:
                vbSize = vertexStream.stride * (resEntryHeader.totalNumVertex)

                if vertexStream.managed:

                    IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, &(lockedVertexBuffer[n]), D3DLOCK_NOSYSLOCK)
                else:
                    lockedSinceLastInst |= vertexStream.geometryFlags

                    IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, &(lockedVertexBuffer[n]), D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)

    # Check morphing parameters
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

    # INSTANCE
    declarationIndex = 0

    if startMT == endMT or scale == 0.:
        # Positions
        if lockedSinceLastInst & rpGEOMETRYLOCKVERTICES:
            pos: "RwV3d" = None

            pos = geometry.morphTarget[startMT].verts

            # Find positions
            declarationIndex = 0
            while declaration[declarationIndex].Usage != D3DDECLUSAGE_POSITION or declaration[declarationIndex].UsageIndex != 0:
                declarationIndex += 1
            RWASSERT(declarationIndex < 16)

            _rpD3D9VertexDeclarationInstV3d(declaration[declarationIndex].Type, lockedVertexBuffer[declaration[declarationIndex].Stream] + declaration[declarationIndex].Offset, pos, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[declaration[declarationIndex].Stream].stride)

        # Normals
        if flags & rxGEOMETRY_NORMALS:
            if lockedSinceLastInst & rpGEOMETRYLOCKNORMALS:
                normal: "RwV3d" = None

                normal = geometry.morphTarget[startMT].normals

                # Find normals
                declarationIndex = 0
                while declaration[declarationIndex].Usage != D3DDECLUSAGE_NORMAL or declaration[declarationIndex].UsageIndex != 0:
                    declarationIndex += 1
                RWASSERT(declarationIndex < 16)

                _rpD3D9VertexDeclarationInstV3d(declaration[declarationIndex].Type, lockedVertexBuffer[declaration[declarationIndex].Stream] + declaration[declarationIndex].Offset, normal, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[declaration[declarationIndex].Stream].stride)
    else:
        vertex1: "RwV3d" = None
        vertex2: "RwV3d" = None

        vertex1 = geometry.morphTarget[startMT].verts
        vertex2 = geometry.morphTarget[endMT].verts

        # Find positions
        declarationIndex = 0
        while declaration[declarationIndex].Usage != D3DDECLUSAGE_POSITION or declaration[declarationIndex].UsageIndex != 0:
            declarationIndex += 1
        RWASSERT(declarationIndex < 16)

        _rpD3D9VertexDeclarationInstV3dMorph(declaration[declarationIndex].Type, lockedVertexBuffer[declaration[declarationIndex].Stream] + declaration[declarationIndex].Offset, vertex1, vertex2, scale, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[declaration[declarationIndex].Stream].stride)

        if flags & rxGEOMETRY_NORMALS:
            normal1: "RwV3d" = None
            normal2: "RwV3d" = None

            normal1 = geometry.morphTarget[startMT].normals
            normal2 = geometry.morphTarget[endMT].normals

            # Find normals
            declarationIndex = 0
            while declaration[declarationIndex].Usage != D3DDECLUSAGE_NORMAL or declaration[declarationIndex].UsageIndex != 0:
                declarationIndex += 1
            RWASSERT(declarationIndex < 16)

            _rpD3D9VertexDeclarationInstV3dMorph(declaration[declarationIndex].Type, lockedVertexBuffer[declaration[declarationIndex].Stream] + declaration[declarationIndex].Offset, normal1, normal2, scale, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[declaration[declarationIndex].Stream].stride)

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        if lockedSinceLastInst & rpGEOMETRYLOCKPRELIGHT:
            color: "RwRGBA" = None
            stride: "RwUInt32" = None

            # Find prelit
            declarationIndex = 0
            while declaration[declarationIndex].Usage != D3DDECLUSAGE_COLOR or declaration[declarationIndex].UsageIndex != 0:
                declarationIndex += 1
            RWASSERT(declarationIndex < 16)

            color = (geometry.preLitLum)
            stride = resEntryHeader.vertexStream[declaration[declarationIndex].Stream].stride

            numMeshes = resEntryHeader.numMeshes
            instancedData = (resEntryHeader + 1)

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                instancedData.vertexAlpha =
                _rpD3D9VertexDeclarationInstColor(lockedVertexBuffer[declaration[declarationIndex].Stream] + declaration[declarationIndex].Offset + ((instancedData.minVert) * stride), color + instancedData.minVert, instancedData.numVertices, stride)


                instancedData += 1
            while numMeshes -= 1:
                pass  # TODO(snake): port the rest of this
        else:
            if not reinstance:
                numMeshes = resEntryHeader.numMeshes
                instancedData = (resEntryHeader + 1)

                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    instancedData.vertexAlpha = False

                    instancedData += 1
                while numMeshes -= 1:
                    pass  # TODO(snake): port the rest of this

        # Texture coordinates
        if numTextureCoords:
            i: "RwUInt32" = None

            if lockedSinceLastInst & rpGEOMETRYLOCKTEXCOORDSALL:
                texCoord: "RwV2d" = None

                for i in range(0, numTextureCoords):
                    if lockedSinceLastInst & (rpGEOMETRYLOCKTEXCOORDS1 << i):
                        texCoord = (geometry.texCoords[i])

                        # Find tex coords
                        declarationIndex = 0
                        while declaration[declarationIndex].Usage != D3DDECLUSAGE_TEXCOORD or declaration[declarationIndex].UsageIndex != i:
                            declarationIndex += 1
                        RWASSERT(declarationIndex < 16)

                        _rpD3D9VertexDeclarationInstV2d(declaration[declarationIndex].Type, lockedVertexBuffer[declaration[declarationIndex].Stream] + declaration[declarationIndex].Offset, texCoord, resEntryHeader.totalNumVertex, resEntryHeader.vertexStream[declaration[declarationIndex].Stream].stride)

    # Tangents
    if (usageFlags & rpD3D9WORLDSECTORUSAGE_CREATETANGENTS) != 0 and numTextureCoords > 0:
        if lockedSinceLastInst & (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKTEXCOORDSALL):
            pos: "RwV3d" = None
            normal: "RwV3d" = None
            texCoord: "RwTexCoords" = None

            # Find tangents
            declarationIndex = 0
            while declaration[declarationIndex].Usage != D3DDECLUSAGE_TANGENT or declaration[declarationIndex].UsageIndex != 0:
                declarationIndex += 1
            RWASSERT(declarationIndex < 16)

            pos = geometry.morphTarget[startMT].verts

            normal = geometry.morphTarget[startMT].normals

            texCoord = (geometry.texCoords[numTextureCoords - 1])

            _rpD3D9VertexDeclarationInstTangent(declaration[declarationIndex].Type, lockedVertexBuffer[declaration[declarationIndex].Stream] + declaration[declarationIndex].Offset, pos, normal, None, texCoord, resEntryHeader, resEntryHeader.vertexStream[declaration[declarationIndex].Stream].stride , geometry.mesh )

    #
    # Unlock the vertex buffer
    for n in range(0, numStreams):
        if lockedVertexBuffer[n] != None:
            IDirect3DVertexBuffer9_Unlock((resEntryHeader.vertexStream[n].vertexBuffer))

    # 2005.3.31 gemani
    resEntryHeader.isLive = 1

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURN(True)

#
# D3D9AtomicDefaultReinstanceCallback
#
# Purpose:   To update vertex data into a locked vertex buffer
#
# On entry:
#
# On exit :
RwBool: "static" = None
def D3D9AtomicDefaultReinstanceCallback(object, resEntry, instanceCallback):
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None

    RWFUNCTION(RWSTRING("D3D9AtomicDefaultReinstanceCallback"))
    RWASSERT(None != object)
    RWASSERT(None != resEntry)

    atomic = object

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    resEntryHeader = (resEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    # 2005.3.31 gemani
    resEntryHeader.isLive = 0

    # If were a morpth target, morph if were dirty
    if (RpGeometryGetNumMorphTargets(geometry) != 1):
        interp = &(atomic.interpolator)

        if (interp.flags & rpINTERPOLATORDIRTYINSTANCE) or geometry.lockedSinceLastInst:
            lockedFlags: "RpGeometryFlag" = None
            #@{ 2006/07/27 burumal
            #RxD3D9ResEntryHeader    *resEntryHeader;
            #@}

            lockedFlags = geometry.lockedSinceLastInst

            geometry.lockedSinceLastInst |= (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS)

            #@{ 2006/07/27 burumal
            #resEntryHeader= (RxD3D9ResEntryHeader *)(resEntry + 1);
            #@}

            D3D9AtomicDefaultInstanceCallback(object, resEntryHeader, True)

            geometry.lockedSinceLastInst = lockedFlags
    else:
        #
        # Call the instance callback
        if instanceCallback:
            #@{ 2006/07/27 burumal
            #RxD3D9ResEntryHeader *resEntryHeader;
            #resEntryHeader = (RxD3D9ResEntryHeader *)(resEntry + 1);
            #@}

            if not instanceCallback(object, resEntryHeader, True):
                #@{ 20050513 DDonSS : Threadsafe
                # ResEntry Unlock
                #@{ 2006/07/21 burumal
                #CS_RESENTRYHEADER_UNLOCK( resEntryHeader );
                #@}
                #@} DDonSS

                RWRETURN(False)

    resEntryHeader.isLive = 1

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURN(True)

#
# D3D9AtomicAllInOneNode
RwBool: "static" = None
def D3D9AtomicAllInOneNode(self, params):
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    resEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    geomFlags: "RwUInt32" = None
    privateData: "_rxD3D9InstanceNodeData" = None
    matrix: "RwMatrix" = None
    lighting: "RwUInt32" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None

    RWFUNCTION(RWSTRING("D3D9AtomicAllInOneNode"))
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
            resEntryHeader = (resEntry + 1)

            if resEntryHeader.serialNumber != meshHeader.serialNum:
                # Destroy resources to force reinstance
                RwResourcesFreeResEntry(resEntry)
                resEntry = None

        # Check to see if a resource entry already exists
        if resEntry:
            # 2005.3.31 gemani
            resEntryHeader = (resEntry + 1)

            #@{ 20050513 DDonSS : Threadsafe
            # ResEntry Lock
            CS_RESENTRYHEADER_LOCK( resEntryHeader )
            #@} DDonSS

            if geometry.lockedSinceLastInst or (RpGeometryGetNumMorphTargets(geometry) != 1):
                if privateData.reinstanceCallback:
                    if not privateData.reinstanceCallback(atomic, resEntry, privateData.instanceCallback):
                        #@{ 20050513 DDonSS : Threadsafe
                        # ResEntry Unlock
                        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
                        #@} DDonSS

                        # Destroy resource entry
                        RwResourcesFreeResEntry(resEntry)

                        RWRETURN(False)

                # Just make sure the interpolator is no longer dirty
                atomic.interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE

                # The geometry is up to date
                geometry.lockedSinceLastInst = 0

            # We have a resEntry so use it
            RwResourcesUseResEntry(resEntry)

            #@{ 20050513 DDonSS : Threadsafe
            # ResEntry Unlock
            CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
            #@} DDonSS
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
            resEntry = _rxD3D9Instance(atomic, owner, rpATOMIC, resEntryPointer, meshHeader, privateData.instanceCallback, (rpGEOMETRYNATIVEINSTANCE & geomFlags) != 0)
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

    resEntryHeader = (resEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    if not resEntryHeader.isLive:
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURN(True)

    #
    # Set up lights
    if privateData.lightingCallback:
        privateData.lightingCallback(atomic)

    #
    # Set the world transform
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    RwD3D9SetTransformWorld(matrix)

    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting and not rwMatrixTestFlags(matrix, (rwMATRIXTYPENORMAL | rwMATRIXINTERNALIDENTITY)):
        minlimit = 0.9
        maxlimit = 1.1
        length: "RwReal" = None

        length = RwV3dDotProduct(&(matrix.right), &(matrix.right))

        if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
            RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
        else:
            length = RwV3dDotProduct(&(matrix.up), &(matrix.up))

            if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
            else:
                length = RwV3dDotProduct(&(matrix.at), &(matrix.at))

                if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                    RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
                else:
                    RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)
    else:
        RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)

    #
    # Render
    if privateData.renderCallback:
        privateData.renderCallback(resEntry, atomic, rpATOMIC, geomFlags)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    # #ifdef RWMETRICS  (preprocessor? i barely know her)
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
    # #endif

    RWRETURN(True)

#
# D3D9AtomicAllInOnePipelineInit
RwBool: "static" = None
def D3D9AtomicAllInOnePipelineInit(node):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWFUNCTION(RWSTRING("D3D9AtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    # Default instance callback
    instanceData.instanceCallback = D3D9AtomicDefaultInstanceCallback

    # Default reinstance callback
    instanceData.reinstanceCallback = D3D9AtomicDefaultReinstanceCallback

    # Default lighting callback
    instanceData.lightingCallback = (_rwD3D9AtomicDefaultLightingCallback)

    # Default render callback
    instanceData.renderCallback = _rxD3D9DefaultRenderCallback

    RWRETURN(True)

#
# \ingroup worldextensionsd3d9
# \ref RxNodeDefinitionGetD3D9AtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Atomic version of PowerPipe. This is especially
# useful if you overload the default pipeline with your
# own.
#
# \return The \ref RxNodeDefinition pointer.
#
# \see RxD3D9AllInOneSetLightingCallBack
# \see RxD3D9AllInOneGetLightingCallBack
# \see RxD3D9AllInOneSetRenderCallBack
# \see RxD3D9AllInOneGetRenderCallBack
#
RxNodeDefinition *
def RxNodeDefinitionGetD3D9AtomicAllInOne():

    _AtomicInstance_csl = RWSTRING("nodeD3D9AtomicAllInOne.csl")

    nodeD3D9AtomicAllInOneCSL = [ /* */
    _AtomicInstance_csl, /* Name */
    { /* Nodemethods */
    D3D9AtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D9AtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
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
len(_rxD3D9InstanceNodeData), /* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWAPIFUNCTION(RxNodeDefinitionGetD3D9AtomicAllInOne): ...

def RWRETURN(nodeD3D9AtomicAllInOneCSL): ...

#
# _rxD3D9VertexShaderAtomicAllInOneNode
RwBool
_rxD3D9VertexShaderAtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)
    privateData: "_rxD3D9VertexShaderInstanceNodeData" = None
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    resEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    geomFlags: "RwUInt32" = None

    dispatch: "_rpD3D9VertexShaderDispatchDescriptor" = None
    desc: "_rpD3D9VertexShaderDescriptor" = None

    matrix: "RwMatrix" = None
    shaderConstantPtr: "RwV4d" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    shaderConstantCount: "RwUInt32" = None
    lastAmbientCoef = 1.
    lastDiffuseCoef = 1.
    color: "RwUInt32" = None
    offsetMaterialColor = 0xff
    offsetMorphing = 0xff
    offsetFog = 0xff

    RWFUNCTION(RWSTRING("_rxD3D9VertexShaderAtomicAllInOneNode"))
    RWASSERT(None != self)
    RWASSERT(None != params)

    privateData = self.privateData

    atomic = RxPipelineNodeParamGetData(params)
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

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

    # If the geometry has more than one morph target the resEntry in the
    # atomic is used else the resEntry in the geometry
    if geometry.numMorphTargets != 1:
        resEntry = atomic.repEntry
    else:
        resEntry = geometry.repEntry

    # If the meshes have changed we should re-instance
    if resEntry:
        resEntryHeader = (resEntry + 1)

        if resEntryHeader.serialNumber != meshHeader.serialNum:
            # Destroy resources to force reinstance
            RwResourcesFreeResEntry(resEntry)
            resEntry = None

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
            resEntryHeader = (resEntry + 1)

            if resEntryHeader.serialNumber != meshHeader.serialNum:
                # Destroy resources to force reinstance
                RwResourcesFreeResEntry(resEntry)
                resEntry = None

        # Check to see if a resource entry already exists
        if resEntry:
            resEntryHeader = (resEntry + 1)

            # ResEntry Lock
            CS_RESENTRYHEADER_LOCK( resEntryHeader )
            #@} DDonSS

            if geometry.lockedSinceLastInst or (RpGeometryGetNumMorphTargets(geometry) != 1):
                # If were a morpth target, morph if were dirty
                if (RpGeometryGetNumMorphTargets(geometry) != 1):
                    interp = &(atomic.interpolator)

                    if (interp.flags & rpINTERPOLATORDIRTYINSTANCE) or (geometry.lockedSinceLastInst):
                        lockedFlags = geometry.lockedSinceLastInst

                        geometry.lockedSinceLastInst |= (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS)

                        resEntryHeader = (resEntry + 1)

                        privateData.instanceCallback(atomic, resEntryHeader, True)

                        geometry.lockedSinceLastInst = lockedFlags
                else:
                    #
                    # Call the instance callback
                    if privateData.instanceCallback:
                        resEntryHeader = (resEntry + 1)

                        if not privateData.instanceCallback(atomic, resEntryHeader, True):
                            #@{ 20050513 DDonSS : Threadsafe
                            # ResEntry Unlock
                            CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
                            #@} DDonSS

                            # Destroy resource entry
                            RwResourcesFreeResEntry(resEntry)

                            RWRETURN(False)

                # Just make sure the interpolator is no longer dirty
                atomic.interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE

                # The geometry is up to date
                geometry.lockedSinceLastInst = 0

            # We have a resEntry so use it
            RwResourcesUseResEntry(resEntry)

            #@{ 20050513 DDonSS : Threadsafe
            # ResEntry Unlock
            CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
            #@} DDonSS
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
            resEntry = _rxD3D9Instance(atomic, owner, rpATOMIC, resEntryPointer, meshHeader, privateData.instanceCallback, (rpGEOMETRYNATIVEINSTANCE & geomFlags) != 0)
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

    # Get header
    resEntryHeader = (resEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    if not resEntryHeader.isLive:
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURN(False)
    #<@

    #
    # Dispatch geometry
    RWASSERT(privateData.beginCallback != None)
    privateData.beginCallback(atomic, rpATOMIC, desc)

    # Set clipping
    RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    # Prepare matrix calculations
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    _rwD3D9VSSetActiveWorldMatrix(matrix)

    shaderConstantPtr = _rxD3D9VertexShaderConstants

    _rwD3D9VSGetComposedTransformMatrix(shaderConstantPtr)
    shaderConstantPtr += 4

    RWASSERT(privateData.lightingCallback != None)
    shaderConstantPtr = privateData.lightingCallback(atomic, rpATOMIC, shaderConstantPtr, desc)

    # Do I need to remove lights in order to make it work?
    shaderConstantCount = _rpD3D9GetNumConstantsUsed(desc)

    if shaderConstantCount > (_rwD3D9VertexShaderMaxConstants - 10):
        /* -10 to be safe */
        # #ifdef RWDEBUG
        LastAtomic = None

        if LastAtomic != atomic:
            buffer = [None] * 512  # was RwChar[512]

            LastAtomic = atomic

            rwsprintf(buffer, "\n\nThere are too many lights:\n" "   Directional lights: %d\n" "   Point lights: %d\n" "   Spot lights: %d\n" "   Fog: %s\n" "   Material color: %s\n", desc.numDirectionalLights, desc.numPointLights, desc.numSpotLights, (desc.fogMode ? "On" : "Off"), (desc.modulateMaterial ? "On" : "Off"))

            RwDebugSendMessage(rwDEBUGMESSAGE, "_rxD3D9VertexShaderAtomicAllInOneNode", buffer)
        # #endif

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if desc.numSpotLights:
                desc -= 1.numSpotLights
            elif desc.numPointLights:
                desc -= 1.numPointLights
            elif desc.numDirectionalLights:
                desc -= 1.numDirectionalLights
            elif desc.fogMode:
                # This is a bit too drastic
                desc.fogMode = 0
            else:
                break

            shaderConstantCount = _rpD3D9GetNumConstantsUsed(desc)
        while shaderConstantCount > (_rwD3D9VertexShaderMaxConstants - 10):
            /* -10 to be safe */

    # upload shared vertex shader constants
    RwD3D9SetVertexShaderConstant(0, _rxD3D9VertexShaderConstants, (shaderConstantPtr - _rxD3D9VertexShaderConstants))

    #
    # Data shared between meshes
    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    # Set the stream sources
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    #
    # Vertex Declaration
    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Init last color to only update color if needed
    color = *((const RwUInt32 *)&(instancedData.material.color))

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        material: "RpMaterial" = None
        matcolor: "RwRGBA" = None

        RWASSERT(instancedData.material != None)

        material = instancedData.material

        matcolor = &(material.color)

        if (0xFF != matcolor.alpha) or instancedData.vertexAlpha:
            _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D9RenderStateVertexAlphaEnable(False)

        # Get right vertex shader
        RWASSERT(privateData.getmaterialshaderCallback != None)
        instancedData.vertexShader = privateData.getmaterialshaderCallback(material, desc, dispatch)

        if FLOATASINT(lastAmbientCoef) != FLOATASINT(material.surfaceProps.ambient) or FLOATASINT(lastDiffuseCoef) != FLOATASINT(material.surfaceProps.diffuse):
            _rpD3D9VertexShaderUpdateLightsColors(_rxD3D9VertexShaderConstants + RWD3D9VSCONST_AMBIENT_OFFSET, desc, (material.surfaceProps.ambient) / lastAmbientCoef, (material.surfaceProps.diffuse) / lastDiffuseCoef)

            lastAmbientCoef = material.surfaceProps.ambient
            lastDiffuseCoef = material.surfaceProps.diffuse

        # Update material color if needed
        if offsetMaterialColor != dispatch.offsetMaterialColor or color != *(matcolor):
            offsetMaterialColor = dispatch.offsetMaterialColor
            color = *(matcolor)

            _rpD3D9VertexShaderUpdateMaterialColor(matcolor, dispatch)

        # Update fog if needed
        if offsetFog != dispatch.offsetFogRange:
            offsetFog = dispatch.offsetFogRange

            _rpD3D9VertexShaderUpdateFogData(desc, dispatch)

        # Update morphing if needed
        if offsetMorphing != dispatch.offsetMorphingCoef:
            interp: "RpInterpolator" = None
            scale: "RwReal" = None

            offsetMorphing = dispatch.offsetMorphingCoef

            interp = &(atomic.interpolator)

            scale = (interp.recipTime) * (interp.position)

            _rpD3D9VertexShaderUpdateMorphingCoef(scale, dispatch)

        RWASSERT(privateData.meshRenderCallback != None)
        privateData.meshRenderCallback(resEntryHeader, instancedData, desc, dispatch)

        # Move onto the next instancedData
        instancedData.vertexShader = None

        instancedData += 1

    RWASSERT(privateData.endCallback != None)
    privateData.endCallback(atomic, rpATOMIC, desc)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    # #ifdef RWMETRICS
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
    # #endif

    RWRETURN(True)

#
# D3D9VertexShaderAtomicAllInOnePipelineInit
RwBool: "static" = None
def D3D9VertexShaderAtomicAllInOnePipelineInit(node):
    instanceData: "_rxD3D9VertexShaderInstanceNodeData" = None

    RWFUNCTION(RWSTRING("D3D9VertexShaderAtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.instanceCallback = D3D9AtomicDefaultInstanceCallback
    instanceData.beginCallback = _rxD3D9VertexShaderDefaultBeginCallBack
    instanceData.lightingCallback = _rxD3D9VertexShaderDefaultLightingCallBack
    instanceData.getmaterialshaderCallback = _rxD3D9VertexShaderDefaultGetMaterialShaderCallBack
    instanceData.meshRenderCallback = _rxD3D9VertexShaderDefaultMeshRenderCallBack
    instanceData.endCallback = _rxD3D9VertexShaderDefaultEndCallBack

    RWRETURN(True)

# #ifdef RWD3D9_USE_VERTEXSHADER_PIPELINE
#
# \ingroup worldextensionsd3d9
# \ref RxNodeDefinitionGetD3D9VertexShaderAtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Atomic version of PowerPipe using vertex shaders. This is especially
# useful if you overload the default pipeline with your
# own.
#
# \return The \ref RxNodeDefinition pointer.
#
# \see RxD3D9AllInOneSetLightingCallBack
# \see RxD3D9AllInOneGetLightingCallBack
# \see RxD3D9AllInOneSetRenderCallBack
# \see RxD3D9AllInOneGetRenderCallBack
#
RxNodeDefinition *
def RxNodeDefinitionGetD3D9VertexShaderAtomicAllInOne():

    _AtomicInstance_csl = "nodeD3D9VertexShaderAtomicAllInOne.csl"

    nodeD3D9VertexShaderAtomicAllInOneCSL = [ /* */
    _AtomicInstance_csl, /* Name */
    { /* Nodemethods */
    _rxD3D9VertexShaderAtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D9VertexShaderAtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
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
len(_rxD3D9VertexShaderInstanceNodeData), /* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWAPIFUNCTION(RxNodeDefinitionGetD3D9VertexShaderAtomicAllInOne): ...

def RWRETURN(nodeD3D9VertexShaderAtomicAllInOneCSL): ...
# #endif
