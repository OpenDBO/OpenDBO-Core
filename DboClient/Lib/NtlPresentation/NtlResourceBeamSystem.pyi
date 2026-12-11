# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceBeamSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceBeamSystem.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceBeamSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlresourceImVertexsystem import *  # noqa: F403 (it is fine)

class CNtlResourceBeamSystem(CNtlResourceImVertexSystem):
    # public:  (we are all consenting adults here)
    self.m_EmitterStandard: "SNtlBeamEmitterStandard" = None

    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...
