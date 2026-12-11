# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRenderState.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRenderState.cpp` (1218 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)

from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)


# 占쏙옙占쏙옙
# typedef void (*fnRenderState)(void)

g_BeginRS = [ None,
None,
None,
None,
BeginCharacterDecalState,
BeginNameRenderState,
BeginDamageBoxRenderState,
None,
None,
None,
None,
None,
None,
None,
None,
None,
None,}

g_EndRS = [ None,
None,
None,
None,
EndCharacterDecalState,
EndNameRenderState,
EndDamageBoxRenderState,
None,
None,
None,
None,
None,
None,
None,
None,
None,
None,}

def BeginRenderGroupLayer(uiRenderLayer) -> None:
    if g_BeginRS[uiRenderLayer]:
        (*g_BeginRS[uiRenderLayer])()

def EndRenderGroupLayer(uiRenderLayer) -> None:
    if g_EndRS[uiRenderLayer]:
        (*g_EndRS[uiRenderLayer])()


def BeginTreeRenderState() -> None:
    RwRenderStateSet( rwRENDERSTATECULLMODE,rwCULLMODECULLNONE)
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0xd0 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

def EndTreeRenderState() -> None:
    RwRenderStateSet( rwRENDERSTATECULLMODE,rwCULLMODECULLBACK)
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATER )

def BeginNameRenderState() -> None:
    RwD3D9SetTexture(None, 0)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def EndNameRenderState() -> None:
    RwD3D9SetTexture(None, 0)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND,rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND,rwBLENDINVSRCALPHA)

def BeginDamageBoxRenderState() -> None:
    RwD3D9SetTexture(None, 0)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def EndDamageBoxRenderState() -> None:
    RwD3D9SetTexture(None, 0)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND,rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND,rwBLENDINVSRCALPHA)

def BeginGuiRenderState() -> None:
    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)

    RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    # stage 0 alpha : nada
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def EndGuiRenderState() -> None:
    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)

    RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def BeginCharacterDecalState() -> None:
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)


def EndCharacterDecalState() -> None:
    RwD3D9SetTexture(None, 0)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

def BegTerrainLayerCommonState() -> None:
    BeginLightState(False)

    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, dGET_WORLD_PARAM().ClrDayAndNight)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
def EndTerrainLayerCommonState() -> None:
    EndLightState()

    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)

    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)

    mIdentity: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE1, mIdentity)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

def BegTerrainBaseLayerState(IsTileTransparencyUse) -> None:
    if IsTileTransparencyUse:
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    else:
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

def EndTerrainBaseLayerState(IsTileTransparencyUse) -> None:
    if IsTileTransparencyUse:
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

def BegTerrainDetailLayerState(IsTileTransparencyUse) -> None:
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
    if IsTileTransparencyUse:
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    else:
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

def EndTerrainDetailLayerState(IsTileTransparencyUse) -> None:
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

def BeginTerrrainShadowState() -> None:
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACEPOSITION)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

def EndTerrrainShadowState() -> None:
    RwD3D9SetTexture(None, 2)

    mIdentity: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE2, mIdentity)

    RwD3D9SetTextureStageState(2, D3DTSS_TEXCOORDINDEX, 2)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

def BeginTerrainWireFrameState() -> None:
    BeginFogState(False)
    BeginLightState(False)

    RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_WIREFRAME)
    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xff808080)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)

def EndTerrainWireFrameState() -> None:
    EndFogState()
    EndLightState()

    RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_SOLID)
    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)


def BegBaseSkyRenderState() -> None:
    BeginFogState(False)
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    fDistMax = 768.0
    RpNtlActiveCameraSetFarDistance(fDistMax)

    return


def EndBaseSkyRenderState() -> None:
    EndFogState()
    EndLightState()

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    RpNtlActiveCameraSetFarDistance(GetNtlPLOptionManager().GetInstance().GetTerrainFar())

    return


def BegDummySkyRenderState() -> None:
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    fDistMax = 768.0
    RpNtlActiveCameraSetFarDistance(fDistMax)

    return


def EndDummySkyRenderState() -> None:
    EndLightState()

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    RpNtlActiveCameraSetFarDistance(GetNtlPLOptionManager().GetInstance().GetTerrainFar())

    return


