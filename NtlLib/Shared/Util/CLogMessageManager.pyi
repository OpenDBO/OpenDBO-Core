# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CLogMessageManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CLogMessageManager.h` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# LogMessageManager.h : Log Message Manager Class Header File
#
#        Programmed by June C. Kim (cynis@hotmail.com)
#
#        Last Update 2004.5.4
#
#/////////////////////////////////////////////////////////////////////////////

# #ifndef _INCLUDED_LOG_MESSAGE_MANAGER_H_  (preprocessor? i barely know her)
_INCLUDED_LOG_MESSAGE_MANAGER_H_ = True

#////////////////
# Header Table //
#////////////////


#/////////////////////////////
# Type Pre-Definition Table //
#/////////////////////////////

CBaseQueue = object  # forward declaration (python: "what is a forward declaration")

CLogMessageManager = object  # forward declaration (python: "what is a forward declaration")
LPLOGMESSAGEMANAGER = CLogMessageManager
LPCLOGMESSAGEMANAGER = CLogMessageManager


#/////////////////////////////
# Constant Definition Table //
#/////////////////////////////

g_Log = lambda  lptDescription : CLogMessageManager.GlobalLog( lptDescription )
g_Error = lambda  lptDescription : CLogMessageManager.GlobalError( lptDescription )
g_Trace = lambda : CLogMessageManager.GlobalTrace( __FILE__, __LINE__ )

LMM_FILEPATH_DEFAULT = _T( "LogMessage.txt\0" )
LMM_FILEPATH_GLOBAL_LOG = _T( "GlobalLog.txt\0" )
LMM_FILEPATH_GLOBAL_TRACE = _T( "GlobalTrace.txt\0" )
LMM_FILEPATH_GLOBAL_ERROR = _T( "GlobalError.txt\0" )

LMM_PRIORITY_CRITICAL = ( 0xF000 )
LMM_PRIORITY_ERROR = ( 0x8000 )
LMM_PRIORITY_WARNING = ( 0x4000 )
LMM_PRIORITY_IMPORTANT = ( 0x8000 )
LMM_PRIORITY_COMMON = ( 0x0100 )
LMM_PRIORITY_DEFAULT = ( LMM_PRIORITY_COMMON )

LMM_FILTER_MAX = ( 0xFFFF )
LMM_FILTER_MIN = ( 0x0000 )
LMM_FILTER_DEFAULT = ( LMM_FILTER_MIN )

LMM_QUEUESIZE_INITIAL = ( 1024 )
LMM_GLOBAL_LOG_BUFFER_MAX = ( 65535 )

LMM_STATE_INVALID = ( 0x8000 )
LMM_STATE_BUSY = ( 0x0800 )
LMM_STATE_IDLE = ( 0x0000 )

MAX_NAME_LENGTH = ( 64 )
MAX_DESC_LENGTH = ( 256 )
MAX_EXT_LENGTH = ( 16 )
MAX_PATH_LENGTH = ( 1024 )


#////////////////////////////
# class CLogMessageManager //
#////////////////////////////

