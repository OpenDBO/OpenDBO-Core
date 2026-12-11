# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlTimer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlTimer.cpp` (362 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlframework import *  # noqa: F403 (it is fine)
from NtlTimer import *  # noqa: F403 (it is fine)


float CNtlTimer.m_fAppTime = 0.0
float CNtlTimer.m_fElapsedTime = 0.0
float CNtlTimer.m_fFps = 0.0

g_fLastTime = 0.0
g_dwFrames = 0

g_bInterEalpsedTime = False  # elapsed time 보간해야 하는가?
g_fTotInterTime = 0.0  # 총 보간해야 할 시간.
g_fTickInterTime = 0.0  # tick당 보간해야 할 시간.
g_fInterTimeRate = 1.1  # 보간 결정 비율.
g_fInterTimeMag = 40.0  # interpolation time 배율.

g_bActiveInterpolation = False

g_fSumElapsedTime = 0.0
g_fAverageElapsedTime = 0.0
g_iCurrAverateElapsedFactor = 0
g_iAverateElapsedFactor = 200


def InterpolationElapsedTime(self, fOldElapsedTime) -> "void __stdcall":
    # averate elapsed time 계산.
    if m_fElapsedTime < 0.1:
        g_fSumElapsedTime += m_fElapsedTime
        g_iCurrAverateElapsedFactor += 1
        if g_iCurrAverateElapsedFactor >= g_iAverateElapsedFactor:
            fSum = g_fSumElapsedTime
            iFactor = g_iAverateElapsedFactor
            if g_fAverageElapsedTime > 0.0001:
                fSum += g_fAverageElapsedTime * g_iAverateElapsedFactor
                iFactor += g_iAverateElapsedFactor

            g_fAverageElapsedTime = fSum / iFactor
            g_iCurrAverateElapsedFactor = 0
            g_fSumElapsedTime = 0.0

    # 형석...  elapsed time을 보간한다.
    if m_fElapsedTime > 1.0:
        m_fElapsedTime += g_fTotInterTime

        g_fTotInterTime = 0.0
        g_fTickInterTime = 0.0
        g_bInterEalpsedTime = False
    else:
        if g_fAverageElapsedTime >= 0.001:
            if m_fElapsedTime / g_fAverageElapsedTime > g_fInterTimeRate:
                g_fTotInterTime = g_fTotInterTime + m_fElapsedTime - g_fAverageElapsedTime
                g_fTickInterTime = g_fTotInterTime/g_fInterTimeMag
                g_bInterEalpsedTime = True

                m_fElapsedTime = g_fAverageElapsedTime

        if g_bInterEalpsedTime:
            if g_fTotInterTime - g_fTickInterTime > 0.0:
                m_fElapsedTime += g_fTickInterTime
                g_fTotInterTime -= g_fTickInterTime
            else:
                m_fElapsedTime += g_fTotInterTime
                g_fTotInterTime = 0.0
                g_fTickInterTime = 0.0
                g_bInterEalpsedTime = False