def BegLinearFogRenderState(iFogColor, Start, End) -> None:
    RwRenderStateSet(rwRENDERSTATEFOGENABLE, True)
    RwRenderStateSet(rwRENDERSTATEFOGCOLOR, iFogColor)
    RwD3D9SetRenderState(D3DRS_FOGSTART, CNtlMath.FtoDW(Start))
    RwD3D9SetRenderState(D3DRS_FOGEND, CNtlMath.FtoDW(End))

    return

def EndLinearFogRenderState() -> None:
    RwRenderStateSet(rwRENDERSTATEFOGENABLE, False)

    return

def BeginEffectParticleSystemState() -> None:
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    # Disable stages 1-6 to prevent leftover state from previous draw calls
    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
def EndEffectParticleSystemState() -> None:
    EndLightState()

    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

def BeginEffectMeshSystemState(bBlend, srcBlend, destBlend, bZwrite) -> None:
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, bZwrite)

    # Disable stages 1-6 to prevent leftover state from previous draw calls
    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    if bBlend:
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)
def EndEffectMeshSystemState(bBlend) -> None:
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    if bBlend:
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BeginEffectImVertexSystemState(bBlend, srcBlend, destBlend) -> None:
    # Disable stages 1-6 to prevent leftover state from previous draw calls
    # (e.g. toon character shading) from tinting effects blue
    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    if bBlend:

        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def EndEffectImVertexSystemState(bBlend) -> None:
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    if bBlend:
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def BeginEffectTraceSystem(bBlend, srcBlend, destBlend) -> None:
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, bBlend)

    if bBlend:
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    # Disable stages 1-6 to prevent leftover state from previous draw calls
    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    #RwRenderStateSet(rwRENDERSTATESTENCILENABLE, (void*)TRUE);
    #RwRenderStateSet(rwRENDERSTATESTENCILFUNCTION, (void*)rwSTENCILFUNCTIONGREATER);
    #RwRenderStateSet(rwRENDERSTATESTENCILFUNCTIONREF, (void*)0x00000001);
    #RwRenderStateSet(rwRENDERSTATESTENCILFUNCTIONMASK, (void*)0xFFFFFFFF);
    #RwRenderStateSet(rwRENDERSTATESTENCILFUNCTIONWRITEMASK, (void*)0xFFFFFFFF);
    #RwRenderStateSet(rwRENDERSTATESTENCILFAIL, (void*)rwSTENCILOPERATIONKEEP);
    #RwRenderStateSet(rwRENDERSTATESTENCILZFAIL, (void*)rwSTENCILOPERATIONKEEP);
    #RwRenderStateSet(rwRENDERSTATESTENCILPASS, (void*)rwSTENCILOPERATIONINCRSAT);

def EndEffectTraceSystem(bBlend) -> None:
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    if bBlend:
        #RwRenderStateSet(rwRENDERSTATEZWRITEENABLE,			(void *)FALSE);
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    RwRenderStateSet(rwRENDERSTATESTENCILENABLE, False)

def BeginEffectHurricaneSystem(bBlend, srcBlend, destBlend) -> None:
    if bBlend:

        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

def EndEffectHurricaneSystem(bBlend) -> None:
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    if bBlend:
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def BeginEffectPostSystemState(srcBlend, destBlend) -> None:
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)

def EndEffectPostSystemState() -> None:
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BeginEffectDecalSystemState(bBlend, srcBlend, destBlend) -> None:
    BeginEffectImVertexSystemState(bBlend, srcBlend, destBlend)

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    fDepthBias = -0.00005
    RwD3D9SetRenderState(D3DRS_DEPTHBIAS, *((DWORD*)&fDepthBias))

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def EndEffectDecalSystemState(bBlend) -> None:
    RwD3D9SetRenderState(D3DRS_DEPTHBIAS, 0x00000000)
    EndEffectImVertexSystemState(bBlend)

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BeginPostEffectState(bEnable) -> None:
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    if bEnable:
        RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState (1, D3DTSS_COLOROP, D3DTOP_ADD)
        RwD3D9SetTextureStageState (1, D3DTSS_COLORARG1, D3DTA_CURRENT)
        RwD3D9SetTextureStageState (1, D3DTSS_COLORARG2, D3DTA_TEXTURE)

