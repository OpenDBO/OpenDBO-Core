# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CLogMessageManager.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CLogMessageManager.cpp` (639 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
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
#        Last Update 2006.5.3
#
#/////////////////////////////////////////////////////////////////////////////

#////////////////
# Header Table //
#////////////////

from stdafx import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
from CBaseQueue import *  # noqa: F403 (it is fine)

from CLogMessageManager import *  # noqa: F403 (it is fine)


#///////////////////////////////////////
# Constant Variables Definition Table //
#///////////////////////////////////////

const TCHAR CLogMessageManager.FILEPATH_DEFAULT[] = LMM_FILEPATH_DEFAULT

const WORD CLogMessageManager.PRIORITY_CRITICAL = LMM_PRIORITY_CRITICAL
const WORD CLogMessageManager.PRIORITY_ERROR = LMM_PRIORITY_ERROR
const WORD CLogMessageManager.PRIORITY_WARNING = LMM_PRIORITY_WARNING
const WORD CLogMessageManager.PRIORITY_IMPORTANT = LMM_PRIORITY_IMPORTANT
const WORD CLogMessageManager.PRIORITY_COMMON = LMM_PRIORITY_COMMON
const WORD CLogMessageManager.PRIORITY_DEFAULT = LMM_PRIORITY_DEFAULT

const WORD CLogMessageManager.FILTER_MAX = LMM_FILTER_MAX
const WORD CLogMessageManager.FILTER_MIN = LMM_FILTER_MIN
const WORD CLogMessageManager.FILTER_DEFAULT = LMM_FILTER_DEFAULT

const DWORD CLogMessageManager.QUEUESIZE_INITIAL = LMM_QUEUESIZE_INITIAL

const WORD CLogMessageManager.STATE_INVALID = LMM_STATE_INVALID
const WORD CLogMessageManager.STATE_BUSY = LMM_STATE_BUSY
const WORD CLogMessageManager.STATE_IDLE = LMM_STATE_IDLE

bool CLogMessageManager.m_bStopAllLogMessage = False


#//////////////////////////////////////
# CLogMessageManager() : Constructor //
#//////////////////////////////////////

def __init__(self):
    Initialize()

    return


#//////////////////////////////////////
# ~CLogMessageManager() : Destructor //
#//////////////////////////////////////

def __del__(self):
    Destroy()

    return


#/////////////////////////////////////////
# Initialize() : Clear Member Variables //
#/////////////////////////////////////////

def Initialize(self) -> None:
    m_bIsValid = False
    m_nState = STATE_INVALID

    _tcscpy_s( m_atFilePath, MAX_PATH_LENGTH, FILEPATH_DEFAULT )

    m_wFilter = LMM_FILTER_DEFAULT

    m_hLogFile = None
    m_pcLogMessageQueue = None

    m_bUseMessageQueue = False

    ZeroMemory( m_atLastLogMessage, MESSAGESIZE_MAX * len( TCHAR ) )

    return


#/////////////////////////////////////////////////////////
# Create() : Create Log Message Queue and Open Log File //
#/////////////////////////////////////////////////////////

def Create(self, lptLogFileName, wFilter, bUseMessageQueue) -> "bool":
    # Set Filter

    m_wFilter = wFilter

    m_bUseMessageQueue = bUseMessageQueue

    # Allocate Log Message Queue

    if m_bUseMessageQueue == True:
        m_pcLogMessageQueue = CBaseQueue
        if m_pcLogMessageQueue == None:
            return False

        # Create Log Message Queue

        if m_pcLogMessageQueue.Create( QUEUESIZE_INITIAL, CBaseQueue.MODE_RESIZE ) == False:
            return False

    # Set Log File Name

    if lptLogFileName == None:
        _tcscpy_s( m_atFilePath, MAX_PATH_LENGTH, FILEPATH_DEFAULT )
    else:
        _tcscpy_s( m_atFilePath, MAX_PATH_LENGTH, lptLogFileName )

    # Create Log File

    m_hLogFile = CreateFileSafe( m_atFilePath, False )

    if m_hLogFile == INVALID_HANDLE_VALUE:
        return False

    # Set Unicode Marker
    # #ifdef _UNICODE  (preprocessor? i barely know her)
    wMarker = 0xFEFF
    nMarkerSize: "long" = None

    WriteFile( m_hLogFile, wMarker, 2, nMarkerSize, None )
    # #endif

    # Set State

    m_bIsValid = True
    m_nState = STATE_IDLE

    atLogMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]
    sLocalTime: "SYSTEMTIME" = None

    GetLocalTime( sLocalTime )
    MakeDateStamp( atLogMessage, sLocalTime )
    AppendTimeStamp( atLogMessage, sLocalTime )

    _stprintf_s( atLogMessage, MESSAGESIZE_MAX, _T( "%sLog Created\r\n" ), atLogMessage )
    SendLogMessage( atLogMessage )

    return True


