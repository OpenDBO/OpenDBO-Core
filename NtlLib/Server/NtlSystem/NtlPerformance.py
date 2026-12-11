# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPerformance.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPerformance.cpp` (297 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPerformance.cpp
#
#	Begin		:	2007-02-08
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlPerformance import *  # noqa: F403 (it is fine)

from NtlError import *  # noqa: F403 (it is fine)

import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI
import psapi  # surely this is on PyPI

# #pragma comment(lib, "Psapi")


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
    m_hProcess = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, hProcess=None */) -> "int":
    szLogFilePath = [ 0x00, ]
    szLogFileNameFormat = [ 0x00, ]

    szProcessFullName = "<unknown>"
    lpszProcessName = None

    m_hProcess = hProcess

    if None == m_hProcess:
        m_hProcess = GetCurrentProcess()
        if None == m_hProcess:
            return GetLastError()


    .GetSystemInfo( m_systemInfo )

    GlobalMemoryStatusEx( m_memoryStatus )

    # Initializes 'szLogFileNameFormat'.
    if True:  # scoped block (python does not have those, so here is an if)
        localTime: "SYSTEMTIME" = None
        GetLocalTime(localTime)

        sprintf_s<len(szLogFileNameFormat)>( szLogFileNameFormat, "%%s\\%04u%02u%02u_%02u%02u%02u_%%s.csv", localTime.wYear, localTime.wMonth, localTime.wDay, localTime.wHour, localTime.wMinute, localTime.wSecond)

    # Initializes 'szProcessFullName' and 'lpszProcessName'.
    if True:  # scoped block (python does not have those, so here is an if)
        hMod = None
        cbNeeded = 0

        rc = EnumProcessModules( m_hProcess, hMod, len(hMod), cbNeeded )
        if ERROR_SUCCESS == rc:
            return 0


        dwSize = GetModuleBaseName( m_hProcess, hMod, szProcessFullName, MAX_PATH )
        if 0 == dwSize:
            return 0


        lpszProcessName = strtok_s( szProcessFullName, ".", lpszProcessName )
        if None == lpszProcessName:
            return 0

    if False == .CreateDirectory("PerformanceLog", None):
        dwLastError = .GetLastError()
        if ERROR_ALREADY_EXISTS != dwLastError:
            strcpy_s<_countof(szLogFilePath)>(szLogFilePath, ".")
        else:
            strcpy_s<_countof(szLogFilePath)>(szLogFilePath, "PerformanceLog")
    else:
        strcpy_s<_countof(szLogFilePath)>(szLogFilePath, "PerformanceLog")

    # Now lets PDH objects begin.

    strLogFileName: "CNtlString" = None

        szPdhPath = [ 0x00, ]
        sprintf_s(szPdhPath, MAX_PATH, "\\Process(%s)\\%% Processor Time", lpszProcessName )

        strLogFileName.Format(szLogFileNameFormat, szLogFilePath, "ProcessUsage")
        m_pdhProcessUsage.Prepare()
        m_pdhProcessUsage.RegisterCounter(szPdhPath)
        m_pdhProcessUsage.Start(strLogFileName.c_str())

        strLogFileName.Format(szLogFileNameFormat, szLogFilePath, "SystemProcessorUsage")
        m_pdhSystemProcessorUsage.Prepare()
        m_pdhSystemProcessorUsage.RegisterCounter( "\\Processor(_Total)\\% Processor Time" )
        m_pdhSystemProcessorUsage.Start(strLogFileName.c_str())

        szPdhPath = [ 0x00, ]

        strLogFileName.Format(szLogFileNameFormat, szLogFilePath, "MemoryUsage")
        m_pdhMemoryUsage.Prepare()

        m_pdhMemoryUsage.RegisterCounter("\\Memory\\Available Bytes")

        sprintf_s(szPdhPath, MAX_PATH, "\\Process(%s)\\Page File Bytes", lpszProcessName)
        m_pdhMemoryUsage.RegisterCounter(szPdhPath)

        m_pdhMemoryUsage.RegisterCounter("\\Memory\\Page Faults/sec")

        sprintf_s(szPdhPath, MAX_PATH, "\\Process(%s)\\Page Faults/sec", lpszProcessName)
        m_pdhMemoryUsage.RegisterCounter(szPdhPath)

        sprintf_s(szPdhPath, MAX_PATH, "\\Process(%s)\\Virtual Bytes", lpszProcessName)
        m_pdhMemoryUsage.RegisterCounter(szPdhPath)

        sprintf_s(szPdhPath, MAX_PATH, "\\Process(%s)\\Private Bytes", lpszProcessName)
        m_pdhMemoryUsage.RegisterCounter(szPdhPath)

        sprintf_s(szPdhPath, MAX_PATH, "\\Process(%s)\\Working Bytes", lpszProcessName)
        m_pdhMemoryUsage.RegisterCounter(szPdhPath)


        m_pdhMemoryUsage.Start(strLogFileName.c_str())


    return ERROR_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_pdhProcessUsage.Stop()

    m_pdhSystemProcessorUsage.Stop()

    m_pdhMemoryUsage.Stop()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetMemoryStatus(self, bRefresh=True */) -> "MEMORYSTATUSEX":
    if bRefresh:
        GlobalMemoryStatusEx( m_memoryStatus )

    return &m_memoryStatus


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UpdateLog(self) -> None:
    m_pdhProcessUsage.UpdateLog()

    m_pdhSystemProcessorUsage.UpdateLog()

    m_pdhMemoryUsage.UpdateLog()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetProcessMemoryUsage(self) -> "size_t":
    if None == m_hProcess:
        return 0


    pmc: "PROCESS_MEMORY_COUNTERS" = None
    if 0 == GetProcessMemoryInfo( m_hProcess, pmc, len(pmc)):
        return 0


    return pmc.WorkingSetSize


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetProcessProcessorLoad(self) -> "DWORD":
    if None == m_hProcess:
        return 0


    return m_pdhProcessUsage.GetValue()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetSystemProcessorLoad(self) -> "DWORD":
    if None == m_hProcess:
        return 0


    return m_pdhSystemProcessorUsage.GetValue()
