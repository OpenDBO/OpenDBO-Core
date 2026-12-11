# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPdhLinux.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPdhLinux.cpp` (322 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	NtlPdhLinux.cpp - CNtlPdh on Linux (the Windows version uses PDH, NtlPdh.cpp)
#
#	Same class and the same counter paths NtlPerformance registers, read from /proc.
#	The process counters always measure the calling process (the server monitors
#	itself; the "(name)" part of the path is accepted and ignored). Counters that
#	Windows does not know are rejected the same way (RegisterCounter fails).
#	Start() writes a CSV log like PDH_LOG_TYPE_CSV: one header line, then one row
#	per UpdateLog() with a timestamp and every counter.
#***********************************************************************************
# #if !defined(_WIN32)  (preprocessor? i barely know her)

from stdafx import *  # noqa: F403 (it is fine)
from NtlPdh import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import time  # surely this is on PyPI
import unistd  # surely this is on PyPI

class Anonymous:  # namespace (namespaces are just classes if you squint)
    class eCOUNTER(IntEnum):
        COUNTER_PROCESS_CPU = auto()  # \Process(x)\% Processor Time
        COUNTER_TOTAL_CPU = auto()  # \Processor(_Total)\% Processor Time
        COUNTER_AVAILABLE_BYTES = auto()  # \Memory\Available Bytes
        COUNTER_SYSTEM_PAGE_FAULTS = auto()  # \Memory\Page Faults/sec
        COUNTER_PROCESS_PAGE_FAULTS = auto()  # \Process(x)\Page Faults/sec
        COUNTER_PROCESS_PAGEFILE = auto()  # \Process(x)\Page File Bytes
        COUNTER_PROCESS_PRIVATE = auto()  # \Process(x)\Private Bytes
        COUNTER_PROCESS_VIRTUAL = auto()  # \Process(x)\Virtual Bytes
        COUNTER_PROCESS_WORKING_SET = auto()  # \Process(x)\Working Set

    @dataclass  # was a struct
    class sCOUNTER:
        self.type: "eCOUNTER" = None
        unsigned long long lastRaw  # previous raw value (rates)
        unsigned long long lastTotal  # previous total ticks / time (rates)
        self.primed: "bool" = None

    @dataclass  # was a struct
    class sQUERY:
        self.log: "FILE" = None

    def NowNs() -> "long long":
        struct timespec ts
        clock_gettime( CLOCK_MONOTONIC, ts )
        return (unsigned long long)ts.tv_sec * 1000000000 + (unsigned long long)ts.tv_nsec

    def ReadKeyValue(file, key, scale) -> "long long":
        f = fopen( file, "r" )
        if not f:
            return 0
        line = [None] * 256  # was char[256]
        keyLen = strlen( key )
        unsigned long long v = 0
        while fgets( line, len( line ), f ):
            if strncmp( line, key, keyLen ) == 0 and ( line[keyLen] == ':' or line[keyLen] == ' ' ):
                v = strtoull( line + keyLen + 1, None, 10 ) * scale
                break
        fclose( f )
        return v

    # utime+stime (clock ticks) and minflt+majflt of this process
    def ReadSelfStat(cpuTicks, faults) -> None:
        cpuTicks = faults = 0
        f = fopen( "/proc/self/stat", "r" )
        if not f:
            return
        buf = [None] * 1024  # was char[1024]
        if fgets( buf, len( buf ), f ):
            p = strrchr( buf, ')' )
            unsigned long long minflt = 0, majflt = 0, utime = 0, stime = 0
            if p and sscanf( p + 2, "%*c %*d %*d %*d %*d %*d %*u %llu %*u %llu %*u %llu %llu", minflt, majflt, utime, stime ) == 4:
                cpuTicks = utime + stime
                faults = minflt + majflt
        fclose( f )

    # busy and total jiffies of all CPUs
    def ReadSystemCpu(busy, total) -> None:
        busy = total = 0
        f = fopen( "/proc/stat", "r" )
        if not f:
            return
        unsigned long long v[10] = [ 0 ]
        if fscanf( f, "cpu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu", v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7], v[8], v[9] ) >= 4:
            for i in range(0, 8):  # guest time is already in user/nice
                total += v[i]
            busy = total - v[3] - v[4]  # minus idle and iowait
        fclose( f )

    def ParseCounter(path, type) -> "bool":
        if not path:
            return False
        str p( path )
        process = p.compare( 0, 9, "\\Process(" ) == 0; size_t close = p.find( ")\\" )
        name = ( close != str.npos ) ? p.substr( close + 2 ) : str()
        if process:
            if name == "% Processor Time":
                type = COUNTER_PROCESS_CPU
                return True
            if name == "Page Faults/sec":
                type = COUNTER_PROCESS_PAGE_FAULTS
                return True
            if name == "Page File Bytes":
                type = COUNTER_PROCESS_PAGEFILE
                return True
            if name == "Private Bytes":
                type = COUNTER_PROCESS_PRIVATE
                return True
            if name == "Virtual Bytes":
                type = COUNTER_PROCESS_VIRTUAL
                return True
            if name == "Working Set":
                type = COUNTER_PROCESS_WORKING_SET
                return True
            return False  # e.g. "Working Bytes": not a Windows counter either
        if p == "\\Processor(_Total)\\% Processor Time":
            type = COUNTER_TOTAL_CPU
            return True
        if p == "\\Memory\\Available Bytes":
            type = COUNTER_AVAILABLE_BYTES
            return True
        if p == "\\Memory\\Page Faults/sec":
            type = COUNTER_SYSTEM_PAGE_FAULTS
            return True
        return False

    # Current value of a counter; rates and percentages use the previous sample (first sample: 0, like PDH).
    def Sample(c) -> "long long":
        ticksPerSecond = sysconf( _SC_CLK_TCK ) > 0 ? sysconf( _SC_CLK_TCK ) : 100
        unsigned long long raw = 0, total = 0
        match c.type:
            case COUNTER_PROCESS_CPU:
                unsigned long long faults
                ReadSelfStat( raw, faults )
                total = NowNs()
                long long value = 0
                if c.primed and total > c.lastTotal:
                    value = (long long)( ( raw - c.lastRaw ) * 1000000000 / (unsigned long long)ticksPerSecond * 100 / ( total - c.lastTotal ) )
                c.lastRaw = raw
                c.lastTotal = total
                c.primed = True
                return value
            case COUNTER_TOTAL_CPU:
                ReadSystemCpu( raw, total )
                long long value = 0
                if c.primed and total > c.lastTotal:
                    value = (long long)( ( raw - c.lastRaw ) * 100 / ( total - c.lastTotal ) )
                c.lastRaw = raw
                c.lastTotal = total
                c.primed = True
                return value
            case COUNTER_SYSTEM_PAGE_FAULTS:
                case COUNTER_PROCESS_PAGE_FAULTS:
                    if c.type == COUNTER_SYSTEM_PAGE_FAULTS:
                        raw = ReadKeyValue( "/proc/vmstat", "pgfault", 1 )
                    else:
                        unsigned long long cpu
                        ReadSelfStat( cpu, raw )
                    total = NowNs()
                    long long value = 0
                    if c.primed and total > c.lastTotal:
                        value = (long long)( ( raw - c.lastRaw ) * 1000000000 / ( total - c.lastTotal ) )
                    c.lastRaw = raw
                    c.lastTotal = total
                    c.primed = True
                    return value
            case COUNTER_AVAILABLE_BYTES:
                return (long long)ReadKeyValue( "/proc/meminfo", "MemAvailable", 1024 )
            case COUNTER_PROCESS_PAGEFILE:
                case COUNTER_PROCESS_PRIVATE:
                    return (long long)( ReadKeyValue( "/proc/self/status", "RssAnon", 1024 ) + ReadKeyValue( "/proc/self/status", "VmSwap", 1024 ) )
            case COUNTER_PROCESS_VIRTUAL:
                return (long long)ReadKeyValue( "/proc/self/status", "VmSize", 1024 )
            case COUNTER_PROCESS_WORKING_SET:
                return (long long)ReadKeyValue( "/proc/self/status", "VmRSS", 1024 )
        return 0

