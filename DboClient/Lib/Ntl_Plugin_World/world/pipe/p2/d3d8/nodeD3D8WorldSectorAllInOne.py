# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/nodeD3D8WorldSectorAllInOne.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/nodeD3D8WorldSectorAllInOne.c` (566 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D8WorldSectorAllInOne.c                                   *
# *
# purpose:                                                                 *
# *

#
# includes

import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from D3D8pipe import *  # noqa: F403 (it is fine)
from D3D8lights import *  # noqa: F403 (it is fine)

from wrldpipe import *  # noqa: F403 (it is fine)

from D3D8VertexBufferManager import *  # noqa: F403 (it is fine)

from nodeD3D8WorldSectorAllInOne import *  # noqa: F403 (it is fine)

#
# Local defines

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0/ 255.0 */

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
# D3D8WorldSectorDefaultLightingCallback
#
# Purpose:   Enable lights.  If any lights are present they will be set and
# lighting will be enabled.
#
# On entry:  object - Pointer to the world sectors object to apply lighting to.
# .
# On exit :
void: "static" = None
def D3D8WorldSectorDefaultLightingCallback(object):
    flags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8WorldSectorDefaultLightingCallback"))

    flags = RpWorldGetFlags(RWSRCGLOBAL(curWorld))
    if flags & rxGEOMETRY_LIGHT:
        sector: "RpWorldSector" = None
        RwLLLink *curLight, *endLight
        lighting = False

        sector = object

        #
        # Global lights, (Directional & Ambient)
        lighting |= _rwD3D8LightsGlobalEnable(rpLIGHTLIGHTWORLD)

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
                lighting |= _rwD3D8LightLocalEnable(lightTie.light)

            # Next
            curLight = rwLLLinkGetNext(curLight)

        # Disable all unwanted lights and activate lighting if needed
        _rwD3D8LightsEnable(lighting, rwSECTORATOMIC)
    else:
        # Disable all lights
        _rwD3D8LightsEnable(False, rwSECTORATOMIC)

    RWRETURNVOID()

#
# D3D8WorldSectorDefaultInstanceCallback
#
# Purpose:   To write vertex data into a locked vertex buffer
#
# On entry:
#
# On exit :
RwBool: "static" = None
def D3D8WorldSectorDefaultInstanceCallback(object, instancedData, __RWUNUSED__):
    sector: "RpWorldSector" = None
    flags: "RpGeometryFlag" = None
    numVertices: "RwUInt32" = None
    vbSize: "RwUInt32" = None
    offset: "RwInt32" = None
    fvfFlags: "RwUInt32" = None
    lockedVertexBuffer: "RwUInt8" = None
    vertexBuffer: "RwUInt8" = None
    pos: "RwV3d" = None

    RWFUNCTION(RWSTRING("D3D8WorldSectorDefaultInstanceCallback"))

    sector = object
    flags = (RpGeometryFlag)
    RpWorldGetFlags(RWSRCGLOBAL(curWorld))

    #
    # Calculate the stride of the vertex if set to the default value of -1

    # Positions
    instancedData.stride = len(RwV3d)
    fvfFlags = D3DFVF_XYZ

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        instancedData.stride += len(RwV3d)
        fvfFlags |= D3DFVF_NORMAL

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        instancedData.stride += len(RwRGBA)
        fvfFlags |= D3DFVF_DIFFUSE

    # Texture coordinates
    if flags & rxGEOMETRY_TEXTURED:
        instancedData.stride += len(RwTexCoords)
        fvfFlags |= (D3DFVF_TEX1 | D3DFVF_TEXCOORDSIZE2(0))
    elif flags & rpWORLDTEXTURED2:
        instancedData.stride += (len(RwTexCoords) << 1)
        fvfFlags |= (D3DFVF_TEX2 | D3DFVF_TEXCOORDSIZE2(0) | D3DFVF_TEXCOORDSIZE2(1))

    #
    # Create the vertex buffer
    vbSize = instancedData.stride * instancedData.numVertices

    instancedData.managed = True

    if False == _rxD3D8VertexBufferManagerCreate(fvfFlags, vbSize, instancedData.vertexBuffer, instancedData.baseIndex):
        RWRETURN(False)

    #
    # Lock the vertex buffer
    IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, vbSize, lockedVertexBuffer, 0)

    # Positions
    pos = (const RwV3d *)&sector.vertices[instancedData.minVert]

    vertexBuffer = lockedVertexBuffer
    numVertices = instancedData.numVertices
    while numVertices -= 1:
        *(vertexBuffer) = *pos
        vertexBuffer += instancedData.stride
        pos += 1

    offset = len(RwV3d)

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        normal: "RpVertexNormal" = None

        normal = (((sector.normals[instancedData.minVert])))

        vertexBuffer = lockedVertexBuffer + offset
        numVertices = instancedData.numVertices
        while numVertices -= 1:
            RPV3DFROMVERTEXNORMAL(*(vertexBuffer), *normal)
            vertexBuffer += instancedData.stride
            normal += 1

        offset += len(RwV3d)

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        color: "RwRGBA" = None
        matColor: "RwRGBA" = None
        alpha: "RwUInt32" = None

        color = (((sector.preLitLum[instancedData.minVert])))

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

                vertexBuffer += instancedData.stride
                color += 1
        else:
            while numVertices -= 1:
                *(vertexBuffer) = ((color.alpha << 24) |
                (color.red << 16) |
                (color.green << 8) |
                (color.blue))

                # Does the pre-light contain alpha
                alpha &= color.alpha

                vertexBuffer += instancedData.stride
                color += 1

        instancedData.vertexAlpha = (alpha != 0xff)

        offset += len(RwUInt32)
    else:
        instancedData.vertexAlpha = False

    # Texture coordinates
    if flags & rxGEOMETRY_TEXTURED:
        texCoord: "RwTexCoords" = None

        texCoord = (((sector.texCoords[0][instancedData.minVert])))

        vertexBuffer = lockedVertexBuffer + offset
        numVertices = instancedData.numVertices
        while numVertices -= 1:
            *(vertexBuffer) = *texCoord
            vertexBuffer += instancedData.stride
            texCoord += 1
    elif flags & rpWORLDTEXTURED2:
        texCoord1: "RwTexCoords" = None
        texCoord2: "RwTexCoords" = None

        texCoord1 = (((sector.texCoords[0][instancedData.minVert])))
        texCoord2 = (((sector.texCoords[1][instancedData.minVert])))

        vertexBuffer = lockedVertexBuffer + offset
        numVertices = instancedData.numVertices
        while numVertices -= 1:
            *(vertexBuffer) = *texCoord1
            texCoord1 += 1

            *((vertexBuffer) + 1) = *texCoord2
            texCoord2 += 1

            vertexBuffer += instancedData.stride

    #
    # Unlock the vertex buffer
    IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

    #
    # Set the vertex shader flags
    instancedData.vertexShader = fvfFlags

    RWRETURN(True)

