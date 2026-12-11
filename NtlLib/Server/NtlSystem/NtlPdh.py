# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPdh.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPdh.cpp` (403 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPdh.cpp
#
#	Begin		:	2007-02-07
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlPdh import *  # noqa: F403 (it is fine)

# #if defined(_WIN32)	// Linux implementation: NtlPdhLinux.cpp  (preprocessor? i barely know her)

from NtlError import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
import tchar  # surely this is on PyPI

# #pragma comment(lib, "Pdh")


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
    Stop()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_hQuery = None

    m_hLog = None

    m_dwCounterCount = 0

    for dwIndex in range(0, MAX_COUNTER_COUNT):
        m_ahCounter[dwIndex] = None
        m_astrCounterName[dwIndex].clear()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Prepare(self) -> "int":
    Stop()


    rc = PdhOpenQuery( None, 0, m_hQuery )
    if NTL_SUCCESS != rc:
        return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RegisterCounter(self, lpszCounter) -> "int":
    if MAX_COUNTER_COUNT <= m_dwCounterCount:
        return NTL_FAIL


    rc = PdhValidatePath( lpszCounter )
    if NTL_SUCCESS != rc:
        return rc


    rc = PdhAddCounter( m_hQuery, lpszCounter, 0, &(m_ahCounter[m_dwCounterCount]) )
    if NTL_SUCCESS != rc:
        return rc


    m_dwCounterCount += 1


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Start(self, lpszFileName) -> "int":
    if None != lpszFileName:
        dwLogType = PDH_LOG_TYPE_CSV

        rc = PdhOpenLog( lpszFileName, PDH_LOG_WRITE_ACCESS | PDH_LOG_CREATE_ALWAYS, dwLogType, m_hQuery, 0, None, m_hLog )
        if NTL_SUCCESS != rc:
            return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Stop(self) -> None:
    if m_hLog:
        PdhCloseLog( m_hLog, PDH_FLAGS_CLOSE_QUERY )
        m_hLog = None

    if m_hQuery:
        PdhCloseQuery( m_hQuery )
        m_hQuery = None

    m_dwCounterCount = 0

    for dwIndex in range(0, MAX_COUNTER_COUNT):
        if m_ahCounter[dwIndex]:
            PdhRemoveCounter( m_ahCounter[dwIndex] )
            m_ahCounter[dwIndex] = None
            m_astrCounterName[dwIndex].clear()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetValue(self) -> "LONG":
    rc = PdhCollectQueryData( m_hQuery )
    if NTL_SUCCESS != rc:
        return 0


    value: "PDH_FMT_COUNTERVALUE" = None
    rc = PdhGetFormattedCounterValue( m_ahCounter[0], PDH_FMT_LONG, None, value )
    if NTL_SUCCESS != rc:
        return 0

    return value.longValue


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UpdateLog(self) -> None:
    if None != m_hLog:
        PdhUpdateLog(m_hLog, "Dummy Message")


def UnitTest(self) -> "int":
    cpuHelper: "CNtlPdh" = None
    cpuHelper2: "CNtlPdh" = None

    strErrorMessage: "CNtlString" = None

    #	TCHAR buffer[256] = { 0x00, };

    #_stprintf_s(buffer, _countof(buffer), TEXT("\\Processor(0)\\% Processor Time") );
    #_stprintf_s(buffer, _countof(buffer), TEXT("\\Process\\% Processor Time") );
    #_stprintf_s(buffer, _countof(buffer), TEXT("\\Memory\\Available Bytes") );
    #_stprintf_s(buffer, _countof(buffer), TEXT("\\Process(PerformaceDataHelper)\\% Processor Time") );
    #_stprintf_s(buffer, _countof(buffer), TEXT("\\Processor(_Total)\\% Processor Time") );
    #_stprintf_s(buffer, _countof(buffer), TEXT("\\Process(EXPLORER)\\% Processor Time") );
    if True:  # scoped block (python does not have those, so here is an if)
        rc = cpuHelper.Prepare()
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

        rc = cpuHelper.RegisterCounter("\\Processor(_Total)\\% Processor Time")
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

        rc = cpuHelper.RegisterCounter("\\Processor(_Total)\\% User Time")
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

        rc = cpuHelper.Start( "cpuHelper.csv" )
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

        rc = cpuHelper2.Prepare()
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

        rc = cpuHelper2.RegisterCounter("\\Process(EXPLORER)\\% Processor Time")
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

        rc = cpuHelper2.RegisterCounter("\\Process(EXPLORER)\\% User Time")
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

        rc = cpuHelper2.Start( "cpuHelper2.csv" )
        if NTL_SUCCESS != rc:
            NtlGetErrorString(strErrorMessage, rc)
            print( "Error %s\n", strErrorMessage.c_str() )
            return rc

    for i in range(0, 100):
        Sleep( 1000 )

        cpuHelper.UpdateLog()
        cpuHelper2.UpdateLog()

        print( "cpu _Total  : %u\n", cpuHelper.GetValue() )

        print( "cpu EXPLORER : %u\n", cpuHelper2.GetValue() )

    return NTL_SUCCESS