#------------------------------------------------------------------
#	FuncName	: BeginRenderState
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def EndPostEffectState(bEnable) -> None:
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    if bEnable:
        RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    # CzStateChange : Start
    # CzStateChange : New
    RwD3D9SetTextureStageState (1, D3DTSS_TEXCOORDINDEX, 1)
    # CzStateChange : End


def BeginBlurEffect() -> None:
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    RwD3D9SetTextureStageState (0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState (0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

def EndBlurEffect() -> None:
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)


def BeginNtlAtomicTwoSideState() -> None:
    RwRenderStateSet( rwRENDERSTATECULLMODE,rwCULLMODECULLNONE)

def EndNtlAtomicTwoSideState() -> None:
    RwRenderStateSet( rwRENDERSTATECULLMODE,rwCULLMODECULLBACK)

def BeginNtlAotmicAlphaTestStateShadow() -> None:
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0x70 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

def BeginNtlAotmicAlphaTestState() -> None:
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0xd0 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

def EndNtlAtomicAlphaTestState() -> None:
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0 )
    RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATER )

def UpdateAlphaState(bEnable) -> None:
    if bEnable:
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    else:
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

# woody1019 // Cz : 07.11.26
def SetWaterRenderStateBegin(SrcAlpha, DstAlpha, IsDepthMapEnable, DayAndNight) -> None:
    #RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void*)TRUE);
    #RwRenderStateSet(rwRENDERSTATESRCBLEND, (void*)SrcAlpha);
    #RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void*)DstAlpha);

    BeginLightState(False)

    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, DayAndNight)

    # Specular Alpha Map
    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACEPOSITION)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    # Specular Map
    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    # Base Map
    RwD3D9SetTextureStageState(2, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    # DepthMap
    RwD3D9SetTextureStageState(3, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(3, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
    RwD3D9SetTextureStageState(3, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
    RwD3D9SetTextureStageState(3, D3DTSS_COLORARG1, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(3, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    # CNtlPLWater::OnRender 占싫울옙占쏙옙 占쏙옙占쏙옙
    #RwD3D9SetTextureStageState(3, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
    #RwD3D9SetTextureStageState(3, D3DTSS_ALPHAARG1, D3DTA_TEXTURE);
    #RwD3D9SetTextureStageState(3, D3DTSS_ALPHAARG2, D3DTA_CURRENT);

def SetWaterRenderStateEnd() -> None:
    EndLightState()

    RwD3D9SetTexture(None, 0)
    RwD3D9SetTexture(None, 1)
    RwD3D9SetTexture(None, 2)
    RwD3D9SetTexture(None, 3)
    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)

    mIdentity: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE1, mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE2, mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE3, mIdentity)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXCOORDINDEX, 2)
    RwD3D9SetTextureStageState(3, D3DTSS_TEXCOORDINDEX, 3)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(3, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(3, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    #RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)FALSE);
    #RwRenderStateSet(rwRENDERSTATESRCBLEND, (void *)rwBLENDSRCALPHA);
    #RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void *)rwBLENDINVSRCALPHA);

def BeginLensFlareState() -> None:
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDONE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TEXTURE)

def EndLensFlareState() -> None:
    EndLightState()

    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)


def BeginSunState() -> None:
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
    #RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE);
    #RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);

    #RwD3D9SetRenderState(D3DRS_COLORVERTEX, TRUE);
    #RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, TRUE);
    #RwD3D9SetRenderState(D3DRS_ALPHAFUNC, D3DCMP_GREATER);
    #RwD3D9SetRenderState(D3DRS_ALPHAREF, 0x5);

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def EndSunState() -> None:
    EndLightState()

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

    #RwD3D9SetRenderState(D3DRS_COLORVERTEX, FALSE);
    #RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, FALSE);

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def BeginD3DLineState() -> None:
    BeginFogState(False)
    BeginLightState(False)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)

def EndD3DLineState() -> None:
    EndFogState()
    EndLightState()

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

def BeginShadowPropState() -> None:
    BeginLightState(True)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACEPOSITION)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

def EndShadowPropState() -> None:
    EndLightState()

    RwD3D9SetTexture(None, 0)

    mIdentity: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

def BeginSkyLightningRenderState() -> None:
    BeginFogState(False)
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

def EndSkyLightningRenderState() -> None:
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)

    EndLightState()
    EndFogState()

