# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9matfxshared.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9matfxshared.c` (563 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d9  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)
from ........matfx..effectPipes import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from skind3d9 import *  # noqa: F403 (it is fine)
from skind3d9matfx import *  # noqa: F403 (it is fine)

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

void: "extern" = None
_rpD3D9SkinVertexShaderBeginCallBack(void *object, RwUInt32 type, _rpD3D9VertexShaderDescriptor *desc)

#
# _rpD3D9SkinVertexShaderMatFXGetMaterialShaderCallBack
static void *
_rpD3D9SkinVertexShaderMatFXGetMaterialShaderCallBack(const RpMaterial *material, _rpD3D9VertexShaderDescriptor *desc, _rpD3D9VertexShaderDispatchDescriptor *dispatch)
    envMapData: "MatFXEnvMapData" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinVertexShaderMatFXGetMaterialShaderCallBack"))
    RWASSERT(material != None)
    RWASSERT(desc != None)
    RWASSERT(dispatch != None)

    desc.effect = 0
    #
    # if (desc->numDirectionalLights || desc->numPointLights || desc->numSpotLights || desc->prelit || )
    if True:  # scoped block (python does not have those, so here is an if)
        matFXData: "rpMatFXMaterialData" = None
        effectType: "RpMatFXMaterialFlags" = None

        matFXData = *MATFXMATERIALGETCONSTDATA(material)
        if None == matFXData:
            # This material hasn't been set up for MatFX so we
            # treat it as is it were set to rpMATFXEFFECTNULL
            effectType = rpMATFXEFFECTNULL
        else:
            effectType = matFXData.flags

        match effectType:
            case rpMATFXEFFECTBUMPMAP:
                if desc.numTexCoords > 0:
                    desc.effect = rwD3D9VERTEXSHADEREFFECT_BUMPMAP
            break

            case rpMATFXEFFECTENVMAP:
                envMapData = MATFXD3D9ENVMAPGETDATA(material, rpSECONDPASS)

                if envMapData.texture:
                    if _rwD3D9RasterIsCubeRaster(RwTextureGetRaster(envMapData.texture)):
                        desc.effect = rwD3D9VERTEXSHADEREFFECT_CUBEMAP
                    else:
                        desc.effect = rwD3D9VERTEXSHADEREFFECT_ENVMAP
            break

            case rpMATFXEFFECTBUMPENVMAP:
                envMapData = MATFXD3D9ENVMAPGETDATA(material, rpSECONDPASS)

                if envMapData.texture:
                    if _rwD3D9RasterIsCubeRaster(RwTextureGetRaster(envMapData.texture)):
                        if desc.numTexCoords > 0:
                            desc.effect = rwD3D9VERTEXSHADEREFFECT_BUMPCUBEMAP
                        else:
                            desc.effect = rwD3D9VERTEXSHADEREFFECT_CUBEMAP
                    else:
                        if desc.numTexCoords > 0:
                            desc.effect = rwD3D9VERTEXSHADEREFFECT_BUMPENVMAP
                        else:
                            desc.effect = rwD3D9VERTEXSHADEREFFECT_ENVMAP
                else:
                    if desc.numTexCoords > 0:
                        desc.effect = rwD3D9VERTEXSHADEREFFECT_BUMPMAP
            break

            case rpMATFXEFFECTDUAL:
                pass  # TODO(snake): port the rest of this
                # desc->effect = rwD3D9VERTEXSHADEREFFECT_DUAL;
            break

            case rpMATFXEFFECTDUALUVTRANSFORM:
                # desc->effect = rwD3D9VERTEXSHADEREFFECT_DUALUVANIM;
                desc.effect = rwD3D9VERTEXSHADEREFFECT_UVANIM
            break

            case rpMATFXEFFECTUVTRANSFORM:
                desc.effect = rwD3D9VERTEXSHADEREFFECT_UVANIM
            break

            case _:
                break

    RWRETURN(_rpD3D9GetVertexShader(desc, dispatch))

