# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLMaterialExtWrapper.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLMaterialExtWrapper.cpp` (669 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
import rpmatfx  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI

g_sNtlMatExtAtomicPipe = None

RENDERFLAGS_HAS_TEXTURE = 1
RENDERFLAGS_HAS_TFACTOR = 2

# Black Render
def D3D9DefaultRenderBlack(resEntryHeader, pAtomic, hasTextureCoordinates) -> None:
    instancedData: "RxD3D9InstanceData" = None
    ditherEnable: "RwUInt32" = None
    shadeMode: "RwUInt32" = None
    useAlphaTexture: "RwBool" = None
    numMeshes: "RwInt32" = None

    RwD3D9GetRenderState(D3DRS_DITHERENABLE, ditherEnable)
    RwD3D9GetRenderState(D3DRS_SHADEMODE, shadeMode)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, False)
    RwD3D9SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)

    # Always black color (only alpha channel may change)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    RwD3D9SetTexture(None, 0)


    useAlphaTexture = False

    instancedData = (resEntryHeader + 1)

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        NTL_ASSERTE(instancedData.material != None)

        if hasTextureCoordinates and instancedData.material.texture and ((RpNtlAtomicGetFlag(pAtomic) & NTL_ALPHA) or (RpNtlAtomicGetFlag(pAtomic) & NTL_ALPHATEST)):
            pass  # TODO(snake): port the rest of this
            #_rwD3D9TextureHasAlpha(instancedData->material->texture))
        if True:  # scoped block (python does not have those, so here is an if)
            RwD3D9SetTexture(instancedData.material.texture, 0)

            if useAlphaTexture == False:
                useAlphaTexture = True
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        else:
            if useAlphaTexture:
                useAlphaTexture = False

                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)

                RwD3D9SetTexture(None, 0)

        RwD3D9SetVertexShader(instancedData.vertexShader)

        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        instancedData += 1

    RwD3D9SetRenderState(D3DRS_DITHERENABLE, ditherEnable)
    RwD3D9SetRenderState(D3DRS_SHADEMODE, shadeMode)

    return

