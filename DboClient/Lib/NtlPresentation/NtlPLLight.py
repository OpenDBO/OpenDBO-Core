# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLight.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLight.cpp` (303 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLLight import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)

def __init__(self):
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOT_VISIBLE)
    SetLayer(PLENTITY_LAYER_NONE)
    SetClassType(PLENTITY_LIGHT)

    m_pLtAmbient = None
    m_ClrAmbient[0].red = 0.0
    m_ClrAmbient[0].green = 0.0
    m_ClrAmbient[0].blue = 0.0
    m_ClrAmbient[0].alpha = 0.0
    m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM]= -999.0

    for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        m_pLtDirectional[i] = None
        m_ClrDirectional[i][0].red = 0.0
        m_ClrDirectional[i][0].green = 0.0
        m_ClrDirectional[i][0].blue = 0.0
        m_ClrDirectional[i][0].alpha = 0.0
        m_AngDirectional[i][0].x = 135.0
        m_AngDirectional[i][0].y = 45.0
        m_AngDirectional[i][0].z = 0.0
        m_RestTime4Change[i] = -999.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLLight::Create")

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED, 0)

    m_pLtAmbient = RpLightCreate(rpLIGHTAMBIENT)
    DBO_ASSERT(m_pLtAmbient, "Light create failed.")

    RpLightSetColor(m_pLtAmbient, m_ClrAmbient[0])
    CNtlWorldRpLightManager.GetInstance().RequestCreateRpLight(m_pLtAmbient, self)

    for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        m_pLtDirectional[i] = RpLightCreate(rpLIGHTDIRECTIONAL)
        DBO_ASSERT(m_pLtDirectional, "Light create failed.")

        pFrame = None
        RpLightSetColor(m_pLtDirectional[i], m_ClrDirectional[i][0])

        pFrame = RwFrameCreate()
        DBO_ASSERT(pFrame, "Frame create failed.")

        RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_AngDirectional[i][0].x, rwCOMBINEREPLACE)
        RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_AngDirectional[i][0].y, rwCOMBINEPOSTCONCAT)
        RpLightSetFrame(m_pLtDirectional[i], pFrame)

        CNtlWorldRpLightManager.GetInstance().RequestCreateRpLight(m_pLtDirectional[i], self)

    NTL_RETURN(True)


def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLLight::Destroy")

    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED)

    if m_pLtAmbient:
        # remove deque event ( m_pLtAmbient )
        CNtlWorldRpLightManager.GetInstance().RequestDestroyRpLight(m_pLtAmbient)
        RpLightDestroy(m_pLtAmbient)
        m_pLtAmbient = None

    for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        if m_pLtDirectional[i]:
            # remove deque event ( m_pLtDirectional[i] )
            CNtlWorldRpLightManager.GetInstance().RequestDestroyRpLight(m_pLtDirectional[i])
            frame = RpLightGetFrame(m_pLtDirectional[i])
            RpLightSetFrame(m_pLtDirectional[i], None)
            RwFrameDestroy(frame)
            RpLightDestroy(m_pLtDirectional[i])
            m_pLtDirectional[i] = None

    NTL_RETURNVOID()


def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLLight::SetProperty")
    NTL_RETURN(True)

