# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceImVertexSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceImVertexSystem.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceImVertexSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlinstancecomponentsystem import *  # noqa: F403 (it is fine)
from ..ntlresourceImVertexsystem import *  # noqa: F403 (it is fine)

class CNtlInstanceImVertexSystem(CNtlInstanceComponentSystem):
    # public:  (we are all consenting adults here)
    self.m_pResourceImVertexSystem: "CNtlResourceImVertexSystem" = None

    self.m_vImVertexSize: "RwV3d" = None

    self.m_nVertexCount: "RwInt32" = None
    self.m_pVertices: "RwIm3DVertex" = None
    self.m_sColor: "RwRGBA" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Reset(self) -> None: ...

    def Delete(self) -> None: ...
    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool": ...
    def Update(self, fElapsedTime) -> "RwBool": ...

    def SetVertexColor(self, color) -> None: ...
    def SetAlpha(self, byValue) -> None: ...  #/< Efffect의 Alpha값을 설정한다.

    def SetWorldMatrix(self, matWorld) -> None: ...

    def BeginRenderState(self, pResourceSystem) -> None: ...
    def EndRenderState(self, pResourceSystem) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateColor(self, fDeltaTime) -> None: ...
    def UpdateSize(self, fDeltaTime) -> None: ...
    def UpdateFinishAlpha(self, uiOriginAlpha, fElapsedTime, fFinishTime) -> "RwUInt8": ...  #/< Finish시의 Alpha값 처리를 한다.
