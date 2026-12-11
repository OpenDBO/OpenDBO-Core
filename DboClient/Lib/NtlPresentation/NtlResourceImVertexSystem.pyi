# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceImVertexSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceImVertexSystem.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceImVertexSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlresourcecomponentsystem import *  # noqa: F403 (it is fine)

class CNtlResourceImVertexSystem(CNtlResourceComponentSystem):
    # public:  (we are all consenting adults here)

    self.m_strTextureName: "str" = None

    self.m_EmitterPrtCol: "RpPrtStdEmitterPrtColor" = None
    self.m_EmitterPrtSize: "SNtlPrtStdEmitterPrtSize" = None

    self.m_EmitterPrtMultiCol: "RpPrtAdvPrtMultiColorEmitter" = None
    self.m_EmitterPrtMultiSize: "SNtlAdvMultiSizeEmitter" = None

    self.m_EmitterPrtFinish: "SNtlPrtStdEmitterPrtFinish" = None  #/< Finish 연출에 사용되는 프로퍼티

    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...
