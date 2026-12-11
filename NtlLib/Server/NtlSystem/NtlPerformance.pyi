# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPerformance.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPerformance.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPerformance.h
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

# pragma once: Python only imports a module once, so this is now a feature

from NtlPdh import *  # noqa: F403 (it is fine)


class CNtlPerformance:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, hProcess=None) -> "int": ...

    # public:  (we are all consenting adults here)

    def GetSystemInfo(self) -> "SYSTEM_INFO":
        return &m_systemInfo
    def GetMemoryStatus(self, bRefresh=True) -> "MEMORYSTATUSEX": ...
    def RefreshMemoryStatus(self) -> None:
        GetMemoryStatus(True)

    def UpdateLog(self) -> None: ...


    # public:  (we are all consenting adults here)

    # cpu
    def GetProcessProcessorLoad(self) -> "DWORD": ...
    def GetSystemProcessorLoad(self) -> "DWORD": ...

    # memory
    def GetProcessMemoryUsage(self) -> "size_t": ...
    def GetSystemMemoryTotalPhy(self) -> "DWORDLONG":
        return m_memoryStatus.ullTotalPhys
    def GetSystemMemoryAvailPhy(self) -> "DWORDLONG":
        return m_memoryStatus.ullAvailPhys
    def GetSystemMemoryTotalVir(self) -> "DWORDLONG":
        return m_memoryStatus.ullTotalVirtual
    def GetSystemMemoryAvailVir(self) -> "DWORDLONG":
        return m_memoryStatus.ullAvailVirtual
    def GetSystemMemoryTotalPageFile(self) -> "DWORDLONG":
        return m_memoryStatus.ullTotalPageFile
    def GetSystemMemoryAvailPageFile(self) -> "DWORDLONG":
        return m_memoryStatus.ullAvailPageFile
    def GetSystemMemoryLoad(self) -> "DWORD":
        return m_memoryStatus.dwMemoryLoad


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_hProcess: "HANDLE" = None


    self.m_pdhProcessUsage: "CNtlPdh" = None

    self.m_pdhSystemProcessorUsage: "CNtlPdh" = None

    self.m_pdhMemoryUsage: "CNtlPdh" = None

    self.m_systemInfo: "SYSTEM_INFO" = None

    self.m_memoryStatus: "MEMORYSTATUSEX" = None
