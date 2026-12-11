# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CLogMessageManager_Format.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CLogMessageManager_Format.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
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

from UserDefinedAssert import *  # noqa: F403 (it is fine)
from CLogMessageManager import *  # noqa: F403 (it is fine)


#///////////////////////////////////////
# Constant Variables Definition Table //
#///////////////////////////////////////

TCHAR CLogMessageManager.TAB_FORMAT[] = _T( "\t" )
TCHAR CLogMessageManager.LINE_FEED_FORMAT[] = _T( "\r\n" )
TCHAR CLogMessageManager.DATE_STAMP_FORMAT[] = _T( "[%04d.%02d.%02d] " )
TCHAR CLogMessageManager.TIME_STAMP_FORMAT[] = _T( "[%.02d:%.02d:%.02d.%.03d] " )


def MakeDateStamp(self, lptString, lpsTime) -> None:
    Assert( lptString != None )

    _stprintf( lptString, DATE_STAMP_FORMAT, lpsTime.wYear, lpsTime.wMonth, lpsTime.wDay )

    return


def MakeTimeStamp(self, lptString, lpsTime) -> None:
    Assert( lptString != None )

    _stprintf( lptString, TIME_STAMP_FORMAT, lpsTime.wHour, lpsTime.wMinute, lpsTime.wSecond, lpsTime.wMilliseconds )

    return


def AppendDateStamp(self, lptString, lpsTime) -> None:
    Assert( lptString != None )

    atLogMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]

    MakeDateStamp( atLogMessage, lpsTime )

    _stprintf( lptString, _T( "%s%s" ), lptString, atLogMessage )

    return


def AppendTimeStamp(self, lptString, lpsTime) -> None:
    Assert( lptString != None )

    atLogMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]

    MakeTimeStamp( atLogMessage, lpsTime )

    _stprintf( lptString, _T( "%s%s" ), lptString, atLogMessage )

    return


def SetLastLogMessageWithTime(self, lptLogMessage, wFilter, bWriteToFile) -> "bool":
    sLocalTime: "SYSTEMTIME" = None
    atLogMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]
    bResult: "bool" = None

    GetLocalTime( sLocalTime )
    MakeTimeStamp( atLogMessage, sLocalTime )

    SetLastLogMessage( atLogMessage, wFilter, bWriteToFile )

    bResult = SetLastLogMessageWithLine( lptLogMessage, 1, wFilter, bWriteToFile )

    return bResult


def SetLastLogMessageWithTab(self, lptLogMessage, nTabLevel, wFilter, bWriteToFile) -> "bool":
    bResult: "bool" = None

    for nTabIndex in range(0, nTabLevel):
        SetLastLogMessage( TAB_FORMAT, wFilter, bWriteToFile )

    bResult = SetLastLogMessageWithLine( lptLogMessage, 1, wFilter, bWriteToFile )

    return bResult


def SetLastLogMessageWithLine(self, lptLogMessage, nLineLevel, wFilter, bWriteToFile) -> "bool":
    bResult: "bool" = None

    bResult = SetLastLogMessage( lptLogMessage, wFilter, bWriteToFile )
    for nLineIndex in range(0, nLineLevel):
        SetLastLogMessage( LINE_FEED_FORMAT, wFilter, bWriteToFile )

    return bResult


def SetTab(self, lptTab) -> None:
    if _tcslen( lptTab ) >= FORMAT_SIZE_MAX:
        return

    _tcscpy_s( TAB_FORMAT, FORMAT_SIZE_MAX, lptTab )

    return


#////////////////////////////////////////////////////////////////////////////
#
# End of File : LogMessageManager_Format.cpp
#
#////////////////////////////////////////////////////////////////////////////
