# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particleaffector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particleaffector.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particleaffector.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 9. 19
# Abstract		:
#
# Desc          : DBO 파티클의 영향을 끼치는 클래스

# #ifndef _GUI_PARTICLE_AFFECTOR_H_  (preprocessor? i barely know her)
_GUI_PARTICLE_AFFECTOR_H_ = True

from gui_particle import *  # noqa: F403 (it is fine)

START_GUI

CSurfaceManager = object  # forward declaration (python: "what is a forward declaration")

#
# \brief Particle의 Fector
class CParticleAffector:
    # public:  (we are all consenting adults here)
    def __init__(self, pParList): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def Update(self, fElapsed, pParticle) -> None: ...

    self.m_nAffectorID: "int" = None

    # protected:  (we are all consenting adults here)
    # Emitter의 속성
    self.m_pParticleList: "PARTICLELIST" = None
    self.m_pSurfaceManager: "CSurfaceManager" = None

class CGravityAffector(CParticleAffector):
    # public:  (we are all consenting adults here)
    def __init__(self, pParList): ...
    def __del__(self): ...

    def SetGravity(self, v2dGravityDir, fWeight) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def Update(self, fElapsed, pParticle) -> None: ...

    self.m_v2dGravityDir: "RwV2d" = None

class CColorAffector(CParticleAffector):
    # public:  (we are all consenting adults here)
    def __init__(self, pParList): ...
    def __del__(self): ...

    def SetColor(self, uRed, uGreen, uBlue, uAlpha, bRed=True, bGreen=True, bBlue=True, bAlpha=True) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def Update(self, fElapsed, pParticle) -> None: ...

    self.m_uRed: "char" = None
    self.m_uGreen: "char" = None
    self.m_uBlue: "char" = None
    self.m_uAlpha: "char" = None

    self.m_bRed: "BOOL" = None
    self.m_bGreen: "BOOL" = None
    self.m_bBlue: "BOOL" = None
    self.m_bAlpha: "BOOL" = None

END_GUI

# #endif//_GUI_PARTICLE_AFFECTOR_H_
