# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeather.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeather.cpp` (147 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)

from NtlPLResourceManager import *  # noqa: F403 (it is fine)

from NtlPLWeatherProperty import *  # noqa: F403 (it is fine)

from NtlPLWeather import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pProperty(NULL)
    ,m_uiFadeState(EPLWEATHER_FADE_NONE)
,m_fFadeDeltaTime(0.0)
,m_fFadeTime(0.0)
,m_fEmitterDeltaTime(0.0)
,m_pWeatherController(None)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD)
    SetLayer(PLENTITY_LAYER_WEATHER)
    SetClassType(PLENTITY_WEATHER)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLWeather::Create")

    itEmitter = m_pProperty.m_mapEmitter.find(pParam._pUserData)
    if itEmitter == m_pProperty.m_mapEmitter.end():
        NTL_RETURN(False)

    # Texture가 없을 경우 Visual이 없는 것으로 판단
    # 기본 Controller를 사용한다.

    sPLWeatherEmitter = itEmitter.second
    if sPLWeatherEmitter.strParticleTextureName.length():
        m_pWeatherController = NTL_NEW CNtlPLWeatherControllerPTank
        m_pWeatherController.Create(m_pProperty, sPLWeatherEmitter)
    else:
        m_pWeatherController = NTL_NEW CNtlPLWeatherController
        m_pWeatherController.Create(m_pProperty, sPLWeatherEmitter)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLWeather::Destroy")

    if m_pWeatherController:
        m_pWeatherController.Destroy()
        NTL_DELETE(m_pWeatherController)

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLWeather::Update")

    UpdateFade(fElapsed)

    if m_pWeatherController and IsVisible():
        NTL_RETURN(m_pWeatherController.Update(fElapsed, m_fEmitterDeltaTime))

    NTL_RETURN(True)

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLWeather::Render")

    if m_pWeatherController:
        NTL_RETURN(m_pWeatherController.Render())

    NTL_RETURN(True)

def SetProperty(self, pProperty) -> "RwBool":
    NTL_FUNCTION("CNtlPLWeather::SetProperty")

    m_pProperty = CNtlPLWeatherProperty(CNtlPLProperty(pProperty))

    NTL_RETURN(True)

def UpdateFade(self, fElapsed) -> "RwBool":
    if (m_uiFadeState != EPLWEATHER_FADE_OUT) and (m_uiFadeState != EPLWEATHER_FADE_IN):
        return False

    m_fFadeDeltaTime += fElapsed / m_fFadeTime

    match m_uiFadeState:
        case EPLWEATHER_FADE_OUT:
            m_fEmitterDeltaTime = 1.0 - m_fFadeDeltaTime

        if m_fEmitterDeltaTime <= 0.0:
            m_fEmitterDeltaTime = 0
            m_fFadeDeltaTime = 0.0
            m_uiFadeState = EPLWEATHER_FADE_OUT_DONE
        break
        case EPLWEATHER_FADE_IN:
            m_fEmitterDeltaTime = m_fFadeDeltaTime

        if m_fEmitterDeltaTime >= 1.0:
            m_fEmitterDeltaTime = 1.0
            m_fFadeDeltaTime = 0.0
            m_uiFadeState = EPLWEATHER_FADE_IN_DONE
        break

    return True

def SetFadeState(self, uiFadeState, fFadeTime) -> None:
    m_uiFadeState = uiFadeState
    m_fFadeTime = (fFadeTime > 0.0 ? fFadeTime : 0.01)
