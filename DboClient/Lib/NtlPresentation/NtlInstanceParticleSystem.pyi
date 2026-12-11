# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceParticleSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceParticleSystem.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceParticleSystem.h
#	Desc		:
#	Begin		:	2006. 7.28
#	Copyright	:	ⓒ 2006 by NTL CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlinstancecomponentsystem import *  # noqa: F403 (it is fine)

from ..ntlresourceparticlesystem import *  # noqa: F403 (it is fine)

from NtlInstanceTrailSystem import *  # noqa: F403 (it is fine)
#
# \ingroup NtlPresentation
# \brief Particle Instance를 구성하는 클래스
# \date 2006-08-28
# \author agebreak
class CNtlInstanceParticleSystem(CNtlInstanceComponentSystem):
    # public:  (we are all consenting adults here)
    self.m_pResourceParticleSystem: "CNtlResourceParticleSystem" = None

    self.m_pEmitterClass: "RpPrtStdEmitterClass" = None
    self.m_pParticleClass: "RpPrtStdParticleClass" = None

    self.m_pEmitter: "RpPrtStdEmitter" = None
    self.m_pEmitterStandard: "RpPrtStdEmitterStandard" = None

    self.m_pAtomic: "RpAtomic" = None
    self.m_pTankProperties: "RpPrtStdEmitterPTank" = None

    self.m_pStandardTexture: "RwTexture" = None

    self.m_nVelocityOffset: "RwInt32" = None
    # hurricane
    self.m_fHurricaneLifeTime: "RwReal" = None
    self.m_fHurricaneDeltaTime: "RwReal" = None

    # Trail System (Trail Action)
    self.m_pTrailSystem: "CNtlInstanceTrailSystem" = None

    # protected:  (we are all consenting adults here)
    # Matrix Action이 적용되었을때 Rotation 관련
    self.m_pEmitterPrtMatrix: "RpPrtStdEmitterPrtMatrix" = None
    self.m_vOrgAt: "RwV3d" = None  #/< 원래 설정된 At값
    self.m_vOrgUp: "RwV3d" = None  #/< 원래 설정된 Up값

    # Follow Particle 관련 (파티클 생성객체를 따라다니는 파티클)
    self.m_vPosPrev: "RwV3d" = None  #/< 생성 객체의 이전 위치
    self.m_vPosDelta: "RwV3d" = None  #/< 이전 위치로 부터 변경된 위치

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Init(self) -> None: ...
    def Reset(self) -> None: ...

    def Delete(self) -> None: ...
    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool": ...
    def Stop(self) -> None: ...

    def SubEmitterCreate(self, pResourceSystem) -> "RpPrtStdEmitter": ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetWorldMatrix(self, matWorld) -> None: ...
    def SetScale(self, fScale) -> None: ...  #/< 파티클의 Scale을 설정한다.
    def SetAlpha(self, byValue) -> None: ...  #/< 파티클의 Alpha를 설정한다.

    def BuildHurricanePoint(self, vPosition, fLifeTime) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateFollow(self) -> None: ...  #/< Follow 파티클의 위치를 업데이트한다.
    def UpdateBillboard(self) -> None: ...  #/< 빌보드가 설정된경우 빌보드를 적용한다.
    def UpdateRotate(self) -> None: ...  #/< Emitter의 Rotate값을 적용한다.
