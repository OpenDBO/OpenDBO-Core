# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlEffectManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlEffectManager.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlEffectManager.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlresourceeffect import *  # noqa: F403 (it is fine)
from ..ntlinstanceeffect import *  # noqa: F403 (it is fine)

import map  # surely this is on PyPI
import vector  # surely this is on PyPI
import string  # surely this is on PyPI

from rpworld import *  # noqa: F403 (it is fine)


from NtlDebug import *  # noqa: F403 (it is fine)

from NtlHandleManager import *  # noqa: F403 (it is fine)

from NtlResourceEffect import *  # noqa: F403 (it is fine)

class CNtlEffectManager:
    # public:  (we are all consenting adults here)
    # resource
    svdef_ResourceEffect = list
    self.m_svResourceEffect: "svdef_ResourceEffect" = None

    smdef_ResourceEffect = dict
    self.m_smResourceEffect: "smdef_ResourceEffect" = None

    # Instance
    CNtlHandleManager<HEFFECT, EFFECT_INVALID_HANDLE> m_InstanceHandle

    smdef_InstanceEffect = dict
    self.m_smInstanceEffect: "smdef_InstanceEffect" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Delete(self) -> "RwBool": ...

    def CreateResourceSystem(self, nType, strName) -> "CNtlResourceComponentSystem": ...

    def GetResourceEffect(self, hResourceEffect) -> "CNtlResourceEffect": ...

    def CreateManagerEffect(self, hResourceEffect, matWorld) -> "HEFFECT": ...
    def DeleteManagerEffect(self, hEffect) -> "RwBool": ...
    def StopManagerEffect(self, hEffect) -> "RwBool": ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...


    # public:  (we are all consenting adults here)
    def InsertResourceEffect(self, pResourceEffect) -> None: ...

#------------------------------------------------------------------
#	FuncName	: InsertResourceSystem
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InsertResourceEffect(self, pResourceEffect) -> None:
    m_svResourceEffect.push_back(pResourceEffect)
    m_smResourceEffect.insert(smdef_ResourceEffect.value_type(pResourceEffect.GetId(), pResourceEffect))
