# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSkyDragon.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSkyDragon.cpp` (292 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSkyDragon import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from ntlworlddi import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
import crtdbg  # surely this is on PyPI
HEAP_CHECK = lambda : do { if (not _CrtCheckMemory()) { OutputDebugStringA("HEAP CORRUPTION DETECTED in NtlPLSkyDragon.cpp\n"); __debugbreak(); } } while(0)
# #else
HEAP_CHECK = lambda : ((void)0)
# #endif
from ceventhandler import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)


def __init__(self):
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED)
    SetLayer(PLENTITY_LAYER_SKY)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_SKY)

    m_pDummySkyLayer = None
    m_pBaseSkyLayer[0] = None
    m_pBaseSkyLayer[1] = None
    m_pBlendedSkyLayer[0] = None
    m_pBlendedSkyLayer[1] = None
    m_pBlendedTmpLayer[0] = None
    m_pBlendedTmpLayer[1] = None

    m_RestTime4Change[0] = -999.0
    m_RestTime4Change[1] = -999.0
    m_RestTime4Change[2] = -999.0

    m_VisibilityFlag = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLSkyDragon::Create")

    pTexture: "RwTexture" = None

    # Dummy sky atomic
    m_pDummySkyLayer = NTL_NEW sSKY_LAYER
    HEAP_CHECK()
    m_pDummySkyLayer._pAtom = API_PL_LoadAtomic("world\\mesh\\sky_dummy.dff", ".\\texture\\ntlwe\\sky\\")
    HEAP_CHECK()
    m_pDummySkyLayer._pRender = True
    if not m_pDummySkyLayer._pAtom:
        DBO_WARNING_MESSAGE("CNtlPLSkyDragon::Create : Failed to load sky_dummy.dff")
        NTL_DELETE(m_pDummySkyLayer)
        NTL_RETURN(False)

    API_PL_AtomicSetGeoFlags(m_pDummySkyLayer._pAtom, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYMODULATEMATERIALCOLOR | rpGEOMETRYTEXTURED)

    # Diffuse sky atomic
    m_pBaseSkyLayer[0] = NTL_NEW sSKY_LAYER
    m_pBaseSkyLayer[0]._pAtom = None
    m_pBaseSkyLayer[0]._pRender = False

    # Base sky atomic
    m_pBaseSkyLayer[1] = NTL_NEW sSKY_LAYER
    m_pBaseSkyLayer[1]._pAtom = API_PL_LoadAtomic("world\\mesh\\sky_base.dff", ".\\texture\\ntlwe\\Sky\\")
    HEAP_CHECK()
    m_pBaseSkyLayer[1]._pRender = False
    if not m_pBaseSkyLayer[1]._pAtom:
        DBO_WARNING_MESSAGE("CNtlPLSkyDragon::Create : Failed to load sky_base.dff (base)")
        NTL_RETURN(False)

    API_PL_AtomicSetGeoFlags(m_pBaseSkyLayer[1]._pAtom, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYMODULATEMATERIALCOLOR | rpGEOMETRYTEXTURED)

    pTexture = CNtlPLResourceManager.GetInstance().LoadTexture("sky01.png", ".\\texture\\ntlwe\\sky\\")
    HEAP_CHECK()
    if not pTexture:
        DBO_WARNING_MESSAGE("CNtlPLSkyDragon::Create : Texture sky01.png load failed")
        NTL_RETURN(False)

    API_PL_AtomicSetTexture(m_pBaseSkyLayer[1]._pAtom, pTexture)
    API_PL_AtomicSetMaterialSetAlpha(m_pBaseSkyLayer[1]._pAtom, 255)
    RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR)
    CNtlPLResourceManager.GetInstance().UnLoadTexture(pTexture)

    # blending temporary sky atomics
    m_pBlendedSkyLayer[0] = NTL_NEW sSKY_LAYER
    m_pBlendedSkyLayer[0]._pAtom = API_PL_LoadAtomic("world\\mesh\\sky_base.dff", ".\\texture\\ntlwe\\Sky\\")
    HEAP_CHECK()
    m_pBlendedSkyLayer[0]._pRender = False
    if not m_pBlendedSkyLayer[0]._pAtom:
        DBO_WARNING_MESSAGE("CNtlPLSkyDragon::Create : Failed to load sky_base.dff (blended)")
        NTL_RETURN(False)

    API_PL_AtomicSetGeoFlags(m_pBlendedSkyLayer[0]._pAtom, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYMODULATEMATERIALCOLOR | rpGEOMETRYTEXTURED)

    pTexture = CNtlPLResourceManager.GetInstance().LoadTexture("cloud-t03.png", ".\\texture\\ntlwe\\sky\\")
    HEAP_CHECK()
    if not pTexture:
        DBO_WARNING_MESSAGE("CNtlPLSkyDragon::Create : Texture cloud-t03.png load failed")
        NTL_RETURN(False)

    API_PL_AtomicSetTexture(m_pBlendedSkyLayer[0]._pAtom, pTexture)
    API_PL_AtomicSetMaterialSetAlpha(m_pBlendedSkyLayer[0]._pAtom, 255)
    RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR)
    CNtlPLResourceManager.GetInstance().UnLoadTexture(pTexture)

    m_pBlendedSkyLayer[1] = NTL_NEW sSKY_LAYER
    m_pBlendedSkyLayer[1]._pAtom = None
    m_pBlendedSkyLayer[1]._pRender = False

    m_pBlendedTmpLayer[0] = NTL_NEW sSKY_LAYER
    m_pBlendedTmpLayer[0]._pAtom = None
    m_pBlendedTmpLayer[0]._pRender = False

    m_pBlendedTmpLayer[1] = NTL_NEW sSKY_LAYER
    m_pBlendedTmpLayer[1]._pAtom = None
    m_pBlendedTmpLayer[1]._pRender = False

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLSkyDragon::Destroy")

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

