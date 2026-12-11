# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/BTTrace.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/BTTrace.h` (251 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# This is a part of the BugTrap package.
# Copyright (c) 2005-2009 IntelleSoft.
# All rights reserved.
#
# Description: C++ wrapper for tracing functions.
# Author: Maksim Pyatkovskiy.
#
# This source code is only intended as a supplement to the
# BugTrap package reference and related electronic documentation
# provided with the product. See these sources for detailed
# information regarding the BugTrap package.

# #ifndef _BTTRACE_H_  (preprocessor? i barely know her)
_BTTRACE_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef _BUGTRAP_H_
# #error Include BugTrap.h first
# #endif // _BUGTRAP_H_

# #ifndef __cplusplus
# #error C++ compiler is required
# #endif // __cplusplus

#/ C++ wrapper for tracing API.
class BTTrace:
    # public:  (we are all consenting adults here)
    #/ Initialize the object.
    def __init__(self):
        Detach()

    #/ Initialize the object.
    def __init__(self, iHandle):
        m_eDefaultLogLevel = BTLL_INFO
        m_iHandle = iHandle

    #/ Initialize the object.
    def __init__(self, pszLogFileName, eLogFormat):
        m_eDefaultLogLevel = BTLL_INFO
        m_iHandle = BT_OpenLogFile(pszLogFileName, eLogFormat)

    #/ Destroy the object.
    def __del__(self):
        Close()

    #/ Open log file.
    def Open(self, pszLogFileName, eLogFormat) -> "INT_PTR":
        Close()
        return (m_iHandle = BT_OpenLogFile(pszLogFileName, eLogFormat))

    #/ Attach log file handle.
    def Attach(self, iHandle) -> None:
        m_iHandle = iHandle

    #/ Detach log file handle.
    def Detach(self) -> None:
        m_eDefaultLogLevel = BTLL_INFO
        m_iHandle = None

    #/ Close log file.
    def Close(self) -> "BOOL":
        bResult: "BOOL" = None
        if m_iHandle != None:
            bResult = BT_CloseLogFile(m_iHandle)
            Detach()
        else:
            bResult = False
        return bResult

    #/ Get default log level.
    def GetDefaultLogLevel(self) -> "BUGTRAP_LOGLEVEL":
        return m_eDefaultLogLevel

    #/ Set default log level.
    def SetDefaultLogLevel(self, eDefaultLogLevel) -> None:
        m_eDefaultLogLevel = eDefaultLogLevel

    #/ Flush contents of the log file.
    def Flush(self) -> "BOOL":
        return BT_FlushLogFile(m_iHandle)

    #/ Get custom log file handle.
    def GetHandle(self) -> "INT_PTR":
        return m_iHandle

    #/ Get custom log file name.
    def GetFileName(self) -> "LPCTSTR":
        return BT_GetLogFileName(m_iHandle)

    #/ Get custom log file size in records.
    def GetLogSizeInEntries(self) -> "DWORD":
        return BT_GetLogSizeInEntries(m_iHandle)

    #/ Set custom log file size in records.
    def SetLogSizeInEntries(self, dwSize) -> "BOOL":
        return BT_SetLogSizeInEntries(m_iHandle, dwSize)

    #/ Get custom log file size in bytes.
    def GetLogSizeInBytes(self) -> "DWORD":
        return BT_GetLogSizeInBytes(m_iHandle)

    #/ Set custom log file size in bytes.
    def SetLogSizeInBytes(self, dwSize) -> "BOOL":
        return BT_SetLogSizeInBytes(m_iHandle, dwSize)

    #/ Return current set of log flags.
    def GetLogFlags(self) -> "DWORD":
        return BT_GetLogFlags(m_iHandle)

    #/ Set new set of log flags.
    def SetLogFlags(self, dwLogFlags) -> "BOOL":
        return BT_SetLogFlags(m_iHandle, dwLogFlags)

    #/ Return minimal log level accepted by tracing functions.
    def GetLogLevel(self) -> "BUGTRAP_LOGLEVEL":
        return BT_GetLogLevel(m_iHandle)

    #/ Set minimal log level accepted by tracing functions.
    def SetLogLevel(self, eLogLevel) -> "BOOL":
        return BT_SetLogLevel(m_iHandle, eLogLevel)

    #/ Get log echo mode.
    def GetLogEchoMode(self) -> "DWORD":
        return BT_GetLogEchoMode(m_iHandle)

    #/ Set log echo mode.
    def SetLogEchoMode(self, dwLogEchoMode) -> "BOOL":
        return BT_SetLogEchoMode(m_iHandle, dwLogEchoMode)

    #/ Clear log file.
    def Clear(self) -> "BOOL":
        return BT_ClearLog(m_iHandle)

    #/ Insert entry into the beginning of custom log file.
    def InsertF(self, eLogLevel, pszFormat, *args) -> "BOOL":
        argList: "va_list" = None
        va_start(argList, pszFormat)
        bResult = BT_InsLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)
        va_end(argList)
        return bResult

    #/ Insert entry into the beginning of custom log file.
    def InsertF(self, pszFormat, *args) -> "BOOL":
        argList: "va_list" = None
        va_start(argList, pszFormat)
        bResult = BT_InsLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)
        va_end(argList)
        return bResult

    #/ Insert entry into the beginning of custom log file.
    def InsertV(self, eLogLevel, pszFormat, argList) -> "BOOL":
        return BT_InsLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)

    #/ Insert entry into the beginning of custom log file.
    def InsertV(self, pszFormat, argList) -> "BOOL":
        return BT_InsLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)

    #/ Insert entry into the beginning of custom log file.
    def Insert(self, eLogLevel, pszEntry) -> "BOOL":
        return BT_InsLogEntry(m_iHandle, eLogLevel, pszEntry)

    #/ Insert entry into the beginning of custom log file.
    def Insert(self, pszEntry) -> "BOOL":
        return BT_InsLogEntry(m_iHandle, m_eDefaultLogLevel, pszEntry)

    #/ Append entry to the end of custom log file.
    def AppendF(self, eLogLevel, pszFormat, *args) -> "BOOL":
        argList: "va_list" = None
        va_start(argList, pszFormat)
        bResult = BT_AppLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)
        va_end(argList)
        return bResult

    #/ Append entry to the end of custom log file.
    def AppendF(self, pszFormat, *args) -> "BOOL":
        argList: "va_list" = None
        va_start(argList, pszFormat)
        bResult = BT_AppLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)
        va_end(argList)
        return bResult

    #/ Append entry to the end of custom log file.
    def AppendV(self, eLogLevel, pszFormat, argList) -> "BOOL":
        return BT_AppLogEntryV(m_iHandle, eLogLevel, pszFormat, argList)

    #/ Append entry to the end of custom log file.
    def AppendV(self, pszFormat, argList) -> "BOOL":
        return BT_AppLogEntryV(m_iHandle, m_eDefaultLogLevel, pszFormat, argList)

    #/ Append entry to the end of custom log file.
    def Append(self, eLogLevel, pszEntry) -> "BOOL":
        return BT_AppLogEntry(m_iHandle, eLogLevel, pszEntry)

    #/ Append entry to the end of custom log file.
    def Append(self, pszEntry) -> "BOOL":
        return BT_AppLogEntry(m_iHandle, m_eDefaultLogLevel, pszEntry)

    # private:  (we are all consenting adults here)
    #/ Prevent object from being accidentally copied.
    def __init__(self, rTrace): ...
    #/ Prevent object from being accidentally copied.
    self.operator = (const BTTrace& rTrace)

    #/ Log file handle.
    self.m_iHandle: "INT_PTR" = None
    #/ Default log level.
    self.m_eDefaultLogLevel: "BUGTRAP_LOGLEVEL" = None

# #endif // _BTTRACE_H_