def HandleEvents(self, pMsg) -> None:
    if CheckEventsWorldEffectChanged(pMsg):
        pNtlFieldProp = sNTL_FIELD_PROP(pMsg.pData)
        if RwInt32(m_ClrAmbient[0].red * 255.0) != RwInt32(pNtlFieldProp._ClrLightAmbient.red * 255.0) or RwInt32(m_ClrAmbient[0].green * 255.0)!= RwInt32(pNtlFieldProp._ClrLightAmbient.green * 255.0) or RwInt32(m_ClrAmbient[0].blue * 255.0) != RwInt32(pNtlFieldProp._ClrLightAmbient.blue * 255.0):
            m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM] = dLIGHT_EFFECT_SWITCHING_TIME

            .CopyMemory(m_ClrAmbient[1], m_ClrAmbient[0], len(RwRGBAReal))
            .CopyMemory(m_ClrAmbient[2], pNtlFieldProp._ClrLightAmbient, len(RwRGBAReal))

            # add deque event ( m_pLtAmbient )
            CNtlWorldRpLightManager.GetInstance().RequestAddRpLight(m_pLtAmbient, self)
        for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
            if RwInt32(m_ClrDirectional[i][0].red * 255.0) != RwInt32(pNtlFieldProp._ClrLightDirectional[i].red * 255.0) or RwInt32(m_ClrDirectional[i][0].green * 255.0) != RwInt32(pNtlFieldProp._ClrLightDirectional[i].green * 255.0) or RwInt32(m_ClrDirectional[i][0].blue * 255.0) != RwInt32(pNtlFieldProp._ClrLightDirectional[i].blue * 255.0) or RwInt32(m_AngDirectional[i][0].x) != RwInt32(pNtlFieldProp._AngLightDirectional[i].x) or RwInt32(m_AngDirectional[i][0].y) != RwInt32(pNtlFieldProp._AngLightDirectional[i].y) or RwInt32(m_AngDirectional[i][0].z) != RwInt32(pNtlFieldProp._AngLightDirectional[i].z):
                m_RestTime4Change[i] = dLIGHT_EFFECT_SWITCHING_TIME

                .CopyMemory(m_ClrDirectional[i][1], m_ClrDirectional[i][0], len(RwRGBAReal))
                .CopyMemory(m_ClrDirectional[i][2], pNtlFieldProp._ClrLightDirectional[i], len(RwRGBAReal))

                .CopyMemory(m_AngDirectional[i][1], m_AngDirectional[i][0], len(RwV3d))
                .CopyMemory(m_AngDirectional[i][2], pNtlFieldProp._AngLightDirectional[i], len(RwV3d))

                # add deque event ( m_pLtDirectional[i] )
                CNtlWorldRpLightManager.GetInstance().RequestAddRpLight(m_pLtDirectional[i], self)
            if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
                CNtlWorldRpLightManager.GetInstance().RequestRemoveRpLight(m_pLtDirectional[1])
                CNtlWorldRpLightManager.GetInstance().RequestRemoveRpLight(m_pLtDirectional[2])
                break

def Update(self, fElapsed) -> "RwBool":
    UpdateAmbient(fElapsed)

    UpdateDirectional(fElapsed)

    return True

def UpdateAmbient(self, fElapsed) -> "RwBool":
    if m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM] >= 0.0:
        m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM] -= g_GetElapsedTime()
        if m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM] < 0.0:
            m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM] = -999.0
            .CopyMemory(m_ClrAmbient[0], m_ClrAmbient[2], len(RwRGBAReal))
            if m_ClrAmbient[0].red == 0.0 and m_ClrAmbient[0].green == 0.0 and m_ClrAmbient[0].blue == 0.0:
                # remove deque event number ( m_pLtAmbient )
                CNtlWorldRpLightManager.GetInstance().RequestRemoveRpLight(m_pLtAmbient)
        else:
            m_ClrAmbient[0].red = RpNtlWorldRealPropLerp(m_ClrAmbient[1].red, m_ClrAmbient[2].red, m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM], dLIGHT_EFFECT_SWITCHING_TIME)
            m_ClrAmbient[0].green = RpNtlWorldRealPropLerp(m_ClrAmbient[1].green, m_ClrAmbient[2].green, m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM], dLIGHT_EFFECT_SWITCHING_TIME)
            m_ClrAmbient[0].blue = RpNtlWorldRealPropLerp(m_ClrAmbient[1].blue, m_ClrAmbient[2].blue, m_RestTime4Change[dNTL_PL_DIRECTIONAL_LIGHT_NUM], dLIGHT_EFFECT_SWITCHING_TIME)

        RpLightSetColor(m_pLtAmbient, m_ClrAmbient[0])

    TFactor = -RwReal(dGET_WORLD_PARAM().ClrDayAndNight & 0x000000ff) / 255.0
    .CopyMemory(m_ClrAmbientBK, m_ClrAmbient[0], len(RwRGBAReal))
    .API_PL_1BColorClamp(m_ClrAmbientBK.red, TFactor)
    .API_PL_1BColorClamp(m_ClrAmbientBK.green, TFactor)
    .API_PL_1BColorClamp(m_ClrAmbientBK.blue, TFactor)
    RpLightSetColor(m_pLtAmbient, m_ClrAmbientBK)

    return True

