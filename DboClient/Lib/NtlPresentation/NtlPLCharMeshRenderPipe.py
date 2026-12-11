# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipe.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipe.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCharMeshRenderPipe import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)


RwTexture* CNtlPLCharMeshRenderPipe.m_pPetrify = None
RwBool CNtlPLCharMeshRenderPipe.m_ToggleEMUVAni = True


def __init__(self):
    RwMatrix _SEMTexMat =

    m_SEMTexMat = _SEMTexMat

    m_mapTinyColorTex.clear()

    if not m_pPetrify:
        m_pPetrify = CNtlPLResourceManager.GetInstance().LoadTexture("petrify", ".\\texture\\effect\\")

def __del__(self):
    for each(std.pair<D3DCOLOR, RwTexture*> pair in m_mapTinyColorTex)
        if pair.second:
            pDel = RwTexture(pair.second)
            RwTextureDestroy(pDel)

            # Do Not manage reference counts
            pDel = None

    m_mapTinyColorTex.clear()

    #NTL_DELETE(m_pPetrify);

def GetRenderCase(self, _pParam) -> None:
    m_DogiWearingOnly = False
    m_pDogiEditedColorTex = None

    # material extension
    m_pParam = sMatExtInfo(_pParam)

    # petrify
    m_PetrifySkillActivated = RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_PETRIFY

    # combination color
    m_pCombinationColor = m_pParam.mesh.material.color

    # We're wearing a dogi without a emblem
    if (m_pParam.flags & rpGEOMETRYTEXTURED2) and (RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_EMBLEM) and not m_pParam.pEmblemTex:
        m_DogiWearingOnly = True

    # Dogi pants have only rpNTL_MATERIAL_DOGI_PANTS
    if (RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_DOGI_PANTS) or (RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_DOGI_SKIRT):
        m_DogiWearingOnly = True

    # NPC, MOB, VEHICLE specular enviroment map
    m_pSEM = RpNtlMaterialExtGetEnvMapTexture(m_pParam.mesh.material)

    # emblem check; all races can have dogis and the dogis only can have the emblems
    m_EmblemWorking = ((m_pParam.flags & rpGEOMETRYTEXTURED2) and (RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_EMBLEM) and m_pParam.pEmblemTex)

    # Dogi edited color textures
    if m_EmblemWorking or m_DogiWearingOnly:
        m_pDogiEditedColorTex = GetTinyColorTex(m_pParam.pDogiColor)

    # Base texture
    m_pBaseTexture = m_pParam.mesh.material.texture

    # MultiTexture only can be for the face or Majin vest
    m_pMultiTexture = RpNtlMaterialExtGetTexture(m_pParam.mesh.material)

    # Character effect color(poisonous, dodge), field color, sphere, cube and so on
    m_EnvColor = ((m_pCombinationColor.alpha) << 24) | ((m_pCombinationColor.red) << 16) | ((m_pCombinationColor.green) << 8) | m_pCombinationColor.blue

    # fake enviroment map
    m_EMUVWorking = (RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_EMUV)

    if m_EMUVWorking:
        m_pEnvMap = RpNtlMaterialExtGetUVTexture(m_pParam.mesh.material)
        m_pTexMat = RpNtlMaterialExtGetUVTransform(m_pParam.mesh.material)

    # Color
    if RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_SKIN_COLOR:
        # Skin color
        m_SkinColor = ((m_pParam.pSkinColor.alpha) << 24) | ((m_pParam.pSkinColor.red) << 16) | ((m_pParam.pSkinColor.green) << 8) | m_pParam.pSkinColor.blue

        # All color(skin & enviroment)
        RwRGBAReal Result, EnvColorReal
        RwRGBARealFromRwRGBA(Result, m_pParam.pSkinColor)
        RwRGBARealFromRwRGBA(EnvColorReal, m_pCombinationColor)
        Result.alpha = EnvColorReal.alpha * Result.alpha
        Result.red = EnvColorReal.red * Result.red
        Result.green = EnvColorReal.green * Result.green
        Result.blue = EnvColorReal.blue * Result.blue
        m_AllColor = ((Result.alpha * 255.0) << 24) | ((Result.red * 255.0) << 16) | ((Result.green * 255.0) << 8) | (Result.blue * 255.0)

        # Skin textures
        m_pSkinTexture = CNtlDefaultItemTable.GetInstance().GetSkinTex(m_SkinColor)
        NTL_ASSERTE(m_pSkinTexture)
    else:
        m_AllColor = m_EnvColor

def GetTinyColorTex(self, _RGBA) -> "RwTexture":
    KeyColor = 0xff000000 | _RGBA.red << 16 | _RGBA.green << 8 | _RGBA.blue

    if m_mapTinyColorTex.find(KeyColor) == m_mapTinyColorTex.end():
        CreateTex = CNtlPLResourceManager.GetInstance().CreateTexture("TinyColorTex", 2, 2, 32, rwRASTERFORMAT8888)
        CNtlPLResourceManager.GetInstance().SetColor(CreateTex, DWORD(KeyColor))
        m_mapTinyColorTex[KeyColor] = CreateTex
        return CreateTex

    return m_mapTinyColorTex[KeyColor]

def RenderCharTgtSelecting(self, basetexture) -> None:
    if RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_ADD_COLOR:
        pAddColor = None
        pAddColor = RpNtlMaterialExtGetAddColor(m_pParam.mesh.material)

        if m_PetrifySkillActivated:
            RwD3D9SetTexture(m_pPetrify, 0)
        else:
            RwD3D9SetTexture(basetexture, 0)

        RwD3D9SetTexture(None, 1)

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

        if m_pParam.resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(m_pParam.resEntryHeader.primType, m_pParam.mesh.baseIndex, 0, m_pParam.mesh.numVertices, m_pParam.mesh.startIndex, m_pParam.mesh.numPrimitives)
        else:
            RwD3D9DrawPrimitive(m_pParam.resEntryHeader.primType, m_pParam.mesh.baseIndex, m_pParam.mesh.numPrimitives)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, m_zWriteEnable)
