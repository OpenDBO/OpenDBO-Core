# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeatherHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeatherHandler.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from CEventHandler import *  # noqa: F403 (it is fine)
from NtlPLWeather import *  # noqa: F403 (it is fine)
from NtlSharedWeather import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

dNTL_PL_WEATHER_PROP_NUM = 2
dNTL_PL_WEATHER_FADE_TIME = 7.0

class CNtlPLWeatherHandler(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    VEC_WEATHER = list
    VEC_WEATHER_IT = VEC_WEATHER.iterator

    #typedef std::vector<SOUND_HANDLE>	VEC_SOUND;
    #typedef VEC_WEATHER::iterator		VEC_SOUND_IT;

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> None: ...
    def Update(self, fElapsedTime) -> None: ...
    def SetVisible(self, bVisible, fFade=0.0*/) -> None: ...
    def GetVisible(self) -> "RwBool":
        return m_bVisible

    def GetNumList(self) -> "RwInt32": ...
    def GetNumRender(self) -> "RwInt32": ...

    # 	void			SetWeatherLevel(RwUInt32 uiWeatherLevel);
    # 	RwUInt32		GetWeatherLevel();


    def InitWeather(self) -> None: ...
    def RefreshWeather(self) -> None: ...

    def LoadWeatherReal(self, pNtlFieldProp, fFadeTime) -> None: ...  # Field로 부터 Weather를 추가한다.
    def LoadWeatherDumm(self, fFadeTime) -> None: ...  # WeatherReal로 부터 Dumm를 추가한다.
    def UnLoadWeatherReal(self) -> None: ...  # Real List를 UnLoad 한다.
    def UnLoadWeatherDumm(self) -> None: ...  # Dumm List를 UnLoad 한다.



    # protected:  (we are all consenting adults here)
    self.m_vecWeatherDumm: "VEC_WEATHER" = None
    self.m_vecWeatherReal: "VEC_WEATHER" = None

    self.m_bVisible: "RwBool" = None

    # Shared weather sent by the server (NtlSharedWeather::ClientInbox).
    self.m_uiSharedWeatherRevision: "RwUInt32" = None
    self.m_bSharedWeatherApplied: "RwBool" = None

    #RwUInt32	m_uiWeatherLevel;
