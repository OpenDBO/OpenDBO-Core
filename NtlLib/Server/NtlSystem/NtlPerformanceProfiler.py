# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPerformanceProfiler.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPerformanceProfiler.cpp` (344 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-- include ------------------------------------------------------------------------
from stdafx import *  # noqa: F403 (it is fine)
from NtlPerformanceProfiler import *  # noqa: F403 (it is fine)
import assert  # surely this is on PyPI
import fstream  # surely this is on PyPI
import winbase  # surely this is on PyPI
#-----------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def __init__(self):
    super().__init__()  # was a C++ initializer list: m_mapProfiles()
    def m_dequeFunc() -> ",":
        def m_strFilename(arg0) -> ",":
            def m_uCpuCycle() -> ",":
                def m_mutex() -> ",":
                    CheckCpuCycle()

                    tempSystemTime: "SYSTEMTIME" = None
                    GetLocalTime(tempSystemTime)
                    sprintf_s(m_szFileNameTime, len(m_szFileNameTime) , "%s(%04d-%02d-%02d %02d_%02d_%02d).txt" , m_strFilename.c_str() , tempSystemTime.wYear , tempSystemTime.wMonth , tempSystemTime.wDay , tempSystemTime.wHour , tempSystemTime.wMinute , tempSystemTime.wSecond )

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def __del__(self):
    Save()
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def BeginProfile(self, startCycle) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    func = [ startCycle, 0 ]
    m_dequeFunc.push_front( func )
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def EndProfile(self, pszToken, endCycle, pszFile, nLine) -> None:
    if None == pszToken:
        assert( 0 )
        return

    if None == pszFile:
        assert( 0 )
        return

    if True == m_dequeFunc.empty():
        assert( 0 )
        return

    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    func = m_dequeFunc.front()
    total_cycle = endCycle - func.m_uiStartCycle
    pure_cycle = total_cycle - func.m_uiChildCycle
    m_dequeFunc.pop_front()

    if False == m_dequeFunc.empty():
        parent_func = m_dequeFunc.front()
        parent_func.m_uiChildCycle += total_cycle

    find_iter = m_mapProfiles.find( pszToken )
    if m_mapProfiles.end() == find_iter:
        if False == m_mapProfiles.insert( PROFILES_VALUE( pszToken, PROFILEUNIT( pszFile, nLine, pure_cycle ) ) ).second:
            assert( 0 )
            return
    else:
        profile = find_iter.second

        INVALID_INT32 = (-1)
        INVALID_INT64 = (-1)

        if INVALID_INT32 == profile.m_uiCalledCount + 1:
            profile += 1.m_uiTurnCount_CalledCount
            profile.m_uiCalledCount = 0

        profile += 1.m_uiCalledCount

        if pure_cycle > INVALID_INT64 - profile.m_uiTotalCycle:
            profile += 1.m_uiTurnCount_TotalCycle
            profile.m_uiTotalCycle = INVALID_INT64 - profile.m_uiTotalCycle
        else:
            profile.m_uiTotalCycle += pure_cycle

        if pure_cycle > profile.m_uiMaxCycle:
            profile.m_uiMaxCycle = pure_cycle

        if pure_cycle < profile.m_uiMinCycle:
            profile.m_uiMinCycle = pure_cycle
    #end of if else
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def Save(self) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    if True == m_mapProfiles.empty():
        return

    strLogFilePath = "PerformanceProfileLog"
    if False == .CreateDirectory(strLogFilePath.c_str(), None):
        dwLastError = .GetLastError()
        if ERROR_ALREADY_EXISTS != dwLastError:
            strLogFilePath = "."

    strLogFile = strLogFilePath
    strLogFile += "\\"
    strLogFile += m_szFileNameTime

    ofstream file( strLogFile.c_str() )
    if file.is_open():
        szCpuCycle = [ 0, ]
        sprintf_s( szCpuCycle, len( szCpuCycle ), "%I64d", m_uCpuCycle )
        file << "Time Unit : ms, "
        file << "CpuCycle : " << szCpuCycle << "\n\n"
        file << "\t\t\t\t MinCycle \t MaxCycle \t AvrCycle \t TotalCycle \t CallCount \t ToTalCycle_TurnCount \t CallCount_TurnCount \n"

        while True:  # was: for(PROFILES_ITER iter = m_mapProfiles.begin() ; m_mapProfiles.end() != iter ; iter++)  TODO(snake): figure out what this loop does
            strToken = iter.first
            profile = iter.second

            char szToken[64], szTotalCycle[64], szAverageCycle[64], szMinCycle[64], szMaxCycle[64]


            fTimeUnit = 1000.0
            sprintf_s( szToken, len( szToken ), "%-31s", strToken.c_str() )
            sprintf_s( szMinCycle, len( szMinCycle ), "%-15.8f", float( profile.m_uiMinCycle ) / float( m_uCpuCycle ) * fTimeUnit )
            sprintf_s( szMaxCycle, len( szMaxCycle ), "%-15.8f", float( profile.m_uiMaxCycle ) / float( m_uCpuCycle ) * fTimeUnit )
            sprintf_s( szTotalCycle, len( szTotalCycle ), "%-15.8f", float( profile.m_uiTotalCycle ) / float( m_uCpuCycle ) * fTimeUnit )
            sprintf_s( szAverageCycle, len( szAverageCycle ), "%-15.8f", float( profile.m_uiTotalCycle ) / float( profile.m_uiCalledCount ) / float( m_uCpuCycle ) * fTimeUnit )

            file << szToken
            file << "\t" << szMinCycle << "\t" << szMaxCycle
            file << "\t" << szAverageCycle
            file << "\t" << szTotalCycle
            file << "\t" << profile.m_uiCalledCount
            file << "\t" << profile.m_uiTurnCount_TotalCycle
            file << "\t" << profile.m_uiTurnCount_CalledCount << endl
    #end of if( file.is_open() )
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def CheckCpuCycle(self) -> None:
    nTotal = 0

    while True:  # was: for(unsigned __int32 nT1 = 0 ; 10 > nT1 ; ++nT1)  TODO(snake): figure out what this loop does
        nStart: "__int64" = None
        QueryPerformanceCounter( ( LARGE_INTEGER* )&nStart )

        Sleep( 1000 )

        nEnd: "__int64" = None
        QueryPerformanceCounter( ( LARGE_INTEGER* )&nEnd )
        nTotal += nEnd - nStart
    #end of for

    nTotal = nTotal / 10

    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_uCpuCycle = nTotal

    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def ClearProfile(self) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_dequeFunc.clear()
    m_mapProfiles.clear()

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def __init__(self, szToken, szFile):
    super().__init__()  # was a C++ initializer list: m_mutex()
    Init( szToken, szFile, 0 )
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def __init__(self, szToken, szFile, nLine):
    super().__init__()  # was a C++ initializer list: m_mutex()
    Init( szToken, szFile, nLine )
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()

    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def Init(self, szToken, szFile, nLine) -> None:
        CNtlAutoMutex mutex( m_mutex )
        mutex.Lock()

        m_cycle = 0
        m_szToken = szToken
        m_szFilename = szFile
        m_nLine = nLine

    Create( nLine )
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def Create(self, nLine) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_nLine = nLine

    nStart: "__int64" = None
    QueryPerformanceCounter( ( LARGE_INTEGER* )&nStart )

    m_cycle = nStart
    CProfileStatistic.GetInstance().BeginProfile( nStart )
    return

#-----------------------------------------------------------------------------------
#  Purpose :
#  Return  :
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    nEnd: "__int64" = None
    QueryPerformanceCounter( ( LARGE_INTEGER* )&nEnd )

    CProfileStatistic.GetInstance().EndProfile( m_szToken, nEnd, m_szFilename, m_nLine )
    return
