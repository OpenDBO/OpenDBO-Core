# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlResourceLightningSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlResourceLightningSystem.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlResourceLightningSystem.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from ..ntlresourceImVertexsystem import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# \brief Lighting을 생성하는 리소스 클래스
# \date 2006-08-11
# \author agebreak
class CNtlResourceLightningSystem(CNtlResourceImVertexSystem):
    # public:  (we are all consenting adults here)
    self.m_EmitterStandard: "SNtlLightningEmitterStandard" = None

    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def Load(self, pFile) -> "RwBool": ...
