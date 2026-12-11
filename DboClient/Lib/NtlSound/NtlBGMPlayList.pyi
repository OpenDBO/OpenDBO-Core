# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlBGMPlayList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlBGMPlayList.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlBGMPlayList.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 7. 22
# Abstract		:
#
# Desc			: 조건에 따라 Play 될 BGM의 List를 보관 및 관리한다

# pragma once: Python only imports a module once, so this is now a feature

@dataclass  # was a struct
class sPLAY_BGM_PARAMETA:
    self.eType: "eBGMType" = None
    self.bEnableParameta: "RwBool" = None  #/ TRUE 일 때만 값이 유효하다
    self.bLoop: "RwBool" = None
    self.fReplayRestTime: "RwReal" = None
    self.strFileName: "str" = None


class CNtlBGMPlayList:
    # protected:  (we are all consenting adults here)
    LIST_SOUND_FILE = list

    @dataclass  # was a struct
    class sBGM_INFO:
        self.hHandle: "SOUND_HANDLE" = None
        self.bLoop: "RwBool" = None
        self.bClearLock: "RwBool" = None
        self.fReplayRestTime: "RwReal" = None
        self.listSoundFile: "LIST_SOUND_FILE" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def AddBGMList(self, eType, pcFileName) -> "VOID": ...
    def ClearBGMList(self, eType) -> "VOID": ...
    def ClearBGMAll(self) -> "VOID": ...

    def SetLock(self, eType, bLock) -> "VOID": ...
    def SetLoop(self, eType, bLoop) -> "VOID": ...
    def SetShareBGMSelectRate(self, fRate) -> "VOID": ...

    def SetRestTime(self, eType, fRestTime) -> "VOID": ...
    def GetRestTime(self, eType) -> "RwReal": ...

    def GetBGM_TopPriority(self) -> "sPLAY_BGM_PARAMETA": ...

    def IsExistMorePriorityBGM(self, eType) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def GetShareBGM_if_Play(self) -> "RwChar": ...

    # protected:  (we are all consenting adults here)
    self.m_fShareBGMSelectRate: "RwReal" = None

    self.m_atBGM_INFO = [None] * NUM_BGM_TYPE  # was sBGM_INFO[NUM_BGM_TYPE]