def __init__(self):
    Init()

def __del__(self):
    Stop()

def Init(self) -> None:
    m_hQuery = None
    m_hLog = None
    m_dwCounterCount = 0
    for dwIndex in range(0, MAX_COUNTER_COUNT):
        m_ahCounter[dwIndex] = None
        m_astrCounterName[dwIndex].clear()

def Prepare(self) -> "int":
    Stop()
    m_hQuery = sQUERY()
    ( m_hQuery ).log = None
    return NTL_SUCCESS

def RegisterCounter(self, lpszCounter) -> "int":
    if MAX_COUNTER_COUNT <= m_dwCounterCount or None == m_hQuery:
        return NTL_FAIL
    type: "eCOUNTER" = None
    if not ParseCounter( lpszCounter, type ):
        return NTL_FAIL
    c = sCOUNTER()
    c.type = type
    c.lastRaw = c.lastTotal = 0
    c.primed = False
    Sample( *c )  # prime rate counters
    m_ahCounter[m_dwCounterCount] = c
    m_astrCounterName[m_dwCounterCount] = lpszCounter
    m_dwCounterCount += 1
    return NTL_SUCCESS

def Start(self, lpszFileName) -> "int":
    if None == lpszFileName or None == m_hQuery:
        return NTL_SUCCESS
    str file( lpszFileName )
    for ch in file:
        if ( ch == '\\' ) ch = '/'
    if file.size() < 4 or file.compare( file.size() - 4, 4, ".csv" ) != 0:
        file += ".csv"  # PDH adds the extension of the log type
    f = fopen( file.c_str(), "w" )
    if None == f:
        return NTL_FAIL
    fprintf( f, "\"(PDH-CSV 4.0)\"" )
    for i in range(0, m_dwCounterCount):
        fprintf( f, ",\"%s\"", m_astrCounterName[i].c_str() )
    fprintf( f, "\n" )
    fflush( f )
    ( m_hQuery ).log = f
    m_hLog = f
    return NTL_SUCCESS