def BeginWeatherPTankRenderState(bUseZTest, bUseFog, bUseLight) -> None:
    BeginFogState(bUseFog)
    BeginLightState(bUseLight)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, bUseZTest)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

def EndWeatherPTankRenderState(bUseZTest, bUseFog, bUseLight) -> None:
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    EndLightState()
    EndFogState()



#
# void BeginWaterRenderstate(DWORD SrcAlpha, DWORD DstAlpha)
# {
# RwD3D9SetRenderState(D3DRS_LIGHTING, FALSE);
# RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0);
# RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0);
# RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2);
# RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2);
#
# RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)TRUE);
# RwRenderStateSet(rwRENDERSTATESRCBLEND, (void*)rwBLENDSRCALPHA);
# RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void*)rwBLENDINVSRCALPHA);
#
# RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, dGET_WORLD_PARAM()->ClrDayAndNight);
# RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE);
# RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR);
# RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SUBTRACT);
# RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE);
# RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
# RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE);
# RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT);
# RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
#
# /*
# RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)TRUE);
# RwRenderStateSet(rwRENDERSTATESRCBLEND, (void*)SrcAlpha);
# RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void*)DstAlpha);
#
# RwD3D9SetRenderState(D3DRS_LIGHTING, FALSE);
# RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0);
# RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2);
# RwD3D9SetTextureStageState(0, D3DTSS_COLOROP,	D3DTOP_MODULATE);
# RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1,	D3DTA_TEXTURE);
# RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2,	D3DTA_DIFFUSE);
#
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP,	D3DTOP_MODULATE);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1,	D3DTA_DIFFUSE);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT);
#
# }
#
# void EndWaterRenderstate()
# {
# RwD3D9SetTexture(NULL, 0);
# RwD3D9SetTexture(NULL, 1);
#
# RwD3D9SetRenderState(D3DRS_LIGHTING, TRUE);
# RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF);
#
# D3DXMATRIXA16 mIdentity;
# D3DXMatrixIdentity(&mIdentity);
# RwD3D9SetTransform(D3DTS_TEXTURE0, &mIdentity);
# RwD3D9SetTransform(D3DTS_TEXTURE1, &mIdentity);
#
# RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0);
# RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0);
# RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE);
# RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE);
#
# RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)FALSE);
# RwRenderStateSet(rwRENDERSTATESRCBLEND, (void *)rwBLENDSRCALPHA);
# RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void *)rwBLENDINVSRCALPHA);
#
# RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE);
# RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT);
# RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE);
# RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE);
# RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
# RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE);
# RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT);
# RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE);
# /*
# RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)FALSE);
# RwRenderStateSet(rwRENDERSTATESRCBLEND, (void*)rwBLENDSRCALPHA);
# RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void*)rwBLENDINVSRCALPHA);
# RwD3D9SetRenderState(D3DRS_LIGHTING, TRUE);
#
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP,	D3DTOP_SELECTARG1);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1,	D3DTA_TEXTURE);
# RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2,	 D3DTA_CURRENT);
#
# }

g_RenderStateFogBackup: "DWORD" = None
def BeginFogState(bFog) -> None:
    RwRenderStateGet(rwRENDERSTATEFOGENABLE, g_RenderStateFogBackup)
    RwRenderStateSet(rwRENDERSTATEFOGENABLE, bFog)

def EndFogState() -> None:
    RwRenderStateSet(rwRENDERSTATEFOGENABLE, g_RenderStateFogBackup)

g_RenderStateLightBackup: "DWORD" = None
def BeginLightState(bLight) -> None:
    RwD3D9GetRenderState(D3DRS_LIGHTING, g_RenderStateLightBackup)
    RwD3D9SetRenderState(D3DRS_LIGHTING, bLight)

def EndLightState() -> None:
    RwD3D9SetRenderState(D3DRS_LIGHTING, g_RenderStateLightBackup)
