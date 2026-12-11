# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourcePostEffectSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourcePostEffectSystem.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourcePostEffectSystem.h
#	Desc		:
#	Begin		:	2006. 7.28
#	Copyright	:	ⓒ 2006 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlResourceComponentSystem import *  # noqa: F403 (it is fine)

class CNtlResourcePostEffectSystem(CNtlResourceComponentSystem):
    # public:  (we are all consenting adults here)
    self.m_EmitterStandard: "SNtlPostEffectEmitterStandard" = None
    self.m_EmitterPrtCol: "RpPrtStdEmitterPrtColor" = None
    self.m_EmitterPrtMultiCol: "RpPrtAdvPrtMultiColorEmitter" = None

    self.m_strTextureName: "str" = None

    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...
