# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundLogic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundLogic.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import stdio  # surely this is on PyPI
from fmod.fmod import *  # noqa: F403 (it is fine)
from fmod.fmod_errors import *  # noqa: F403 (it is fine)

from NtlSound import *  # noqa: F403 (it is fine)

CNtlSound = object  # forward declaration (python: "what is a forward declaration")

sNtlVolume = object  # forward declaration (python: "what is a forward declaration")
sNtlPitch = object  # forward declaration (python: "what is a forward declaration")
sNtlSoundPlayParameta = object  # forward declaration (python: "what is a forward declaration")


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Load from memory
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# typedef void (*CallbackLoadSoundFile)(const RwChar* pFileName, void** pData, int* iSize)
g_fnCallback_LoadSound_from_Memory: "CallbackLoadSoundFile" = None

def LinkLoadSound_from_Memory(fn) -> None: ...
def UnLinkLoadSound_from_Memory() -> None: ...

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# IsExistSoundFile
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# typedef bool (*CallbackIsExistSoundFile)(const RwChar* pFileName)
g_fnCallback_IsExistSoundFile: "CallbackIsExistSoundFile" = None

def Link_IsExistSoundFile(fn) -> None: ...
def UnLink_IsExistSoundFile() -> None: ...

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# log
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_NtlSoundLog(pcContition, pcSoundFileName=None) -> "VOID": ...
def Logic_NtlSoundLog(pcContition, iChannelGroup, pcSoundFileName=None) -> "VOID": ...
def Logic_NtlSoundLog(pcContition, result, pcSoundFileName=None) -> "VOID": ...

def Logic_IsExistLog(pcText) -> "RwBool": ...

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Sound operation
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# FMOD에서 지원하는 볼륨으로 변환한다
def Logic_GetFMODValidVolume(fVolume) -> "RwReal": ...

# 실제 FMOD에서 쓰이는 볼륨을 결정한다
def Logic_CalcPlayVolume(pNtlVolume) -> "RwReal": ...

# FMOD에서 지원하는 Pitch으로 변환한다
def Logic_GetFMODValidPitch(fPitch) -> "RwReal": ...

# 실제 FMOD에서 쓰이는 Pitch를 결정한다
def Logic_CalcPlayPitch(pNtlPitch) -> "RwReal": ...

def Logic_IsExistFile(pcFileName) -> "RwBool": ...

def Logic_GetNewSoundHandle() -> "SOUND_HANDLE": ...

def API_Create_Stream(pSound, pParameta, mode, strFullName) -> "FMOD_RESULT": ...
def API_Create_Sound(pSound, pParameta, mode, strFullName) -> "FMOD_RESULT": ...
