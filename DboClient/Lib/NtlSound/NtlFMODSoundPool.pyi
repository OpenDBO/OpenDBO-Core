# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlFMODSoundPool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlFMODSoundPool.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlFMODSoundPool.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 16
# Abstract		:
#
# Desc			: FMOD::Sound

# pragma once: Python only imports a module once, so this is now a feature


class CNtlFMODSoundPool:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sPOOL:
        self.pFMODSound: "FMOD.Sound" = None
        self.iUseCount: "RwInt32" = None

    MAP_FMODSOUND = dict
    MAP_RESIDENT = dict

    # public:  (we are all consenting adults here)
    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> "VOID": ...
    def GetInstance(self) -> "CNtlFMODSoundPool":
        return m_pInstance

    def __init__(self): ...
    def __del__(self): ...

    def GetFMODSound(self, pcFileName) -> "FMOD.Sound": ...

    # protected:  (we are all consenting adults here)
    def LoadResidentPool(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNtlFMODSoundPool" = None

    self.m_mapFMODSoundPool: "MAP_FMODSOUND" = None
    self.m_mapResidentPool: "MAP_RESIDENT" = None  #/< 자주 사용하는 FMOD::Sound는 메모리에 상주시킨다

    self.m_uiFileSize_FMODSound: "RwUInt32" = None
    self.m_uiFileSize_ResidentPool: "RwUInt32" = None

def GetSoundPool() -> "CNtlFMODSoundPool":
    return CNtlFMODSoundPool.GetInstance()
