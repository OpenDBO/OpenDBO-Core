# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlAsyncLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlAsyncLog.h` (215 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# Off-thread text log writer for dbolog.txt.
#
# dbolog lines used to be written on the calling thread with several file-system calls each (attributes,
# size check, open, close). On a busy disk those calls took seconds and froze the main thread.
# Append() now only copies the bytes into a fixed buffer; a writer thread appends them to the file.
#
# Nothing is dropped:
#   - a full buffer (or a line larger than it) is written synchronously by the caller,
#   - Flush() drains from the crash / abort / exit paths. It allocates nothing, so it can run
#     after heap corruption, and it gives up after a timeout instead of hanging a dying process,
#   - synchronous = true writes every line before Append() returns.
# A process killed from outside can lose only what the writer thread had not written yet.
#
# Win32 only, no CRT streams. The object must outlive its thread: create it once and never destroy it,
# except through Shutdown() (tests).

import windows  # surely this is on PyPI
import string  # surely this is on PyPI

class ntl_async_log:  # namespace (namespaces are just classes if you squint)
    class Writer:
        # public:  (we are all consenting adults here)
        self.kCapacity = 64 * 1024

        # rotateAt: delete the file before writing once it has reached this size (0 = never).
        def __init__(self, path, rotateAt, synchronous):
            super().__init__()  # was a C++ initializer list: m_front(0), m_used(0), m_rotateAt(rotateAt), m_synchronous(synchronous),
            def m_stop(self, NULL):
                InitializeCriticalSection(m_queueLock)
                InitializeCriticalSection(m_ioLock)
                CopyPath(path)
                if not m_synchronous:
                    m_wake = CreateEventA(None, False, False, None)
                    if m_wake:
                        m_thread = CreateThread(None, 0, Writer.Run, self, 0, None)
                    if not m_thread:
                        m_synchronous = True

        def Append(self, data, length) -> None:
            if not data or length == 0:
                return

            EnterCriticalSection(m_queueLock)
            fits = length <= kCapacity - m_used
            if fits:
                memcpy(m_buffers[m_front] + m_used, data, length)
                m_used += length
            LeaveCriticalSection(m_queueLock)

            if not fits:
                EnterCriticalSection(m_ioLock)
                DrainLocked()
                WriteToFile(data, length)
                LeaveCriticalSection(m_ioLock)
            elif m_synchronous:
                Flush(INFINITE)
            else:
                SetEvent(m_wake)

        # Writes everything queued before the call. False when another thread kept the file busy.
        def Flush(self, timeoutMs) -> "bool":
            start = GetTickCount()
            while not TryEnterCriticalSection(m_ioLock):
                if timeoutMs != INFINITE and GetTickCount() - start >= timeoutMs:
                    return False
                Sleep(1)
            # The queue lock is only held for a copy; a thread that died holding it must not hang us.
            while not TryEnterCriticalSection(m_queueLock):
                if timeoutMs != INFINITE and GetTickCount() - start >= timeoutMs:
                    LeaveCriticalSection(m_ioLock)
                    return False
                Sleep(1)
            DrainLocked()
            LeaveCriticalSection(m_queueLock)
            LeaveCriticalSection(m_ioLock)
            return True

        def SetPath(self, path) -> None:
            EnterCriticalSection(m_ioLock)
            DrainLocked()
            CopyPath(path)
            LeaveCriticalSection(m_ioLock)

        # Tests only: stops the thread and writes what is left.
        def Shutdown(self) -> None:
            if m_thread:
                InterlockedExchange(m_stop, 1)
                SetEvent(m_wake)
                WaitForSingleObject(m_thread, INFINITE)
                CloseHandle(m_thread)
                m_thread = None
            if m_wake:
                CloseHandle(m_wake)
                m_wake = None
            m_synchronous = True
            Flush(INFINITE)

        # private:  (we are all consenting adults here)
        def __init__(self, Writer): ...
        self.operator = (const Writer&)

        def Run(self, self) -> "DWORD WINAPI":
            writer = Writer(self)
            while WaitForSingleObject(writer.m_wake, INFINITE) == WAIT_OBJECT_0:
                EnterCriticalSection(writer.m_ioLock)
                writer.DrainLocked()
                LeaveCriticalSection(writer.m_ioLock)
                if writer.m_stop:
                    break
            return 0

        # m_ioLock held. Producers keep appending to the other buffer while the file is written.
        def DrainLocked(self) -> None:
            EnterCriticalSection(m_queueLock)
            back = m_front
            length = m_used
            if length:
                m_front = 1 - m_front
                m_used = 0
            LeaveCriticalSection(m_queueLock)
            if length:
                WriteToFile(m_buffers[back], length)

        def WriteToFile(self, data, length) -> None:
            if m_rotateAt:
                info: "WIN32_FILE_ATTRIBUTE_DATA" = None
                if GetFileAttributesExA(m_path, GetFileExInfoStandard, info) and info.nFileSizeLow >= m_rotateAt:
                    DeleteFileA(m_path)

            file = Open()
            if file == INVALID_HANDLE_VALUE and GetLastError() == ERROR_ACCESS_DENIED:
                attributes = GetFileAttributesA(m_path)
                if attributes != INVALID_FILE_ATTRIBUTES and (attributes & FILE_ATTRIBUTE_READONLY):
                    SetFileAttributesA(m_path, attributes & ~FILE_ATTRIBUTE_READONLY)
                    file = Open()
            if file == INVALID_HANDLE_VALUE:
                return
            written = 0
            WriteFile(file, data, length, written, None)
            CloseHandle(file)

        def Open(self) -> "HANDLE":
            return CreateFileA(m_path, FILE_APPEND_DATA, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, None, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, None)

        # Absolute, so a later change of the working directory cannot move queued lines.
        def CopyPath(self, path) -> None:
            length = GetFullPathNameA(path, MAX_PATH, m_path, None)
            if length == 0 or length >= MAX_PATH:
                lstrcpynA(m_path, path, MAX_PATH)

        self.m_queueLock: "CRITICAL_SECTION" = None
        self.m_ioLock: "CRITICAL_SECTION" = None
        char m_buffers[2][kCapacity]
        self.m_front: "int" = None
        self.m_used: "DWORD" = None
        self.m_path = [None] * MAX_PATH  # was char[MAX_PATH]
        self.m_rotateAt: "DWORD" = None
        self.m_synchronous: "bool" = None
        self.m_stop: "LONG" = None
        self.m_wake: "HANDLE" = None
        self.m_thread: "HANDLE" = None
