# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/Msjexhnd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/Msjexhnd.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __MSJEXHND_H__  (preprocessor? i barely know her)
__MSJEXHND_H__ = True

import imagehlp  # surely this is on PyPI
import stdio  # surely this is on PyPI

# core
from NtlCoreUtil import *  # noqa: F403 (it is fine)


class MSJExceptionHandler:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetLogFileName(self, pszLogFileName) -> None: ...

    # typedef void (*APPLICATION_FILTER)( PEXCEPTION_POINTERS pExceptionInfo )
    def SetApplicationFilter(self, pApplicationFilter) -> None: ...

    # private:  (we are all consenting adults here)

    # entry point where control comes on an unhandled exception
    def MSJUnhandledExceptionFilter(self, pExceptionInfo) -> "LONG WINAPI": ...

    # where report info is extracted and generated
    def GenerateExceptionReport(self, pExceptionInfo) -> None: ...

    # Helper functions
    def GetExceptionString(self, dwCode) -> "LPTSTR": ...
    def GetLogicalAddress(self, addr, szModule, len, section, offset) -> "BOOL": ...
    def IntelStackWalk(self, pContext) -> None: ...
    # #if 1
    def ImagehlpStackWalk(self, pContext) -> None: ...
    # #endif
    def _tprintf(self, format, *args) -> "int __cdecl": ...

    # #if 1
    def InitImagehlpFunctions(self) -> "BOOL": ...
    # #endif

    # Variables used by the class
    self.m_szLogFileName = [None] * NTL_MAX_DIR_PATH  # was TCHAR[NTL_MAX_DIR_PATH]
    self.m_previousFilter: "LPTOP_LEVEL_EXCEPTION_FILTER" = None
    self.m_pReportFile: "FILE" = None
    self.m_pApplicationFilter: "APPLICATION_FILTER" = None

    # #if 1
    # Make typedefs for some IMAGEHLP.DLL functions so that we can use them
    # with GetProcAddress
    # typedef BOOL (__stdcall * SYMINITIALIZEPROC)( HANDLE, LPSTR, BOOL )
    # typedef BOOL (__stdcall *SYMCLEANUPPROC)( HANDLE )

    # #if defined(_WIN64)
    # typedef BOOL (__stdcall * STACKWALKPROC)
    ( DWORD, HANDLE, HANDLE, LPSTACKFRAME64, LPVOID, PREAD_PROCESS_MEMORY_ROUTINE64,PFUNCTION_TABLE_ACCESS_ROUTINE64, PGET_MODULE_BASE_ROUTINE64, PTRANSLATE_ADDRESS_ROUTINE64 )

    # typedef LPVOID (__stdcall *SYMFUNCTIONTABLEACCESSPROC)( HANDLE, DWORD64 )

    # typedef DWORD64 (__stdcall *SYMGETMODULEBASEPROC)( HANDLE, DWORD64 )

    # typedef BOOL (__stdcall *SYMGETSYMFROMADDRPROC)
    ( HANDLE, DWORD64, PDWORD64, PIMAGEHLP_SYMBOL64 )
    # #else
    # typedef BOOL (__stdcall * STACKWALKPROC)
    ( DWORD, HANDLE, HANDLE, LPSTACKFRAME, LPVOID, PREAD_PROCESS_MEMORY_ROUTINE,PFUNCTION_TABLE_ACCESS_ROUTINE, PGET_MODULE_BASE_ROUTINE, PTRANSLATE_ADDRESS_ROUTINE )

    # typedef LPVOID (__stdcall *SYMFUNCTIONTABLEACCESSPROC)( HANDLE, DWORD )

    # typedef DWORD (__stdcall *SYMGETMODULEBASEPROC)( HANDLE, DWORD )

    # typedef BOOL (__stdcall *SYMGETSYMFROMADDRPROC)
    ( HANDLE, DWORD, PDWORD, PIMAGEHLP_SYMBOL )
    # #endif

    self._SymInitialize: "SYMINITIALIZEPROC" = None
    self._SymCleanup: "SYMCLEANUPPROC" = None
    self._StackWalk: "STACKWALKPROC" = None
    self._SymFunctionTableAccess: "SYMFUNCTIONTABLEACCESSPROC" = None
    self._SymGetModuleBase: "SYMGETMODULEBASEPROC" = None
    self._SymGetSymFromAddr: "SYMGETSYMFROMADDRPROC" = None

    # #endif




g_MSJExceptionHandler: "MSJExceptionHandler" = None  #  global instance of class

# #endif
