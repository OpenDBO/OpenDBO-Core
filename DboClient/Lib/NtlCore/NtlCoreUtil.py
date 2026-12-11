# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCoreUtil.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCoreUtil.cpp` (396 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)
from NtlAsyncLog import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI

import ddraw  # surely this is on PyPI

g_fElapsedTime: "float" = None

s_bEnableTrace = True
s_bInitTraceFile = False

g_fpLastError = None

def g_SetElapsedTime(fElapsedTime) -> None:
    g_fElapsedTime = fElapsedTime

def g_GetElapsedTime() -> "float":
    return g_fElapsedTime



def NtlFileAttrReadOnlyRelease(pFileName) -> None:
    dwAttrs = .GetFileAttributes(pFileName)
    if dwAttrs == INVALID_FILE_ATTRIBUTES:
        return

    if dwAttrs & FILE_ATTRIBUTE_READONLY:
        dwAttrs &= ~FILE_ATTRIBUTE_READONLY
        .SetFileAttributes(pFileName, dwAttrs)

def NtlGetFileSize(pFileName) -> "RwUInt32":
    uiFileSize = -1

    fp = None

    if fopen_s(fp, pFileName, "rb") != 0:
        return uiFileSize

    fseek(fp, 0, SEEK_END)

    uiFileSize = ftell(fp)

    fclose(fp)

    return uiFileSize

def DeleteFolder(pFolderName) -> "RwBool":
    FileOp = [0]
    szTemp = [None] * MAX_PATH  # was char[MAX_PATH]

    strcpy_s(szTemp, MAX_PATH, pFolderName)
    szTemp[strlen(pFolderName) + 1] = None

    FileOp.hwnd = None
    FileOp.wFunc = FO_DELETE
    FileOp.pFrom = None
    FileOp.pTo = None
    FileOp.fFlags = FOF_NOCONFIRMATION | FOF_NOERRORUI
    FileOp.fAnyOperationsAborted = False
    FileOp.hNameMappings = None
    FileOp.lpszProgressTitle = None
    FileOp.pFrom = szTemp

    SHFileOperation(FileOp)

    return True

g_chLogPath = "dbolog.txt"

