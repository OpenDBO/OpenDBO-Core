# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particleemitter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particleemitter.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particleemitter.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 9. 19
# Abstract		:
#
# Desc          : DBO 파티클의 생성기

# #ifndef _GUI_PARTICLE_EMITTER_H_  (preprocessor? i barely know her)
_GUI_PARTICLE_EMITTER_H_ = True

from gui_particle import *  # noqa: F403 (it is fine)

START_GUI

CSurfaceManager = object  # forward declaration (python: "what is a forward declaration")

class e2DParticleEmitterType(IntEnum):
    eEMITTER_POINT = 0
    eEMITTER_BOX = auto()

    eEMITTER_NUMS = auto()
    eEMITTER_INVALID = 0xFF

#
# \brief Particle의 생성을 하는 클래스
class CParticleEmitter:
    # public:  (we are all consenting adults here)
    def __init__(self, pParList, pSurfaceManager): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def SetPosition(self, nPosX, nPosY) -> None: ...
    def SetLifeTime(self, fLifeMin, fLifeMax) -> None: ...
    def SetVelocity(self, fVelMin, fVelMax) -> None: ...
    def SetEmissivity(self, fEmissivity) -> None: ...
    def SetDirection(self, v2dDir, fAngle) -> None: ...
    def SetRotate(self, fRotateMin, fRotateMax) -> None: ...
    def SetScale(self, fScaleMin, fScaleMax) -> None: ...

    def SetColorRed(self, uRedMin, uRedMax) -> None: ...
    def SetColorGreen(self, uGreenMin, uGreenMax) -> None: ...
    def SetColorBlue(self, uBlueMin, uBlueMax) -> None: ...
    def SetAlpha(self, uAlphaMin, uAlphaMax) -> None: ...

    def SetSurface(self, strSurPage, strSurface) -> None: ...
    def SetSurface(self, surpage, surface) -> None: ...

    self.m_nID: "int" = None  # Emitter간에 구별할수 있는 ID

    self.m_nPosX: "int" = None  # 위치
    self.m_nPosY: "int" = None

    self.m_fLifeMin: "float" = None  # 생명 최소 ~ 최대
    self.m_fLifeMax: "float" = None

    self.m_fVelMin: "float" = None  # 속도 최소 ~ 최대
    self.m_fVelMax: "float" = None

    self.m_fEmissivity: "float" = None

    self.m_v2dDir: "RwV2d" = None  # 생성 방향
    self.m_fAngle: "float" = None  # 방사각

    self.m_fRotateAngleMin: "float" = None  # Rotate per sec
    self.m_fRotateAngleMax: "float" = None

    self.m_fScaleMin: "float" = None
    self.m_fScaleMax: "float" = None

    self.m_uRedMin: "char" = None
    self.m_uRedMax: "char" = None

    self.m_uGreenMin: "char" = None
    self.m_uGreenMax: "char" = None

    self.m_uBlueMin: "char" = None
    self.m_uBlueMax: "char" = None

    self.m_uAlphaMin: "char" = None
    self.m_uAlphaMax: "char" = None

    self.m_strSurPage: "str" = None
    self.m_strSurface: "str" = None

    # protected:  (we are all consenting adults here)
    @abstractmethod
    def AddParticle(self, nEmitNums) -> None: ...

    # protected:  (we are all consenting adults here)
    # Emitter의 속성
    self.m_pParticleList: "PARTICLELIST" = None
    self.m_pSurfaceManager: "CSurfaceManager" = None



    # protected:  (we are all consenting adults here)
    # Emitter의 동작 관련
    self.m_bPlay: "BOOL" = None
    self.m_fEmissivityRate: "float" = None

class CPointEmitter(CParticleEmitter):
    # public:  (we are all consenting adults here)
    def __init__(self, pParList, pSurfaceManager): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def AddParticle(self, nEmitNums) -> None: ...

class CBoxEmitter(CParticleEmitter):
    # public:  (we are all consenting adults here)
    def __init__(self, pParList, pSurfaceManager): ...
    def __del__(self): ...

    def SetWidthHeight(self, nWidth, nHeight) -> None: ...

    self.m_nWidth: "int" = None
    self.m_nHeight: "int" = None

    # protected:  (we are all consenting adults here)
    def AddParticle(self, nEmitNums) -> None: ...


END_GUI

# #endif//_GUI_PARTICLE_EMITTER_H_
