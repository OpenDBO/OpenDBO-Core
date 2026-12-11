# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9.c` (1795 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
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

from x86matbl import *  # noqa: F403 (it is fine)

# #if !defined(NOSSEASM)  (preprocessor? i barely know her)
from ssematbl import *  # noqa: F403 (it is fine)
# #endif

from skind3d9generic import *  # noqa: F403 (it is fine)
from skind3d9instance import *  # noqa: F403 (it is fine)

def _rwD3D9RenderStateVertexAlphaEnable(enable) -> "RwBool": ...

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

RENDERFLAGS_HAS_TEXTURE = 1
RENDERFLAGS_HAS_TFACTOR = 2

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

SkinGlobals _rpSkinGlobals =
    0,
    0,
    0,
    0,
    None,
    { /* SkinGlobalPlatform platform */
        None, /* rpSKIND3D9PIPELINEGENERIC */
        None, /* rpSKIND3D9PIPELINEMATFX */
        None, /* rpSKIND3D9PIPELINETOON */
        None, /* rpSKIND3D9PIPELINEMATFXTOON */
    ,
    None, /* Last hierarchy used */
    0, /* Last render frame */
    None, /* Last frame used */
    False, /* Hardware T&L */
    False, /* Hardware VS */
    0, /* Hardware Max NumBones */
    0 /* Hardware Max Num Constants */
,
None

One = 1.
Zero = 0.

_rpD3D9SkinVertexShaderConstants = [None] * 128  # was RwV4d[128]

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

#
# - _rpD3D9SkinMatBlendAtomicRender
#
# - Matrix blending Atomic render function - performs weighted transform of
# an atomic's vertices according to the attached RpSkin data.
#
# - If NOASM=0 then an Intel x86 assembler function is used for matrix blending.
# Otherwise...
#
# - Inputs :   RpAtomic *    A pointer to the atomic.
# - Outputs:   RwBool        TRUE if the atomic has a skin, a hierarchy an
# everything works right
void: "static" = None
_rpD3D9SkinMatBlendAtomicRender(RpAtomic *atomic, RpGeometry *geometry, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    resEntry: "RwResEntry" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    originalVertices: "RwV3d" = None
    originalNormals: "RwV3d" = None
    vertexData: "RwUInt8" = None
    stride: "RwUInt32" = None
    vertexBuffer = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinMatBlendAtomicRender"))
    RWASSERT(None != atomic)
    RWASSERT(None != skin)
    RWASSERT(None != hierarchy)

    # Get instanced data
    if geometry.numMorphTargets != 1:
        resEntry = atomic.repEntry
    else:
        resEntry = geometry.repEntry

    resEntryHeader = (resEntry + 1)

    # Get original vertex information
    originalVertices = (const RwV3d *)
    (geometry.morphTarget.verts)

    if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
        originalNormals = (const RwV3d *)
        (geometry.morphTarget.normals)
    else:
        originalNormals = None

    # Check right vertexbuffer
    vertexData = None

    #@{ Jaewon 20050428
    # resEntry can be null here. I don't know why...==;
    if resEntry:
        pass  # TODO(snake): port the rest of this
        #@} Jaewon
    if True:  # scoped block (python does not have those, so here is an if)
        if _rwD3D9SkinNeedsAManagedVertexBuffer(atomic, resEntryHeader):
            if not resEntryHeader.vertexStream[0].managed:
                _rpD3D9SkinAtomicCreateVertexBuffer(atomic, resEntryHeader, True)

                geometry.lockedSinceLastInst = rpGEOMETRYLOCKALL

            vertexBuffer = resEntryHeader.vertexStream[0].vertexBuffer

            stride = resEntryHeader.vertexStream[0].stride

            IDirect3DVertexBuffer9_Lock( vertexBuffer, resEntryHeader.vertexStream[0].offset, (geometry.numVertices) * stride, vertexData, D3DLOCK_NOSYSLOCK)
        else:
            if resEntryHeader.vertexStream[0].managed:
                _rpD3D9SkinAtomicCreateVertexBuffer(atomic, resEntryHeader, True)

                geometry.lockedSinceLastInst = rpGEOMETRYLOCKALL

            vertexBuffer = resEntryHeader.vertexStream[0].vertexBuffer

            stride = resEntryHeader.vertexStream[0].stride

            if vertexBuffer != None and resEntryHeader.vertexStream[0].offset == 0 and resEntryHeader.vertexStream[0].dynamicLock == False:
                IDirect3DVertexBuffer9_Lock( vertexBuffer, 0, 0, vertexData, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
            else:
                newOffset: "RwUInt32" = None

                # Use Dynamic Lock
                RwD3D9DynamicVertexBufferLock(stride, geometry.numVertices, (void **)&vertexBuffer, (void **)&vertexData, newOffset)

                resEntryHeader.vertexStream[0].vertexBuffer = vertexBuffer

                newOffset = newOffset * stride

                resEntryHeader.vertexStream[0].offset = newOffset

                if resEntryHeader.useOffsets == False:
                    numMeshes: "RwUInt32" = None
                    instancedData: "RxD3D9InstanceData" = None

                    numMeshes = resEntryHeader.numMeshes
                    instancedData = (resEntryHeader + 1)

                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        instancedData.baseIndex = instancedData.minVert + (newOffset / stride)

                        instancedData += 1
                    while numMeshes -= 1:
                        pass  # TODO(snake): port the rest of this

                geometry.lockedSinceLastInst |= resEntryHeader.vertexStream[0].geometryFlags

    if vertexData != None:
        vertices: "RwUInt8" = None
        normals: "RwUInt8" = None

        # Find Destination offset
        vertices = vertexData

        if originalNormals != None:
            normals = vertexData + len(RwV3d)
        else:
            normals = None

        # #if !defined(NOASM)

        # #if !defined(NOSSEASM)
        if _rwIntelSSEsupported():
            matrixArray: "RwMatrix" = None

            matrixArray = _rwD3D9SkinPrepareMatrix(atomic, skin, hierarchy)

            if skin.vertexMaps.maxWeights > 2:
                _rpSkinIntelSSEMatrixBlend(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
            elif skin.vertexMaps.maxWeights > 1:
                _rpSkinIntelSSEMatrixBlend2Weights(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
            else:
                if skin.boneData.numUsedBones == 1:
                    _rpSkinIntelSSEMatrixBlend1Matrix( geometry.numVertices, &(matrixArray[skin.boneData.usedBoneList[0]]), vertices, originalVertices, normals, originalNormals, stride)
                else:
                    _rpSkinIntelSSEMatrixBlend1Weight( geometry.numVertices, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
        else:
            pass  # TODO(snake): port the rest of this
            # #endif  /* !defined(NOSSEASM) */

            # #endif  /* !defined(NOASSM) */
        if True:  # scoped block (python does not have those, so here is an if)
            matrixArray: "_rwD3D9MatrixTransposed" = None

            matrixArray = _rwD3D9SkinPrepareMatrixTransposed(atomic, skin, hierarchy)

            # Vertex blending
            if skin.vertexMaps.maxWeights > 2:
                _rpD3D9SkinGenericMatrixBlend(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
            elif skin.vertexMaps.maxWeights > 1:
                _rpD3D9SkinGenericMatrixBlend2Weights(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
            else:
                if skin.boneData.numUsedBones == 1:
                    _rpD3D9SkinGenericMatrixBlend1Matrix( geometry.numVertices, &(matrixArray[skin.boneData.usedBoneList[0]]), vertices, originalVertices, normals, originalNormals, stride)
                else:
                    _rpD3D9SkinGenericMatrixBlend1Weight( geometry.numVertices, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)

        IDirect3DVertexBuffer9_Unlock(vertexBuffer)

    geometry.lockedSinceLastInst &= ~(rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS)

    RWRETURNVOID()

#
# D3DMATRIXFromRwMatrix
void: "__inline" = None
def D3DMATRIXFromRwMatrix(d, m):
    val = d
    RWFUNCTION(RWSTRING("D3DMATRIXFromRwMatrix"))

    *val += 1 = m.right.x
    *val += 1 = m.up.x
    *val += 1 = m.at.x
    *val += 1 = m.pos.x

    *val += 1 = m.right.y
    *val += 1 = m.up.y
    *val += 1 = m.at.y
    *val += 1 = m.pos.y

    *val += 1 = m.right.z
    *val += 1 = m.up.z
    *val += 1 = m.at.z
    *val += 1 = m.pos.z

    RWRETURNVOID()

#
# _rpD3D9SkinVertexShaderMatrixUpdate
void
_rpD3D9SkinVertexShaderMatrixUpdate(RwV4d *shaderConstants, RpAtomic *atomic, RpSkin *skin)
    hierarchy: "RpHAnimHierarchy" = None
    atomicData: "SkinAtomicData" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinVertexShaderMatrixUpdate"))
    RWASSERT(None != atomic)
    RWASSERT(None != skin)

    # Get the atomic's extension data.
    atomicData = RPSKINATOMICGETDATA(atomic)
    RWASSERT(None != atomicData)

    # Then it's hierarchy.
    hierarchy = atomicData.hierarchy

    if None != hierarchy:
        # We need to distinguish between VS and FFP, so we negate the
        # render frame
        if _rpSkinGlobals.platform.lastHierarchyUsed != hierarchy or _rpSkinGlobals.platform.lastRenderFrame != ~(RWSRCGLOBAL(renderFrame)) or _rpSkinGlobals.platform.lastFrame != RpAtomicGetFrame(atomic):
            result: "RwMatrix" = None
            skinToBone: "RwMatrix" = None

            _rpSkinGlobals.platform.lastHierarchyUsed = hierarchy
            _rpSkinGlobals.platform.lastRenderFrame = ~(RWSRCGLOBAL(renderFrame))
            _rpSkinGlobals.platform.lastFrame = RpAtomicGetFrame(atomic)

            # Get the bone information.
            skinToBone = RpSkinGetSkinToBoneMatrices(skin)
            RWASSERT(None != skinToBone)

            if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:
                inverseLtm: "RwMatrix" = None
                prodMatrix: "RwMatrix" = None
                i: "RwInt32" = None

                frameInfo: "RpHAnimNodeInfo" = None

                # Get the hierarchy's frame information.
                frameInfo = hierarchy.pNodeInfo
                RWASSERT(None != frameInfo)

                # Setup the matrix flags.
                prodMatrix.flags = 0

                # Invert the atomics ltm.
                _rwD3D9VSGetInverseWorldMatrix(inverseLtm)

                for i in range(0, hierarchy.numNodes):
                    frame: "RwFrame" = None
                    ltm: "RwMatrix" = None

                    frame = frameInfo[i].pFrame
                    RWASSERT(None != frame)
                    ltm = RwFrameGetLTM(frame)
                    RWASSERT(None != ltm)

                    RwMatrixMultiply(prodMatrix, skinToBone[i], ltm )

                    RwMatrixMultiply(result, prodMatrix, inverseLtm)

                    D3DMATRIXFromRwMatrix((D3DMATRIX *)&shaderConstants[i * 3], result)
            else:
                matrixArray: "RwMatrix" = None

                matrixArray = hierarchy.pMatrixArray
                RWASSERT(None != matrixArray)

                if hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
                    i: "RwInt32" = None

                    for i in range(0, hierarchy.numNodes):
                        RwMatrixMultiply(result, skinToBone[i], matrixArray[i])

                        D3DMATRIXFromRwMatrix((D3DMATRIX *)&shaderConstants[i * 3], result)
                else:
                    inverseLtm: "RwMatrix" = None
                    tempMatrix: "RwMatrix" = None
                    i: "RwInt32" = None

                    _rwD3D9VSGetInverseWorldMatrix(inverseLtm)

                    for i in range(0, hierarchy.numNodes):
                        RwMatrixMultiply(tempMatrix, skinToBone[i], matrixArray[i])

                        RwMatrixMultiply(result, tempMatrix, inverseLtm)

                        D3DMATRIXFromRwMatrix((D3DMATRIX *)&shaderConstants[i * 3], result)

    RWRETURNVOID()

#
# _rpD3D9SkinVertexShaderAtomicRender
void: "static" = None
_rpD3D9SkinVertexShaderAtomicRender(_rxD3D9SkinVertexShaderNodeData *vertexShaderNode, RpAtomic *atomic, RpGeometry *geometry, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    dispatch: "_rpD3D9VertexShaderDispatchDescriptor" = None
    desc: "_rpD3D9VertexShaderDescriptor" = None
    matrix: "RwMatrix" = None

    shaderConstantPtr: "RwV4d" = None
    resEntry: "RwResEntry" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None

    numMeshes: "RwInt32" = None
    meshBatches: "RwUInt8" = None
    boneBatches: "RwUInt8" = None
    shaderConstantCount: "RwUInt32" = None

    lastAmbientCoef = 1.
    lastDiffuseCoef = 1.
    color: "RwUInt32" = None
    offsetMaterialColor = 0xff
    offsetBoneMatrices = 0xff
    offsetFog = 0xff

    RWFUNCTION(RWSTRING("_rpD3D9SkinVertexShaderAtomicRender"))

    RWASSERT(vertexShaderNode.beginCallback != None)
    vertexShaderNode.beginCallback(atomic, rpATOMIC, desc)

    desc.numWeights = skin.vertexMaps.maxWeights

    # Set clipping
    RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    # Prepare matrix calculations
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    _rwD3D9VSSetActiveWorldMatrix(matrix)

    shaderConstantPtr = _rpD3D9SkinVertexShaderConstants

    _rwD3D9VSGetComposedTransformMatrix(shaderConstantPtr)
    shaderConstantPtr += 4

    RWASSERT(vertexShaderNode.lightingCallback != None)
    shaderConstantPtr = vertexShaderNode.lightingCallback(atomic, rpATOMIC, shaderConstantPtr, desc)

    shaderConstantCount = (shaderConstantPtr - _rpD3D9SkinVertexShaderConstants) / len(RwV4d)

    # upload per atomic shader constants
    RwD3D9SetVertexShaderConstant(0, _rpD3D9SkinVertexShaderConstants, shaderConstantCount)

    _rpD3D9SkinVertexShaderMatrixUpdate(_rpSkinGlobals.matrixCache.aligned, atomic, skin)

    # Get instanced data
    if geometry.numMorphTargets != 1:
        resEntry = atomic.repEntry
    else:
        resEntry = geometry.repEntry

    # Get header
    resEntryHeader = (resEntry + 1)

    #
    # Data shared between meshes
    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    #
    # Set the stream source
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    #
    # Vertex Declaration
    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # Get skin split data
    meshBatches = skin.skinSplitData.meshRLECount
    boneBatches = skin.skinSplitData.meshRLE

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
        RWASSERT(vertexShaderNode.getmaterialshaderCallback != None)
        instancedData.vertexShader = vertexShaderNode.getmaterialshaderCallback(material, desc, dispatch)


        # Do I need to remove lights in order to make it work?
        shaderConstantCount = _rpD3D9GetNumConstantsUsed(desc) +
        skin.platformData.maxNumBones * 3

        if shaderConstantCount > _rpSkinGlobals.platform.maxNumConstants:
            # #ifdef RWDEBUG
            lastskin = None

            if lastskin != skin:
                buffer = [None] * 512  # was RwChar[512]

                lastskin = skin

                rwsprintf(buffer, "\n\nThere are too many bones for this combination of lights and effects:\n" "   Required Vertex Shader constants: %d\n" "   Max Vertex Shader constants: %d\n" "   Bones: %d\n" "   Directional lights: %d\n" "   Point lights: %d\n" "   Spot lights: %d\n" "   Fog: %s\n" "   Material color: %s\n" "   Effect: %d\n" "\n   Use the RtSkinSplit Toolkit to reduce the number of bones.\n", shaderConstantCount, _rpSkinGlobals.platform.maxNumConstants, skin.platformData.maxNumBones, desc.numDirectionalLights, desc.numPointLights, desc.numSpotLights, (desc.fogMode ? "On" : "Off"), (desc.modulateMaterial ? "On" : "Off"), desc.effect)

                RwDebugSendMessage(rwDEBUGMESSAGE, "_rpD3D9SkinVertexShaderAtomicRender", buffer)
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
                    # This should never happend!!!!
                    break

                shaderConstantCount = _rpD3D9GetNumConstantsUsed(desc) +
                skin.platformData.maxNumBones * 3
            while shaderConstantCount > _rpSkinGlobals.platform.maxNumConstants:

                instancedData.vertexShader =
            vertexShaderNode.getmaterialshaderCallback(material, desc, dispatch)

            # Force lights upload
            lastAmbientCoef = 1. - material.surfaceProps.ambient

        if lastAmbientCoef != material.surfaceProps.ambient or lastDiffuseCoef != material.surfaceProps.diffuse:
            _rpD3D9VertexShaderUpdateLightsColors(_rpD3D9SkinVertexShaderConstants + RWD3D9VSCONST_AMBIENT_OFFSET, desc, (material.surfaceProps.ambient) / lastAmbientCoef, (material.surfaceProps.diffuse) / lastDiffuseCoef)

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

        # Upload matrices
        if meshBatches != None:
            matrixArray = _rpSkinGlobals.matrixCache.aligned
            firstBatch = meshBatches[0]
            numBatches = meshBatches[1]
            currentBatch: "RwUInt32" = None

            offsetBoneMatrices = dispatch.offsetBoneMatrices

            meshBatches += 2

            for currentBatch in range(0, numBatches):
                firstBone = boneBatches[(firstBatch + currentBatch) * 2]
                numBones = boneBatches[(firstBatch + currentBatch) * 2 + 1]

                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    RwD3D9SetVertexShaderConstant(offsetBoneMatrices + (skin.skinSplitData.matrixRemapIndices[firstBone] * 3), matrixArray + (firstBone * 3), 3)
                    firstBone += 1
                while numBones -= 1:
                    pass  # TODO(snake): port the rest of this
            else:
                if offsetBoneMatrices != dispatch.offsetBoneMatrices:
                    matrixArray: "RwV4d" = None

                    offsetBoneMatrices = dispatch.offsetBoneMatrices

                    matrixArray = _rpSkinGlobals.matrixCache.aligned

                    if hierarchy.numNodes <= _rpSkinGlobals.platform.maxNumBones:
                        if skin.boneData.numUsedBones < hierarchy.numNodes:
                            numUsedBones = skin.boneData.numUsedBones
                            usedBones = skin.boneData.usedBoneList
                            n = 0

                            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                baseIndex = n

                                while n < numUsedBones - 1 and usedBones[n] + 1 == usedBones[n + 1]:
                                    n += 1
                                n += 1

                                RwD3D9SetVertexShaderConstant(offsetBoneMatrices + usedBones[baseIndex] * 3, (matrixArray + usedBones[baseIndex] * 3), (n - baseIndex) * 3)
                            while n < numUsedBones:
                                pass  # TODO(snake): port the rest of this
                            else:
                                RwD3D9SetVertexShaderConstant(offsetBoneMatrices, matrixArray, (hierarchy.numNodes) * 3)
                    else:
                        numUsedBones = skin.boneData.numUsedBones
                        usedBones = skin.boneData.usedBoneList
                        n = 0

                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            baseIndex = n

                            while n < (numUsedBones - 1) and (usedBones[n] + 1) == usedBones[n + 1]:
                                n += 1
                            n += 1

                            RwD3D9SetVertexShaderConstant(offsetBoneMatrices + baseIndex * 3, (matrixArray + usedBones[baseIndex] * 3), (n - baseIndex) * 3)
                        while n < numUsedBones:
                            pass  # TODO(snake): port the rest of this

            RWASSERT(vertexShaderNode.meshRenderCallback != None)
        vertexShaderNode.meshRenderCallback(resEntryHeader, instancedData, desc, dispatch)

        # Move onto the next instancedData
        instancedData.vertexShader = None

        instancedData += 1

    RWASSERT(vertexShaderNode.endCallback != None)
    vertexShaderNode.endCallback(atomic, rpATOMIC, desc)

    RWRETURNVOID()

#
# _rpD3D9SkinFFPAtomicRender
void: "static" = None
_rpD3D9SkinFFPAtomicRender(_rxD3D9SkinInstanceNodeData *privateData, RwResEntry *resEntry, RpAtomic *atomic, RwUInt32 geomFlags)
    matrix: "RwMatrix" = None
    lighting: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinFFPAtomicRender"))

    #
    # Set up lights
    if privateData.lightingCallback:
        privateData.lightingCallback(atomic)

    #
    # Set the world transform to identity because all the akin matrix were in world space
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    RwD3D9SetTransformWorld(matrix)


    # Check if we need to normalize
    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting:
        if _rpSkinGlobals.platform.hardwareTL:
            RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
        elif not rwMatrixTestFlags(matrix, (rwMATRIXTYPENORMAL | rwMATRIXINTERNALIDENTITY)):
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
    else:
        RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)

    #
    # Render
    if privateData.renderCallback:
        privateData.renderCallback(resEntry, atomic, rpATOMIC, geomFlags)

    RWRETURNVOID()

RwBool
def RpSkinD3DAtomicOnlyVertexUpdate(atomic):
    geometry: "RpGeometry" = None
    resEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    geomFlags: "RwUInt32" = None
    skin: "RpSkin" = None
    hierarchy: "RpHAnimHierarchy" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None

    RWFUNCTION(RWSTRING("_rwSkinD3DAtomicAllInOneNodeOnlyVertexUpdate"))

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

    # Check to see if a resource entry already exists
    if not resEntry:
        resEntryPointer: "RwResEntry" = None
        owner: "void" = None

        meshHeader = geometry.mesh

        if geometry.numMorphTargets != 1:
            owner = atomic
            resEntryPointer = atomic.repEntry
        else:
            owner = geometry
            resEntryPointer = geometry.repEntry

        #
        # Create vertex buffers and instance
        resEntry = _rxD3D9SkinInstance(atomic, owner, resEntryPointer, meshHeader)
        if not resEntry:
            RWRETURN(False)

        # 2005.3.31 gemani
        resEntryHeader = (resEntry + 1)

        # 2005.3.31 gemani - instanced
        resEntryHeader.isLive = 1

        # The geometry is up to date
        geometry.lockedSinceLastInst = 0
    else:
        # We have a resEntry so use it
        RwResourcesUseResEntry(resEntry)

    resEntryHeader = (resEntry + 1)

    #@{ 2006/10/12 burumal
    if resEntryHeader.isLive:
        if resEntryHeader.vertexStream[0].vertexBuffer == None:
            if resEntryHeader.numMeshes > 1:
                nMeshNum: "int" = None
                for nMeshNum in range(1, resEntryHeader.numMeshes):
                    if resEntryHeader.vertexStream[nMeshNum].vertexBuffer != None:
                        break

                if nMeshNum >= resEntryHeader.numMeshes:
                    resEntryHeader.isLive = 0
    #@}

    #. 2006. 7. 28. Nonstopdj
    #. �̹� ������ resEntryHeader�̹Ƿ�.
    #if(!resEntryHeader->isLive || resEntryHeader->vertexStream[0].vertexBuffer == NULL)
    if not resEntryHeader.isLive:
        #.RwResourcesFreeResEntry(resEntry);
        if resEntry.link.next:
            #@{ 20050513 DDonSS : Threadsafe
            # Resource Arena Lock
            CS_RESARENA_LOCK()
            #@} DDonSS

            # Remove the link list attachment
            rwLinkListRemoveLLLink(resEntry.link)

            # Adjust the current size
            RWRESOURCESGLOBAL(res.currentSize) -= resEntry.size

            #@{ 20050513 DDonSS : Threadsafe
            # Resource Arena Unlock
            CS_RESARENA_UNLOCK()
            #@} DDonSS

            # #ifdef RWRESOURCESDYNAMIC

            # Free from main memory
            RwFree(resEntry)

            # #else /* RWRESOURCESDYNAMIC */

            # Free from resources heap
            _rwResHeapFree(resEntry)

            # #endif /* RWRESOURCESDYNAMIC */

        else:
            # This entry is not in a list and must be in main memory
            RwFree(resEntry)

        RWRETURN(True)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #
    # Reinstance
    skin = *RPSKINGEOMETRYGETDATA(geometry)
    hierarchy = RPSKINATOMICGETDATA(atomic).hierarchy

    if skin != None:
        pass  # TODO(snake): port the rest of this
        #&& skin->platformData.useVertexShader == FALSE)
    if True:  # scoped block (python does not have those, so here is an if)
        # Perform matrix blending
        if hierarchy != None:
            # Update skin vertices
            _rpD3D9SkinMatBlendAtomicRender(atomic, geometry, skin, hierarchy)


    if geometry.lockedSinceLastInst:
        resEntryHeader: "RxD3D9ResEntryHeader" = None

        resEntryHeader = (resEntry + 1)

        _rpD3D9SkinGeometryReinstance(atomic, resEntryHeader, hierarchy, geometry.lockedSinceLastInst)

        # 2005.3.31 gemani - instanced
        resEntryHeader.isLive = 1

        geometry.lockedSinceLastInst = 0

    atomic.interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE

    # #ifdef RWMETRICS
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
    # #endif

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURN(True)

#
# _rwSkinD3D9AtomicAllInOneNode
RwBool
_rwSkinD3D9AtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)
    privateData: "_rxD3D9SkinInstanceNodeData" = None
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    resEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    geomFlags: "RwUInt32" = None
    skin: "RpSkin" = None
    hierarchy: "RpHAnimHierarchy" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None

    RWFUNCTION(RWSTRING("_rwSkinD3D9AtomicAllInOneNode"))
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

    # Check to see if a resource entry already exists
    if not resEntry:
        resEntryPointer: "RwResEntry" = None
        owner: "void" = None

        meshHeader = geometry.mesh

        if geometry.numMorphTargets != 1:
            owner = atomic
            resEntryPointer = atomic.repEntry
        else:
            owner = geometry
            resEntryPointer = geometry.repEntry

        #
        # Create vertex buffers and instance
        resEntry = _rxD3D9SkinInstance(atomic, owner, resEntryPointer, meshHeader)
        if not resEntry:
            RWRETURN(False)

        # 2005.3.31 gemani
        resEntryHeader = (resEntry + 1)

        # 2005.3.31 gemani - instanced
        resEntryHeader.isLive = 1

        # The geometry is up to date
        geometry.lockedSinceLastInst = 0
    else:
        # We have a resEntry so use it
        RwResourcesUseResEntry(resEntry)

    resEntryHeader = (resEntry + 1)

    #@{ 2006/10/12 burumal
    if resEntryHeader.isLive:
        if resEntryHeader.vertexStream[0].vertexBuffer == None:
            if resEntryHeader.numMeshes > 1:
                nMeshNum: "int" = None
                for nMeshNum in range(1, resEntryHeader.numMeshes):
                    if resEntryHeader.vertexStream[nMeshNum].vertexBuffer != None:
                        break

                if nMeshNum >= resEntryHeader.numMeshes:
                    resEntryHeader.isLive = 0
    #@}

    #. 2006. 7. 28. Nonstopdj
    #. �̹� ������ resEntryHeader�̹Ƿ�.
    #if(!resEntryHeader->isLive || resEntryHeader->vertexStream[0].vertexBuffer == NULL)
    if not resEntryHeader.isLive:
        #.RwResourcesFreeResEntry(resEntry);
        if resEntry.link.next:
            #@{ 20050513 DDonSS : Threadsafe
            # Resource Arena Lock
            CS_RESARENA_LOCK()
            #@} DDonSS

            # Remove the link list attachment
            rwLinkListRemoveLLLink(resEntry.link)

            # Adjust the current size
            RWRESOURCESGLOBAL(res.currentSize) -= resEntry.size

            #@{ 20050513 DDonSS : Threadsafe
            # Resource Arena Unlock
            CS_RESARENA_UNLOCK()
            #@} DDonSS

            # #ifdef RWRESOURCESDYNAMIC

            # Free from main memory
            RwFree(resEntry)

            # #else /* RWRESOURCESDYNAMIC */

            # Free from resources heap
            _rwResHeapFree(resEntry)

            # #endif /* RWRESOURCESDYNAMIC */

        else:
            # This entry is not in a list and must be in main memory
            RwFree(resEntry)

        RWRETURN(True)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #
    # Reinstance
    skin = *RPSKINGEOMETRYGETDATA(geometry)
    hierarchy = RPSKINATOMICGETDATA(atomic).hierarchy

    if skin != None and skin.platformData.useVertexShader == False:
        # Perform matrix blending
        if hierarchy != None:
            # Update skin vertices
            _rpD3D9SkinMatBlendAtomicRender(atomic, geometry, skin, hierarchy)


    if geometry.lockedSinceLastInst:
        resEntryHeader: "RxD3D9ResEntryHeader" = None

        resEntryHeader = (resEntry + 1)

        _rpD3D9SkinGeometryReinstance(atomic, resEntryHeader, hierarchy, geometry.lockedSinceLastInst)

        # 2005.3.31 gemani - instanced
        resEntryHeader.isLive = 1

        geometry.lockedSinceLastInst = 0

    atomic.interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE



    #
    # Dispatch geometry
    if skin != None and skin.platformData.useVertexShader and hierarchy != None:
        _rpD3D9SkinVertexShaderAtomicRender(&(privateData.vertexShaderNode), atomic, geometry, skin, hierarchy)
    else:

        _rpD3D9SkinFFPAtomicRender(privateData, resEntry, atomic, geomFlags)


    # #ifdef RWMETRICS
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
    # #endif

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURN(True)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpSkinPipelinesDestroy
# Destroy the skinning pipelines.
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpSkinPipelinesDestroy(void)
    pipeIndex: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesDestroy"))

    for pipeIndex in range(rpSKIND3D9PIPELINEGENERIC, rpSKIND3D9PIPELINEMAX):
        if _rpSkinPipeline(pipeIndex):
            RxPipelineDestroy(_rpSkinPipeline(pipeIndex))

            _rpSkinPipeline(pipeIndex) = None

    RWRETURN(True)

#
# BonesUsedSort
int
def BonesUsedSort(data0, data1):
    index0 = data0
    index1 = data1

    RWFUNCTION(RWSTRING("BonesUsedSort"))

    RWRETURN(*index0 - *index1)

#
# _rpSkinInitialize
#
# Initialise an atomic's matrix-blending skin data.
#
# Inputs :   RpGeometry * - Pointer to a skinned geometry.
# Outputs:   RpGeometry * - Pointer to the skinned geometry on success.
RpGeometry *
_rpSkinInitialize(RpGeometry *geometry)
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinInitialize"))
    RWASSERT(None != geometry)

    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if skin != None:
        n: "RwInt32" = None
        matrixWeights: "RwMatrixWeights" = None
        matrixIndexMap: "RwUInt32" = None

        matrixWeights = skin.vertexMaps.matrixWeights

        matrixIndexMap = skin.vertexMaps.matrixIndices

        for n in range(0, geometry.numVertices):
            RWASSERT(FLOATASINT(matrixWeights.w0) > FLOATASINT(Zero))

            if FLOATASINT(matrixWeights.w0) < FLOATASINT(One):
                bCheck: "RwBool" = None

                # Sort indices and weights
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    bCheck = False

                    if FLOATASINT(matrixWeights.w0) < FLOATASINT(matrixWeights.w1):
                        indices = (matrixIndexMap + n)

                        temp = indices[0]
                        tempf = matrixWeights.w0

                        indices[0] = indices[1]
                        indices[1] = temp

                        matrixWeights.w0 = matrixWeights.w1
                        matrixWeights.w1 = tempf

                        bCheck = True

                    if FLOATASINT(matrixWeights.w1) < FLOATASINT(matrixWeights.w2):
                        indices = (matrixIndexMap + n)

                        temp = indices[1]
                        tempf = matrixWeights.w1

                        indices[1] = indices[2]
                        indices[2] = temp

                        matrixWeights.w1 = matrixWeights.w2
                        matrixWeights.w2 = tempf

                        bCheck = True

                    if FLOATASINT(matrixWeights.w2) < FLOATASINT(matrixWeights.w3):
                        indices = (matrixIndexMap + n)

                        temp = indices[2]
                        tempf = matrixWeights.w2

                        indices[2] = indices[3]
                        indices[3] = temp

                        matrixWeights.w2 = matrixWeights.w3
                        matrixWeights.w3 = tempf

                        bCheck = True
                while bCheck:
                    pass  # TODO(snake): port the rest of this

                matrixWeights += 1

    # Sort the used bones list
    if skin.boneData.usedBoneList != None:
        qsort(skin.boneData.usedBoneList, skin.boneData.numUsedBones, len(RwUInt8), BonesUsedSort)

    RWRETURN(geometry)


#
# _rpSkinDeinitialize
# Platform specific deinitialize function for skinned geometry's.
# Inputs :  *geometry    - Pointer to the skinned geometry.
# Outputs:  RpGeometry * - The geometry which has been deinitialized.
RpGeometry *
_rpSkinDeinitialize(RpGeometry *geometry)
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinDeinitialize"))
    RWASSERT(None != geometry)

    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if None != skin:
        pass  # TODO(snake): port the rest of this

    RWRETURN(geometry)

# ===========================================================================
# --- Plugin Native Serialization Functions ---------------------------------*
# ===========================================================================

#
# _rpSkinGeometryNativeSize
RwInt32
_rpSkinGeometryNativeSize(const RpGeometry *geometry __RWUNUSED__)
    # #if 0
    size: "RwInt32" = None
    skin: "RpSkin" = None
    # #endif /* 0 */

    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeSize"))

    # #if 0
    RWASSERT(geometry)

    # Chunk header for version number + platform specific ID
    size = rwCHUNKHEADERSIZE + len(RwPlatformID)

    # Num bones.
    size += len(RwUInt32)

    # ...

    RWRETURN(size)
    # #endif /* 0 */

    RWRETURN(0)

#
# _rpSkinGeometryNativeWrite
RwStream *
_rpSkinGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry)
    id = rwID_PCD3D9
    size: "RwInt32" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeWrite"))
    RWASSERT(stream)
    RWASSERT(geometry)

    # Get size of data to write
    size = _rpSkinGeometryNativeSize(geometry) - rwCHUNKHEADERSIZE

    # Write a chunk header so we get a VERSION NUMBER
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, size):
        RWRETURN(None)

    # Write a platform unique identifier
    if not RwStreamWriteInt32(stream, (RwInt32 *)&id, len(RwPlatformID)):
        RWRETURN(None)

    skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

    #
    # Write the number of bones
    if not RwStreamWriteInt32(stream, (const RwInt32 *)&(skin.boneData.numBones), len(RwUInt32)):
        RWRETURN(None)

    RWRETURN(stream)

#
# _rpSkinGeometryNativeRead
RwStream *
_rpSkinGeometryNativeRead(RwStream *stream, RpGeometry *geometry)
    RwUInt32 version, size
    id: "RwPlatformID" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeRead"))
    RWASSERT(stream)
    RWASSERT(geometry)

    if not RwStreamFindChunk(stream, rwID_STRUCT, (RwUInt32 *)&size, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    # Read the platform unique identifier
    if not RwStreamReadInt32(stream, (RwInt32 *)&id, len(RwPlatformID)):
        RWRETURN(None)

    # Check this data is funky for this platform
    if rwID_PCD3D9 != id:
        RWASSERT(rwID_PCD3D9 == id)

        RWRETURN(None)

    # Create a new skin
    skin = RwFreeListAlloc(_rpSkinGlobals.freeList, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(None != skin)

    # Clean the skin.
    memset(skin, 0, len(RpSkin))

    # Read the number of bones
    if not RwStreamReadInt32(stream, (RwInt32 *)&skin.boneData.numBones, len(RwInt32)):
        RWRETURN(None)

    RpSkinGeometrySetSkin(geometry, skin)

    RWRETURN(stream)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
