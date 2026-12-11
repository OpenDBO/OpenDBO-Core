# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CLogMessageManager_GlobalTrace.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CLogMessageManager_GlobalTrace.cpp` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# LogMessageManager.cpp : Log Message Manager Class Code
#
#        Programmed by June C. Kim (cynis@hotmail.com)
#
#        Last Update 2004.5.4
#
#/////////////////////////////////////////////////////////////////////////////

#////////////////
# Header Table //
#////////////////

from stdafx import *  # noqa: F403 (it is fine)

from CLogMessageManager import *  # noqa: F403 (it is fine)
from UserDefinedAssert import *  # noqa: F403 (it is fine)


#///////////////////////////////////////
# Constant Variables Definition Table //
#///////////////////////////////////////

CLogMessageManager * CLogMessageManager.m_lpcGlobalTraceMessageManager = None
TCHAR CLogMessageManager.m_atGlobalTraceFilePath[] = LMM_FILEPATH_GLOBAL_TRACE
DWORD CLogMessageManager.m_dwGlobalTraceMaxLineLength = LMM_GLOBAL_LOG_BUFFER_MAX



def SetGlobalTraceFilePath(self, lptFilePath) -> None:
    _tcscpy_s( m_atGlobalTraceFilePath, MAX_PATH_LENGTH, lptFilePath )

    return


def SetGlobalTraceMaxLineLength(self, dwLineLength) -> None:
    m_dwGlobalTraceMaxLineLength = dwLineLength

    return


def CreateGlobalTraceMessageManager(self, lptFileName, wFilter) -> "CLogMessageManager":
    UNREFERENCED_PARAMETER( wFilter )

    #///////////////////////////////////////
    # Create Global Trace Message Manager //
    #///////////////////////////////////////

    if m_lpcGlobalTraceMessageManager == None:
        m_lpcGlobalTraceMessageManager = CLogMessageManager
        Assert( m_lpcGlobalTraceMessageManager != None )

        if m_lpcGlobalTraceMessageManager.Create( lptFileName ) == False:
            DestroyGlobalTraceMessageManager()

            return None

    return m_lpcGlobalTraceMessageManager


def DestroyGlobalTraceMessageManager(self) -> None:
    if m_lpcGlobalTraceMessageManager != None:
        del m_lpcGlobalTraceMessageManager
        m_lpcGlobalTraceMessageManager = None

    return


def GlobalTrace(self, lpstrFileName, nLine) -> None:
    if m_bStopAllLogMessage == True:
        return

    nTraceCount = 0
    nTracePageCount = 0
    atLogCountMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]
    sLocalTime: "SYSTEMTIME" = None


    if nTraceCount >= m_dwGlobalTraceMaxLineLength:
        DestroyGlobalTraceMessageManager()

    if m_lpcGlobalTraceMessageManager == None:
        nTracePageCount += 1
        nTraceCount = 0

        CreateGlobalTraceMessageManager( m_atGlobalTraceFilePath )

        _stprintf_s( atLogCountMessage, MESSAGESIZE_MAX, _T( " (Page Number %d)\r\n\r\n" ), nTracePageCount )
        m_lpcGlobalTraceMessageManager.SetLastLogMessage( atLogCountMessage )

    nTraceCount += 1

    GetLocalTime( sLocalTime )
    MakeTimeStamp( atLogCountMessage, sLocalTime )

    m_lpcGlobalTraceMessageManager.SetLastLogMessage( atLogCountMessage )
    m_lpcGlobalTraceMessageManager.SetLastLogMessage( lpstrFileName )

    _stprintf_s( atLogCountMessage, MESSAGESIZE_MAX, _T( ", Line %d\r\n" ), nLine )
    m_lpcGlobalTraceMessageManager.SetLastLogMessage( atLogCountMessage )

    return


#////////////////////////////////////////////////////////////////////////////
#
# End of File : LogMessageManager_GlobalTrace.cpp
#
#////////////////////////////////////////////////////////////////////////////
