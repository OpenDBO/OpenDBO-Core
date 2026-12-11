# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceHurricaneSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceHurricaneSystem.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceHurricaneSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlinstanceImVertexsystem import *  # noqa: F403 (it is fine)
from ..ntlresourceHurricanesystem import *  # noqa: F403 (it is fine)

class CNtlInstanceHurricaneSystem(CNtlInstanceImVertexSystem):
    # public:  (we are all consenting adults here)
    self.m_nStartPoint: "RwInt32" = None
    self.m_nCurrentPoint: "RwInt32" = None

    # protected:  (we are all consenting adults here)
    self.m_pResourceHurricaneSystem: "CNtlResourceHurricaneSystem" = None

    self.m_fHurricaneAngle: "RwReal" = None
    self.m_fDeltaAngle: "RwReal" = None

    self.m_fDeltaAlpha: "RwReal" = None
    self.m_fTemp: "RwReal" = None
    self.m_vPoint: "list" = None
    self.m_vPrev: "RwV3d" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Init(self) -> None: ...
    def Reset(self) -> None: ...

    def Delete(self) -> None: ...
    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool": ...

    def SetVertexColor(self, color) -> None: ...
    def SetAlpha(self, byValue) -> None: ...  #/< 알파값을 설정한다.

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...


    # protected:  (we are all consenting adults here)
    def BuildEmitterStandard(self, pEmitterStandard) -> None: ...
    def UpdateVertices(self, fElapsedTime, fLifeTime) -> None: ...
    def UpdateVanish(self, fElapsedTime) -> None: ...  #/< 알파를 없애서 소멸효과를 만든다.
    def UpdateFinish(self, fElapsedTime) -> "RwBool": ...  #/< Finish 효과를 처리한다.
