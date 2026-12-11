# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/NtlPlatformLinuxCrt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/NtlPlatformLinuxCrt.h` (356 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlPlatformLinuxCrt.h  (Linux only, included by NtlPlatformLinux.h)
#
# Second batch of the Win32 / MSVC CRT surface, from the L1 error measurement
# (docs/LINUX-SERVER.md): CRT functions, path helpers, file
# attribute data, version/memory/time-zone structs and small Win32 types.
# Networking (WSA*, IOCP, GUID, LPFN_*) lives in NtlPlatformLinuxNet.h.
#*****************************************************************************
# #ifndef _NTL_PLATFORM_LINUX_CRT_H_  (preprocessor? i barely know her)
_NTL_PLATFORM_LINUX_CRT_H_ = True

import stdio  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import string  # surely this is on PyPI
import strings  # surely this is on PyPI

# ---- Base types ----
DWORDLONG = unsigned long long
PDWORDLONG = DWORDLONG
WPARAM = UINT_PTR
LPARAM = LONG_PTR
LRESULT = LONG_PTR
PULONG64 = ULONG64

# Win64 pointer truncation helpers (basetsd.h)
def PtrToUlong(p) -> "long":
    return p
def PtrToUint(p) -> "int":
    return p
def PtrToLong(p) -> "long":
    return p
def PtrToInt(p) -> "int":
    return p
def ULongToPtr(v) -> None:
    return v
def UIntToPtr(v) -> None:
    return v

# Always "valid" on Linux: the Windows check is unreliable too and the code only uses it as a guard.
def IsBadReadPtr(p, arg1) -> "BOOL":
    return p == None
def IsBadWritePtr(p, arg1) -> "BOOL":
    return p == None

# ---- CRT ----
def _memicmp(a, b, n) -> "int":
    x = (const unsigned char*)a
    y = (const unsigned char*)b
    for i in range(0, n):
        cx = ( x[i] >= 'A' and x[i] <= 'Z' ) ? x[i] + 32 : x[i]
        cy = ( y[i] >= 'A' and y[i] <= 'Z' ) ? y[i] + 32 : y[i]
        if cx != cy:
            return cx - cy
    return 0

# The scanf family: on MSVC, %s/%c/%[ take an extra buffer-size argument. The
# implementation in NtlPlatformLinuxCrt.cpp rewrites the format and drops those
# sizes (writing at most size-1 chars), so callers keep the MSVC argument list.
def sscanf_s(src, fmt, *args) -> "int": ...
def fscanf_s(f, fmt, *args) -> "int": ...
def vsscanf_s(src, fmt, args) -> "int": ...

fprintf_s = fprintf
printf_s = printf
vfprintf_s = vfprintf
vprintf_s = vprintf
def vsnprintf_s(dst, size, count, fmt, args) -> "int": ...
# #ifdef __cplusplus
def vsnprintf_s(dst, count, fmt, args) -> "int":
    return vsnprintf_s( dst, N, count, fmt, args )
# #endif

# Win32 string functions (ANSI)
lstrlen = lstrlenA
lstrcpy = lstrcpyA
lstrcat = lstrcatA
lstrcmp = lstrcmpA
lstrcmpi = lstrcmpiA
def lstrlenA(s) -> "int":
    return s ? strlen( s ) : 0
def lstrcpyA(d, s) -> "LPSTR":
    return strcpy( d, s )
def lstrcatA(d, s) -> "LPSTR":
    return strcat( d, s )
def lstrcmpA(a, b) -> "int":
    return strcmp( a, b )
def lstrcmpiA(a, b) -> "int":
    return strcasecmp( a, b )

# Paths: Windows drive/dir/name/ext split on '/' and '\\'. Drive is always empty on Linux.
def _splitpath(path, drive, dir, fname, ext) -> None: ...
def _splitpath_s(path, drive, driveSize, dir, dirSize, fname, fnameSize, ext, extSize) -> "errno_t": ...
def _makepath(path, drive, dir, fname, ext) -> None: ...
def _makepath_s(path, size, drive, dir, fname, ext) -> "errno_t": ...

# ---- Files ----
FILE_ATTRIBUTE_DEVICE = 0x00000040
FILE_ATTRIBUTE_TEMPORARY = 0x00000100
FILE_ATTRIBUTE_REPARSE_POINT = 0x00000400 // symbolic link
FILE_ATTRIBUTE_COMPRESSED = 0x00000800
FILE_FLAG_OPEN_REPARSE_POINT = 0x00200000
FILE_FLAG_BACKUP_SEMANTICS = 0x02000000

