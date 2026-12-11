# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particle.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particle.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 9. 18
# Abstract		:
#
# Desc          :
# DBO의 파티클
# gui_particle.h .cpp
# gui_particlebox.h .cpp
# gui_particlebox_generic.h .cpp
# gui_particleparser.h .cpp
# gui_particlepage.h .cpp

# #ifndef _GUI_PARTICLE_H_  (preprocessor? i barely know her)
_GUI_PARTICLE_H_ = True

START_GUI

#
# \ingroup gui
# Objects representing particles
class CParticle:
    # public:  (we are all consenting adults here)
    def __init__(self, v2dPos, v2dDir, fLifeTime, fVel, fRotate, fScale, uRed, uGreen, uBlue, uAlpha, surface): ...

    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def IsDie(self) -> "BOOL":
        return m_bDie

    self.m_fLifeTime: "float" = None  #/< 생명(초)
    self.m_fAge: "float" = None

    self.m_v2dPos: "RwV2d" = None  #/< 위치
    self.m_v2dDir: "RwV2d" = None  #/< 속도

    self.m_surParticle: "CSurface" = None  #/< 서페이스
    self.m_OriginSnapShot: "PlaneSnapShot" = None

    self.m_nWidth: "int" = None  #/< 서페이스 크기
    self.m_nHeight: "int" = None

    self.m_fRotate: "float" = None  #/< Rotate 될 수치

    self.m_fScale: "float" = None  #/< Scale값

    # protected:  (we are all consenting adults here)
    self.m_bDie: "BOOL" = None  #/< 죽었나?

#/< Type
PARTICLELIST = list
PARTICLELISTIT = list.iterator

END_GUI

# #endif//_GUI_PARTICLE_H_