#////////////////////////////////////////////////////////////
# Destroy() : Destroy Log Message Queue and Close Log File //
#////////////////////////////////////////////////////////////

def Destroy(self) -> "bool":
    atLogMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]
    sLocalTime: "SYSTEMTIME" = None

    GetLocalTime( sLocalTime )
    MakeDateStamp( atLogMessage, sLocalTime )
    AppendTimeStamp( atLogMessage, sLocalTime )

    _stprintf_s( atLogMessage, MESSAGESIZE_MAX, _T( "\r\n%sLog Destroyed" ), atLogMessage )
    SendLogMessage( atLogMessage )

    # Reset State

    m_bIsValid = False
    m_nState = STATE_INVALID


    # Close Log File

    if m_hLogFile != INVALID_HANDLE_VALUE:
        # Write Queue Data

        Refresh()

        # Close File

        CloseHandle( m_hLogFile )

        m_hLogFile = INVALID_HANDLE_VALUE

    # Destroy Log Message Queue

    if m_pcLogMessageQueue != None:
        del m_pcLogMessageQueue
        m_pcLogMessageQueue = None

    return True


#/////////////////////////////////////
# SetFilter() : Set Filtering Level //
#/////////////////////////////////////

def SetFilter(self, wNewFilter) -> "WORD":
    wOldFilter = m_wFilter


    m_wFilter = wNewFilter

    return wOldFilter


#/////////////////////////////////////////////////////////////////////////////////////
# SetLastLogMessage() : Write Last Log Message to File or Push to Log Message Queue //
#/////////////////////////////////////////////////////////////////////////////////////

def SetLastLogMessage(self, lptLogMessage, wFilter, bWriteToFile) -> "bool":
    if self == None:
        return False

    sQueueInfo: "QUEUEINFO" = None
    dwWriteSize: "DWORD" = None


    # If Message Prioity is lower than Filter Level, Do Nothing

    if wFilter < m_wFilter:
        return True

    if m_nState != STATE_IDLE:
        return False

    m_nState = STATE_BUSY

    if _tcslen( lptLogMessage ) >= MESSAGESIZE_MAX:
        lptLogMessage[MESSAGESIZE_MAX - 1] = _T( '\0' )

    # If File Writing Mode

    if bWriteToFile == True:
        # Pop and Write Log Messages in Queue to Log File

        if m_bUseMessageQueue == True:
            while m_pcLogMessageQueue.GetSize() > 0:
                m_pcLogMessageQueue.Pop( sQueueInfo, m_atLastLogMessage )

                WriteFile( m_hLogFile, m_atLastLogMessage, sQueueInfo.wSize, dwWriteSize, None )

            # Write Last Log Message to Log File

            if lptLogMessage != None:
                _tcscpy_s( m_atLastLogMessage, MESSAGESIZE_MAX, lptLogMessage )
                sQueueInfo.wSize = WORD(_tcslen( m_atLastLogMessage ) * len( TCHAR ))

                WriteFile( m_hLogFile, m_atLastLogMessage, sQueueInfo.wSize, dwWriteSize, None )
        else:
            _tcscpy_s( m_atLastLogMessage, MESSAGESIZE_MAX, lptLogMessage )
            sQueueInfo.wSize = WORD(_tcslen( m_atLastLogMessage ) * len( TCHAR ))

            WriteFile( m_hLogFile, m_atLastLogMessage, sQueueInfo.wSize, dwWriteSize, None )

    # If Queue Pushing Mode

    else:
        # Push Last Log Message To Queue

        if lptLogMessage != None:
            if m_bUseMessageQueue == True:
                _tcscpy_s( m_atLastLogMessage, MESSAGESIZE_MAX, lptLogMessage )
                sQueueInfo.wSize = WORD(_tcslen( m_atLastLogMessage ))

                if m_pcLogMessageQueue.Push( sQueueInfo, m_atLastLogMessage ) == False:
                    m_nState = STATE_IDLE

                    return False
            else:
                m_nState = STATE_IDLE

                return False
        else:
            m_nState = STATE_IDLE

            return False

    m_nState = STATE_IDLE

    return True