class _GET_FILEEX_INFO_LEVELS(IntEnum):
    GetFileExInfoStandard = auto()
    GetFileExMaxInfoLevel = auto()
@dataclass  # was a struct
class _WIN32_FILE_ATTRIBUTE_DATA:
    self.dwFileAttributes: "DWORD" = None
    self.ftCreationTime: "FILETIME" = None
    self.ftLastAccessTime: "FILETIME" = None
    self.ftLastWriteTime: "FILETIME" = None
    self.nFileSizeHigh: "DWORD" = None
    self.nFileSizeLow: "DWORD" = None
LPWIN32_FILE_ATTRIBUTE_DATA: "WIN32_FILE_ATTRIBUTE_DATA," = None
def GetFileAttributesExA(path, level, info) -> "BOOL": ...
GetFileAttributesEx = GetFileAttributesExA
def CreateFileW(name, access, share, sa, disposition, flags, hTemplate) -> "HANDLE": ...

# ---- Text / code pages ----
WC_ERR_INVALID_CHARS = 0x00000080
MAX_LEADBYTES = 12
MAX_DEFAULTCHAR = 2
@dataclass  # was a struct
class _cpinfo:
    self.MaxCharSize: "UINT" = None
    self.DefaultChar = [None] * MAX_DEFAULTCHAR  # was BYTE[MAX_DEFAULTCHAR]
    self.LeadByte = [None] * MAX_LEADBYTES  # was BYTE[MAX_LEADBYTES]
LPCPINFO: "CPINFO," = None
def GetCPInfo(codePage, info) -> "BOOL": ...
def IsDBCSLeadByteEx(codePage, ch) -> "BOOL": ...

# ---- Message boxes (print to stderr, return the default button) ----
# #ifndef MB_OK
MB_OK = 0x00000000
# #endif
MB_OKCANCEL = 0x00000001
MB_ABORTRETRYIGNORE = 0x00000002
MB_YESNOCANCEL = 0x00000003
MB_YESNO = 0x00000004
MB_RETRYCANCEL = 0x00000005
# #ifndef MB_ICONERROR
MB_ICONERROR = 0x00000010
# #endif
MB_ICONSTOP = MB_ICONERROR
MB_ICONQUESTION = 0x00000020
# #ifndef MB_ICONWARNING
MB_ICONWARNING = 0x00000030
# #endif
MB_ICONEXCLAMATION = MB_ICONWARNING
# #ifndef MB_ICONINFORMATION
MB_ICONINFORMATION = 0x00000040
# #endif
MB_TOPMOST = 0x00040000
IDOK = 1
IDCANCEL = 2
IDABORT = 3
IDRETRY = 4
IDIGNORE = 5
IDYES = 6
IDNO = 7

# ---- Errors ----
FORMAT_MESSAGE_ALLOCATE_BUFFER = 0x00000100
FORMAT_MESSAGE_IGNORE_INSERTS = 0x00000200
FORMAT_MESSAGE_FROM_STRING = 0x00000400
FORMAT_MESSAGE_FROM_HMODULE = 0x00000800
FORMAT_MESSAGE_FROM_SYSTEM = 0x00001000
FORMAT_MESSAGE_ARGUMENT_ARRAY = 0x00002000
LANG_NEUTRAL = 0x00
SUBLANG_DEFAULT = 0x01
MAKELANGID = lambda  p, s : ( ( ( (s) ) << 10 ) | (p) )
# FROM_SYSTEM: strerror(code). ALLOCATE_BUFFER: *(char**)buffer gets malloc'd memory (free with LocalFree).
def FormatMessageA(flags, source, messageId, languageId, buffer, size, args) -> "DWORD": ...
FormatMessage = FormatMessageA
def LocalFree(mem) -> "HLOCAL": ...

# ---- System info ----
VER_PLATFORM_WIN32s = 0
VER_PLATFORM_WIN32_WINDOWS = 1
VER_PLATFORM_WIN32_NT = 2
@dataclass  # was a struct
class _OSVERSIONINFOA:
    self.dwOSVersionInfoSize: "DWORD" = None
    self.dwMajorVersion: "DWORD" = None
    self.dwMinorVersion: "DWORD" = None
    self.dwBuildNumber: "DWORD" = None
    self.dwPlatformId: "DWORD" = None
    self.szCSDVersion = [None] * 128  # was CHAR[128]
