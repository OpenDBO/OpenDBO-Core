# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlRangeBGM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlRangeBGM.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlSoundRangeBGM.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			:
# Update		: 2009. 7. 10
# Abstract		: Simulation sound range BGM
#
# Desc         : 일정 반경 안에서 플레이 되는 BGM

# #ifndef __NTL_RANGE_BGM_H__  (preprocessor? i barely know her)
__NTL_RANGE_BGM_H__ = True

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSoundNode import *  # noqa: F403 (it is fine)

class CNtlRangeBGM(CNtlSoundNode):
    # protected:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sRANGE_BGM:
        self.hHandle: "SOUND_HANDLE" = None
        self.strFileName: "str" = None
        self.fRadius: "RwReal" = None
        self.v3Position: "RwV3d" = None

    RANGE_BGM_KEY = SOUND_HANDLE
    MAP_RANGE_BGM = dict

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destory(self) -> "VOID": ...
    def HandleEvents(self, pMsg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def Update_PlayableRangeBGM(self, fElapsed) -> "VOID": ...
    def Update_PlayingRangeBGM(self, fElapsed) -> "VOID": ...

    def RangeBGM_Register(self, key, pcFileName, fRadius, pPosition) -> "VOID": ...
    def RangeBGM_Unregister(self, key) -> "VOID": ...

    def Released_RangeSound(self) -> "VOID": ...
    def GetRangeBGM(self, key) -> "sRANGE_BGM": ...

    # protected:  (we are all consenting adults here)
    self.m_mapRangeBGM: "MAP_RANGE_BGM" = None
    self.m_hPlayingSound: "SOUND_HANDLE" = None

    self.m_fUpdateSkipTime: "RwReal" = None

# #endif