#
# D3D8WorldSectorAllInOneNode
RwBool: "static" = None
def D3D8WorldSectorAllInOneNode(self, params):
    sector: "RpWorldSector" = None
    repEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    worldFlags: "RwUInt32" = None
    privateData: "_rxD3D8InstanceNodeData" = None
    numMeshes: "RwInt16" = None

    RWFUNCTION(RWSTRING("D3D8WorldSectorAllInOneNode"))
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
            resEntryHeader: "RxD3D8ResEntryHeader" = None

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
            repEntry = _rxD3D8Instance(sector, sector, sector.repEntry, meshHeader, privateData.instanceCallback, (rpWORLDNATIVEINSTANCE & worldFlags) != 0)
            if not repEntry:
                RWRETURN(False)

    #
    # Early out of rendering if we're really preinstancing
    # - might be doing this on a loading screen for example...
    if rpWORLDNATIVEINSTANCE & worldFlags:
        RWRETURN(True)

    #
    # Set up lights here, (for now at least)
    if privateData.lightingCallback:
        privateData.lightingCallback(sector)

    #
    # Set the world transform

    # Set an identity matrix
    RwD3D8SetTransformWorld(None)

    RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)

    #
    # Render
    if privateData.renderCallback:
        privateData.renderCallback(repEntry, sector, rwSECTORATOMIC, worldFlags)

    # #ifdef RWMETRICS  (preprocessor? i barely know her)
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpWorldSectorGetNumVertices(sector)
    RWSRCGLOBAL(metrics).numTriangles += RpWorldSectorGetNumTriangles(sector)
    # #endif

    RWRETURN(True)

#
# D3D8WorldSectorAllInOnePipelineInit
RwBool: "static" = None
def D3D8WorldSectorAllInOnePipelineInit(node):
    instanceData: "_rxD3D8InstanceNodeData" = None

    RWFUNCTION(RWSTRING("D3D8WorldSectorAllInOnePipelineInit"))

    instanceData = node.privateData

    # Assert pipeline node private data pointer != NULL
    RWASSERT(None != instanceData)

    # Default instance callback
    instanceData.instanceCallback = (D3D8WorldSectorDefaultInstanceCallback)

    # Default reinstance callback
    instanceData.reinstanceCallback = None

    # Default lighting callback
    instanceData.lightingCallback = (D3D8WorldSectorDefaultLightingCallback)

    # No execution callback
    instanceData.renderCallback = (_rxD3D8DefaultRenderCallback)

    RWRETURN(True)


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup worldextensionsd3d8
# \ref RxNodeDefinitionGetD3D8WorldSectorAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the world sector version of PowerPipe. This is especially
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
def RxNodeDefinitionGetD3D8WorldSectorAllInOne():
    _D3D8ObjWorldSectorAllInOne_csl = "nodeD3D8WorldSectorAllInOne.csl"

    nodeD3D8WorldSectorAllInOneCSL = [ /* */
    _D3D8ObjWorldSectorAllInOne_csl, /* Name */
    { /* Nodemethods */
    D3D8WorldSectorAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    D3D8WorldSectorAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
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

def RWAPIFUNCTION(RxNodeDefinitionGetD3D8WorldSectorAllInOne): ...

def RWRETURN(nodeD3D8WorldSectorAllInOneCSL): ...