def UpdateDirectional(self, fElapsed) -> "RwBool":
    for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        if m_RestTime4Change[i] >= 0.0:
            m_RestTime4Change[i] -= g_GetElapsedTime()
            if m_RestTime4Change[i] < 0.0:
                m_RestTime4Change[i] = -999.0
                .CopyMemory(m_ClrDirectional[i][0], m_ClrDirectional[i][2], len(RwRGBAReal))
                .CopyMemory(m_AngDirectional[i][0], m_AngDirectional[i][2], len(RwV3d))
                if m_ClrDirectional[i][0].red == 0.0 and m_ClrDirectional[i][0].green == 0.0 and m_ClrDirectional[i][0].blue == 0.0:
                    # remove deque event number ( m_pLtDirectional[i] )
                    CNtlWorldRpLightManager.GetInstance().RequestRemoveRpLight(m_pLtDirectional[i])

            else:
                m_ClrDirectional[i][0].red = RpNtlWorldRealPropLerp(m_ClrDirectional[i][1].red, m_ClrDirectional[i][2].red, m_RestTime4Change[i], dLIGHT_EFFECT_SWITCHING_TIME)
                m_ClrDirectional[i][0].green = RpNtlWorldRealPropLerp(m_ClrDirectional[i][1].green, m_ClrDirectional[i][2].green, m_RestTime4Change[i], dLIGHT_EFFECT_SWITCHING_TIME)
                m_ClrDirectional[i][0].blue = RpNtlWorldRealPropLerp(m_ClrDirectional[i][1].blue, m_ClrDirectional[i][2].blue, m_RestTime4Change[i], dLIGHT_EFFECT_SWITCHING_TIME)

                m_AngDirectional[i][0].x = RpNtlWorldRealPropLerp(m_AngDirectional[i][1].x, m_AngDirectional[i][2].x, m_RestTime4Change[i], dLIGHT_EFFECT_SWITCHING_TIME)
                m_AngDirectional[i][0].y = RpNtlWorldRealPropLerp(m_AngDirectional[i][1].y, m_AngDirectional[i][2].y, m_RestTime4Change[i], dLIGHT_EFFECT_SWITCHING_TIME)
                m_AngDirectional[i][0].z = RpNtlWorldRealPropLerp(m_AngDirectional[i][1].z, m_AngDirectional[i][2].z, m_RestTime4Change[i], dLIGHT_EFFECT_SWITCHING_TIME)

            RpLightSetColor(m_pLtDirectional[i], m_ClrDirectional[i][0])

            pFrame = RpLightGetFrame(m_pLtDirectional[i])
            if pFrame:
                RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_AngDirectional[i][0].x, rwCOMBINEREPLACE)
                RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_AngDirectional[i][0].y, rwCOMBINEPOSTCONCAT)
                RwFrameUpdateObjects(pFrame)

        TFactor = -RwReal(dGET_WORLD_PARAM().ClrDayAndNight & 0x000000ff) / 255.0
        .CopyMemory(m_ClrDirectionalBK[i], m_ClrDirectional[i][0], len(RwRGBAReal))
        .API_PL_1BColorClamp(m_ClrDirectionalBK[i].red, TFactor)
        .API_PL_1BColorClamp(m_ClrDirectionalBK[i].green, TFactor)
        .API_PL_1BColorClamp(m_ClrDirectionalBK[i].blue, TFactor)
        RpLightSetColor(m_pLtDirectional[i], m_ClrDirectionalBK[i])

        if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
            break

    return True


def Render(self) -> "RwBool":

    return True

# #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
def SetRpLightDirectinalColor(self, iIdx, rgbaf) -> None:
    m_ClrDirectional[iIdx][0] = rgbaf
    m_ClrDirectional[iIdx][1] = rgbaf
    m_ClrDirectional[iIdx][2] = rgbaf
    m_RestTime4Change[iIdx] = -999.0

    RpLightSetColor(m_pLtDirectional[iIdx], m_ClrDirectional[iIdx][0])

    CNtlWorldRpLightManager.GetInstance().RequestAddRpLight(m_pLtDirectional[iIdx], self)

def SetRpLightDirectinalAngle(self, iIdx, vAngle) -> None:
    m_AngDirectional[iIdx][0] = vAngle
    m_AngDirectional[iIdx][1] = vAngle
    m_AngDirectional[iIdx][2] = vAngle
    m_RestTime4Change[iIdx] = -999.0

    pFrame = RpLightGetFrame(m_pLtDirectional[iIdx])
    if pFrame:
        RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_AngDirectional[iIdx][0].x, rwCOMBINEREPLACE)
        RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_AngDirectional[iIdx][0].y, rwCOMBINEPOSTCONCAT)
        RwFrameUpdateObjects(pFrame)

    CNtlWorldRpLightManager.GetInstance().RequestAddRpLight(m_pLtDirectional[iIdx], self)
# #endif
