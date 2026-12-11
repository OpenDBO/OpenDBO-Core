# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CLogMessageManager_GlobalError.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CLogMessageManager_GlobalError.cpp` (176 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# LogMessageManager_GloblaError.cpp : Log Message Manager Class Code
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

from UserDefinedAssert import *  # noqa: F403 (it is fine)
from CLogMessageManager import *  # noqa: F403 (it is fine)


#///////////////////////////////////////
# Constant Variables Definition Table //
#///////////////////////////////////////

CLogMessageManager * CLogMessageManager.m_lpcGlobalErrorMessageManager = None
TCHAR CLogMessageManager.m_atGlobalErrorFilePath[] = LMM_FILEPATH_GLOBAL_ERROR
DWORD CLogMessageManager.m_dwGlobalErrorMaxLineLength = LMM_GLOBAL_LOG_BUFFER_MAX



def SetGlobalErrorFilePath(self, lptFilePath) -> None:
    _tcscpy_s( m_atGlobalErrorFilePath, MAX_PATH_LENGTH, lptFilePath )

    return


def SetGlobalErrorMaxLineLength(self, dwLineLength) -> None:
    m_dwGlobalErrorMaxLineLength = dwLineLength

    return


def CreateGlobalErrorMessageManager(self, lptFileName, wFilter) -> "CLogMessageManager":
    UNREFERENCED_PARAMETER( wFilter )

    #/////////////////////////////////////
    # Create Global Log Message Manager //
    #/////////////////////////////////////

    if m_lpcGlobalErrorMessageManager == None:
        m_lpcGlobalErrorMessageManager = CLogMessageManager
        Assert( m_lpcGlobalErrorMessageManager != None )

        if m_lpcGlobalErrorMessageManager.Create( lptFileName ) == False:
            DestroyGlobalErrorMessageManager()

            return None

    return m_lpcGlobalErrorMessageManager


def DestroyGlobalErrorMessageManager(self) -> None:
    if m_lpcGlobalLogMessageManager != None:
        del m_lpcGlobalErrorMessageManager
        m_lpcGlobalErrorMessageManager = None

    return


def GlobalError(self, lptLogMessage) -> None:
    if m_bStopAllLogMessage == True:
        return

    nTraceCount = 0
    nTracePageCount = 0
    atLogCountMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]
    sLocalTime: "SYSTEMTIME" = None


    if nTraceCount >= m_dwGlobalErrorMaxLineLength:
        DestroyGlobalErrorMessageManager()

    if m_lpcGlobalErrorMessageManager == None:
        nTracePageCount += 1
        nTraceCount = 0

        CreateGlobalErrorMessageManager( m_atGlobalErrorFilePath )

        _stprintf_s( atLogCountMessage, MESSAGESIZE_MAX, _T( " (Page Number %d)\r\n\r\n" ), nTracePageCount )
        m_lpcGlobalErrorMessageManager.SetLastLogMessage( atLogCountMessage )

    nTraceCount += 1
    if lptLogMessage != None:
        GetLocalTime( sLocalTime )
        MakeTimeStamp( atLogCountMessage, sLocalTime )

        m_lpcGlobalErrorMessageManager.SetLastLogMessage( atLogCountMessage )
        m_lpcGlobalErrorMessageManager.SetLastLogMessage( lptLogMessage )
        m_lpcGlobalErrorMessageManager.SetLastLogMessage( LINE_FEED_FORMAT )

    return


def GlobalError(self, lptLogMessage) -> None:
    if m_bStopAllLogMessage == True:
        return

    nTraceCount = 0
    nTracePageCount = 0
    atLogCountMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]
    sLocalTime: "SYSTEMTIME" = None


    if nTraceCount >= m_dwGlobalErrorMaxLineLength:
        DestroyGlobalErrorMessageManager()

    if m_lpcGlobalErrorMessageManager == None:
        nTracePageCount += 1
        nTraceCount = 0

        CreateGlobalErrorMessageManager( m_atGlobalErrorFilePath )

        _stprintf_s( atLogCountMessage, MESSAGESIZE_MAX, _T( " (Page Number %d)\r\n\r\n" ), nTracePageCount )
        m_lpcGlobalErrorMessageManager.SetLastLogMessage( atLogCountMessage )

    nTraceCount += 1
    if lptLogMessage != None:
        GetLocalTime( sLocalTime )
        MakeTimeStamp( atLogCountMessage, sLocalTime )

        m_lpcGlobalErrorMessageManager.SetLastLogMessage( atLogCountMessage )
        m_lpcGlobalErrorMessageManager.SetLastLogMessage( lptLogMessage )
        m_lpcGlobalErrorMessageManager.SetLastLogMessage( LINE_FEED_FORMAT )

    return


#////////////////////////////////////////////////////////////////////////////
#
# End of File : LogMessageManager_GlobalError.cpp
#
#////////////////////////////////////////////////////////////////////////////