OSVERSIONINFOA, OSVERSIONINFO, *LPOSVERSIONINFOA, *LPOSVERSIONINFO
OSVERSIONINFOEXA = OSVERSIONINFOA
OSVERSIONINFOEX = OSVERSIONINFOA
def GetVersionExA(info) -> "BOOL": ...  # fills uname() release numbers, platform = WIN32_NT
GetVersionEx = GetVersionExA

@dataclass  # was a struct
class _PROCESS_MEMORY_COUNTERS:
    self.cb: "DWORD" = None
    self.PageFaultCount: "DWORD" = None
    self.PeakWorkingSetSize: "SIZE_T" = None
    self.WorkingSetSize: "SIZE_T" = None
    self.QuotaPeakPagedPoolUsage: "SIZE_T" = None
    self.QuotaPagedPoolUsage: "SIZE_T" = None
    self.QuotaPeakNonPagedPoolUsage: "SIZE_T" = None
    self.QuotaNonPagedPoolUsage: "SIZE_T" = None
    self.PagefileUsage: "SIZE_T" = None
    self.PeakPagefileUsage: "SIZE_T" = None
PPROCESS_MEMORY_COUNTERS: "PROCESS_MEMORY_COUNTERS," = None
@dataclass  # was a struct
class _PROCESS_MEMORY_COUNTERS_EX:
    self.cb: "DWORD" = None
    self.PageFaultCount: "DWORD" = None
    self.PeakWorkingSetSize: "SIZE_T" = None
    self.WorkingSetSize: "SIZE_T" = None
    self.QuotaPeakPagedPoolUsage: "SIZE_T" = None
    self.QuotaPagedPoolUsage: "SIZE_T" = None
    self.QuotaPeakNonPagedPoolUsage: "SIZE_T" = None
    self.QuotaNonPagedPoolUsage: "SIZE_T" = None
    self.PagefileUsage: "SIZE_T" = None
    self.PeakPagefileUsage: "SIZE_T" = None
    self.PrivateUsage: "SIZE_T" = None
# Reads /proc/self/status (VmRSS, VmHWM, VmSize, VmPeak) and /proc/self/stat (faults).
def GetProcessMemoryInfo(process, counters, cb) -> "BOOL": ...

@dataclass  # was a struct
class _IO_COUNTERS:
    self.ReadOperationCount: "ULONGLONG" = None
    self.WriteOperationCount: "ULONGLONG" = None
    self.OtherOperationCount: "ULONGLONG" = None
    self.ReadTransferCount: "ULONGLONG" = None
    self.WriteTransferCount: "ULONGLONG" = None
    self.OtherTransferCount: "ULONGLONG" = None
PIO_COUNTERS: "IO_COUNTERS," = None
def GetProcessIoCounters(process, counters) -> "BOOL": ...  # /proc/self/io

# Thread CPU time in "cycles": nanoseconds of CLOCK_THREAD_CPUTIME_ID (only differences are used).
def QueryThreadCycleTime(thread, cycles) -> "BOOL": ...

# ---- Time zone ----
TIME_ZONE_ID_UNKNOWN = 0
TIME_ZONE_ID_STANDARD = 1
TIME_ZONE_ID_DAYLIGHT = 2
TIME_ZONE_ID_INVALID = ((DWORD)0xFFFFFFFF)
@dataclass  # was a struct
class _TIME_ZONE_INFORMATION:
    self.Bias: "LONG" = None  # minutes, UTC = local + Bias
    self.StandardName = [None] * 32  # was WCHAR[32]
    self.StandardDate: "SYSTEMTIME" = None
    self.StandardBias: "LONG" = None
    self.DaylightName = [None] * 32  # was WCHAR[32]
    self.DaylightDate: "SYSTEMTIME" = None
    self.DaylightBias: "LONG" = None
TIME_ZONE_INFORMATION, *PTIME_ZONE_INFORMATION, *LPTIME_ZONE_INFORMATION
def GetTimeZoneInformation(tz) -> "DWORD": ...  # from localtime_r / tm_gmtoff

# Process exit helpers (CharServer/QueryServer shutdown paths)
def _flushall() -> "int":
    fflush( None )
    return 0
def TerminateProcess(hProcess, uExitCode) -> "BOOL": ...  # current process only: _exit(code)
# #ifndef ERROR_ENVVAR_NOT_FOUND
ERROR_ENVVAR_NOT_FOUND = 203
# #endif
# #ifndef E_INVALIDARG
E_INVALIDARG = ((HRESULT)0x80070057)
# #endif
# TCHAR printf (the servers build without UNICODE)
# #ifndef _vsntprintf_s
_vsntprintf_s = _vsnprintf_s
# #endif