#
# Desc: Performs timer opertations. Use the following commands:
# TIMER_RESET           - to reset the timer
# TIMER_START           - to start the timer
# TIMER_STOP            - to stop (or pause) the timer
# TIMER_ADVANCE         - to advance the timer by 0.1 seconds
# TIMER_GETABSOLUTETIME - to get the absolute system time
# TIMER_GETAPPTIME      - to get the current time
# TIMER_GETELAPSEDTIME  - to get the time that elapsed between
# TIMER_GETELAPSEDTIME calls
# \param command 위참조
# \return 각각의 Command에 의한 결과값
def DXUtil_Timer(self, command) -> "float __stdcall":
    m_bTimerInitialized = False
    m_bUsingQPF = False
    m_bTimerStopped = True
    m_llQPFTicksPerSec = 0

    # Initialize the timer
    if False == m_bTimerInitialized:
        m_bTimerInitialized = True

        # Use QueryPerformanceFrequency() to get frequency of timer.  If QPF is
        # not supported, we will timeGetTime() which returns milliseconds.
        qwTicksPerSec: "LARGE_INTEGER" = None
        m_bUsingQPF = QueryPerformanceFrequency( qwTicksPerSec )
        if m_bUsingQPF:
            m_llQPFTicksPerSec = qwTicksPerSec.QuadPart

    if m_bUsingQPF:
        m_llStopTime = 0
        m_llLastElapsedTime = 0
        m_llBaseTime = 0
        fTime: "double" = None
        qwTime: "LARGE_INTEGER" = None

        # Get either the current time or the stop time, depending
        # on whether we're stopped and what command was sent
        if m_llStopTime != 0 and command != TIMER_START and command != TIMER_GETABSOLUTETIME:
            qwTime.QuadPart = m_llStopTime
        else:
            QueryPerformanceCounter( qwTime )

        # Return the elapsed time
        if command == TIMER_GETELAPSEDTIME:
            fOldElapsedTime = m_fElapsedTime

            m_fElapsedTime = (( qwTime.QuadPart - m_llLastElapsedTime ) / m_llQPFTicksPerSec)
            m_llLastElapsedTime = qwTime.QuadPart

            # elapsed time 보간.
            if g_bActiveInterpolation:
                InterpolationElapsedTime(fOldElapsedTime)

            return m_fElapsedTime

        # Return the current time
        if command == TIMER_GETAPPTIME:
            fAppTime = ( qwTime.QuadPart - m_llBaseTime ) / m_llQPFTicksPerSec
            return fAppTime

        # Reset the timer
        if command == TIMER_RESET:
            m_llBaseTime = qwTime.QuadPart
            m_llLastElapsedTime = qwTime.QuadPart
            m_llStopTime = 0
            m_bTimerStopped = False
            return 0.0

        # Start the timer
        if command == TIMER_START:
            if m_bTimerStopped:
                m_llBaseTime += qwTime.QuadPart - m_llStopTime
            m_llStopTime = 0
            m_llLastElapsedTime = qwTime.QuadPart
            m_bTimerStopped = False
            return 0.0

        # Stop the timer
        if command == TIMER_STOP:
            if not m_bTimerStopped:
                m_llStopTime = qwTime.QuadPart
                m_llLastElapsedTime = qwTime.QuadPart
                m_bTimerStopped = True
            return 0.0

        # Advance the timer by 1/10th second
        if command == TIMER_ADVANCE:
            m_llStopTime += m_llQPFTicksPerSec/10
            return 0.0

        if command == TIMER_GETABSOLUTETIME:
            fTime = qwTime.QuadPart / m_llQPFTicksPerSec
            return fTime

        return -1.0  # Invalid command specified
    else:
        # Get the time using timeGetTime()
        m_fLastElapsedTime = 0.0
        m_fBaseTime = 0.0
        m_fStopTime = 0.0
        fTime: "double" = None
        fElapsedTime: "double" = None

        # Get either the current time or the stop time, depending
        # on whether we're stopped and what command was sent
        if m_fStopTime != 0.0 and command != TIMER_START and command != TIMER_GETABSOLUTETIME:
            fTime = m_fStopTime
        else:
            fTime = GETTIMESTAMP() * 0.001

        # Return the elapsed time
        if command == TIMER_GETELAPSEDTIME:
            fElapsedTime = (fTime - m_fLastElapsedTime)
            m_fLastElapsedTime = fTime
            return fElapsedTime

        # Return the current time
        if command == TIMER_GETAPPTIME:
            return (fTime - m_fBaseTime)

        # Reset the timer
        if command == TIMER_RESET:
            m_fBaseTime = fTime
            m_fLastElapsedTime = fTime
            m_fStopTime = 0
            m_bTimerStopped = False
            return 0.0

        # Start the timer
        if command == TIMER_START:
            if m_bTimerStopped:
                m_fBaseTime += fTime - m_fStopTime
            m_fStopTime = 0.0
            m_fLastElapsedTime = fTime
            m_bTimerStopped = False
            return 0.0

        # Stop the timer
        if command == TIMER_STOP:
            if not m_bTimerStopped:
                m_fStopTime = fTime
                m_fLastElapsedTime = fTime
                m_bTimerStopped = True
            return 0.0

        # Advance the timer by 1/10th second
        if command == TIMER_ADVANCE:
            m_fStopTime += 0.1
            return 0.0

        if command == TIMER_GETABSOLUTETIME:
            return fTime

        return -1.0  # Invalid command specified


#
# Time을 갱신하고 Fps를 계산해서 다시 넘겨준다.
# \param &fps Fps값을 Caller로 넘겨준다.
def UpdateFrame(self, fps) -> "void __stdcall":
    fTime = DXUtil_Timer( TIMER_GETABSOLUTETIME )
    g_dwFrames += 1

    # Update the scene stats once per second
    if fTime - g_fLastTime > 1.0:
        fps = g_dwFrames / (fTime - g_fLastTime)
        g_fLastTime = fTime
        g_dwFrames = 0


def StartTimer(self) -> "void __stdcall":
    CNtlTimer.DXUtil_Timer( CNtlTimer.TIMER_START )

def UpdateTimer(self) -> "void __stdcall":
    m_fAppTime = CNtlTimer.DXUtil_Timer( CNtlTimer.TIMER_GETAPPTIME )
    m_fElapsedTime = CNtlTimer.DXUtil_Timer( CNtlTimer.TIMER_GETELAPSEDTIME )

    CNtlTimer.UpdateFrame(m_fFps)


def GetAppTime(self) -> "float __stdcall":
    return m_fAppTime

def GetElapsedTime(self) -> "float __stdcall":
    return m_fElapsedTime

def GetFps(self) -> "float __stdcall":
    return m_fFps

def ActiveInterpolation(self, bActive) -> "void __stdcall":
    g_bActiveInterpolation = bActive

    if g_bActiveInterpolation == False:
        g_bInterEalpsedTime = False
        g_fTotInterTime = 0.0  # 총 보간해야 할 시간.
        g_fTickInterTime = 0.0  # tick당 보간해야 할 시간.

def AdjustBestFpsToSec(self) -> "float __stdcall":
    if m_fFps < 3.0:
        return 3.0
    elif m_fFps < 5.0:
        return 1.0
    elif m_fFps < 10.0:
        return 0.5
    elif m_fFps < 20.0:
        return 0.1
    else:
        return 0.001
