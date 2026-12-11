# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundDSP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundDSP.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSoundDSP.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 4. 3
# Abstract		: FMOD의 DSP(Disital Signal Processor)를 관리한다
#
# Desc: A class for applying effects to FMOD systems, channel groups, and channels.
# You can apply the same effect to duplicate objects
# Sound is not good and you can control each effect by giving it an argument.
# The same effect can not be applied in duplicate.
# However, the same effect on the system (master group), channel group, and channel
# It can be duplicated, but it is not recommended.
#
# Note) The range of parameter of each effect is different. Is currently
# Use fixed parameter values.

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI

class CNtlSoundDSP:
    # public:  (we are all consenting adults here)
    MAP_DSP = dict
    MAP_DSP_ITER = dict.iterator

    def __init__(self):
        pass
    def __del__(self): ...

    def Destroy(self) -> "VOID": ...

    def CreateDSP(self, eType) -> "FMOD.DSP": ...
    def ReleaseDSP(self, eType) -> "VOID": ...

    def SetParameta(self, eType, byParametaType, fValue) -> "VOID": ...
    def GetParameta(self, eType, byParametaType) -> "RwReal": ...

    def IsExistDSP(self, eType) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def SetDetailParameta(self, eType, pDSP) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_mapDSP: "MAP_DSP" = None
