# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipe.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlMaterialExt import *  # noqa: F403 (it is fine)


dRW_DXT1_ALPHA_CHECKER_ON = {g_DXT1AlphaChecker = RpNtlMaterialExtGetFlag(m_pParam.mesh.material) & rpNTL_MATERIAL_DXT1_ALPHA_CHECK;}
dRW_DXT1_ALPHA_CHECKER_OFF = {g_DXT1AlphaChecker = False;}


class CNtlPLCharMeshRenderPipe:
    # public:  (we are all consenting adults here)
    MAP_TINY_COLOR_TEX = dict
    MAP_TINY_COLOR_TEX_ITER = dict.iterator

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_SEMTexMat: "RwMatrix" = None
    self.m_mapTinyColorTex: "MAP_TINY_COLOR_TEX" = None
    D3DCOLOR m_EnvColor, m_SkinColor, m_AllColor
    RwBlendFunction m_srcBlend, m_destBlend
    self.m_zWriteEnable: "RwBool" = None
    self.m_bAlphaEnable: "RwBool" = None
    self.m_pEnvMap: "RwTexture" = None
    self.m_pTexMat: "RwMatrix" = None
    self.m_EMUVWorking: "RwBool" = None
    self.m_pBaseTexture: "RwTexture" = None
    self.m_pMultiTexture: "RwTexture" = None
    self.m_EmblemWorking: "RwBool" = None
    self.m_DogiWearingOnly: "RwBool" = None
    self.m_pSkinTexture: "RwTexture" = None
    self.m_pDogiEditedColorTex: "RwTexture" = None
    self.m_pParam: "sMatExtInfo" = None
    self.m_pCombinationColor: "RwRGBA" = None
    self.m_pSEM: "RwTexture" = None
    self.m_pPetrify: "RwTexture" = None
    self.m_PetrifySkillActivated: "RwBool" = None

    # protected:  (we are all consenting adults here)
    self.m_ToggleEMUVAni: "RwBool" = None

    # public:  (we are all consenting adults here)
    @abstractmethod
    def Execute(self, _pParam) -> None: ...
    def GetRenderCase(self, _pParam) -> None: ...
    def RenderCharTgtSelecting(self, basetexture) -> None: ...
    def GetTinyColorTex(self, _pRGBA) -> "RwTexture": ...

    # public:  (we are all consenting adults here)
    def GetSEMTexMat(self) -> "RwMatrix":
        return &m_SEMTexMat
    def ToggleEMUVAni(self, _Visibility) -> "VOID":
        m_ToggleEMUVAni = _Visibility
    def GetToggleEMUVAni(self) -> "RwBool":
        return m_ToggleEMUVAni
