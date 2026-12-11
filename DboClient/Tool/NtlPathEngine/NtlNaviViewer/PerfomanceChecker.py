# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/NtlNaviViewer/PerfomanceChecker.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/NtlNaviViewer/PerfomanceChecker.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PerfomanceChecker import *  # noqa: F403 (it is fine)
from stdio import *  # noqa: F403 (it is fine)

def __init__(self):
    if QueryPerformanceFrequency(m_liFreq) and QueryPerformanceCounter(m_liCount):
        m_bQuery = True
    else:
        m_bQuery = False

    m_fAverageTime = 0.0
    m_fLastTime = 0.0
    m_iCallCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Print(self, msg) -> None:
    # #ifdef dPERF_PRINT_FILE  (preprocessor? i barely know her)
    DBO_TRACE(False, "Scheduling Load Log[" << GetTime() << "] : " << msg << " : " << m_fLastTime << " ms")
    # #else
    cTemp = [None] * 256  # was char[256]
    OutputDebugStringA("------------------------------------------------\n")
    if msg:
        sprintf_s(cTemp, 256, "MSG : %s\n", msg)
        OutputDebugStringA(cTemp)
    sprintf_s(cTemp, 256, "Call Count : %u\n", m_iCallCount)
    sprintf_s(cTemp, 256, "Call Count : %u\n", m_iCallCount)
    OutputDebugStringA(cTemp)
    sprintf_s(cTemp, 256, "Last Time(ms) : %f\n", m_fLastTime)
    OutputDebugStringA(cTemp)
    sprintf_s(cTemp, 256, "Average Time(ms) : %f\n", m_fAverageTime)
    OutputDebugStringA(cTemp)
    OutputDebugStringA("------------------------------------------------\n")
    # #endif

def Run(self) -> None:
    m_fStartTime = GetTime()

def Stop(self) -> None:
    m_fEndTime = GetTime()

    if m_bQuery:
        m_fLastTime = (m_fEndTime - m_fStartTime)

        if m_iCallCount:
            m_fAverageTime = (m_fLastTime + m_fAverageTime) * 0.5
        else:
            m_fAverageTime = m_fLastTime

        m_iCallCount += 1

def GetTime(self) -> "double":
    liFreq: "LARGE_INTEGER" = None
    liCount: "LARGE_INTEGER" = None
    if QueryPerformanceFrequency(liFreq) and QueryPerformanceCounter(liCount):
        m_bQuery &= True
        return ((liCount.QuadPart - m_liCount.QuadPart)) / (liFreq.QuadPart) * 1000.0
    else:
        m_bQuery &= False
        return 0.0
