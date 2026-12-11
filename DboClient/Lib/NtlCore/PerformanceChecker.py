# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/PerformanceChecker.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/PerformanceChecker.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from PerformanceChecker import *  # noqa: F403 (it is fine)

from NtlCoreUtil import *  # noqa: F403 (it is fine)

##define dPERF_PRINT_FILE

def __init__(self):
    if QueryPerformanceFrequency(m_liFreq) and QueryPerformanceCounter(m_liCount):
        m_bQuery = True
    else:
        m_bQuery = False

    m_fAverageTime = 0.0
    m_fLastTime = 0.0
    m_fMaxTime = 0.0
    m_iCallCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Print(self, msg) -> None:
    # #ifdef dPERF_PRINT_FILE  (preprocessor? i barely know her)
    DBO_TRACE(False, "Scheduling Load Log[" << GetTime() << "] : " << msg << " : " << m_fLastTime << " ms")
    # #else
    #char cTemp[256];
    #OutputDebugStringA("------------------------------------------------\n");
    #if (msg)
    #{
    #	sprintf_s(cTemp, 256, "MSG : %s\n", msg);
    #	OutputDebugStringA(cTemp);
    #}
    #sprintf_s(cTemp, 256, "Call Count : %u\n", m_iCallCount);
    #sprintf_s(cTemp, 256, "Call Count : %u\n", m_iCallCount);
    #OutputDebugStringA(cTemp);
    #sprintf_s(cTemp, 256, "Last Time(ms) : %f\n", m_fLastTime);
    #OutputDebugStringA(cTemp);
    #sprintf_s(cTemp, 256, "Average Time(ms) : %f\n", m_fAverageTime);
    #OutputDebugStringA(cTemp);
    #OutputDebugStringA("------------------------------------------------\n");
    # #endif

def Run(self) -> None:
    m_fStartTime = GetTime()

def Stop(self) -> None:
    m_fEndTime = GetTime()

    if m_bQuery:
        m_fLastTime = (m_fEndTime - m_fStartTime)
        if m_fMaxTime < m_fLastTime:
            m_fMaxTime = m_fLastTime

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
