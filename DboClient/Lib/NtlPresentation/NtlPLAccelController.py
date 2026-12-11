# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAccelController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAccelController.cpp` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLAccelController import *  # noqa: F403 (it is fine)

def __init__(self):
    m_fStartVal = 0.0
    m_fEndVal = 0.0
    m_fCurrentVal = 0.0
    m_fStartVelocity = 0.0
    m_fAccel = 0.0
    m_fCurrVel = 0.0
    m_fCurrProgress = 0.0
    m_bUpdate = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


# fStartVal : 시작값
# fEndVal : 목표값
# fStartVelocity : 속도 (증가값/초)
# fAccel : 가속도 (증가속도/초)
def SetAccel(self, fStartVal, fEndVal, fStartVelocity, fAccel) -> None:
    m_fStartVal = m_fCurrentVal = fStartVal
    m_fEndVal = fEndVal
    m_fStartVelocity = m_fCurrVel = fStartVelocity
    m_fAccel = fAccel  #/< 가속도는 Update시마다 계산하는것을 줄이기 위해서 미리 제곱해둔다.
    m_bUpdate = True

def Update(self, fElapsed) -> "RwBool":
    if not m_bUpdate:
        return False

    # 속도 증가
    m_fCurrVel += m_fAccel * fElapsed

    # 값 증가
    if m_fEndVal >= m_fStartVal:
        m_fCurrentVal += m_fCurrVel * fElapsed
    else:
        m_fCurrentVal -= m_fCurrVel * fElapsed

    if (m_fEndVal >= m_fStartVal and m_fCurrentVal >= m_fEndVal) or (m_fEndVal < m_fStartVal and m_fCurrentVal <= m_fEndVal):
        m_fCurrentVal = m_fEndVal
        m_bUpdate = False

    # Current Progress
    m_fCurrProgress = RwFabs(( m_fStartVal-m_fCurrentVal)/(m_fStartVal-m_fEndVal))

    return m_bUpdate

def Stop(self) -> None:
    m_bUpdate = False

def GetCurrentProgress(self) -> "RwReal":
    return m_fCurrProgress