#/////////////////////////////////////////////////////////////////////////////////////
# SetLastLogMessage() : Write Last Log Message to File or Push to Log Message Queue //
#/////////////////////////////////////////////////////////////////////////////////////

def SetLastLogMessage(self, lptLogMessage, wFilter, bWriteToFile) -> "bool":
    if self == None:
        return False

    sQueueInfo: "QUEUEINFO" = None
    dwWriteSize: "DWORD" = None
    nMessageLength = _tcslen( lptLogMessage )
    ptLogmessage = TCHAR[nMessageLength + 1]
    _tcscpy( ptLogmessage, lptLogMessage )

    # If Message Prioity is lower than Filter Level, Do Nothing

    if wFilter < m_wFilter:
        return True

    if m_nState != STATE_IDLE:
        return False

    m_nState = STATE_BUSY

    if nMessageLength >= MESSAGESIZE_MAX:
        ptLogmessage[MESSAGESIZE_MAX - 1] = _T( '\0' )

    # If File Writing Mode

    if bWriteToFile == True:
        # Pop and Write Log Messages in Queue to Log File

        if m_bUseMessageQueue == True:
            while m_pcLogMessageQueue.GetSize() > 0:
                m_pcLogMessageQueue.Pop( sQueueInfo, m_atLastLogMessage )

                WriteFile( m_hLogFile, m_atLastLogMessage, sQueueInfo.wSize, dwWriteSize, None )

            # Write Last Log Message to Log File

            if lptLogMessage != None:
                _tcscpy_s( m_atLastLogMessage, MESSAGESIZE_MAX, ptLogmessage )
                sQueueInfo.wSize = WORD(_tcslen( m_atLastLogMessage ) * len( TCHAR ))

                WriteFile( m_hLogFile, m_atLastLogMessage, sQueueInfo.wSize, dwWriteSize, None )
        else:
            _tcscpy_s( m_atLastLogMessage, MESSAGESIZE_MAX, ptLogmessage )
            sQueueInfo.wSize = WORD(_tcslen( m_atLastLogMessage ) * len( TCHAR ))

            WriteFile( m_hLogFile, m_atLastLogMessage, sQueueInfo.wSize, dwWriteSize, None )

    # If Queue Pushing Mode

    else:
        # Push Last Log Message To Queue

        if lptLogMessage != None:
            if m_bUseMessageQueue == True:
                _tcscpy_s( m_atLastLogMessage, MESSAGESIZE_MAX, ptLogmessage )
                sQueueInfo.wSize = WORD(_tcslen( m_atLastLogMessage ))

                if m_pcLogMessageQueue.Push( sQueueInfo, m_atLastLogMessage ) == False:
                    del ptLogmessage

                    m_nState = STATE_IDLE

                    return False
            else:
                del ptLogmessage

                m_nState = STATE_IDLE

                return False
        else:
            del ptLogmessage

            m_nState = STATE_IDLE

            return False

    del ptLogmessage

    m_nState = STATE_IDLE

    return True


#//////////////////////////////////////////////
# GetLastLogMessage() : Get Last Log Message //
#//////////////////////////////////////////////

def GetLastLogMessage(self, lptLogMessage) -> "bool":
    if lptLogMessage == None:
        return False

    if m_nState != STATE_IDLE:
        return False

    m_nState = STATE_BUSY

    _tcscpy_s( lptLogMessage, MESSAGESIZE_MAX, m_atLastLogMessage )

    m_nState = STATE_IDLE

    return True


