# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlLog.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlLog.cpp` (302 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlLog.cpp
#
#	Begin		:	2006-01-05
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
import tchar  # surely this is on PyPI


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
LPCTSTR s_log_channel_string[ LOG_LAST ] =
    TEXT( "GENERAL" ),
    TEXT( "SYSTEM" ),
    TEXT( "WARNING" ),
    TEXT( "ASSERT" ),
    TEXT( "NETWORK" ),
    TEXT( "TRAFFIC" ),
    TEXT( "LOG_USER" ),
    TEXT( "LOG_QUEST" ),
    TEXT("LOG_SCRIPT"),
    TEXT("LOG_BOTAI"),
    TEXT("LOG_HACK"),
    TEXT("LOG_RANKBATTLE"),
#-----------------------------------------------------------------------------------
s_log_stream = stderr
#-----------------------------------------------------------------------------------
BUFSIZE_LOG = 1024
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLogChannelString(byLogChannel) -> "LPCTSTR":
    if byLogChannel >= LOG_LAST:
        return "NOT DEFINED TYPE"

    return s_log_channel_string[ byLogChannel ]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetDefaultLogSource(self, dwDefaultLogSource) -> None:
    m_dwDefaultLogSource = dwDefaultLogSource


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AttachLogStream(self, fp) -> "int":
    s_log_stream = fp

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def DetachLogStream(self) -> None:
    s_log_stream = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RegisterSource(self, dwSource, lpszSourceName) -> "int":
    UNREFERENCED_PARAMETER( dwSource )
    UNREFERENCED_PARAMETER( lpszSourceName )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RegisterChannel(self, dwSource, byChannel, lpszChannelName, lpszFileNamePrefix, lpszFileNameSuffix) -> "int":
    UNREFERENCED_PARAMETER( dwSource )
    UNREFERENCED_PARAMETER( byChannel )
    UNREFERENCED_PARAMETER( lpszChannelName )
    UNREFERENCED_PARAMETER( lpszFileNamePrefix )
    UNREFERENCED_PARAMETER( lpszFileNameSuffix )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RegisterBaseChannel(self, dwSource, lpszSourceName) -> "int":
    RegisterChannel( dwSource, LOG_GENERAL, "LOG_GENERAL", lpszSourceName, "GENERAL" )
    RegisterChannel( dwSource, LOG_SYSTEM, "LOG_SYSTEM", lpszSourceName, "SYSTEM" )
    RegisterChannel( dwSource, LOG_WARNING, "LOG_WARNING", lpszSourceName, "WARNING" )
    RegisterChannel( dwSource, LOG_ASSERT, "LOG_ASSERT", lpszSourceName, "ASSERT" )
    RegisterChannel( dwSource, LOG_NETWORK, "LOG_NETWORK", lpszSourceName, "NETWORK" )
    RegisterChannel( dwSource, LOG_TRAFFIC, "LOG_TRAFFIC", lpszSourceName, "TRAFFIC" )
    RegisterChannel( dwSource, LOG_USER, "LOG_USER", lpszSourceName, "USER" )
    RegisterChannel( dwSource, LOG_QUEST, "LOG_QUEST", lpszSourceName, "QUEST")
    RegisterChannel(dwSource, LOG_SCRIPT, "LOG_SCRIPT", lpszSourceName, "SCRIPT")
    RegisterChannel(dwSource, LOG_BOTAI, "LOG_BOTAI", lpszSourceName, "BOTAI")
    RegisterChannel(dwSource, LOG_HACK, "LOG_HACK", lpszSourceName, "HACK")
    RegisterChannel(dwSource, LOG_RANKBATTLE, "LOG_RANKBATTLE", lpszSourceName, "RANKBATTLE")

    NTL_LOG( LOG_TRAFFIC, "SessionType,Address,Port,ConnectTime,TotalSize,BytesRecvSize,BytesRecvSizeMax,BytesSendSize,BytesSendSizeMax," "PacketTotalCount,PacketRecvCount,PacketSendCount,RecvQueueMaxUseSize,SendQueueMaxUseSize,RecvBufferLoopCount,SendBufferLoopCount")

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Log(self, byLogChannel, bDate, lpszFile, nLine, lpszFunc, lpszText, *args) -> None:
    szLogBuffer = [ 0x00, ]
    nBuffSize = len( szLogBuffer )
    nWriteSize = 0

    nWriteSize += _stprintf_s( szLogBuffer, nBuffSize, TEXT("[%s]\t"), GetLogChannelString(byLogChannel) )

    if bDate:
        systemTime: "SYSTEMTIME" = None
        GetLocalTime( systemTime )
        nWriteSize += _stprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT("[%d-%02d-%02d %d:%d:%d:%d]\t"), systemTime.wYear, systemTime.wMonth, systemTime.wDay, systemTime.wHour, systemTime.wMinute, systemTime.wSecond, systemTime.wMilliseconds )


    args: "va_list" = None
    va_start( args, lpszText )
    nWriteSize += _vstprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, lpszText, args )
    va_end( args )


    if lpszFile:
        nWriteSize += _stprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT(" file[%s]\tline[%d]\t"), lpszFile, nLine )


    if lpszFunc:
        nWriteSize += _stprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT(" function[%s]\t"), lpszFunc )

    if byLogChannel == LOG_ASSERT:
        #CNtlMiniDump::Snapshot();
        print( "LOG_ASSERT: %s\n", szLogBuffer)
        #	Sleep(900000);

    if s_log_stream:
        _ftprintf( s_log_stream, "%s\n", szLogBuffer )
        fflush( s_log_stream )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Log(self, lpszText, *args) -> None:
    szLogBuffer = [ 0x00, ]
    nBuffSize = len(szLogBuffer)
    nWriteSize = 0

    nWriteSize += _stprintf_s(szLogBuffer, nBuffSize, TEXT("[%s]\t"), GetLogChannelString(LOG_HACK))

    systemTime: "SYSTEMTIME" = None
    GetLocalTime(systemTime)
    nWriteSize += _stprintf_s(szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT("[%d-%02d-%02d %d:%d:%d:%d]\t"), systemTime.wYear, systemTime.wMonth, systemTime.wDay, systemTime.wHour, systemTime.wMinute, systemTime.wSecond, systemTime.wMilliseconds)


    args: "va_list" = None
    va_start(args, lpszText)
    nWriteSize += _vstprintf_s(szLogBuffer + nWriteSize, nBuffSize - nWriteSize, lpszText, args)
    va_end(args)

    if s_log_stream:
        _ftprintf(s_log_stream, "%s\n", szLogBuffer)
        fflush(s_log_stream)



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnitTest(self) -> "int":
    nTemp = 1
    lpszTemp = "Hello World!!"

    NTL_LOG( LOG_GENERAL, TEXT( "test : [%d] [%s]" ) , nTemp, lpszTemp )
    NTL_LOGD( LOG_SYSTEM, TEXT( "test : [%d] [%s]" ), nTemp, lpszTemp )
    NTL_LOGL( LOG_ASSERT, TEXT( "test : [%d] [%s]" ), nTemp, lpszTemp )
    NTL_LOGDL( LOG_GENERAL, TEXT( "test : [%d] [%s]" ), nTemp, lpszTemp )
    NTL_LOG_ASSERT( TEXT( "test : [%d] [%s]" ), nTemp, lpszTemp )

    return 0

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ResetList(self) -> None:
    .EnterCriticalSection(m_loglock)
    while True:  # was: for(LOGLISTIT iter = m_listLog.begin() ; m_listLog.end() != iter ; iter++)  TODO(snake): figure out what this loop does
        SAFE_DELETE(*iter)
    m_listLog.clear()

    .LeaveCriticalSection(m_loglock)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def IsNew(self, lpszFile, nLine, lpszFunc) -> "bool":
    .EnterCriticalSection(m_loglock)
    while True:  # was: for(LOGLISTIT iter = m_listLog.begin() ; m_listLog.end() != iter ; iter++)  TODO(snake): figure out what this loop does
        psData = *iter
        if None != psData:
            if (0 == strcmp(psData.szFile.c_str(), lpszFile ) ) and (nLine == psData.nLine) and (0 == strcmp(psData.szFuntion.c_str(), lpszFunc ) ):
                .LeaveCriticalSection(m_loglock)
                return False

    psData = sLOG_BRIEF
    if None == psData:
        .LeaveCriticalSection(m_loglock)
        return False

    psData.szFile = lpszFile
    psData.nLine = nLine
    psData.szFuntion = lpszFunc

    m_listLog.push_back(psData)

    .LeaveCriticalSection(m_loglock)
    return True
