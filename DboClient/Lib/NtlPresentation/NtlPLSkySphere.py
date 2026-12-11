# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSkySphere.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSkySphere.cpp` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSkySphere import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from ntlworlddi import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)

def __init__(self):
    m_VisibilityFlag = True

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLSkySphere::Create")

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED, 0)

    # Dummy sky atomic
    m_pDummySkyLayer = NTL_NEW sSKY_LAYER
    m_pDummySkyLayer._pAtom = None
    m_pDummySkyLayer._pRender = False

    # Diffuse sky atomic
    m_pBaseSkyLayer[0] = NTL_NEW sSKY_LAYER
    m_pBaseSkyLayer[0]._pAtom = None
    m_pBaseSkyLayer[0]._pRender = False

    # Base sky atomic
    m_pBaseSkyLayer[1] = NTL_NEW sSKY_LAYER
    m_pBaseSkyLayer[1]._pAtom = API_PL_LoadAtomic("world\\mesh\\Sphere_sky_base.dff", "texture\\ntlwe\\Sky\\")
    m_pBaseSkyLayer[1]._pRender = False
    DBO_ASSERT(m_pBaseSkyLayer[1]._pAtom, "Resource load failed.")

    API_PL_AtomicSetGeoFlags(m_pBaseSkyLayer[1]._pAtom, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYMODULATEMATERIALCOLOR | rpGEOMETRYTEXTURED)
    API_PL_AtomicSetMaterialSetAlpha(m_pBaseSkyLayer[1]._pAtom, 255)

    # blending temporary sky atomics
    m_pBlendedTmpLayer[0] = NTL_NEW sSKY_LAYER
    m_pBlendedTmpLayer[0]._pAtom = None
    m_pBlendedTmpLayer[0]._pRender = False

    m_pBlendedTmpLayer[1] = NTL_NEW sSKY_LAYER
    m_pBlendedTmpLayer[1]._pAtom = None
    m_pBlendedTmpLayer[1]._pRender = False

    # blending sky atomics
    m_pBlendedSkyLayer[0] = NTL_NEW sSKY_LAYER
    m_pBlendedSkyLayer[0]._pAtom = API_PL_LoadAtomic("world\\mesh\\Sphere_sky_blended0.dff", "texture\\ntlwe\\Sky\\")
    m_pBlendedSkyLayer[0]._pRender = False
    DBO_ASSERT(m_pBlendedSkyLayer[0]._pAtom, "Resource load failed.")

    API_PL_AtomicSetGeoFlags(m_pBlendedSkyLayer[0]._pAtom, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYMODULATEMATERIALCOLOR | rpGEOMETRYTEXTURED)
    API_PL_AtomicSetMaterialSetAlpha(m_pBlendedSkyLayer[0]._pAtom, 255)

    m_pBlendedSkyLayer[1] = NTL_NEW sSKY_LAYER
    m_pBlendedSkyLayer[1]._pAtom = API_PL_LoadAtomic("world\\mesh\\Sphere_sky_blended1.dff", "texture\\ntlwe\\Sky\\")
    m_pBlendedSkyLayer[1]._pRender = False
    DBO_ASSERT(m_pBlendedSkyLayer[1]._pAtom, "Resource load failed.")

    API_PL_AtomicSetGeoFlags(m_pBlendedSkyLayer[1]._pAtom, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYMODULATEMATERIALCOLOR | rpGEOMETRYTEXTURED)
    API_PL_AtomicSetMaterialSetAlpha(m_pBlendedSkyLayer[1]._pAtom, 255)

    NTL_RETURN(True)


def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLSkySphere::Destroy")

    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED)

    if m_pDummySkyLayer:
        NTL_DELETE(m_pDummySkyLayer)
    if m_pBaseSkyLayer[0]:
        NTL_DELETE(m_pBaseSkyLayer[0])
    if m_pBaseSkyLayer[1]:
        NTL_DELETE(m_pBaseSkyLayer[1])
    if m_pBlendedSkyLayer[0]:
        NTL_DELETE(m_pBlendedSkyLayer[0])
    if m_pBlendedSkyLayer[1]:
        NTL_DELETE(m_pBlendedSkyLayer[1])
    if m_pBlendedTmpLayer[0]:
        NTL_DELETE(m_pBlendedTmpLayer[0])
    if m_pBlendedTmpLayer[1]:
        NTL_DELETE(m_pBlendedTmpLayer[1])

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "RwBool":
    if CNtlPLGlobal.m_bWorldSkyVisible == False:
        return True

    UpdateFieldVariation(fElapsed)

    m_pBaseSkyLayer[1].Rotate(m_pBaseSkyLayer[1]._RotSpeedMPS)
    m_pBlendedSkyLayer[0].Rotate(m_pBlendedSkyLayer[0]._RotSpeedMPS)
    m_pBlendedSkyLayer[1].Rotate(m_pBlendedSkyLayer[1]._RotSpeedMPS)
    API_PL_RotationAtomic(m_pBaseSkyLayer[1]._pAtom, m_pBaseSkyLayer[1]._RotSpeed, rwCOMBINEREPLACE)
    API_PL_RotationAtomic(m_pBlendedSkyLayer[0]._pAtom, m_pBlendedSkyLayer[0]._RotSpeed, rwCOMBINEREPLACE)
    API_PL_RotationAtomic(m_pBlendedSkyLayer[1]._pAtom, m_pBlendedSkyLayer[1]._RotSpeed, rwCOMBINEREPLACE)

    if m_pBaseSkyLayer[1]._pRender:
        API_PL_TranslationAtomic(m_pBaseSkyLayer[1]._pAtom, m_WorldDatumPos, rwCOMBINEPOSTCONCAT)

    if m_pBlendedSkyLayer[0]._pRender:
        API_PL_TranslationAtomic(m_pBlendedSkyLayer[0]._pAtom, m_WorldDatumPos, rwCOMBINEPOSTCONCAT)

    if m_pBlendedSkyLayer[1]._pRender:
        API_PL_TranslationAtomic(m_pBlendedSkyLayer[1]._pAtom, m_WorldDatumPos, rwCOMBINEPOSTCONCAT)

    return True

