# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceMeshSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceMeshSystem.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceMeshSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


from ..ntlinstancecomponentsystem import *  # noqa: F403 (it is fine)
from NtlResourceMeshSystem import *  # noqa: F403 (it is fine)

from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)

from NtlInstanceTrailSystem import *  # noqa: F403 (it is fine)

import rpuvanim  # surely this is on PyPI
import rtdict  # surely this is on PyPI

class CNtlInstanceMeshSystem(CNtlInstanceComponentSystem):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Init(self) -> None: ...
    def Reset(self) -> None: ...

    def Delete(self) -> None: ...
    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool": ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def Finish(self) -> "RwBool": ...  #/< 이펙트의 삭제 작업을 처리한다.

    def SetWorldMatrix(self, matWorld) -> None: ...
    def SetAlpha(self, byValue) -> None: ...  #/< 이펙트의 Alpha값을 적용한다.
    def SetScale(self, fScale) -> None: ...

    def CreateToonData(self, pClump, pToonData) -> None: ...
    # protected:  (we are all consenting adults here)
    def UVAnimDictLoad(self, strFullName) -> "RtDict": ...
    def BuildEmitterStandard(self, pEmitterStandard) -> None: ...
    def UpdateSize(self, fDeltaTime) -> None: ...
    def UpdateColor(self, fDeltaTime) -> None: ...
    def UpdateRotate(self, fDeltaTime) -> None: ...
    def UpdateFinish(self, fElapsedTime) -> "RwBool": ...  #/< Finish 작업을 처리한다.
    def CalcBoundingSphere(self) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_pResourceMeshSystem: "CNtlResourceMeshSystem" = None
    self.m_pClumpResource: "CNtlPLResource" = None
    self.m_pAnimationResource: "CNtlPLResource" = None

    self.m_pUvAnimDict: "RtDict" = None
    self.m_pAnimationMaterialList: "RwSList" = None

    self.m_Color: "RwRGBA" = None

    self.m_nSizeSeed: "RwInt32" = None

    self.m_bDefaultRotate: "RwBool" = None

    self.m_bUpdateRenderMatrix: "RwBool" = None

    self.m_pMatEmitter: "RwMatrix" = None  #/< Attach Option이 False 상태일때 처음 Emitter의 Matrix
    self.m_matInvScale: "RwMatrix" = None  #/< Scale 행렬의 역행렬. Spline 계산시 사용된다.
    self.m_pAnimhierarchy: "RpHAnimHierarchy" = None  #/< Clump의 Hierarchy (Animation이 있을때만 사용)

    self.m_pTrailSystem: "CNtlInstanceTrailSystem" = None  #/< Trail System (Trail Action)
    self.m_pToonData: "SToonData" = None  #/< 툰이 적용된 메시를 위한 툰 정보
