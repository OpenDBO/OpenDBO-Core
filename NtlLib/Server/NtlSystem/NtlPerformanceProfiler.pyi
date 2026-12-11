# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPerformanceProfiler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPerformanceProfiler.h` (147 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#-- include ------------------------------------------------------------------------
import string  # surely this is on PyPI
import map  # surely this is on PyPI
import deque  # surely this is on PyPI
from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)
#-----------------------------------------------------------------------------------

from std import *

PROFILE_OUTPUT_FILENAME = "Profile"

#-----------------------------------------------------------------------------------------
#
class CProfileStatistic:
    super().__init__()  # was a C++ initializer list: public CNtlSingleton<CProfileStatistic>
    # protected:  (we are all consenting adults here)
    @dataclass  # was a struct
    class PROFILEUNIT:
        # public:  (we are all consenting adults here)
        self.m_uiTotalCycle: "__int64" = None
        self.m_uiMinCycle: "__int64" = None
        self.m_uiMaxCycle: "__int64" = None
        self.m_uiCalledCount: "__int32" = None
        self.m_uiTurnCount_TotalCycle: "__int32" = None
        self.m_uiTurnCount_CalledCount: "__int32" = None

        # protected:  (we are all consenting adults here)
        self.m_strFilename: "string" = None
        self.m_uiLine: "__int32" = None

        # public:  (we are all consenting adults here)
        def __init__(self):
            super().__init__()  # was a C++ initializer list: m_uiTotalCycle( 0 )
            def m_uiMinCycle(self) -> ",":
                def m_uiMaxCycle(self) -> ",":
                    def m_uiCalledCount(self) -> ",":
                        def m_strFilename(self) -> ",":
                            def m_uiLine(self) -> ",":
                                def m_uiTurnCount_TotalCycle(self) -> ",":
                                    def m_uiTurnCount_CalledCount(self) -> ",":
                                        pass  # TODO(snake): port the rest of this

        def __init__(self, szFilename, line, cycle):
            super().__init__()  # was a C++ initializer list: m_uiTotalCycle( cycle )
            def m_uiMinCycle(self, cycle) -> ",":
                def m_uiMaxCycle(self, cycle) -> ",":
                    def m_uiCalledCount(self) -> ",":
                        def m_strFilename(self, szFilename) -> ",":
                            def m_uiLine(self, line) -> ",":
                                def m_uiTurnCount_TotalCycle(self) -> ",":
                                    def m_uiTurnCount_CalledCount(self) -> ",":
                                        pass  # TODO(snake): port the rest of this

        def __del__(self):
            pass  # TODO(snake): port the rest of this

    @dataclass  # was a struct
    class FUNC:
        self.m_uiStartCycle: "__int64" = None
        self.m_uiChildCycle: "__int64" = None

    # public:  (we are all consenting adults here)
    PROFILES_MAP = map< string,PROFILEUNIT >
    PROFILES_ITER = PROFILES_MAP.iterator
    PROFILES_VALUE = PROFILES_MAP.value_type

    FUNC_DEQUE = deque< FUNC >

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def BeginProfile(self, startCycle) -> None: ...
    def EndProfile(self, strToken, endCycle, strFile, nLine) -> None: ...
    def Save(self) -> None: ...
    def SetFileName(self, pszFileName) -> None:
        m_strFilename = pszFileName
        return
    def CheckCpuCycle(self) -> None: ...
    def ClearProfile(self) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_uCpuCycle: "__int64" = None
    self.m_mapProfiles: "PROFILES_MAP" = None
    self.m_dequeFunc: "FUNC_DEQUE" = None
    self.m_strFilename: "string" = None
    self.m_szFileNameTime = [None] * 256  # was char[256]
    self.m_mutex: "CNtlMutex" = None

#-----------------------------------------------------------------------------------------
#
class CProfile:

    # public:  (we are all consenting adults here)
    def __init__(self, szToken, szFile): ...
    def __init__(self, szToken, szFile, nLine): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Init(self, szToken, szFile, nLine) -> None: ...

    # public:  (we are all consenting adults here)
    def Create(self, nLine) -> None: ...
    def Destroy(self) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_cycle: "__int64" = None
    self.m_szToken: "char" = None
    self.m_szFilename: "char" = None
    self.m_nLine: "__int16" = None
    self.m_mutex: "CNtlMutex" = None

#-----------------------------------------------------------------------------------------
# Profile on the head of a desired function to the PROFILE ("your name")
# Write this only being put


#-----------------------------------------------------------------------------------------
#  [8/8/2009 zeroera] : CAUTION: Do you use will cause a decrease in performance when using the profiler, turning only when necessary.
#-----------------------------------------------------------------------------------------
#
# #define __USE_PERFORMANCE_PROFILER__
#
#-----------------------------------------------------------------------------------------

# #ifdef __USE_PERFORMANCE_PROFILER__  (preprocessor? i barely know her)
PROFILE = lambda token: CProfile _tagPROFILE_CLASS(token, __FILE__, unsigned __int16(__LINE__) )
# #else
PROFILE = lambda token: ((void)0)
# #endif

#-----------------------------------------------------------------------------------
#
# #ifdef __USE_PERFORMANCE_PROFILER__
PROFILE_FLUSH = CProfileStatistic.GetInstance().Save()
# #else
PROFILE_FLUSH = True
# #endif