def HandleEvents(self, pMsg) -> None:
    # 1. only one type of sphere sky must be created
    # 2. there was no need to think the variation; interpolation over
    # 3. the atomics 4 sky has a texture which's got "sky_sp" so careful with this when loading textures

    if CheckEventsWorldEffectChanged(pMsg):
        pNtlFieldProp = sNTL_FIELD_PROP(pMsg.pData)
        m_InterpolationMode = 0x00000000
        m_RestTime4Change[0] = -999.0
        m_RestTime4Change[1] = -999.0
        m_RestTime4Change[2] = -999.0

        # force to change current test textures
        if strcmp(pNtlFieldProp._BaseSkyTexName, API_PL_AtomicGetTexture(m_pBaseSkyLayer[1]._pAtom).name):
            if strcmp(pNtlFieldProp._BaseSkyTexName, "null"):
                pTexture = CNtlPLResourceManager.GetInstance().LoadTexture(pNtlFieldProp._BaseSkyTexName, "texture\\ntlwe\\sky\\")
                DBO_ASSERT(pTexture, "Texture load failed.")

                API_PL_AtomicSetTexture(m_pBaseSkyLayer[1]._pAtom, pTexture)
                API_PL_AtomicSetMaterialSetAlpha(m_pBaseSkyLayer[1]._pAtom, 255)
                RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR)
                CNtlPLResourceManager.GetInstance().UnLoadTexture(pTexture)
                m_pBaseSkyLayer[1]._pRender = True
            else:
                m_pBaseSkyLayer[1]._pRender = False

        if strcmp(pNtlFieldProp._BlendedTexName[0], API_PL_AtomicGetTexture(m_pBlendedSkyLayer[0]._pAtom).name):
            if strcmp(pNtlFieldProp._BlendedTexName[0], "null"):
                pTexture = CNtlPLResourceManager.GetInstance().LoadTexture(pNtlFieldProp._BlendedTexName[0], "texture\\ntlwe\\sky\\")
                DBO_ASSERT(pTexture, "Texture load failed.")

                API_PL_AtomicSetTexture(m_pBlendedSkyLayer[0]._pAtom, pTexture)
                API_PL_AtomicSetMaterialSetAlpha(m_pBlendedSkyLayer[0]._pAtom, 255)
                RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR)
                CNtlPLResourceManager.GetInstance().UnLoadTexture(pTexture)
                m_pBlendedSkyLayer[0]._pRender = True
            else:
                m_pBlendedSkyLayer[0]._pRender = False

        if strcmp(pNtlFieldProp._BlendedTexName[1], API_PL_AtomicGetTexture(m_pBlendedSkyLayer[1]._pAtom).name):
            if strcmp(pNtlFieldProp._BlendedTexName[1], "null"):
                pTexture = CNtlPLResourceManager.GetInstance().LoadTexture(pNtlFieldProp._BlendedTexName[1], "texture\\ntlwe\\sky\\")
                DBO_ASSERT(pTexture, "Texture load failed.")

                API_PL_AtomicSetTexture(m_pBlendedSkyLayer[1]._pAtom, pTexture)
                API_PL_AtomicSetMaterialSetAlpha(m_pBlendedSkyLayer[1]._pAtom, 255)
                RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR)
                CNtlPLResourceManager.GetInstance().UnLoadTexture(pTexture)
                m_pBlendedSkyLayer[1]._pRender = True
            else:
                m_pBlendedSkyLayer[1]._pRender = False

        # force interpolation of speed
        m_pBaseSkyLayer[1]._RotSpeedMPS = pNtlFieldProp._BaseSkySpeed
        m_pBlendedSkyLayer[0]._RotSpeedMPS = pNtlFieldProp._BlendedTexSpeed[0]
        m_pBlendedSkyLayer[1]._RotSpeedMPS = pNtlFieldProp._BlendedTexSpeed[1]

def UpdateFieldVariation(self, fElapsed) -> None:
    return