def HandleEvents(self, pMsg) -> None:
    return

def VisibilitySwitch(self, _Switch) -> "VOID":
    m_VisibilityFlag = _Switch
    if m_pBaseSkyLayer[1]:
        m_pBaseSkyLayer[1]._pRender = _Switch
    if m_pBlendedSkyLayer[0]:
        m_pBlendedSkyLayer[0]._pRender = _Switch

def FadeLerp(self, _CFS, _pAtom, _STime, _ETime) -> "VOID":
    if _CFS == eCFS_NOTHING:
        API_PL_AtomicSetMaterialSetAlpha(_pAtom, 0)
    elif _CFS == eCFS_IN:
        API_PL_AtomicSetMaterialSetAlpha(_pAtom, RpNtlWorldUInt8PropLerp(0, 255, _STime, dSKY_DRAGON_FADE_VARIATION_TIME))
    elif _CFS == eCFS_OUT:
        API_PL_AtomicSetMaterialSetAlpha(_pAtom, RpNtlWorldUInt8PropLerp(255, 0, _STime, dSKY_DRAGON_FADE_VARIATION_TIME))

def VisibilitySwitchOfMainSky(self, _Switch) -> "VOID":
    pBaseSky = CNtlPLSky(GetSceneManager().GetSky())
    pBaseSky.m_VisibilityFlag = _Switch