#////////////////////////////////////////////////////////////////////////////////////
# RefreshLogMessageQueue() : Refresh Log Message Queue and Write to File if needed //
#////////////////////////////////////////////////////////////////////////////////////

def Refresh(self, bWriteToFile) -> "UINT":
    if m_nState != STATE_IDLE:
        return 0

    m_nState = STATE_BUSY


    nRefreshCount = 0
    dwWriteSize: "DWORD" = None
    QueueInfo: "QUEUEINFO" = None
    szLogMessage = [None] * MESSAGESIZE_MAX  # was char[MESSAGESIZE_MAX]


    # If File Writing Mode

    if m_bUseMessageQueue == True:
        if bWriteToFile == True:
            while m_pcLogMessageQueue.GetSize() > 0:
                m_pcLogMessageQueue.Pop( QueueInfo, szLogMessage )

                WriteFile( m_hLogFile, szLogMessage, QueueInfo.wSize, dwWriteSize, None )

                nRefreshCount += 1

        # If Queue Pop Mode

        elif m_pcLogMessageQueue.GetSize() > 0:
            nRefreshCount = m_pcLogMessageQueue.GetSize()

            m_pcLogMessageQueue.Refresh()

    m_nState = STATE_IDLE

    return nRefreshCount


#//////////////////////////////////////////////////////////////////
# SendLogMessage() : Send Log Message to Last Log Message Buffer //
#//////////////////////////////////////////////////////////////////

def SendLogMessage(self, lptLogMessage, wFilter) -> "bool":
    if lptLogMessage == None:
        return False
    else:
        return SetLastLogMessage( lptLogMessage, wFilter, True )


#///////////////////////////////////
# CreateFileSafe() : Create File  //
#///////////////////////////////////

def CreateFileSafe(self, lptFileName, bForRead) -> "HANDLE":
    hFile: "HANDLE" = None
    dwAccessMode = ( bForRead == True ) ? GENERIC_READ : GENERIC_WRITE
    dwShareMode = ( bForRead == True ) ? FILE_SHARE_READ : ( FILE_SHARE_READ | FILE_SHARE_WRITE )
    #	DWORD		dwCreateMode	= ( bForRead == true ) ? OPEN_EXISTING : CREATE_ALWAYS;
    bConvertUnicodeToAnsi: "bool" = None
    bUseUnicodeAPI: "bool" = None

    # #ifdef _UNICODE
    szFileNameAnsi = [None] * 512  # was char[512]

    if len( TCHAR ) == len( WCHAR ):
        sOSVersionInfo: "OSVERSIONINFO" = None

        sOSVersionInfo.dwOSVersionInfoSize = len( OSVERSIONINFO )

        GetVersionEx( sOSVersionInfo )

        match sOSVersionInfo.dwPlatformId:
            case VER_PLATFORM_WIN32s:
                case VER_PLATFORM_WIN32_WINDOWS:
                    bConvertUnicodeToAnsi = True
                    bUseUnicodeAPI = False

                    break

            case VER_PLATFORM_WIN32_NT:
                bConvertUnicodeToAnsi = False
                bUseUnicodeAPI = True

                break

            case _:
                return False
    else:
        bConvertUnicodeToAnsi = False
        bUseUnicodeAPI = False
    # #else //_UNICODE
    bConvertUnicodeToAnsi = False
    bUseUnicodeAPI = False
    # #endif //_UNICODE

    # #ifdef _UNICODE
    if bConvertUnicodeToAnsi == True:
        WideCharToMultiByte( CP_ACP, WC_NO_BEST_FIT_CHARS, lptFileName, -1, szFileNameAnsi, 512, None, None )

        hFile = CreateFileA( szFileNameAnsi, dwAccessMode, dwShareMode, None, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, None )
    else:
        hFile = CreateFile( lptFileName, dwAccessMode, dwShareMode, None, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, None )
    # #else

    hFile = CreateFile( lptFileName, dwAccessMode, dwShareMode, None, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, None )

    # #endif //_UNICODE

    return hFile


#////////////////////////////////////////////////////////////////////////////
#
# End of File : LogMessageManager.cpp
#
#////////////////////////////////////////////////////////////////////////////
