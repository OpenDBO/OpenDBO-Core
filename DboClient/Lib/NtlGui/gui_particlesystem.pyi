# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlesystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlesystem.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particlesystem.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 10. 10
# Abstract		:
#
# Desc          : 하나의 파티클 시스템

# #ifndef _GUI_PARTICLE_SYSTEM_H_  (preprocessor? i barely know her)
_GUI_PARTICLE_SYSTEM_H_ = True

START_GUI

from gui_particle import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from gui_particle_doc import *  # noqa: F403 (it is fine)

CParticleDoc = object  # forward declaration (python: "what is a forward declaration")
CParticleEmitter = object  # forward declaration (python: "what is a forward declaration")
CGravityAffector = object  # forward declaration (python: "what is a forward declaration")
CColorAffector = object  # forward declaration (python: "what is a forward declaration")
CParticlePath = object  # forward declaration (python: "what is a forward declaration")
SCtrlPoint = object  # forward declaration (python: "what is a forward declaration")
SPathInfo = object  # forward declaration (python: "what is a forward declaration")

#
# \brief 파티클 시스템
class CParticleSystem:
    # public:  (we are all consenting adults here)
    def __init__(self, pRect, pSurfaceMgr): ...
    def __del__(self): ...

    def Play(self, bRepeat) -> None: ...
    def Stop(self) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def Render(self) -> None: ...

    def IsRepeat(self) -> "BOOL": ...
    def IsPlay(self) -> "BOOL": ...

    def GetName(self) -> "str": ...

    def SetLife(self, fLife) -> None: ...
    def SetLimit(self, nLimit) -> None: ...

    def AddPointEmitter(self, nPosX, nPosY, fLifeMin, fLifeMax, fVelMin, fVelMax, fEmissivity, v2dDir, fRadiationAngle, fRotateAngleMin, fRotateAngleMax, fScaleMin, fScaleMax, uRedMin, uRedMax, uGreenMin, uGreenMax, uBlueMin, uBlueMax, uAlphaMin, uAlphaMax, surpage, surface) -> "VOID": ...

    def AddBoxEmitter(self, nPosX, nPosY, nWidth, nHeight, fLifeMin, fLifeMax, fVelMin, fVelMax, fEmissivity, v2dDir, fRadiationAngle, fRotateAngleMin, fRotateAngleMax, fScaleMin, fScaleMax, uRedMin, uRedMax, uGreenMin, uGreenMax, uBlueMin, uBlueMax, uAlphaMin, uAlphaMax, surpage, surface) -> "VOID": ...

    def AddGravityAffector(self, v2dGravityDir, fWeight) -> "VOID": ...
    def AddColorAffector(self, uRed, uGreen, uBlue, uAlpha, bRed=True, bGreen=True, bBlue=True, bAlpha=True) -> "VOID": ...
    def AddPath(self, sPathInfo, pBuffer, nBufferSize) -> "VOID": ...

    # Interface
    # public:  (we are all consenting adults here)
    def SetPosition(self, nNewX, nNewY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_listParticle: "PARTICLELIST" = None
    self.m_nParticleLimit: "int" = None

    self.m_pPath: "CParticlePath" = None
    self.m_pEmitter: "CParticleEmitter" = None
    self.m_pGravity: "CGravityAffector" = None
    self.m_pColor: "CColorAffector" = None

    self.m_fPlayTime: "float" = None
    self.m_fLifeTime: "float" = None

    self.m_bPlay: "BOOL" = None
    self.m_bRepeat: "BOOL" = None
    self.m_bFirstUpdate: "BOOL" = None

    self.m_nPosX: "int" = None
    self.m_nPosY: "int" = None

    self.m_strParticleName: "str" = None

    self.m_pSurfaceMgr: "CSurfaceManager" = None

END_GUI

# #endif//
