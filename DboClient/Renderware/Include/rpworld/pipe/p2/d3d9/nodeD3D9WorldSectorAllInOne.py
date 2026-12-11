# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/nodeD3D9WorldSectorAllInOne.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/nodeD3D9WorldSectorAllInOne.c` (1139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D9WorldSectorAllInOne.c                                   *
# *
# purpose:                                                                 *
# *

#
# includes

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from D3D9pipe import *  # noqa: F403 (it is fine)
from D3D9lights import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)

from d3d9vertexdeclaration import *  # noqa: F403 (it is fine)
from d3d9usage import *  # noqa: F403 (it is fine)
from d3d9vertexshader import *  # noqa: F403 (it is fine)
from d3d9vertexshaderutils import *  # noqa: F403 (it is fine)

from nodeD3D9WorldSectorAllInOne import *  # noqa: F403 (it is fine)

#
# Local defines

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

#
# Global variables

#
# Local global variable


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# D3D9WorldSectorDefaultLightingCallback
#
# Purpose:   Enable lights.  If any lights are present they will be set and
# lighting will be enabled.
#
# On entry:  object - Pointer to the world sectors object to apply lighting to.
# .
# On exit :
void: "static" = None
def D3D9WorldSectorDefaultLightingCallback(object):
    flags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9WorldSectorDefaultLightingCallback"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    flags = RpWorldGetFlags(RWSRCGLOBAL(curWorld))
    if flags & rxGEOMETRY_LIGHT:
        sector: "RpWorldSector" = None
        RwLLLink *curLight, *endLight
        lighting = False

        sector = object

        #
        # Global lights, (Directional & Ambient)
        lighting |= _rwD3D9LightsGlobalEnable(rpLIGHTLIGHTWORLD)

        #
        # Local Lights, (Point, Soft & Soft spot)

        # Increase the marker !
        RWSRCGLOBAL(lightFrame)++

        # Lights in the sector
        curLight = rwLinkListGetFirstLLLink(sector.lightsInWorldSector)
        endLight = rwLinkListGetTerminator(sector.lightsInWorldSector)

        while curLight != endLight:
            lightTie: "RpLightTie" = None

            lightTie = rwLLLinkGetData(curLight, RpLightTie, lightInWorldSector)

            # NB lightTie may actually be a dummyTie from a enclosing ForAll

            # Check to see if the light is set to light worlds
            if lightTie.light and (rwObjectTestFlags(lightTie.light, rpLIGHTLIGHTWORLD)):
                # Setup light
                lighting |= _rwD3D9LightLocalEnable(lightTie.light)

            # Next
            curLight = rwLLLinkGetNext(curLight)

        # Disable all unwanted lights and activate lighting if needed
        _rwD3D9LightsEnable(lighting, rwSECTORATOMIC)
    else:
        # Disable all lights
        _rwD3D9LightsEnable(False, rwSECTORATOMIC)

    RWRETURNVOID()

