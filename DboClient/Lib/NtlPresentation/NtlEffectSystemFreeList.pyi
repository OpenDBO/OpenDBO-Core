# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlEffectSystemFreeList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlEffectSystemFreeList.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlEffectSystemFreeList.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	Agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from NtlPLDef import *  # noqa: F403 (it is fine)

from NtlResourceFileManager import *  # noqa: F403 (it is fine)

from NtlPLResource import *  # noqa: F403 (it is fine)

CNtlInstanceComponentSystem = object  # forward declaration (python: "what is a forward declaration")

class CNtlEffectSystemFreeList:
    # private:  (we are all consenting adults here)
    self.m_pParticleSystemFreeList: "RwFreeList" = None
    self.m_pMeshSystemFreeList: "RwFreeList" = None
    self.m_pBeamSystemFreeList: "RwFreeList" = None
    self.m_pHurricaneSystemFreeList: "RwFreeList" = None
    self.m_pLightningSystemFreeList: "RwFreeList" = None
    self.m_pDecalSystemFreeList: "RwFreeList" = None
    self.m_pPostEffectSystemFreeList: "RwFreeList" = None
    self.m_pTraceSystemFreeList: "RwFreeList" = None
    self.m_pLineSystemFreeList: "RwFreeList" = None
    self.m_pTrailSystemFreeList: "RwFreeList" = None
    self.m_pVertex1024: "RwFreeList" = None  #/< 버텍스(1024) 메모리 풀
    self.m_pVertex5120: "RwFreeList" = None  #/< 버텍스(5120) 메모리 풀

    # public:  (we are all consenting adults here)
    self.m_strClumpTexturePath: "str" = None
    self.m_ClumpFileManager: "CNtlResourceFileManager" = None
    self.m_AnimationFileManager: "CNtlResourceFileManager" = None
    self.m_UvAnimationFileManager: "CNtlResourceFileManager" = None
    self.m_TextureFileManager: "CNtlResourceFileManager" = None
    self.m_SoundFileManager: "CNtlResourceFileManager" = None  #/< Sound File들의 리스트 (현재는 Venus에서만 사용한다)

    #typedef std::map<std::string, CNtlPLResource*, STRING_COMPARE_NOCASE>	smdef_PLResource;
    #static	smdef_PLResource		m_smClumpResource;
    #static	smdef_PLResource		m_smAnimationResource;

    #typedef std::map<std::string, RwTexture*, STRING_COMPARE_NOCASE>	smdef_Texture;
    #static	smdef_Texture			m_smTextureResource;

    # public:  (we are all consenting adults here)

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Alloc(self, type) -> None: ...
    def Free(self, type, pObj) -> None: ...

    def CreateSystem(self, type) -> "CNtlInstanceComponentSystem": ...
    def DeleteSystem(self, pSystem) -> None: ...

    def FindClump(self, strName) -> "CNtlPLResource": ...
    def FindAnimation(self, strName) -> "CNtlPLResource": ...
    def FindTexture(self, strName) -> "RwTexture": ...
