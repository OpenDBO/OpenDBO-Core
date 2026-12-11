# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusEventEnemy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusEventEnemy.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusEventEnemy.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


from NtlPLResource import *  # noqa: F403 (it is fine)

class CVenusEventEnemy:
    # public:  (we are all consenting adults here)
    self.m_strClumpName: "str" = None
    self.m_strIdleAnimationName: "str" = None
    self.m_strDamageAnimationName: "str" = None

    self.m_strEffectName: "str" = None


    self.m_pClumpResource: "CNtlPLResource" = None
    self.m_pIdleAnimationResource: "CNtlPLResource" = None
    self.m_pDamageAnimationResource: "CNtlPLResource" = None

    self.m_pCurrentAnimation: "RtAnimAnimation" = None

    self.m_fCurrentTime: "RwReal" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Delete(self) -> None: ...

    def DeleteResource(self) -> None: ...
    def CreateResource(self) -> None: ...

    def SetDamage(self) -> "RwBool": ...
    def SetPosition(self, vPosition) -> "RwBool": ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def Save(self, pFile) -> "RwBool": ...
    def Load(self, pFile) -> "RwBool": ...