#
# D3D9WorldSectorDefaultInstanceCallback
#
# Purpose:   To write vertex data into a locked vertex buffer
#
# On entry:
#
# On exit :
RwBool: "static" = None
def D3D9WorldSectorDefaultInstanceCallback(object, resEntryHeader, __RWUNUSED__):
    declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
    RwUInt32 declarationIndex, offset
    sector: "RpWorldSector" = None
    flags: "RpGeometryFlag" = None
    usageFlags: "RpD3D9WorldSectorUsageFlag" = None
    vertexStream: "RxD3D9VertexStream" = None
    vbSize: "RwUInt32" = None
    lockedVertexBuffer: "RwUInt8" = None
    pos: "RwV3d" = None
    numMeshes: "RwUInt32" = None
    instancedData: "RxD3D9InstanceData" = None

    RWFUNCTION(RWSTRING("D3D9WorldSectorDefaultInstanceCallback"))

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    # 2005.3.31 gemani
    resEntryHeader.isLive = 0

    sector = object
    flags = (RpGeometryFlag)
    RpWorldGetFlags(RWSRCGLOBAL(curWorld))

    usageFlags = RpD3D9WorldSectorGetUsageFlags(sector)

    resEntryHeader.totalNumVertex = sector.numVertices

    vertexStream = &(resEntryHeader.vertexStream[0])

    #
    # Calculate the stride of the vertex if set to the default value of -1
    declarationIndex = 0
    offset = 0

    # Positions
    declaration[declarationIndex].Stream = 0
    declaration[declarationIndex].Offset = offset
    declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
    declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
    declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
    declaration[declarationIndex].UsageIndex = 0
    declarationIndex += 1
    offset += len(RwV3d)
    vertexStream.stride = len(RwV3d)
    vertexStream.geometryFlags = rpGEOMETRYLOCKVERTICES

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset

        if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
            declaration[declarationIndex].Type = D3DDECLTYPE_DEC3N
            offset += len(RwUInt32)
            vertexStream.stride += len(RwUInt32)
        else:
            declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
            offset += len(RwV3d)
            vertexStream.stride += len(RwV3d)

        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_NORMAL
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        vertexStream.geometryFlags |= rpGEOMETRYLOCKNORMALS

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwRGBA)
        vertexStream.stride += len(RwRGBA)
        vertexStream.geometryFlags |= rpGEOMETRYLOCKPRELIGHT

    # Texture coordinates
    if flags & (rxGEOMETRY_TEXTURED | rpWORLDTEXTURED2):
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT2
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwV2d)
        vertexStream.stride += len(RwV2d)
        vertexStream.geometryFlags |= rpGEOMETRYLOCKTEXCOORDS1

    if flags & rpWORLDTEXTURED2:
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT2
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
        declaration[declarationIndex].UsageIndex = 1
        declarationIndex += 1
        offset += len(RwV2d)
        vertexStream.stride += len(RwV2d)
        vertexStream.geometryFlags |= rpGEOMETRYLOCKTEXCOORDS2

    if usageFlags & rpD3D9WORLDSECTORUSAGE_CREATETANGENTS:
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset

        if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
            declaration[declarationIndex].Type = D3DDECLTYPE_DEC3N
            offset += len(RwUInt32)
            vertexStream.stride += len(RwUInt32)
        else:
            declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
            offset += len(RwV3d)
            vertexStream.stride += len(RwV3d)

        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TANGENT
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1

    declaration[declarationIndex].Stream = 0xFF
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
    declaration[declarationIndex].Method = 0
    declaration[declarationIndex].Usage = 0
    declaration[declarationIndex].UsageIndex = 0

    #
    # Set the vertex shader flags
    RwD3D9CreateVertexDeclaration(declaration, &(resEntryHeader.vertexDeclaration))

    #
    # Create the vertex buffer
    vbSize = (vertexStream.stride) * (resEntryHeader.totalNumVertex)

    vertexStream.managed = True

    if False == RwD3D9CreateVertexBuffer(vertexStream.stride, vbSize, vertexStream.vertexBuffer, vertexStream.offset):
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURN(False)

    # Fix base index
    resEntryHeader.useOffsets = False

    numMeshes = resEntryHeader.numMeshes
    instancedData = (resEntryHeader + 1)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        instancedData.baseIndex = instancedData.minVert +
        (vertexStream.offset / vertexStream.stride)

        instancedData += 1
    while numMeshes -= 1:

        #
        # Lock the vertex buffer
        IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, vbSize, lockedVertexBuffer, 0)

    declarationIndex = 0
    offset = 0

    # Positions
    pos = (sector.vertices)

    offset += _rpD3D9VertexDeclarationInstV3d(declaration[declarationIndex].Type, lockedVertexBuffer + offset, pos, resEntryHeader.totalNumVertex, vertexStream.stride)

    declarationIndex += 1

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        normal: "RpVertexNormal" = None

        normal = (sector.normals)

        offset += _rpD3D9VertexDeclarationInstV3dComp(declaration[declarationIndex].Type, lockedVertexBuffer + offset, normal, resEntryHeader.totalNumVertex, vertexStream.stride)

        declarationIndex += 1

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        color: "RwRGBA" = None
        stride: "RwUInt32" = None

        color = (sector.preLitLum)
        stride = vertexStream.stride

        numMeshes = resEntryHeader.numMeshes
        instancedData = (resEntryHeader + 1)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            instancedData.vertexAlpha =
            _rpD3D9VertexDeclarationInstColor(lockedVertexBuffer + offset + ((instancedData.minVert) * stride), color + instancedData.minVert, instancedData.numVertices, stride)


            instancedData += 1
        while numMeshes -= 1:

            declarationIndex += 1
        offset += len(RwUInt32)
    else:
        numMeshes = resEntryHeader.numMeshes
        instancedData = (resEntryHeader + 1)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            instancedData.vertexAlpha = False

            instancedData += 1
        while numMeshes -= 1:
            pass  # TODO(snake): port the rest of this

        # Texture coordinates
        if flags & (rxGEOMETRY_TEXTURED | rpWORLDTEXTURED2):
            texCoord: "RwV2d" = None

            texCoord = (sector.texCoords[0])

            offset += _rpD3D9VertexDeclarationInstV2d(declaration[declarationIndex].Type, lockedVertexBuffer + offset, texCoord, resEntryHeader.totalNumVertex, vertexStream.stride)

            declarationIndex += 1

    if flags & rpWORLDTEXTURED2:
        texCoord: "RwV2d" = None

        texCoord = (sector.texCoords[1])

        offset += _rpD3D9VertexDeclarationInstV2d(declaration[declarationIndex].Type, lockedVertexBuffer + offset, texCoord, resEntryHeader.totalNumVertex, vertexStream.stride)

        declarationIndex += 1

    if usageFlags & rpD3D9WORLDSECTORUSAGE_CREATETANGENTS:
        normal: "RpVertexNormal" = None
        texCoord: "RwTexCoords" = None

        pos = (sector.vertices)

        normal = (sector.normals)

        if flags & rpWORLDTEXTURED2:
            texCoord = (sector.texCoords[1])
        else:
            texCoord = (sector.texCoords[0])

        offset += _rpD3D9VertexDeclarationInstTangent(declaration[declarationIndex].Type, lockedVertexBuffer + offset, pos, None, normal, texCoord, resEntryHeader, vertexStream.stride , sector.mesh )

        declarationIndex += 1

    RWASSERT(offset == vertexStream.stride)

    #
    # Unlock the vertex buffer
    IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

    # 2005.3.31 gemani
    resEntryHeader.isLive = 1

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURN(True)

