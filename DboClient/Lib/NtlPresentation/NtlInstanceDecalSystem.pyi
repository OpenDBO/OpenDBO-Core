# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceDecalSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceDecalSystem.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceDecalSystem.h
#	Desc		:
#	Begin		:	2007. 3.19
#	Copyright	:
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlinstanceImVertexsystem import *  # noqa: F403 (it is fine)
from ..ntlresourcedecalsystem import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class DecalParam:
    self.vPos: "RwV3d" = None
    self.vSize: "RwV3d" = None
    self.pBufferCnt: "RwInt32" = None
    self.pVertices: "RwIm3DVertex" = None

class CNtlInstanceDecalSystem(CNtlInstanceComponentSystem):
    # Vertex를 사용하지만, CNtlDecal을 사용하기 때문에 ImvertexSystem에서 상속 받지 않는다.
    # public:  (we are all consenting adults here)
    self.m_pResourceDecalSystem: "CNtlResourceDecalSystem" = None  #/< 프로퍼티 정보를 가지고 있는 리소스 객체
    self.m_bUpdateVertex: "RwBool" = None
    self.m_pDecalSystem: "CNtlPLDecal" = None  #/< 실제 Decal을 그리는 Decal 객체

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
    def SetAlpha(self, byValue) -> None: ...
    def SetScale(self, fScale) -> None: ...  #/< 이펙트의 Scale을 설정한다. (현재는 파티클에서만 유효하다)

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def BuildEmitterStandard(self, pEmitterStandard) -> None: ...

    def SetWorldMatrix(self, matWorld) -> None: ...

    def GetPolyCount(self) -> "RwInt32": ...  #/< 현재 그려지고 있는 폴리곤의 개수를 반환한다. (Vertex 개수 / 3)
