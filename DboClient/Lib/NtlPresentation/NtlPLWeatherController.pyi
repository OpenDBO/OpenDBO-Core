# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeatherController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeatherController.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLWeatherProperty import *  # noqa: F403 (it is fine)

class CNtlPLWeatherController:
    # protected:  (we are all consenting adults here)
    self.m_eWeatherUpdateFlag: "RwUInt32" = None

    self.m_pWeatherEmitter: "SPLWeatherEmitter" = None
    self.m_vWeatherEmitter: "RwV3d" = None
    self.m_fCreateTime: "RwReal" = None

    self.m_listParticle: "PARTICLE_LIST" = None

    self.m_hGlobalSound: "SOUND_HANDLE" = None
    self.m_iParticleSoundNum: "RwInt32" = None
    self.m_fParticleSoundTime: "RwReal" = None

    self.m_fCollisionLineScale: "RwReal" = None

    # typedef RwBool (CNtlPLWeatherController::*CB_WEATHER_COLLISION)(SPLWeatherParticle* pParticle)

    self.m_CBParticleCollisionTime: "CB_WEATHER_COLLISION" = None
    self.m_CBParticleCollisionXRay: "CB_WEATHER_COLLISION" = None

    self.m_vErrorPos: "RwV3d" = None
    self.m_vEmitterLerp: "RwV3d" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pWeatherProperty, pWeatherEmitter) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed, fFade=0.0) -> "RwBool": ...
    def Render(self) -> "RwBool":
        return True
    def GetCountParticle(self) -> "RwInt32":
        return m_listParticle.size()
    def GetCountRender(self) -> "RwInt32":
        return 0

    def GetWeatherEmitter(self) -> "SPLWeatherEmitter":
        return m_pWeatherEmitter

    # protected:  (we are all consenting adults here)
    def UpdateEmitterPos(self) -> "RwBool": ...

    def UpdateParticleCreate(self, fElapsed, fFade) -> "RwBool": ...
    def UpdateParticleDelete(self, pParticle, itParticleList) -> "RwBool": ...
    def UpdateParticleTime(self, pParticle, fElapsed) -> "RwBool": ...
    def UpdateParticleFrustom(self, pParticle, fElapsed) -> "RwBool": ...
    def UpdateParticlePos(self, pParticle, fElapsed) -> "RwBool": ...
    def UpdateParticleMatrix(self, pParticle, fElapsed) -> "RwBool": ...
    def UpdateParticleColor(self, pParticle, fElapsed) -> "RwBool": ...

    def CreateParticle(self, iIndex, iNum) -> "SPLWeatherParticle": ...
    def DeleteParticle(self, pParticle) -> "SPLWeatherParticle": ...

    def SendParticleEvent(self, pParticle, eEvent) -> "RwBool": ...

    def CalcParticleCollisionTimeOutdoor(self, pParticle) -> "RwBool": ...
    def CalcParticleCollisionXRayOutdoor(self, pParticle) -> "RwBool": ...

    def CalcParticleCollisionTimeIndoor(self, pParticle) -> "RwBool": ...
    def CalcParticleCollisionXRayIndoor(self, pParticle) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
# CNtlPLWeatherControllerPTank :: Rw PTank System Use
#////////////////////////////////////////////////////////////////////////
class CNtlPLWeatherControllerPTank(CNtlPLWeatherController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pWeatherProperty, pWeatherEmitter) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Render(self) -> "RwBool": ...
    def Update(self, fElapsed, fFade=0.0) -> "RwBool": ...

    def GetCountRender(self) -> "RwInt32":
        return RpPTankAtomicGetActiveParticlesCount(m_pAtmPTank)

    # protected:  (we are all consenting adults here)
    self.m_pAtmPTank: "RpAtomic" = None
    self.m_pFrmPTank: "RwFrame" = None
    self.m_pTexPTank: "RwTexture" = None