def NtlMatExtRenderCallback(repEntry, object, type, flags) -> None:
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    vertexAlphaBlend: "RwBool" = None
    lastRenderFlags: "RwUInt32" = None
    pCurAtomic = RpAtomic(object)

    RwD3D9SetPixelShader(None)

    _rwD3D9EnableClippingIfNeeded(object, type)

    resEntryHeader = (repEntry + 1)

    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)
    if not lighting and CNtlPostEffectCamera.IsMSAAMode():
        # Im2D/UI states can leave lighting disabled before a world atomic is
        # submitted. This callback otherwise intentionally renders the atomic
        # black when lighting is disabled.
        RwD3D9SetRenderState(D3DRS_LIGHTING, True)
        lighting = True

    if lighting == False:
        if (flags & rxGEOMETRY_PRELIT) == 0:
            D3D9DefaultRenderBlack(resEntryHeader, object, (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0)
            return

    # Get vertex alpha Blend state
    RwRenderStateGet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)&vertexAlphaBlend)

    # force refresh
    lastRenderFlags = 0x80000000

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    #//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    _pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(pCurAtomic))

    # dogi gym. emblem mark attach
    pEmblemMark = None
    if RpNtlAtomicGetFlag(pCurAtomic) & NTL_EMBLEM_MARK:
        pEmblemMark = RwTexture(RpNtlAtomicGetUserDat(pCurAtomic))
    # only if the pCurAtomic's got a texture for shadow
    elif _pUserDat and _pUserDat.m_pTexShadow:
        if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
            _pUserDat.Update()
            RwD3D9SetTexture(_pUserDat.m_pTexShadow, 1)
            RwD3D9SetTransform(D3DTS_TEXTURE1, _pUserDat.m_matTex)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACEPOSITION)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

    #//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        material: "RpMaterial" = None
        matcolor: "RwRGBA" = None
        currentRenderFlags = 0

        NTL_ASSERTE(instancedData.material != None)

        material = instancedData.material

        matcolor = &(material.color)

        if (0xFF != matcolor.alpha) or instancedData.vertexAlpha:
            if vertexAlphaBlend == False:
                vertexAlphaBlend = True
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        else:
            if vertexAlphaBlend != False:
                vertexAlphaBlend = False
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

        if lighting:
            RwD3D9SetSurfaceProperties(&(material.surfaceProps), matcolor, flags)
        else:
            if flags & rxGEOMETRY_MODULATE:
                if *(matcolor) != 0xffffffff:
                    tFactor: "RwUInt32" = None

                    currentRenderFlags |= RENDERFLAGS_HAS_TFACTOR

                    tFactor = (((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue))

                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, tFactor)

        # Cz : WorldEditor占쏙옙占쏙옙 Shadow Property占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 rxGEOMETRY_TEXTURED, rxGEOMETRY_TEXTURED2 Flag占쏙옙
        # 占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 Texture占쏙옙 NULL占쏙옙 占쏙옙占쏙옙占실억옙 Radeon占쏙옙占쏙옙 ShadowMap占쏙옙 Render占쏙옙占쏙옙 占십는댐옙.
        # WorldEditor에서는 이부분을 교체하여 사용한다.
        # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
        if material.texture != None and (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0:
            currentRenderFlags |= RENDERFLAGS_HAS_TEXTURE

            if pEmblemMark:
                RwD3D9SetTexture(pEmblemMark, 0)
            else:
                RwD3D9SetTexture(material.texture, 0)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
        else:
            RwD3D9SetTexture(None, 0)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

        lastRenderFlags = currentRenderFlags
        # #else
        if material.texture != None and (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0:
            currentRenderFlags |= RENDERFLAGS_HAS_TEXTURE

            if pEmblemMark:
                RwD3D9SetTexture(pEmblemMark, 0)
            else:
                RwD3D9SetTexture(material.texture, 0)
        else:
            RwD3D9SetTexture(None, 0)


        if currentRenderFlags != lastRenderFlags:
            if currentRenderFlags & RENDERFLAGS_HAS_TEXTURE:
                if (lastRenderFlags & RENDERFLAGS_HAS_TEXTURE) == 0:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                if currentRenderFlags & RENDERFLAGS_HAS_TFACTOR:
                    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
                else:
                    if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
                        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
            else:
                if currentRenderFlags & RENDERFLAGS_HAS_TFACTOR:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
                else:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
                    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

            lastRenderFlags = currentRenderFlags
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
        # #endif

        #
        # Vertex shader
        RwD3D9SetVertexShader(instancedData.vertexShader)

        # Apply UV-animation texture transform from the material's MatFX data.
        # RpMaterialUVAnimExists detects materials that had their UV transform
        # matrices set by RpMaterialUVAnimApplyUpdate (called every frame from CNtlPLUVAnim::Update). For those materials it is safe to read the
        # matrices via RpMatFXMaterialGetUVTransformMatrices. Materials without
        # UV animation are skipped — calling the getter on them would crash
        # inside MatFXGetConstData.
        if RpMaterialUVAnimExists(material):
            pUVMatBase = None
            pUVMatDual = None
            RpMatFXMaterialGetUVTransformMatrices(material, pUVMatBase, pUVMatDual)
            pUVMat = (pUVMatBase != None) ? pUVMatBase : pUVMatDual
            if pUVMat != None:
                RwD3D9SetTransform(D3DTS_TEXTURE0, pUVMat)
                RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

        #
        # Render
        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # restore
        if _pUserDat and _pUserDat.m_pTexShadow:
            if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                mIdentity: "D3DXMATRIXA16" = None
                D3DXMatrixIdentity(mIdentity)
                RwD3D9SetTransform(D3DTS_TEXTURE1, mIdentity)
                RwD3D9SetTexture(None, 1)

                RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
                RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)


        #/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


        # 선택했을때 밝게 처리 되는 부분
        if RpNtlMaterialExtGetFlag(material) & rpNTL_MATERIAL_ADD_COLOR:
            matColor: "D3DCOLOR" = None
            pAddColor = None
            RwBlendFunction srcBlend, destBlend
            zWriteEnable: "RwBool" = None

            pAddColor = RpNtlMaterialExtGetAddColor(material)
            RwD3D9SetTexture(material.texture, 0)
            matColor = ((pAddColor.alpha) << 24) |
            ((pAddColor.red) << 16) |
            ((pAddColor.green) << 8) |
            pAddColor.blue

            RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, matColor )

            RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
            RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

            RwD3D9GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
            RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, False)
            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

            #Add
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDONE)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDONE)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TFACTOR)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

            if resEntryHeader.indexBuffer != None:
                RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
            else:
                RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)

            RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)
        # Reset UV-animation texture transform so the next material is not
        # affected by this material's UV matrix.
        RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
        RwD3D9SetTransform(D3DTS_TEXTURE0, CNtlPLGlobal.m_mD3D9IdentityMatrix)
        instancedData += 1

    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)
    RwD3D9SetTransform(D3DTS_TEXTURE0, CNtlPLGlobal.m_mD3D9IdentityMatrix)
    RwD3D9SetTransform(D3DTS_TEXTURE1, CNtlPLGlobal.m_mD3D9IdentityMatrix)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

