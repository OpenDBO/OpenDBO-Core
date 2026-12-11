# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundSubSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundSubSystem.cpp` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsound import *  # noqa: F403 (it is fine)
from NtlSoundSubSystem import *  # noqa: F403 (it is fine)

# sound
from NtlFadeInOut import *  # noqa: F403 (it is fine)
from NtlSoundEventHandler import *  # noqa: F403 (it is fine)
from NtlFMODSoundPool import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pSoundEventHandler(NULL)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSoundSubSystem::Create")

    m_pSoundEventHandler = NTL_NEW CNtlSoundEventHandler
    if not m_pSoundEventHandler.Create():
        NTL_RETURN(False)

    if not CNtlFadeInOut.CreateInstance():
        NTL_RETURN(False)

    if not CNtlFMODSoundPool.CreateInstance():
        NTL_RETURN(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSoundSubSystem::Destroy")

    CNtlFMODSoundPool.DestroyInstance()

    CNtlFadeInOut.DestroyInstance()

    if m_pSoundEventHandler:
        m_pSoundEventHandler.Destroy()
        NTL_DELETE( m_pSoundEventHandler )

    NTL_RETURNVOID()