class CLogMessageManager:
    # public:  (we are all consenting adults here)

    class AnonymousEnum3019(IntEnum):
        MESSAGESIZE_MAX = 256
    class AnonymousEnum8426(IntEnum):
        FORMAT_SIZE_MAX = 64

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, lptFilePath=None, wFilter=LMM_FILTER_DEFAULT, bUseMessageQueue=False) -> "bool": ...
    def Destroy(self) -> "bool": ...

    def IsValid(self) -> "bool":
        return m_bIsValid

    def SetLastLogMessage(self, lptLogMessage, wFilter=LMM_PRIORITY_DEFAULT, bWriteToFile=True) -> "bool": ...
    def SetLastLogMessage(self, lptLogMessage, wFilter=LMM_PRIORITY_DEFAULT, bWriteToFile=True) -> "bool": ...
    def GetLastLogMessage(self, lptLogMessage) -> "bool": ...

    def SetLastLogMessageWithTime(self, lptLogMessage, wFilter=LMM_PRIORITY_DEFAULT, bWriteToFile=True) -> "bool": ...
    def SetLastLogMessageWithTab(self, lptLogMessage, nTabLevel=0, wFilter=LMM_PRIORITY_DEFAULT, bWriteToFile=True) -> "bool": ...
    def SetLastLogMessageWithLine(self, lptLogMessage, nLineLevel=1, wFilter=LMM_PRIORITY_DEFAULT, bWriteToFile=True) -> "bool": ...

    def Refresh(self, bWriteToFile=True) -> "UINT": ...

    def SetFilter(self, wNewFilter=LMM_PRIORITY_DEFAULT) -> "WORD": ...
    def GetFilter(self) -> "WORD":
        return m_wFilter

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def SendLogMessage(self, lptLogMessage, wPriority=LMM_PRIORITY_DEFAULT) -> "bool": ...
    def CreateFileSafe(self, lpctstrFileName, bForRead) -> "HANDLE": ...

    # protected:  (we are all consenting adults here)

    self.m_bIsValid: "bool" = None
    self.m_nState: "int" = None

    self.m_atFilePath = [None] * MAX_PATH_LENGTH  # was TCHAR[MAX_PATH_LENGTH]

    self.m_wFilter: "WORD" = None

    self.m_hLogFile: "HANDLE" = None
    self.m_atLastLogMessage = [None] * MESSAGESIZE_MAX  # was TCHAR[MESSAGESIZE_MAX]

    self.m_bUseMessageQueue: "bool" = None
    self.m_pcLogMessageQueue: "CBaseQueue" = None

    # public:  (we are all consenting adults here)

    def CreateGlobalLogMessageManager(self, lptFilePath=None, wFilter=LMM_FILTER_DEFAULT) -> "CLogMessageManager": ...
    def DestroyGlobalLogMessageManager(self) -> None: ...
    def GlobalLog(self, lptLogMessage) -> None: ...
    def GlobalLog(self, lptLogMessage) -> None: ...
    def SetGlobalLogFilePath(self, lptFilePath) -> None: ...
    def SetGlobalLogMaxLineLength(self, dwLineLength) -> None: ...

    def CreateGlobalTraceMessageManager(self, lptFilePath=None, wFilter=LMM_FILTER_DEFAULT) -> "CLogMessageManager": ...
    def DestroyGlobalTraceMessageManager(self) -> None: ...
    def GlobalTrace(self, lptFile, nLine) -> None: ...
    def SetGlobalTraceFilePath(self, lptFilePath) -> None: ...
    def SetGlobalTraceMaxLineLength(self, dwLineLength) -> None: ...

    def CreateGlobalErrorMessageManager(self, lptFilePath=None, wFilter=LMM_FILTER_DEFAULT) -> "CLogMessageManager": ...
    def DestroyGlobalErrorMessageManager(self) -> None: ...
    def GlobalError(self, lptErrorMessage) -> None: ...
    def GlobalError(self, lptErrorMessage) -> None: ...
    def SetGlobalErrorFilePath(self, lptFilePath) -> None: ...
    def SetGlobalErrorMaxLineLength(self, dwLineLength) -> None: ...

    def StopAllLogMessage(self) -> None:
        m_bStopAllLogMessage = True

    def SetTab(self, lptTab) -> None: ...

    def MakeDateStamp(self, lptString, lpsTime) -> None: ...
    def MakeTimeStamp(self, lptString, lpsTime) -> None: ...

    def AppendDateStamp(self, lptString, lpsTime) -> None: ...
    def AppendTimeStamp(self, lptString, lpsTime) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_lpcGlobalLogMessageManager: "CLogMessageManager" = None
    self.m_lpcGlobalTraceMessageManager: "CLogMessageManager" = None
    self.m_lpcGlobalErrorMessageManager: "CLogMessageManager" = None

    self.m_atGlobalLogFilePath = [None] * MAX_PATH_LENGTH  # was TCHAR[MAX_PATH_LENGTH]
    self.m_atGlobalTraceFilePath = [None] * MAX_PATH_LENGTH  # was TCHAR[MAX_PATH_LENGTH]
    self.m_atGlobalErrorFilePath = [None] * MAX_PATH_LENGTH  # was TCHAR[MAX_PATH_LENGTH]

    self.m_dwGlobalLogMaxLineLength: "DWORD" = None
    self.m_dwGlobalTraceMaxLineLength: "DWORD" = None
    self.m_dwGlobalErrorMaxLineLength: "DWORD" = None

    self.m_bStopAllLogMessage: "bool" = None

    self.TAB_FORMAT = [None] * FORMAT_SIZE_MAX  # was TCHAR[FORMAT_SIZE_MAX]
    self.LINE_FEED_FORMAT = [None] * FORMAT_SIZE_MAX  # was TCHAR[FORMAT_SIZE_MAX]
    self.DATE_STAMP_FORMAT = [None] * FORMAT_SIZE_MAX  # was TCHAR[FORMAT_SIZE_MAX]
    self.TIME_STAMP_FORMAT = [None] * FORMAT_SIZE_MAX  # was TCHAR[FORMAT_SIZE_MAX]

    # public:  (we are all consenting adults here)

    self.FILEPATH_DEFAULT = [None] * MAX_PATH_LENGTH  # was TCHAR[MAX_PATH_LENGTH]

    self.PRIORITY_CRITICAL: "WORD" = None
    self.PRIORITY_ERROR: "WORD" = None
    self.PRIORITY_WARNING: "WORD" = None
    self.PRIORITY_IMPORTANT: "WORD" = None
    self.PRIORITY_COMMON: "WORD" = None
    self.PRIORITY_DEFAULT: "WORD" = None

    self.FILTER_MAX: "WORD" = None
    self.FILTER_MIN: "WORD" = None
    self.FILTER_DEFAULT: "WORD" = None

    self.QUEUESIZE_INITIAL: "DWORD" = None

    self.STATE_INVALID: "WORD" = None
    self.STATE_BUSY: "WORD" = None
    self.STATE_IDLE: "WORD" = None

# #endif _INCLUDED_LOG_MESSAGE_MANAGER_H_

#////////////////////////////////////////////////////////////////////////////
#
# End of File : LogMessageManager.h
#
#////////////////////////////////////////////////////////////////////////////
