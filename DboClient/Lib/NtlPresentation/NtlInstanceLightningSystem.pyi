# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceLightningSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceLightningSystem.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceLightningSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlinstanceImVertexsystem import *  # noqa: F403 (it is fine)
from ..ntlresourcelightningsystem import *  # noqa: F403 (it is fine)

class CNtlInstanceLightningSystem(CNtlInstanceImVertexSystem):
    # public:  (we are all consenting adults here)
    self.m_pResourceLightningSystem: "CNtlResourceLightningSystem" = None

    self.m_nLevelCount: "RwInt32" = None
    self.m_pLocation: "RwV3d" = None

    self.m_matLightning: "RwMatrix" = None



    self.m_fUpdateTime: "RwReal" = None

    # protected:  (we are all consenting adults here)
    self.m_vStartPoint: "RwV3d" = None
    self.m_vEndPoint: "RwV3d" = None
    self.m_vFinishPoint: "RwV3d" = None  #/< Finish에 사용될 임시 변수

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Init(self) -> None: ...
    def Reset(self) -> None: ...

    def Delete(self) -> None: ...
    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool": ...

    def SetVertexUv(self) -> None: ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...




    def GetLineWidth(self, fRatio) -> "RwReal": ...
    # protected:  (we are all consenting adults here)
    def BuildEmitterStandard(self, pEmitterStandard) -> None: ...
    def UpdateVertices(self) -> None: ...
    def CalculateMatrix(self, matWorld, vStart, vEnd) -> None: ...
    def CalculatePoints(self, vStart, vEnd, fAmp, fRough) -> None: ...
    def UpdateFinish(self, fElapsedTime) -> "RwBool": ...  #/< Finish 작업을 처리한다.