# �α� ������ �뷮�� 10kb�� �Ѿ�� �����Ѵ�.
MAX_LOG_FILE_SIZE = 10240
def NtlLogFileSizeCheck() -> None:
    hFile = .CreateFile(g_chLogPath, GENERIC_READ, 0, None, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, None)
    if hFile:
        dwFileSize = .GetFileSize(hFile, None)

        if dwFileSize >= MAX_LOG_FILE_SIZE:
            CloseHandle(hFile)
            .DeleteFile(g_chLogPath)
        else:
            CloseHandle(hFile)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # dbolog.txt is written by a background thread (NtlAsyncLog.h): each line used to open, write and close the
    # file on the calling thread, which is usually the main thread. DBO_SYNC_LOG=1 restores a write per call.
    # The writer is never destroyed. It is published once created, so a crash path never constructs it.
    ntl_async_log.Writer* volatile s_pLogWriter = None

    def CreateLogWriter() -> "ntl_async_log.Writer":
        value = []
        synchronous = GetEnvironmentVariableA("DBO_SYNC_LOG", value, len(value)) == 1 and value[0] == '1'
        writer = ntl_async_log.Writer(g_chLogPath, MAX_LOG_FILE_SIZE, synchronous)
        s_pLogWriter = writer
        atexit([]()
        return writer

    def LogWriter() -> "ntl_async_log.Writer":
        writer = CreateLogWriter()
        return *writer

    # Same layout as before: date header, the text, then a line break (the file used to be opened in text mode).
    def SubmitLogLine(body) -> None:
        cLog: "CNtlLog" = None
        header = cLog.GetDay()
        line = header ? header : ""
        while True:  # was: for(const char* p = body; *p; ++p)  TODO(snake): figure out what this loop does
            if *p == '\n':
                line += '\r'
            line += *p
        line += "\r\n"
        LogWriter().Append(line.c_str(), line.size())

def NtlLogFilePath(pFilePath) -> None:
    if pFilePath == None:
        return

    strcpy_s(g_chLogPath, _countof(g_chLogPath), pFilePath)
    LogWriter().SetPath(g_chLogPath)

def NtlLogFileFlush(uiTimeoutMs) -> None:
    if ntl_async_log.Writer* writer = s_pLogWriter:
        writer.Flush(uiTimeoutMs)

def NtlLogFilePrint(pLog) -> None:
    if pLog == None:
        return

    SubmitLogLine(pLog)


def NtlLogFilePrintArgs(fmt, *args) -> None:
    args: "va_list" = None
    va_start(args, fmt)
    length = _vscprintf(fmt, args)
    va_end(args)
    if length < 0:
        return

    str body(size_t(length) + 1, '\0')
    va_start(args, fmt)
    vsnprintf_s(body[0], body.size(), _TRUNCATE, fmt, args)
    va_end(args)

    SubmitLogLine(body.c_str())

# Trace는 매일 새로운 파일을 생성하여 기록한다
g_chTracePath = ""

def NtlTraceEnable_inRelease(bEnable) -> None:
    s_bEnableTrace = bEnable

def NtlTraceInitFilePath() -> None:
    if not s_bEnableTrace:
        return

    curTime: "tm" = None
    timer = time(None)

    localtime_s(curTime, timer)

    curTime.tm_year += 1900
    curTime.tm_mon += 1

    sprintf(g_chTracePath, "%d%d%dTrace.txt", curTime.tm_year, curTime.tm_mon, curTime.tm_mday)

def NtlTraceInitFilePath(pFilePath) -> None:
    if not s_bEnableTrace:
        return

    if pFilePath == None:
        return

    strcpy_s(g_chTracePath, _countof(g_chTracePath), pFilePath)

    s_bInitTraceFile = True
    NtlTraceFilePrint("=============== Start Trace ===============\n")

def NtlTraceFilePrint(pLog) -> None:
    if not s_bEnableTrace:
        return

    if not s_bInitTraceFile:
        s_bInitTraceFile = True
        NtlTraceInitFilePath()
        NtlTraceFilePrint("=============== Start Trace ===============\n")

    if pLog == None:
        return

    NtlFileAttrReadOnlyRelease(g_chTracePath)
    NtlLogFileSizeCheck()

    fp = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    if fopen_s(fp, g_chTracePath, "a+") != 0:
        return
    # #else
    fp = fopen(g_chTracePath, "a+")
    if fp == None:
        return
    # #endif

    cLog: "CNtlLog" = None
    pHeaderLog = cLog.GetDay()
    if pHeaderLog:
        fprintf(fp, pHeaderLog)

    fprintf(fp, pLog)
    fprintf(fp, "\n")

    fclose(fp)

def NtlTraceFilePrintArgs(fmt, *args) -> None:
    if not s_bEnableTrace:
        return

    if not s_bInitTraceFile:
        s_bInitTraceFile = True
        NtlTraceInitFilePath()
        NtlTraceFilePrint("=============== Start Trace ===============\n")

    NtlFileAttrReadOnlyRelease(g_chTracePath)
    NtlLogFileSizeCheck()

    fp = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    if fopen_s(fp, g_chTracePath, "a+") != 0:
        return
    # #else
    fp = fopen(g_chTracePath, "a+")
    if fp == None:
        return
    # #endif

    cLog: "CNtlLog" = None
    pHeaderLog = cLog.GetDay()
    if pHeaderLog:
        fprintf(fp, pHeaderLog)

    args: "va_list" = None
    va_start(args, fmt)
    vfprintf_s(fp, fmt, args)
    va_end(args)
    fprintf(fp, "\n")

    fclose(fp)


def LinkLastErrorHandler(fp) -> None:
    g_fpLastError = fp

def UnLinkLastErrorHandler() -> None:
    g_fpLastError = None

def NtlSetLastError(pError) -> None:
    if g_fpLastError:
        (*g_fpLastError)(pError)

def HaveMagicKeyword(pcFileName, pcKeyword) -> "bool":
    acBuffer = ""
    fp: "FILE" = None

    if not pcFileName or not pcKeyword:
        return False

    fopen_s(fp, pcFileName, "r")
    if not fp:
        return False

    while fgets(acBuffer, 1024, fp):
        if strcmp(acBuffer, pcKeyword) == 0:
            fclose(fp)
            return True

    fclose(fp)
    return False

def GetSystemMemorySize(pMemorySizeAvailPhys, pMemorySizeTotalPhys, pMemorySizeAvailVirtual, pMemorySizeTotalVirtual, pMemorySizeAvailPageFile, pMemorySizeTotalPageFile) -> "bool":
    MemStatus: "MEMORYSTATUSEX" = None
    MemStatus.dwLength = len(MemStatus)
    GlobalMemoryStatusEx(MemStatus)

    *pMemorySizeAvailPhys = MemStatus.ullAvailPhys
    *pMemorySizeAvailVirtual = MemStatus.ullAvailVirtual
    *pMemorySizeAvailPageFile = MemStatus.ullAvailPageFile

    *pMemorySizeTotalPhys = MemStatus.ullTotalPhys
    *pMemorySizeTotalVirtual = MemStatus.ullTotalVirtual
    *pMemorySizeTotalPageFile = MemStatus.ullTotalPageFile

    return True

def GetVideoMemorySize(pMemorySizeAvail, pMemorySizeTotal) -> "bool":
    # Creating a DirectDraw object takes milliseconds and the debug display asks twice a second,
    # so it is created once and kept for the life of the process.
    s_lpDD = None
    s_bCreateFailed = False
    ddsCaps2: "DDSCAPS2" = None
    hr: "HRESULT" = None

    if s_lpDD == None:
        if s_bCreateFailed or FAILED(DirectDrawCreateEx(None, void(s_lpDD), IID_IDirectDraw7, None)):
            s_lpDD = None
            s_bCreateFailed = True
            return False

    # Initialize the structure.
    ZeroMemory(ddsCaps2, len(ddsCaps2))

    ddsCaps2.dwCaps = DDSCAPS_VIDEOMEMORY | DDSCAPS_LOCALVIDMEM
    hr = s_lpDD.GetAvailableVidMem(ddsCaps2, pMemorySizeTotal, pMemorySizeAvail)

    if FAILED(hr):
        return False
    return True