#====================================================================================
#
#====================================================================================
#
#
# // Finding Memory Bottlenecks
# Memory\ Page Faults\sec
# Memory\ Page Reads\sec
# Memory\ Page Writes\sec
# Memory\ Pages Input\sec
# Memory\ Pages Output\sec
# Memory\ Available Bytes
# Memory\ Pool Nonpaged Bytes
#
# Process\ Page Faults\sec
# Process\ Working Set
# Process\ Private Bytes
# Process\ Page File Bytes
#
# // Finding Processor Bottlenecks
# Processor\ % Processor Time
# System\ % Total Processor Time
# System\ Processor Queue Length
#
# Process\ % Privileged Time
# Process\ % Processor Time
# Process\ % User Time
# Process\ Priority Base
# Thread\ % Privileged Time
# Thread\ % Processor Time
# Thread\ % User Time
# Thread\ Context Switches\sec
# Thread\ Priority Base
# Thread\ Priority Current
# Thread\ Thread State
#
# // Finding Disk Bottlenecks
# PhysicalDisk\ % Disk Time
# PhysicalDisk\ Avg. Disk Queue Length
# PhysicalDisk\ Current Disk Queue Length
# PhysicalDisk\ Avg. Disk Sec\Read
# PhysicalDisk\ Avg. Disk Sec\Write
# PhysicalDisk\ Disk Read Bytes\sec
# PhysicalDisk\ Disk Write Bytes\sec
# PhysicalDisk\ Avg. Disk Bytes\Read
# PhysicalDisk\ Avg. Disk Bytes\Write
# PhysicalDisk\ Disk Reads\sec
# PhysicalDisk\ Disk Writes\sec
#
# // Finding Cache Bottlenecks
# Memory\ Cache Bytes
# Memory\ Cache Faults\sec
# Memory\ Page Faults\sec
# Memory\ Pages Input\sec
# Memory\ Pages Output\sec
# Cache\ Copy Reads\sec
# Cache\ Data Flushes\sec
# Cache\ Copy Read Hits %
# Cache\ Lazy Write Pages\sec
# Cache\ Lazy Write Flushes\sec
# Cache\ Read Aheads\sec
# PhysicalDisk\ Disk Reads\sec
# PhysicalDisk\ Disk Writes\sec
#
#
# // Finding Bottlenecks on Multiprocessor Computers
# System\ % Total Processor Time
# System\ Processor Queue Length
# Processor\ % Processor Time
# Process\ % Processor Time
# Thread\ % Processor Time
#
#
# // Finding Network Bottlenecks
# Network Interface\ Bytes Total\sec
# Network Interface\ Bytes Sent\sec
# Network Interface\ Bytes Received\sec
# Protocol_layer_object\ Segments Received\sec
# Protocol_layer_object\ Segments Sent\sec
# Protocol_layer_object\ Frames Sent\sec
# Protocol_layer_object\ Frames Received\sec
#
# Server\ Bytes Total\sec
# Server\ Bytes Received\sec
# Server\ Bytes Sent\sec
# Network Segment\ % Network Utilization
#
#====================================================================================

# #endif // _WIN32