def UpdateFieldVariation(self, fElapsed) -> None:
    if m_RestTime4Change[0] >= 0.0:
        m_RestTime4Change[0] -= g_GetElapsedTime()

        if m_pBaseSkyLayer[1] and m_pBaseSkyLayer[1]._pAtom:
            FadeLerp(m_CFSIdx, m_pBaseSkyLayer[1]._pAtom, m_RestTime4Change[0], dSKY_DRAGON_FADE_VARIATION_TIME)
        if m_pBlendedSkyLayer[0] and m_pBlendedSkyLayer[0]._pAtom:
            FadeLerp(m_CFSIdx, m_pBlendedSkyLayer[0]._pAtom, m_RestTime4Change[0], dSKY_DRAGON_FADE_VARIATION_TIME)

        if m_RestTime4Change[0] < 0:
            m_RestTime4Change[0] = -999.0

            if m_CFSIdx == eCFS_IN:
                if m_pBaseSkyLayer[1] and m_pBaseSkyLayer[1]._pAtom:
                    API_PL_AtomicSetMaterialSetAlpha(m_pBaseSkyLayer[1]._pAtom, 255)
                if m_pBlendedSkyLayer[0] and m_pBlendedSkyLayer[0]._pAtom:
                    API_PL_AtomicSetMaterialSetAlpha(m_pBlendedSkyLayer[0]._pAtom, 255)

                VisibilitySwitch(True)
                VisibilitySwitchOfMainSky(False)

                m_CFSIdx = eCFS_NOTHING
            elif m_CFSIdx == eCFS_OUT:
                if m_pBaseSkyLayer[1] and m_pBaseSkyLayer[1]._pAtom:
                    API_PL_AtomicSetMaterialSetAlpha(m_pBaseSkyLayer[1]._pAtom, 0)
                if m_pBlendedSkyLayer[0] and m_pBlendedSkyLayer[0]._pAtom:
                    API_PL_AtomicSetMaterialSetAlpha(m_pBlendedSkyLayer[0]._pAtom, 0)

                VisibilitySwitch(False)
                VisibilitySwitchOfMainSky(True)

                m_CFSIdx = eCFS_NOTHING

def Update(self, fElapsed) -> "RwBool":
    if CNtlPLGlobal.m_bWorldSkyVisible == False:
        return True

    if not m_pDummySkyLayer or not m_pBaseSkyLayer[1] or not m_pBlendedSkyLayer[0]:
        return True

    # update fade variation
    UpdateFieldVariation(fElapsed)

    # update trasform variation
    if m_pDummySkyLayer._pAtom:
        API_PL_TranslationAtomic(m_pDummySkyLayer._pAtom, m_WorldDatumPos, rwCOMBINEREPLACE)

    m_pBaseSkyLayer[1].Rotate(dSKY_DRAGON_LAYER0_ROTATION_SPEED)
    m_pBlendedSkyLayer[0].Rotate(dSKY_DRAGON_LAYER1_ROTATION_SPEED)
    if m_pBaseSkyLayer[1]._pAtom:
        API_PL_RotationAtomic(m_pBaseSkyLayer[1]._pAtom, m_pBaseSkyLayer[1]._RotSpeed, rwCOMBINEREPLACE)
    if m_pBlendedSkyLayer[0]._pAtom:
        API_PL_RotationAtomic(m_pBlendedSkyLayer[0]._pAtom, m_pBlendedSkyLayer[0]._RotSpeed, rwCOMBINEREPLACE)

    if m_pBaseSkyLayer[0]._pRender and m_pBaseSkyLayer[0]._pAtom:
        API_PL_TranslationAtomic(m_pBaseSkyLayer[0]._pAtom, m_WorldDatumPos, rwCOMBINEREPLACE)

    if m_pBaseSkyLayer[1]._pRender and m_pBaseSkyLayer[1]._pAtom:
        API_PL_TranslationAtomic(m_pBaseSkyLayer[1]._pAtom, m_WorldDatumPos, rwCOMBINEPOSTCONCAT)

    if m_pBlendedSkyLayer[0]._pRender and m_pBlendedSkyLayer[0]._pAtom:
        API_PL_TranslationAtomic(m_pBlendedSkyLayer[0]._pAtom, m_WorldDatumPos, rwCOMBINEPOSTCONCAT)

    return True

def FadeIn(self) -> "VOID":
    m_CFSIdx = eCFS_IN
    m_RestTime4Change[0] = dSKY_DRAGON_FADE_VARIATION_TIME

    VisibilitySwitch(True)
    VisibilitySwitchOfMainSky(True)

def FadeOut(self) -> "VOID":
    m_CFSIdx = eCFS_OUT
    m_RestTime4Change[0] = dSKY_DRAGON_FADE_VARIATION_TIME

    VisibilitySwitch(True)
    VisibilitySwitchOfMainSky(True)
