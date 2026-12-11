# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobSyncStatus.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobSyncStatus.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobSyncStatus import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

# simulation
from ntlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobFactory import *  # noqa: F403 (it is fine)

def __init__(self):
    m_bActive = False
    m_bFinish = False

    SetClassID(SLCLASS_SYNC_STATUS)

def __del__(self):
    m_bActive = False
    m_bFinish = False

def Create(self) -> "RwBool":
    CNtlSob.Create()

    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobStatus::Destroy")

    CNtlSob.Destroy()

    NTL_RETURNVOID()

def IsFinish(self) -> "RwBool":
    return m_bFinish

def Update(self, fElapsed) -> None:
    if m_bActive:
        m_bFinish = True



#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fActiveTime = 0.0
        m_fCurrTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Destroy(self) -> None:
    CNtlSobSyncStatus.Destroy()

def IsFinish(self) -> "RwBool":
    if m_fCurrTime >= m_fActiveTime:
        return True

    return False

def Update(self, fElapsed) -> None:
    m_fCurrTime+= fElapsed

def ActiveTime(self, fTime) -> None:
    m_fActiveTime = fTime

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this



def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def EventGenerator(self) -> None:
    CNtlSLEventGenerator.SobFainting(GetSobParent().GetSerialID())
    # 이벤트를 보낸다.
    CNtlSobSyncStatus.Destroy()

def Update(self, fElapsed) -> None:
    CNtlSobSyncStatus.Update(fElapsed)

    if Logic_GetLp(GetSobParent()) == 0:
        EventGenerator()
        m_bFinish = True