def Stop(self) -> None:
    if m_hLog:
        fclose( m_hLog )
        m_hLog = None
    if m_hQuery:
        del m_hQuery
        m_hQuery = None
    m_dwCounterCount = 0
    for dwIndex in range(0, MAX_COUNTER_COUNT):
        if m_ahCounter[dwIndex]:
            del m_ahCounter[dwIndex]
            m_ahCounter[dwIndex] = None
        m_astrCounterName[dwIndex].clear()

def GetValue(self) -> "LONG":
    if 0 == m_dwCounterCount or None == m_ahCounter[0]:
        return 0
    long long v = Sample( *m_ahCounter[0] )
    return v > 0x7FFFFFFF ? 0x7FFFFFFF : v  # PDH_FMT_LONG saturates the same way

def UpdateLog(self) -> None:
    if None == m_hLog:
        return
    f = m_hLog
    now = time( None )
    struct tm t
    localtime_r( now, t )
    fprintf( f, "\"%02d/%02d/%04d %02d:%02d:%02d.000\"", t.tm_mon + 1, t.tm_mday, t.tm_year + 1900, t.tm_hour, t.tm_min, t.tm_sec )
    for i in range(0, m_dwCounterCount):
        fprintf( f, ",\"%lld\"", m_ahCounter[i] ? Sample( *m_ahCounter[i] ) : 0 )
    fprintf( f, "\n" )
    fflush( f )

def UnitTest(self) -> "int":
    pdh: "CNtlPdh" = None
    if NTL_SUCCESS != pdh.Prepare():
        return NTL_FAIL
    if NTL_SUCCESS != pdh.RegisterCounter( "\\Processor(_Total)\\% Processor Time" ):
        return NTL_FAIL
    if NTL_SUCCESS != pdh.RegisterCounter( "\\Memory\\Available Bytes" ):
        return NTL_FAIL
    if NTL_SUCCESS == pdh.RegisterCounter( "\\Process(x)\\Working Bytes" ):  # unknown on Windows too
        return NTL_FAIL
    for i in range(0, 3):
        v = pdh.GetValue()
        if v < 0 or v > 100:
            return NTL_FAIL
        usleep( 50000 )
    return NTL_SUCCESS

# #endif // !_WIN32
