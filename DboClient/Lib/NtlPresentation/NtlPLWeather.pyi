# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeather.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeather.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLWeatherDefine import *  # noqa: F403 (it is fine)
from NtlPLWeatherProperty import *  # noqa: F403 (it is fine)
from NtlPLWeatherController import *  # noqa: F403 (it is fine)

class CNtlPLWeather(CNtlPLEntity):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetProperty(self, pProperty) -> "RwBool": ...

    def GetCountParticle(self) -> "RwInt32":
        if (m_pWeatherController) { return m_pWeatherController.GetCountParticle()
        } return 0
    def GetCountRender(self) -> "RwInt32":
        if (m_pWeatherController) { return m_pWeatherController.GetCountRender()
        } return 0

    def SetFadeState(self, uiFadeState, fFadeTime) -> None: ...
    def GetFadeState(self) -> "RwInt32":
        return m_uiFadeState

    def UpdateFade(self, fElapsed) -> "RwBool": ...

    def GetWeatherEmitter(self) -> "SPLWeatherEmitter":
        return m_pWeatherController.GetWeatherEmitter()

    # protected:  (we are all consenting adults here)
    self.m_pProperty: "CNtlPLWeatherProperty" = None

    # FadeSystem
    self.m_uiFadeState: "RwUInt32" = None
    self.m_fFadeTime: "RwReal" = None
    self.m_fFadeDeltaTime: "RwReal" = None

    # Property
    self.m_fEmitterDeltaTime: "RwReal" = None

    self.m_pWeatherController: "CNtlPLWeatherController" = None