def AtomicNtlMatExtPipelineCreate() -> "RxPipeline":
    pipe: "RxPipeline" = None

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_NTL_MATERIAL_EXT
        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the instance node definition
            instanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

            #
            # Add the node to the pipeline
            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            #
            # Unlock the pipeline
            lpipe = RxLockedPipeUnlock(lpipe)

            return pipe

        RxPipelineDestroy(pipe)
    return None

def NtlMatExtPipelineCreate() -> "RwBool":
    instanceNode: "RxNodeDefinition" = None
    node: "RxPipelineNode" = None

    g_sNtlMatExtAtomicPipe = AtomicNtlMatExtPipelineCreate()
    NTL_ASSERTE(None != g_sNtlMatExtAtomicPipe)

    instanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()
    NTL_ASSERTE(None != instanceNode)

    node = RxPipelineFindNodeByName(g_sNtlMatExtAtomicPipe, instanceNode.name, None, None)
    NTL_ASSERTE(None != node)

    RxD3D9AllInOneSetRenderCallBack(node, NtlMatExtRenderCallback)

    return True

def NtlMatExtPipelineDestroy() -> "RwBool":
    if g_sNtlMatExtAtomicPipe:
        RxPipelineDestroy(g_sNtlMatExtAtomicPipe)
        g_sNtlMatExtAtomicPipe = None

    return True

def NtlMatExtOpen(instance, __RWUNUSED__, __RWUNUSED__) -> None:
    NTL_ASSERTE( instance )

    if False == NtlMatExtPipelineCreate():
        instance = None
        return instance

    return instance

def NtlMatExtClose(instance, __RWUNUSED__, __RWUNUSED__) -> None:
    NTL_ASSERTE( instance )

    NtlMatExtPipelineDestroy()

    return instance


def NtlMatExtSetPipeline(pAtomic) -> None:
    NTL_ASSERTE( pAtomic )
    NTL_ASSERTE( g_sNtlMatExtAtomicPipe )
    pAtomic.pipeline = g_sNtlMatExtAtomicPipe

def NtlMatExtSetToonSkinPipelineRenderCB(pAtomic) -> None:
    NTL_ASSERTE(pAtomic)

    pipeline = pAtomic.pipeline
    if not pipeline or pipeline.numNodes == 0 or not pipeline.nodes:
        return

    node = &pipeline.nodes[0]
    if node and node.privateData:
        pRenderCB = node.privateData
        *pRenderCB = NtlMatExtRenderCallback

def NtlMatExtPluginAttach() -> "RwBool":
    if RwEngineRegisterPlugin(0, MAKECHUNKID(rwVENDORID_CRITERIONTK, rwID_NTL_MATERIAL_EXT), NtlMatExtOpen, NtlMatExtClose) < 0:
        return False

    return RpNtlMatFxPluginAttach()

def NtlMatExtSetMultiTexture(pMaterial, pTexture) -> "RwBool":

    return RpNtlMaterialExtSetTexture(pMaterial, pTexture)

def NtlMatExtGetMultiTexture(pMaterial) -> "RwTexture":
    return RpNtlMaterialExtGetTexture(pMaterial)


def NtlMatExtSetFlag(pMaterial, uiFlag) -> None:
    RpNtlMaterialExtSetFlag(pMaterial, uiFlag)

def NtlMatExtGetFlag(pMaterial) -> "RwUInt32":
    return RpNtlMaterialExtGetFlag(pMaterial)
