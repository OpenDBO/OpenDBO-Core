# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipeFarAway.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipeFarAway.cpp` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCharMeshRenderPipeFarAway import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMaterialExt import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CNtlPLCharMeshRenderPipe":
    Instance: "CNtlPLCharMeshRenderPipeFarAway" = None

    return CNtlPLCharMeshRenderPipe(Instance)

def Execute(self, _pParam) -> None:
    def NTL_SPROFILE(Execute):

        pParam = sMatExtInfo(_pParam)
    baseTexture: "RwTexture" = None
    color = &pParam.mesh.material.color
    D3DCOLOR SkinColor, EnvColor, FinalColor
    RwBlendFunction srcBlend, destBlend
    zWriteEnable: "RwBool" = None
    bAlphaEnable: "RwBool" = None


    # Base texture
    baseTexture = pParam.mesh.material.texture
    #
    # RwRenderStateGet(rwRENDERSTATESRCBLEND, (void*)&srcBlend);
    # RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void*)&destBlend);
    # RwRenderStateGet(rwRENDERSTATEZWRITEENABLE, (void*)&zWriteEnable);
    # RwRenderStateGet(rwRENDERSTATEVERTEXALPHAENABLE, (void*)&bAlphaEnable);
    # RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void*)FALSE);
    #
    # RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0);
    # RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE);
    # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP,   D3DTOP_SELECTARG1);
    # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE);
    # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP,   D3DTOP_SELECTARG1);
    # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE);
    # RwD3D9SetTransform(D3DTS_TEXTURE0, &CNtlPLGlobal::m_mD3D9IdentityMatrix);
    # RwD3D9SetTexture(baseTexture, 0);
    #
    # // Character effect color(poisonous, dodge), field color, sphere, cube and so on
    # EnvColor = (((RwUInt32)color->alpha) << 24) | (((RwUInt32)color->red) << 16) | (((RwUInt32)color->green) << 8) | color->blue;
    #
    # // get the current skin colors & textures
    # if(RpNtlMaterialExtGetFlag(pParam->mesh->material) & rpNTL_MATERIAL_SKIN_COLOR)
    # {
    # SkinColor = (((RwUInt32)color->alpha) << 24) | (((RwUInt32)pParam->pSkinColor->red) << 16) | (((RwUInt32)pParam->pSkinColor->green) << 8) | pParam->pSkinColor->blue;
    #
    # FinalColor = SkinColor;
    # }
    # else
    # {
    # FinalColor = EnvColor;
    # }
    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0x88888888)

    RwRenderStateGet(rwRENDERSTATESRCBLEND, (void*)&srcBlend)
    RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void*)&destBlend)
    RwRenderStateGet(rwRENDERSTATEZWRITEENABLE, (void*)&zWriteEnable)
    RwRenderStateGet(rwRENDERSTATEVERTEXALPHAENABLE, (void*)&bAlphaEnable)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TFACTOR)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTransform(D3DTS_TEXTURE0, CNtlPLGlobal.m_mD3D9IdentityMatrix)
    RwD3D9SetTexture(None, 0)


    # Character effect color(poisonous, dodge), field color, sphere, cube and so on
    EnvColor = ((color.alpha) << 24) | ((color.red) << 16) | ((color.green) << 8) | color.blue

    # get the current skin colors & textures
    if RpNtlMaterialExtGetFlag(pParam.mesh.material) & rpNTL_MATERIAL_SKIN_COLOR:
        SkinColor = ((color.alpha) << 24) | ((pParam.pSkinColor.red) << 16) | ((pParam.pSkinColor.green) << 8) | pParam.pSkinColor.blue

        FinalColor = SkinColor
    else:
        FinalColor = EnvColor

    if pParam.resEntryHeader.indexBuffer:
        RwD3D9DrawIndexedPrimitive(pParam.resEntryHeader.primType, pParam.mesh.baseIndex, 0, pParam.mesh.numVertices, pParam.mesh.startIndex, pParam.mesh.numPrimitives)
    else:

        RwD3D9DrawPrimitive(pParam.resEntryHeader.primType, pParam.mesh.baseIndex, pParam.mesh.numPrimitives)

    # restore
    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
    RwD3D9SetTransform(D3DTS_TEXTURE0, CNtlPLGlobal.m_mD3D9IdentityMatrix)
    RwD3D9SetTexture(None, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_RESULTARG, D3DTA_CURRENT)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, bAlphaEnable)

    # when selecting the target
    if RpNtlMaterialExtGetFlag(pParam.mesh.material) & rpNTL_MATERIAL_ADD_COLOR:
        pAddColor = None
        pAddColor = RpNtlMaterialExtGetAddColor(pParam.mesh.material)

        RwD3D9SetTexture(baseTexture, 0)

        EnvColor = ((pAddColor.alpha) << 24) | ((pAddColor.red) << 16) | ((pAddColor.green) << 8) | pAddColor.blue

        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, False)
        RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, EnvColor)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        RwRenderStateSet(rwRENDERSTATESRCBLEND,rwBLENDONE)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND,rwBLENDONE)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TFACTOR)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

        if pParam.resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(pParam.resEntryHeader.primType, pParam.mesh.baseIndex, 0, pParam.mesh.numVertices, pParam.mesh.startIndex, pParam.mesh.numPrimitives)
        else:
            RwD3D9DrawPrimitive(pParam.resEntryHeader.primType, pParam.mesh.baseIndex, pParam.mesh.numPrimitives)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, bAlphaEnable)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, zWriteEnable)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, bAlphaEnable)

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this
