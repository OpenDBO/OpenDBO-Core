# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlLogSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlLogSystem.h` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlString import *  # noqa: F403 (it is fine)
from NtlFile import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
import map  # surely this is on PyPI

class CNtlLogSystem:
    # public:  (we are all consenting adults here)
    class eMaxLength(IntEnum):
        MAX_SOURCE_NAME = 32
        MAX_CHANNEL_NAME = 32

        MAX_LOG_PATH_NAME_LENGTH = 64
        MAX_DATE_NAME_LENGTH = 8
        MAX_FILE_PREFIX_LENGTH = 32
        MAX_FILE_SUFFIX_LENGTH = 32
        MAX_FILE_EXT_LENGTH = 8

        # ex) C:\Work\20070731\20070731_GAMESERVER_ASSERT.csv
        # MAX_LOG_PATH_NAME_LENGTH -> C:\Work
        # MAX_DATA_NAME_LENGTH -> 20070731
        # MAX_FILE_PREFIX_LENGTH -> GAMESERVER
        # MAX_FILE_SUFFIX_LENGTH -> ASSERT
        # MAX_FILE_EXT_LENGTH -> csv

        # "C:\Work" + "\" + "20070731"
        MAX_PATH_FULL_NAME = MAX_LOG_PATH_NAME_LENGTH + 1 + MAX_DATE_NAME_LENGTH
        # "C:\Work" + "\" + "20070731" + "\" + "20070731" + "_" + "Name" + "." + "Ext"
        MAX_FILE_FULL_NAME = MAX_LOG_PATH_NAME_LENGTH + 1 + MAX_DATE_NAME_LENGTH + 1 + MAX_DATE_NAME_LENGTH + 1 + MAX_FILE_PREFIX_LENGTH + 1 + MAX_FILE_SUFFIX_LENGTH + 1 + MAX_FILE_EXT_LENGTH

    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sLOG_FILE_KEY:
        def __init__(self, dwInitialSource, byInitialChannel):
            dwSource(dwInitialSource),
        def byChannel(self, byInitialChannel):
            pass  # TODO(snake): port the rest of this

        def __operator__3c__(self, rLogFileKey) -> "bool":
            if dwSource < rLogFileKey.dwSource:
                return True
            if dwSource > rLogFileKey.dwSource:
                return False
            if byChannel < rLogFileKey.byChannel:
                return True

            return False

        self.dwSource: "DWORD" = None
        self.byChannel: "BYTE" = None

    @dataclass  # was a struct
    class sLOG_FILE_INFO:
        def __init__(self):
            wLastLogYear(0),
        wLastLogMonth(0),
        wLastLogDay(0),
        def dwRefCount(self):
            .InitializeCriticalSection(lock)

            .ZeroMemory(szLogFileFullName, len(szLogFileFullName))
            .ZeroMemory(szLogFileNamePrefix, len(szLogFileNamePrefix))
            .ZeroMemory(szLogFileNameSuffix, len(szLogFileNameSuffix))
            .ZeroMemory(szLogFileExtName, len(szLogFileExtName))

        def __del__(self):
            .DeleteCriticalSection(lock)

        self.lock: "CRITICAL_SECTION" = None

        self.wLastLogYear: "WORD" = None
        self.wLastLogMonth: "WORD" = None
        self.wLastLogDay: "WORD" = None

        self.szLogFileFullName = [None] * MAX_FILE_FULL_NAME + 1  # was char[MAX_FILE_FULL_NAME + 1]
        self.szLogFileNamePrefix = [None] * MAX_FILE_PREFIX_LENGTH + 1  # was char[MAX_FILE_PREFIX_LENGTH + 1]
        self.szLogFileNameSuffix = [None] * MAX_FILE_SUFFIX_LENGTH + 1  # was char[MAX_FILE_SUFFIX_LENGTH + 1]
        self.szLogFileExtName = [None] * MAX_FILE_EXT_LENGTH + 1  # was char[MAX_FILE_EXT_LENGTH  + 1]

        self.fileStream: "CNtlFileStream" = None

        self.dwRefCount: "DWORD" = None

    @dataclass  # was a struct
    class sCHANNEL_INFO:
        def __init__(self, bIsOnWhenStarting):
            def bIsOn(self, bIsOnWhenStarting):
                .ZeroMemory(szChannelName, len(szChannelName))

        self.bIsOn: "bool" = None

        self.szChannelName = [None] * MAX_CHANNEL_NAME + 1  # was char[MAX_CHANNEL_NAME + 1]

    @dataclass  # was a struct
    class sSOURCE_INFO:
        def __init__(self):
            .ZeroMemory(szSourceName, len(szSourceName))

        self.szSourceName = [None] * MAX_SOURCE_NAME + 1  # was char[MAX_SOURCE_NAME + 1]

        dict mapChannel
        dict mapLoggingFileInfo

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> "bool": ...

    # public:  (we are all consenting adults here)
    def SetEnabled(self) -> None:
        m_bIsEnabled = True
    def SetDisabled(self) -> None:
        m_bIsEnabled = False
    def IsEnabled(self) -> "bool":
        return m_bIsEnabled

    # "PszLogPath" can be a NULL.
    # "PszLogPath" can be NULL.
    # In this case, the log file directory is created in the default working directory.
    # In this case, log file directories will be created in the default work directory.
    def SetLogPath(self, pszLogPath) -> "bool": ...

    def RegisterSource(self, dwSource, pszSourceName) -> "bool": ...
    def RegisterSource(self, dwSource, strSourceName) -> "bool": ...

    def RegisterChannel(self, dwSource, byChannel, pszChannelName, pszLogFileNamePrefix, pszLogFileNameSuffix, pszLogFileExtName="txt", bIsOn=True) -> "bool": ...
    def RegisterChannel(self, dwSource, byChannel, strChannelName, strLogFileNamePrefix, strLogFileNameSuffix, strLogFileExtName, bIsOn=True) -> "bool": ...

    def TurnOnChannel(self, dwSource, byChannel) -> "bool": ...
    def TurnOffChannel(self, dwSource, byChannel) -> "bool": ...

    def IsChannelOn(self, dwSource, byChannel) -> "bool": ...

    def AddLog(self, dwSource, byChannel, pszFormatString, *args) -> "bool": ...
    def AddLog(self, dwSource, byChannel, pszFormatString, *args) -> "bool": ...
    def AddLogAlternative(self, dwSource, byChannel, pszFormatString, args) -> "bool": ...

    # public:  (we are all consenting adults here)
    def UnitTest(self) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def GetSourceInfo(self, dwSource) -> "sSOURCE_INFO": ...
    def GetChannelInfo(self, pSourceInfo, byChannel) -> "sCHANNEL_INFO": ...
    def GetLogFileInfo(self, dwSource, byChannel) -> "sLOG_FILE_INFO": ...

    def RefreshLogFileFullName(self) -> None: ...

    def OpenLogFile(self, pLogFileInfo) -> "bool": ...
    def CloseLogFile(self, pLogFileInfo) -> "bool": ...

    def MakeSurePathIsValid(self, pszLogFilePath) -> "bool": ...

    # private:  (we are all consenting adults here)
    self.m_pszShortMonthName = [None] * 0  # was char[]

    # private:  (we are all consenting adults here)
    self.m_bIsEnabled: "bool" = None

    self.m_szLogPath = [None] * MAX_LOG_PATH_NAME_LENGTH + 1  # was char[MAX_LOG_PATH_NAME_LENGTH + 1]

    dict m_mapSource
    dict m_mapLogFileRef

    self.m_lock: "CRITICAL_SECTION" = None