#
# D3D9WorldSectorAllInOneNode
RwBool: "static" = None
def D3D9WorldSectorAllInOneNode(self, params):
    sector: "RpWorldSector" = None
    repEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    worldFlags: "RwUInt32" = None
    privateData: "_rxD3D9InstanceNodeData" = None
    numMeshes: "RwInt32" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None

    RWFUNCTION(RWSTRING("D3D9WorldSectorAllInOneNode"))
    RWASSERT(None != self)
    RWASSERT(None != params)

    sector = RxPipelineNodeParamGetData(params)
    RWASSERT(None != sector)

    privateData = self.privateData

    # If there ain't vertices, we cain't make packets...
    if sector.numVertices <= 0:
        # Don't execute the rest of the pipeline
        RWRETURN(True)

    meshHeader = sector.mesh
    numMeshes = meshHeader.numMeshes

    # Early out if no meshes
    if numMeshes <= 0:
        # If the app wants to use plugin data to make packets, it
        # should use its own instancing function. If we have verts
        # here, we need meshes too in order to build a packet.
        RWRETURN(True)

    repEntry = sector.repEntry

    worldFlags = RpWorldGetFlags(RWSRCGLOBAL(curWorld))

    # if we have native data, don't even look at instancing
    if not (rpWORLDNATIVE & worldFlags):
        # If the meshes have changed we should re-instance
        if repEntry:
            resEntryHeader = (repEntry + 1)

            if resEntryHeader.serialNumber != meshHeader.serialNum:
                # Destroy resources to force reinstance
                RwResourcesFreeResEntry(repEntry)
                repEntry = None

        # Check to see if a resource entry already exists
        if repEntry:
            # Nothing changed and we have a repEntry so use it
            RwResourcesUseResEntry(repEntry)
        else:
            #
            # Create vertex buffers and instance
            repEntry = _rxD3D9Instance(sector, sector, rwSECTORATOMIC, sector.repEntry, meshHeader, privateData.instanceCallback, (rpWORLDNATIVEINSTANCE & worldFlags) != 0)
            if not repEntry:
                RWRETURN(False)

    #
    # Early out of rendering if we're really preinstancing
    # - might be doing this on a loading screen for example...
    if rpWORLDNATIVEINSTANCE & worldFlags:
        RWRETURN(True)

    resEntryHeader = (repEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #
    # Set up lights here, (for now at least)
    if privateData.lightingCallback:
        privateData.lightingCallback(sector)

    #
    # Set the world transform

    # Set an identity matrix
    RwD3D9SetTransformWorld(None)

    RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)

    #
    # Render
    if privateData.renderCallback:
        privateData.renderCallback(repEntry, sector, rwSECTORATOMIC, worldFlags)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    # #ifdef RWMETRICS  (preprocessor? i barely know her)
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpWorldSectorGetNumVertices(sector)
    RWSRCGLOBAL(metrics).numTriangles += RpWorldSectorGetNumTriangles(sector)
    # #endif

    RWRETURN(True)