#
# _rpD3D9SkinVertexShaderMatMatFXMeshRenderCallBack
void: "static" = None
_rpD3D9SkinVertexShaderMatMatFXMeshRenderCallBack(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedMesh, const _rpD3D9VertexShaderDescriptor *desc, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)
    material: "RpMaterial" = None
    matFXData: "rpMatFXMaterialData" = None
    effectType: "RpMatFXMaterialFlags" = None
    bumpmap: "MatFXBumpMapData" = None
    envMapData: "MatFXEnvMapData" = None
    dualData: "MatFXDualData" = None
    uvAnim: "MatFXUVAnimData" = None
    bumpTexture: "RwTexture" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinVertexShaderMatMatFXMeshRenderCallBack"))
    RWASSERT(resEntryHeader != None)
    RWASSERT(instancedMesh)
    RWASSERT(desc != None)
    RWASSERT(dispatch != None)
    RWASSERT(instancedMesh.material != None)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #>@ 2005.3.31 gemani
    if not resEntryHeader.isLive:  #validation check
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURNVOID()
    #<@

    material = instancedMesh.material

    matFXData = *MATFXMATERIALGETCONSTDATA(material)
    if None == matFXData:
        # This material hasn't been set up for MatFX so we
        # treat it as is it were set to rpMATFXEFFECTNULL
        effectType = rpMATFXEFFECTNULL
    else:
        effectType = matFXData.flags

    match effectType:
        case rpMATFXEFFECTBUMPMAP:
            bumpmap = MATFXD3D9BUMPMAPGETDATA(material)

            bumpTexture = bumpmap.texture

            if bumpTexture == None:
                if material.texture != None and _rwD3D9TextureHasAlpha(material.texture):
                    bumpTexture = material.texture

            if bumpTexture != None and desc.numTexCoords > 0:
                _rpD3D9VertexShaderSetBumpMatrix(bumpmap.frame, (bumpmap.coef) * (bumpmap.invBumpWidth), dispatch)

                _rpMatFXD3D9VertexShaderAtomicBumpMapRender(resEntryHeader, instancedMesh, material.texture, bumpTexture, None, desc, dispatch)
            else:
                _rxD3D9VertexShaderDefaultMeshRenderCallBack(resEntryHeader, instancedMesh, desc, dispatch)
        break

        case rpMATFXEFFECTENVMAP:
            envMapData = MATFXD3D9ENVMAPGETDATA(material, rpSECONDPASS)

            if envMapData.texture and envMapData.coef > 0.0:
                _rpD3D9VertexShaderSetEnvMatrix(envMapData.frame, desc, dispatch)

                _rpMatFXD3D9VertexShaderAtomicEnvRender(resEntryHeader, instancedMesh, material.texture, envMapData.texture, desc)
            else:
                _rxD3D9VertexShaderDefaultMeshRenderCallBack(resEntryHeader, instancedMesh, desc, dispatch)
        break

        case rpMATFXEFFECTBUMPENVMAP:
            bumpmap = MATFXD3D9BUMPMAPGETDATA(material)
            envMapData = MATFXD3D9ENVMAPGETDATA(material, rpTHIRDPASS)

            _rpD3D9VertexShaderSetEnvMatrix(envMapData.frame, desc, dispatch)

            bumpTexture = bumpmap.texture

            if bumpTexture == None:
                if material.texture != None and _rwD3D9TextureHasAlpha(material.texture):
                    bumpTexture = material.texture

            if bumpTexture != None and desc.numTexCoords > 0:
                _rpD3D9VertexShaderSetBumpMatrix(bumpmap.frame, (bumpmap.coef) * (bumpmap.invBumpWidth), dispatch)

                _rpMatFXD3D9VertexShaderAtomicBumpMapRender(resEntryHeader, instancedMesh, material.texture, bumpTexture, envMapData.texture, desc, dispatch)
            else:
                if envMapData.texture and envMapData.coef > 0.0:
                    _rpD3D9VertexShaderSetEnvMatrix(envMapData.frame, desc, dispatch)

                    _rpMatFXD3D9VertexShaderAtomicEnvRender(resEntryHeader, instancedMesh, material.texture, envMapData.texture, desc)
                else:
                    _rxD3D9VertexShaderDefaultMeshRenderCallBack(resEntryHeader, instancedMesh, desc, dispatch)
        break

        case rpMATFXEFFECTDUAL:
            dualData = MATFXD3D9DUALGETDATA(material)

            if dualData.texture and dualData.texture.raster:
                _rpMatFXD3D9VertexShaderAtomicDualRender(resEntryHeader, instancedMesh, material.texture, dualData.texture, desc, dispatch)
            else:
                _rxD3D9VertexShaderDefaultMeshRenderCallBack(resEntryHeader, instancedMesh, desc, dispatch)
        break

        case rpMATFXEFFECTDUALUVTRANSFORM:
            dualData = MATFXD3D9DUALUVANIMGETDUALDATA(material)

            if dualData.texture and dualData.texture.raster:
                _rpMatFXD3D9VertexShaderAtomicDualRender(resEntryHeader, instancedMesh, material.texture, dualData.texture, desc, dispatch)
            else:
                _rxD3D9VertexShaderDefaultMeshRenderCallBack(resEntryHeader, instancedMesh, desc, dispatch)
        break

        case rpMATFXEFFECTUVTRANSFORM:
            uvAnim = MATFXD3D9UVANIMGETDATA(material)

            _rpD3DVertexShaderSetUVAnimMatrix(uvAnim.baseTransform, dispatch)
        # Fall to default render

        case _:
            _rxD3D9VertexShaderDefaultMeshRenderCallBack(resEntryHeader, instancedMesh, desc, dispatch)
        break

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURNVOID()

