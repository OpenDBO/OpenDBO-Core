# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSound.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSound.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSound.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 4. 3
# Abstract		:
#
# Desc			: Dbo에서 쓰이는 개별 사운드를 다룬다

# pragma once: Python only imports a module once, so this is now a feature

from NtlSoundDefines import *  # noqa: F403 (it is fine)

class CNtlSound:
    # public:  (we are all consenting adults here)
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...
    def Shutdown(self) -> None: ...

    def __init__(self, hHandle, pcFileName): ...
    def __del__(self): ...

    def Release(self) -> None: ...
    def FreeMemoryData(self) -> None: ...

    def SetVolume_FadeInit(self) -> None: ...
    def SetFadeVolume(self, volume) -> None: ...

    def SetMinMax(self, fMin, fMax) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_pFreeList: "RwFreeList" = None

    self.m_hHandle: "SOUND_HANDLE" = None
    self.m_iChannelGroup: "int" = None
    self.m_strName: "str" = None
    self.m_eState: "eSoundPlayState" = None
    self.m_bLoop: "bool" = None
    self.m_bCreatedfromSoundPool: "bool" = None  #/< Sound pool에서 FMOD::Sound를 가지고 왔다
    self.m_tVolume: "sNtlVolume" = None
    self.m_tMinMax: "sNtlMinMax" = None
    self.m_fXPos: "float" = None
    self.m_fYPos: "float" = None
    self.m_fZPos: "float" = None
    self.m_fMinDistance: "float" = None
    self.m_fMaxDistance: "float" = None
    self.m_pFMODSound: "FMOD.Sound" = None  #/< Information about sound sources
    self.m_pFMODChannel: "FMOD.Channel" = None  #/< It has the current Play information of the sound source.
    self.pMemoryData: "char" = None  #/< Pointer to sound file loaded into memory
