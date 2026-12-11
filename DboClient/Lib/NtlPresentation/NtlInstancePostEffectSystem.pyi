# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstancePostEffectSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstancePostEffectSystem.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstancePostEffectSystem.h
#	Desc		:
#	Begin		:	2007. 1.17
#	Copyright	:	ⓒ 2007 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlinstancecomponentsystem import *  # noqa: F403 (it is fine)
from NtlResourcePostEffectSystem import *  # noqa: F403 (it is fine)

class CNtlInstancePostEffectSystem(CNtlInstanceComponentSystem):
    # public:  (we are all consenting adults here)
    # comic effect
    class COMIC_STATE(IntEnum):
        COMIC_STATE_IDLE = 0
        COMIC_STATE_FADE_OUT = auto()
        COMIC_STATE_FADE_IN = auto()

        COMIC_STATE_MAX_COUNT = auto()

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
    def RenderPostEffect(self) -> "RwBool": ...
    def SetWorldMatrix(self, matWorld) -> None: ...

    def GetComicState(self) -> "COMIC_STATE":
        return m_nComicState
    def SetCenterFixEnable(self, bEnable) -> None: ...  #/< 중심점 고정 기능을 On/Off 한다.

    # protected:  (we are all consenting adults here)
    def BuildEmitterStandard(self, pEmitterStandard) -> None: ...
    def SetComicVertex(self) -> None: ...
    def SetComicIndex(self) -> None: ...
    def RebuildPostEffectVertex(self) -> None: ...
    def UpdateVertex(self, fElapsedTime) -> None: ...
    def UpdateColor(self, fDeltaTime) -> "RwRGBA": ...

    # protected:  (we are all consenting adults here)
    self.m_pResourcePostEffectSystem: "CNtlResourcePostEffectSystem" = None
    self.m_nVertexCount: "RwInt32" = None
    self.m_nIndexCount: "RwInt32" = None  #/< Index의 개수
    self.m_nCurLoopCount: "RwInt32" = None
    self.m_bHalfIndexType: "RwBool" = None
    self.m_nComicState: "COMIC_STATE" = None
    self.m_fComicAlpha: "RwReal" = None
    self.m_v2dCenterPos: "RwV2d" = None  #/< 중심점의 좌표
    self.m_bCenterFix: "RwBool" = None  #/< 중심점 고정 기능 사용 플래그
    self.m_bUpdateCenter: "RwBool" = None  #/< 중심점 위치를 변경해야하는지 유무 플래그

    self.m_pComicVertices: "RwIm2DVertex" = None
    self.m_pComicHalfIndex: "RwImVertexIndex" = None
