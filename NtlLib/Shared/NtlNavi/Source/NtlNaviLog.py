# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviLog.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviLog.cpp` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)


def GetInstance(self) -> "CNtlNaviLog":
    g_clNaviLog: "CNtlNaviLog" = None
    return &g_clNaviLog


char CNtlNaviLog.s_szStrBuf[LOG_MAX_BUFFER]


def __init__(self):
    m_pLog = None

def __del__(self):
    m_pLog = None

def SetLog(self, pLog) -> None:
    CNtlNaviAutoCS clAutoLock( m_clLogCS )

    m_pLog = pLog

def Log(self, pFormat, *args) -> None:
    CNtlNaviAutoCS clAutoLock( m_clLogCS )

    if m_pLog:
        vaList: "va_list" = None

        va_start( vaList, pFormat )
        vsprintf_s( s_szStrBuf, LOG_MAX_BUFFER, pFormat, vaList )
        va_end( vaList )

        m_pLog.Log( s_szStrBuf )
