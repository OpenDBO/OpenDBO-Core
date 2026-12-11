# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCoreUtil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCoreUtil.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlCoreUtil.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 11. 14
# Abstract		: NTl CoreUtil Function
#
# Desc         :
#
# #ifndef _NTL_CORE_UTIL_  (preprocessor? i barely know her)
_NTL_CORE_UTIL_ = True

from rwcore import *  # noqa: F403 (it is fine)


NTL_MAX_DIR_PATH = 512


g_fElapsedTime: "float" = None


def g_SetElapsedTime(fElapsedTime) -> None: ...
def g_GetElapsedTime() -> "float": ...

#------------------------------------------------------------------------------
# file attribute 관련 util function
#------------------------------------------------------------------------------

def NtlFileAttrReadOnlyRelease(pFileName) -> None: ...

def NtlGetFileSize(pFileName) -> "RwUInt32": ...

def DeleteFolder(strFolder) -> "RwBool": ...


#------------------------------------------------------------------------------
# log file util function
#------------------------------------------------------------------------------

# log file name을 설정한다.
def NtlLogFilePath(pFilePath) -> None: ...

# logfile print 함수.
def NtlLogFilePrint(pLog) -> None: ...
def NtlLogFilePrintArgs(fmt, *args) -> None: ...
# Writes the queued dbolog lines now (crash, abort and exit paths).
def NtlLogFileFlush(uiTimeoutMs=2000) -> None: ...

def NtlTraceEnable_inRelease(bEnable) -> None: ...

# trace file name을 설정한다.
def NtlTraceInitFilePath() -> None: ...
def NtlTraceInitFilePath(pFilePath) -> None: ...

# logfile print 함수.
def NtlTraceFilePrint(pLog) -> None: ...
def NtlTraceFilePrintArgs(fmt, *args) -> None: ...


#------------------------------------------------------------------------------
# error handler function
#------------------------------------------------------------------------------

# typedef void(*fpFuncLastErrorHandler)(const RwChar *pError)

def LinkLastErrorHandler(fp) -> None: ...
def UnLinkLastErrorHandler() -> None: ...

def NtlSetLastError(pError) -> None: ...

#------------------------------------------------------------------------------
# error handler function
#------------------------------------------------------------------------------

def HaveMagicKeyword(pcFileName, pcKeyword) -> "bool": ...

#------------------------------------------------------------------------------
# System Info
#------------------------------------------------------------------------------

def GetSystemMemorySize(pMemorySizeAvailPhys, pMemorySizeTotalPhys, pMemorySizeAvailVirtual, pMemorySizeTotalVirtual, pMemorySizeAvailPageFile, pMemorySizeTotalPageFile) -> "bool": ...
def GetVideoMemorySize(pMemorySizeAvail, pMemorySizeTotal) -> "bool": ...

# #endif
