# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceDecalSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceDecalSystem.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceDecalSystem.h
#	Desc		:
#	Begin		:	2007. 3.21
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlresourceImVertexsystem import *  # noqa: F403 (it is fine)

class CNtlResourceDecalSystem(CNtlResourceImVertexSystem):
    # public:  (we are all consenting adults here)
    self.m_EmitterStandard: "SNtlDecalEmitterStandard" = None
    self.m_EmitterPrtRotate: "RpPrtStdEmitterPrt2DRotate" = None  #/< Rotate Emitter
    self.m_EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None  #/< UV Anim Emitter

    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...
