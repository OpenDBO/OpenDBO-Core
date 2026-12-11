# -*- coding: utf-8 -*-
"""
DboClient/Tool/SoundEnvironment/SoundInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SoundEnvironment/SoundInfo.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CSoundInfo.h
# Author		: Hong SungBock
# Copyright		: NTL Inc.
# Date			: 2007. 12. 18
# Abstract		:
# Update		: ported to FMOD Core (the FMOD Ex driver caps and hardware channels are gone)
#
# Desc			: Reports the sound environment of the computer to the console and SoundInfo.txt

# pragma once: Python only imports a module once, so this is now a feature

class CSoundInfo:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destory(self) -> None: ...

    def ReportSoundEnvironment(self) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def DisplaySoundEnvironment(self, fp, pFMODSystem) -> "bool": ...

    def Print(self, fp, pcFormat, *args) -> None: ...
    def GetSpeakerModeName(self, mode) -> "char": ...
    def GetOutputTypeName(self, type) -> "char": ...
    def IsExistError(self, fp, result) -> "bool": ...
