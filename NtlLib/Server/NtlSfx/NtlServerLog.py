# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSfx/NtlServerLog.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSfx/NtlServerLog.cpp` (204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlServerLog.cpp
#
#	Begin		:	2007-03-07
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlServerLog import *  # noqa: F403 (it is fine)

import tchar  # surely this is on PyPI


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
SERVER_LOGDATA_RESERVED = 100
#-----------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------
def DEFINE_DYNAMIC_MEMORYPOOL_THREADSAFE(arg0, arg1): ...
#-----------------------------------------------------------------------------------
# #ifdef _WIN64  (preprocessor? i barely know her)
DWORD64 CNtlServerLogData.curSequence = 0
# #else
DWORD CNtlServerLogData.curSequence = 0
# #endif
#-----------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    pLogData = PopLog()
    while pLogData:
        SAFE_DELETE( pLogData )

        pLogData = PopLog()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Log(self, byLogChannel, bDate, lpszFile, nLine, lpszFunc, lpszText, *args) -> None:
    pLogData = CNtlServerLogData
    if None == pLogData:
        # 예외처리
        return


    nBuffSize = pLogData.GetBufSize()
    nWriteSize = 0

    pLogData.dwSource = GetDefaultLogSource()
    pLogData.byChannel = byLogChannel


    if bDate:
        systemTime: "SYSTEMTIME" = None
        GetLocalTime( systemTime )
        nWriteSize += _stprintf_s( pLogData.achLogText + nWriteSize, nBuffSize - nWriteSize, TEXT("%d-%02d-%02d %02d:%02d:%02d,"), systemTime.wYear, systemTime.wMonth, systemTime.wDay, systemTime.wHour, systemTime.wMinute, systemTime.wSecond )


    args: "va_list" = None
    va_start( args, lpszText )
    nWriteSize += _vstprintf_s( pLogData.achLogText + nWriteSize, nBuffSize - nWriteSize, lpszText, args )
    va_end( args )


    if lpszFile:
        nWriteSize += _stprintf_s( pLogData.achLogText + nWriteSize, nBuffSize - nWriteSize, TEXT(" file:%s\t(line:%d)"), lpszFile, nLine )


    if lpszFunc:
        nWriteSize += _stprintf_s( pLogData.achLogText + nWriteSize, nBuffSize - nWriteSize, TEXT(" function[%s]\t"), lpszFunc )


    pLogData.wStrLen = nWriteSize


    if False == PushLog( pLogData ):
        SAFE_DELETE( pLogData )




#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PushLog(self, pLogData) -> "bool":
    m_mutex.Lock()

    pLogData.sequence = ++(pLogData.curSequence)
    m_logQueue.push_back( pLogData )

    m_mutex.Unlock()

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PopLog(self) -> "CNtlServerLogData":
    pLogData = None

    m_mutex.Lock()

    if False == m_logQueue.empty():
        pLogData = m_logQueue.front()
        m_logQueue.pop_front()

    m_mutex.Unlock()


    return pLogData


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PeekLog(self) -> "CNtlServerLogData":
    pLogData = None

    m_mutex.Lock()

    if False == m_logQueue.empty():
        pLogData = m_logQueue.front()

    m_mutex.Unlock()


    return pLogData
