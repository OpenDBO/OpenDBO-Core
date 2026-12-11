# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceEffect.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceEffect.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2006 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI
import vector  # surely this is on PyPI

from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlResourceComponentSystem import *  # noqa: F403 (it is fine)

class CNtlResourceEffect(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    svdef_ResourceComponentSystem = list
    self.m_svResourceSystem: "svdef_ResourceComponentSystem" = None

    self.m_nVersion: "RwUInt32" = None
    self.m_bUpdateBoundingSphere: "RwBool" = None  #/< Whether to update the bounding sphere of the effect

    self.m_bShow: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> "RwBool": ...

    def CreateResourceSystem(self, nType, strName) -> "CNtlResourceComponentSystem": ...

    def GetResourceSystem(self, strSystemName) -> "CNtlResourceComponentSystem": ...
    def ResetSubSystem(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...

    def IsAutoDelete(self) -> "RwBool": ...  #/< 루프 이펙트인지 아닌지 반환한다.

    def Load(self, pDoc, pNode) -> "RwBool":
        return False
    def Save(self, pDoc, pNode) -> "RwBool":
        return False

    # public:  (we are all consenting adults here)
    self.m_EffectSound: "SEffectSoundEx" = None  #/< Effect Sound Property
    self.m_EffectBoundingSphere: "SEffectBoundingSphere" = None  #/< Effect의 바운딩 스피어
    self.m_abyVersion18Value = [None] * 4  # was RwUInt8[4]  #/< written after the sound since file version 0x18; its meaning is unknown, it is kept so a re-save does not lose it
    self.m_fScaleForTool: "RwReal" = None  #/< Tool에서 테스트를 위한 스케일 변수(저장은 되지 않는다)