#
# _rxSkinD3D9AtomicAllInOnePipelineInitMatFX
RwBool: "static" = None
_rxSkinD3D9AtomicAllInOnePipelineInitMatFX(RxPipelineNode *node)
    instanceData: "_rxD3D9SkinInstanceNodeData" = None

    RWFUNCTION(RWSTRING("_rxSkinD3D9AtomicAllInOnePipelineInitMatFX"))

    instanceData = node.privateData

    instanceData.renderCallback = _rwD3D9AtomicMatFXRenderCallback
    instanceData.lightingCallback = _rwD3D9AtomicDefaultLightingCallback

    if _rpSkinGlobals.platform.hardwareVS:
        instanceData.vertexShaderNode.beginCallback = _rpD3D9SkinVertexShaderBeginCallBack
        instanceData.vertexShaderNode.lightingCallback = _rxD3D9VertexShaderDefaultLightingCallBack
        instanceData.vertexShaderNode.getmaterialshaderCallback = _rpD3D9SkinVertexShaderMatFXGetMaterialShaderCallBack
        instanceData.vertexShaderNode.meshRenderCallback = _rpD3D9SkinVertexShaderMatMatFXMeshRenderCallBack
        instanceData.vertexShaderNode.endCallback = _rxD3D9VertexShaderDefaultEndCallBack
    else:
        instanceData.vertexShaderNode.beginCallback = None
        instanceData.vertexShaderNode.lightingCallback = None
        instanceData.vertexShaderNode.getmaterialshaderCallback = None
        instanceData.vertexShaderNode.meshRenderCallback = None
        instanceData.vertexShaderNode.endCallback = None

    RWRETURN(True)

#
# _rxNodeDefinitionGetD3D9SkinAtomicAllInOneMatFx returns a
# pointer to the \ref RxNodeDefinition associated with
# the Skin Atomic version of PowerPipe.
static RxNodeDefinition *
_rxNodeDefinitionGetD3D9SkinAtomicAllInOneMatFx(void)
    _SkinAtomicInstance_csl = RWSTRING("nodeD3D9SkinAtomicAllInOne.csl")

    nodeD3D9SkinAtomicAllInOneCSL = [ /* */
    _SkinAtomicInstance_csl, /* Name */
    { /* Nodemethods */
    _rwSkinD3D9AtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    _rxSkinD3D9AtomicAllInOnePipelineInitMatFX, /* +pipelinenodeinit -= 1 */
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
len(_rxD3D9SkinInstanceNodeData),/* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(_rxNodeDefinitionGetD3D9SkinAtomicAllInOneMatFx): ...

def RWRETURN(nodeD3D9SkinAtomicAllInOneCSL): ...

RxPipeline *
_rpSkinD3D9CreateMatFXPipe()
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpSkinD3D9CreateMatFXPipe"))

    pipeline = RxPipelineCreate()

    if pipeline:
        lpipe: "RxLockedPipe" = None

        pipeline.pluginId = rwID_SKINPLUGIN
        pipeline.pluginData = rpSKINTYPEMATFX

        if None != (lpipe = RxPipelineLock(pipeline)):
            lpipe = RxLockedPipeAddFragment(lpipe, None, _rxNodeDefinitionGetD3D9SkinAtomicAllInOneMatFx(), None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipeline == lpipe)
            RWRETURN(pipeline)
        else:
            RxPipelineDestroy(pipeline)
            pipeline = None

    RWRETURN(pipeline)

RwBool
_rwD3D9SkinMatFXNeedsAManagedVertexBuffer(const RxD3D9ResEntryHeader *resEntryHeader)
    RWFUNCTION(RWSTRING("_rwD3D9SkinMatFXNeedsAManagedVertexBuffer"))

    if not _rpSkinGlobals.platform.hardwareTL:
        RWRETURN(True)
    else:
        if resEntryHeader != None:
            instancedData: "RxD3D9InstanceData" = None
            numMeshes: "RwUInt32" = None

            # Get the first instanced data structures
            instancedData = (resEntryHeader + 1)

            # Get the number of meshes
            numMeshes = resEntryHeader.numMeshes

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if instancedData.material != None and _rwD3D9MaterialMatFXHasBumpMap(instancedData.material):
                    RWRETURN(True)

                instancedData += 1
            while numMeshes -= 1:
                pass  # TODO(snake): port the rest of this

        RWRETURN(False)