#
# D3D9WorldSectorAllInOnePipelineInit
RwBool: "static" = None
def D3D9WorldSectorAllInOnePipelineInit(node):
    instanceData: "_rxD3D9InstanceNodeData" = None

    RWFUNCTION(RWSTRING("D3D9WorldSectorAllInOnePipelineInit"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    # Default instance callback
    instanceData.instanceCallback = (D3D9WorldSectorDefaultInstanceCallback)

    # Default reinstance callback
    instanceData.reinstanceCallback = None

    # Default lighting callback
    instanceData.lightingCallback = (D3D9WorldSectorDefaultLightingCallback)

    # No execution callback
    instanceData.renderCallback = (_rxD3D9DefaultRenderCallback)

    RWRETURN(True)


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup worldextensionsd3d9
# \ref RxNodeDefinitionGetD3D9WorldSectorAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the world sector version of PowerPipe. This is especially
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
def RxNodeDefinitionGetD3D9WorldSectorAllInOne():
    _D3D9ObjWorldSectorAllInOne_csl = RWSTRING("nodeD3D9WorldSectorAllInOne.csl")

    nodeD3D9WorldSectorAllInOneCSL = [ /* */
    _D3D9ObjWorldSectorAllInOne_csl, /* Name */
    { /* Nodemethods */
    D3D9WorldSectorAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D9WorldSectorAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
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

def RWAPIFUNCTION(RxNodeDefinitionGetD3D9WorldSectorAllInOne): ...

def RWRETURN(nodeD3D9WorldSectorAllInOneCSL): ...

#
# _rxD3D9VertexShaderWorldSectorAllInOneNode
RwBool
_rxD3D9VertexShaderWorldSectorAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)
    privateData: "_rxD3D9VertexShaderInstanceNodeData" = None
    sector: "RpWorldSector" = None
    repEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    worldFlags: "RwUInt32" = None
    numMeshes: "RwInt32" = None

    dispatch: "_rpD3D9VertexShaderDispatchDescriptor" = None
    desc: "_rpD3D9VertexShaderDescriptor" = None

    shaderConstantPtr: "RwV4d" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    shaderConstantCount: "RwUInt32" = None
    lastAmbientCoef = 1.
    lastDiffuseCoef = 1.
    color: "RwUInt32" = None
    offsetMaterialColor = 0xff
    offsetMorphing = 0xff
    offsetFog = 0xff

    RWFUNCTION(RWSTRING("_rxD3D9VertexShaderWorldSectorAllInOneNode"))
    RWASSERT(None != self)
    RWASSERT(None != params)

    privateData = self.privateData

    sector = RxPipelineNodeParamGetData(params)
    RWASSERT(None != sector)

    # If there ain't vertices, we cain't make packets...
    if sector.numVertices <= 0:
        # Don't execute the rest of the pipeline
        RWRETURN(True)

    meshHeader = sector.mesh
    numMeshes = meshHeader.numMeshes

    # Early out if no meshes
    if numMeshes <= 0:
        # If the app wants to use plugin data to make packets, it
        # should use its own instancing function. If we have verts
        # here, we need meshes too in order to build a packet.
        RWRETURN(True)

    repEntry = sector.repEntry

    worldFlags = RpWorldGetFlags(RWSRCGLOBAL(curWorld))

    # if we have native data, don't even look at instancing
    if not (rpWORLDNATIVE & worldFlags):
        # If the meshes have changed we should re-instance
        if repEntry:
            resEntryHeader = (repEntry + 1)

            if resEntryHeader.serialNumber != meshHeader.serialNum:
                # Destroy resources to force reinstance
                RwResourcesFreeResEntry(repEntry)
                repEntry = None

        # Check to see if a resource entry already exists
        if repEntry:
            # Nothing changed and we have a repEntry so use it
            RwResourcesUseResEntry(repEntry)
        else:
            #
            # Create vertex buffers and instance
            repEntry = _rxD3D9Instance(sector, sector, rwSECTORATOMIC, sector.repEntry, meshHeader, privateData.instanceCallback, (rpWORLDNATIVEINSTANCE & worldFlags) != 0)
            if not repEntry:
                RWRETURN(False)

    #
    # Early out of rendering if we're really preinstancing
    # - might be doing this on a loading screen for example...
    if rpWORLDNATIVEINSTANCE & worldFlags:
        RWRETURN(True)

    resEntryHeader = (repEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    if not resEntryHeader.isLive:
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURN(True)
    #<@

    #
    # Dispatch sector
    RWASSERT(privateData.beginCallback != None)
    privateData.beginCallback(sector, rwSECTORATOMIC, desc)

    # Set clipping
    RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    # Prepare matrix calculations
    _rwD3D9VSSetActiveWorldMatrix(None)

    shaderConstantPtr = _rxD3D9VertexShaderConstants

    _rwD3D9VSGetComposedTransformMatrix(shaderConstantPtr)
    shaderConstantPtr += 4

    RWASSERT(privateData.lightingCallback != None)
    shaderConstantPtr = privateData.lightingCallback(sector, rwSECTORATOMIC, shaderConstantPtr, desc)

    # Do I need to remove lights in order to make it work?
    shaderConstantCount = _rpD3D9GetNumConstantsUsed(desc)

    if shaderConstantCount > (_rwD3D9VertexShaderMaxConstants - 10):
        /* 10 to be safe */
        # #ifdef RWDEBUG
        LastSector = None

        if LastSector != sector:
            buffer = [None] * 512  # was RwChar[512]

            LastSector = sector

            rwsprintf(buffer, "\n\nThere are too many lights:\n" "   Directional lights: %d\n" "   Point lights: %d\n" "   Spot lights: %d\n" "   Fog: %s\n" "   Material color: %s\n", desc.numDirectionalLights, desc.numPointLights, desc.numSpotLights, (desc.fogMode ? "On" : "Off"), (desc.modulateMaterial ? "On" : "Off"))

            RwDebugSendMessage(rwDEBUGMESSAGE, "_rxD3D9VertexShaderWorldSectorAllInOneNode", buffer)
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
            /* 10 to be safe */

    # upload shared vertex shader constants
    RwD3D9SetVertexShaderConstant(0, _rxD3D9VertexShaderConstants, (shaderConstantPtr - _rxD3D9VertexShaderConstants))

    # Get header
    resEntryHeader = (repEntry + 1)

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

        RWASSERT(privateData.meshRenderCallback != None)
        privateData.meshRenderCallback(resEntryHeader, instancedData, desc, dispatch)

        # Remove vertex shader just in case
        instancedData.vertexShader = None

        # Move onto the next instancedData
        instancedData += 1

    RWASSERT(privateData.endCallback != None)
    privateData.endCallback(sector, rwSECTORATOMIC, desc)

    # #ifdef RWMETRICS
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpWorldSectorGetNumVertices(sector)
    RWSRCGLOBAL(metrics).numTriangles += RpWorldSectorGetNumTriangles(sector)
    # #endif

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURN(True)

#
# D3D9VertexShaderWorldSectorAllInOnePipelineInit
RwBool: "static" = None
def D3D9VertexShaderWorldSectorAllInOnePipelineInit(node):
    instanceData: "_rxD3D9VertexShaderInstanceNodeData" = None

    RWFUNCTION(RWSTRING("D3D9VertexShaderWorldSectorAllInOnePipelineInit"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    instanceData.instanceCallback = D3D9WorldSectorDefaultInstanceCallback
    instanceData.beginCallback = _rxD3D9VertexShaderDefaultBeginCallBack
    instanceData.lightingCallback = _rxD3D9VertexShaderDefaultLightingCallBack
    instanceData.getmaterialshaderCallback = _rxD3D9VertexShaderDefaultGetMaterialShaderCallBack
    instanceData.meshRenderCallback = _rxD3D9VertexShaderDefaultMeshRenderCallBack
    instanceData.endCallback = _rxD3D9VertexShaderDefaultEndCallBack

    RWRETURN(True)


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# #ifdef RWD3D9_USE_VERTEXSHADER_PIPELINE
#
# \ingroup worldextensionsd3d9
# \ref RxNodeDefinitionGetD3D9VertexShaderWorldSectorAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the world sector version of PowerPipe using vertex shaders. This is especially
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
def RxNodeDefinitionGetD3D9VertexShaderWorldSectorAllInOne():
    _D3D9ObjVertexShaderWorldSectorAllInOne_csl = "nodeD3D9VertexShaderWorldSectorAllInOne.csl"

    nodeD3D9VertexShaderWorldSectorAllInOneCSL = [ /* */
    _D3D9ObjVertexShaderWorldSectorAllInOne_csl, /* Name */
    { /* Nodemethods */
    _rxD3D9VertexShaderWorldSectorAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D9VertexShaderWorldSectorAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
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

def RWAPIFUNCTION(RxNodeDefinitionGetD3D9VertexShaderWorldSectorAllInOne): ...

def RWRETURN(nodeD3D9VertexShaderWorldSectorAllInOneCSL): ...
# #endif