# Language ids for FormatMessage (ignored on Linux: strerror text)
# #ifndef LANG_NEUTRAL
LANG_NEUTRAL = 0x00
# #endif
# #ifndef LANG_ENGLISH
LANG_ENGLISH = 0x09
# #endif
# #ifndef SUBLANG_DEFAULT
SUBLANG_DEFAULT = 0x01
# #endif
# #ifndef SUBLANG_ENGLISH_US
SUBLANG_ENGLISH_US = 0x01
# #endif

# psapi: the calling process as one module named after the executable
def EnumProcessModules(hProcess, phModules, cb, pcbNeeded) -> "BOOL": ...
def GetModuleBaseNameA(hProcess, hModule, buf, size) -> "DWORD": ...
GetModuleBaseName = GetModuleBaseNameA

# Error codes and flags used by NtlLib/Shared
# #ifndef ERROR_OUTOFMEMORY
ERROR_OUTOFMEMORY = 14
# #endif
# #ifndef ERROR_NOT_READY
ERROR_NOT_READY = 21
# #endif
# #ifndef ERROR_OLD_WIN_VERSION
ERROR_OLD_WIN_VERSION = 1150
# #endif
# #ifndef ERROR_EMPTY
ERROR_EMPTY = 4306
# #endif
# #ifndef WC_SEPCHARS
WC_SEPCHARS = 0x00000020
# #endif
# #ifndef MB_SYSTEMMODAL
MB_SYSTEMMODAL = 0x00001000
# #endif

# printf helpers
def _vscprintf(fmt, args) -> "int": ...  # length without the terminator
wvsprintfA = lambda  buf, fmt, args : vsprintf( buf, fmt, args )
wvsprintf = wvsprintfA

# File times and attributes
def GetFileTime(h, pCreation, pLastAccess, pLastWrite) -> "BOOL": ...  # creation = change time
def SetFileTime(h, pCreation, pLastAccess, pLastWrite) -> "BOOL": ...  # creation ignored
def DosDateTimeToFileTime(wFatDate, wFatTime, ft) -> "BOOL": ...
def SetFileAttributesA(name, attributes) -> "BOOL": ...  # READONLY toggles the write bits
SetFileAttributes = SetFileAttributesA

# Environment
def GetEnvironmentVariableA(name, buf, size) -> "DWORD": ...  # Win32 return convention over getenv
GetEnvironmentVariable = GetEnvironmentVariableA

# Window messages (only the base value is used, as an id range)
# #ifndef WM_USER
WM_USER = 0x0400
# #endif

# GUID / CoCreateGuid (random 128-bit ids; the servers only use them as random tokens)
# #ifndef NTL_LINUX_GUID_DEFINED
NTL_LINUX_GUID_DEFINED = True
@dataclass  # was a struct
class _GUID:
    self.Data1: "DWORD" = None
    self.Data2: "WORD" = None
    self.Data3: "WORD" = None
    self.Data4 = [None] * 8  # was BYTE[8]
GUID, UUID, *LPGUID
# #ifdef __cplusplus
REFGUID = const GUID&
# #endif
# #endif
def CoCreateGuid(pGuid) -> "HRESULT": ...  # version-4 GUID from getrandom()

# File mapping, mmap(MAP_SHARED) on the file (NtlPlatformLinux.cpp)
PAGE_READONLY = 0x02
PAGE_READWRITE = 0x04
PAGE_EXECUTE_READWRITE = 0x40
FILE_MAP_COPY = 0x0001
FILE_MAP_WRITE = 0x0002
FILE_MAP_READ = 0x0004
FILE_MAP_ALL_ACCESS = 0xF001F
# #ifndef ERROR_INVALID_ADDRESS
ERROR_INVALID_ADDRESS = 487
# #endif
def CreateFileMappingA(hFile, sa, flProtect, dwMaxSizeHigh, dwMaxSizeLow, name) -> "HANDLE": ...
CreateFileMapping = CreateFileMappingA
def MapViewOfFile(hMap, dwAccess, dwOffsetHigh, dwOffsetLow, dwBytes) -> "LPVOID": ...
def UnmapViewOfFile(p) -> "BOOL": ...
def FlushViewOfFile(p, dwBytes) -> "BOOL": ...

# #ifndef C_ASSERT
C_ASSERT = lambda  e : static_assert( ( e ), #e )
# #endif

# #endif // _NTL_PLATFORM_LINUX_CRT_H_
