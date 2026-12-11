# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptController.cpp` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptController import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)

from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)


def __init__(self):
    m_fStateTime = 0.0
    m_iWorldState = WORLD_STATE_NONE
    m_eType = WORLD_PLAY_NONE
    m_bPause = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# 디폴트는 모든 액션이 가능한 상태이다. 각 컨셉에 따라 하면 안되는 액션이 있는 경우에는 오버라이딩한다.
# \param eAction 액션 가능 유무 판별 플래그
# return 액션 가능 유무
def IsEnableAction(self, eAction) -> "RwBool":
    return True

#
# 디폴트는 아무것도 하지 않는다. 컨셉에 따라 하위 클래스에서 오버라이딩한다.
def Update(self, fElapsedTime) -> None:
    match m_iWorldState:
        case WORLD_STATE_ENTER:
            case WORLD_STATE_IDLE:
                break
        case WORLD_STATE_EXIT:
            ChangeState(WORLD_STATE_NONE)
        break

def ChangeState(self, iState) -> None:
    m_fStateTime = 0.0
    m_iWorldState = iState

    CNtlSLEventGenerator.ChangeWorldConceptState(m_eType, iState)

def SetConceptType(self, eType) -> None:
    m_eType = eType

def GetConceptType(self) -> "EWorldPlayConcept":
    return m_eType

def Pause(self, bPause) -> None:
    m_bPause = bPause
