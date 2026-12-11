# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlMiniDump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlMiniDump.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlMiniDump.h
#
#	Begin		:	2007-03-05
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


class CNtlMiniDump:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Start(self) -> "bool": ...

    def Stop(self) -> None: ...

    def Snapshot(self) -> None: ...

    #static void			ThreadSnapshot(void *hThread, SYSTEMTIME *SystemTime, bool bIsDump);


    # public:  (we are all consenting adults here)

    def UnitTest(self) -> "int": ...

    def SetDumpPath(self, lptFilePath) -> None: ...
    def GetDumpPath(self) -> "char":
        return m_szDumpPath

    # #if !defined(_WIN32)  (preprocessor? i barely know her)
    # Linux: crash handling is signals + a text report (backtrace, registers, memory map) + core dump.
    # Per-thread alternate signal stack so a stack overflow is reported too. CNtlThread calls these;
    # Start() prepares the calling thread.
    def PrepareThread(self) -> None: ...
    def ReleaseThread(self) -> None: ...
    # Path of the last report written (crash or Snapshot), empty if none.
    def GetLastReportPath(self) -> "char": ...
    # #endif
    # private:  (we are all consenting adults here)

    self.m_szDumpPath = [None] * MAX_PATH + 1  # was char[MAX_PATH + 1]
