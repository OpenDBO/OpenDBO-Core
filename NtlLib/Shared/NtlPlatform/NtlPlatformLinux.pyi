# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/NtlPlatformLinux.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/NtlPlatformLinux.h` (948 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlPlatformLinux.h
#
# Linux implementation of the Win32 / MSVC surface used by the server.
# Include NtlPlatform.h (or any linux_shim header), not this file.
#
# Rules:
#  - Every type keeps the Windows size: DWORD and LONG are 32-bit here even
#    though `long` is 64-bit on Linux. Packets and tables depend on it.
#  - WCHAR is char16_t (2 bytes, UTF-16, same layout as Windows). Wide string
#    helpers live in NtlWide.h.
#  - Only what the server uses is implemented. Add more when the Linux build
#    asks for it (scripts/linux/classify-errors.py lists what is missing).
#*****************************************************************************
# #ifndef _NTL_PLATFORM_LINUX_H_  (preprocessor? i barely know her)
_NTL_PLATFORM_LINUX_H_ = True

# #if defined(_WIN32)
# #error "NtlPlatformLinux.h is for non-Windows builds only"
# #endif

import stdint  # surely this is on PyPI
import stddef  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import strings  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import errno  # surely this is on PyPI
import time  # surely this is on PyPI
import ctype  # surely this is on PyPI
import math  # surely this is on PyPI
import limits  # surely this is on PyPI
import float  # surely this is on PyPI
import assert  # surely this is on PyPI
import unistd  # surely this is on PyPI
import fcntl  # surely this is on PyPI
import pthread  # surely this is on PyPI
import sched  # surely this is on PyPI
import sys.types  # surely this is on PyPI
import sys.stat  # surely this is on PyPI
import sys.time  # surely this is on PyPI
import sys.socket  # surely this is on PyPI
import sys.ioctl  # surely this is on PyPI
import netinet.in  # surely this is on PyPI
import netinet.tcp  # surely this is on PyPI
import arpa.inet  # surely this is on PyPI
import netdb  # surely this is on PyPI

# #ifdef __cplusplus
import type_traits  # surely this is on PyPI
import algorithm  # surely this is on PyPI
# #endif

#-----------------------------------------------------------------------------
# Calling conventions, MSVC keywords and attributes
#-----------------------------------------------------------------------------
WINAPI = True
APIENTRY = True
CALLBACK = True
__stdcall = True
__cdecl = True
__fastcall = True
__thiscall = True
__clrcall = True
IN = True
OUT = True
OPTIONAL = True
CONST = const
FAR = True
NEAR = True

__forceinline = inline __attribute__((always_inline))
__int64 = long long
__int32 = int
__int16 = short
__int8 = char
__noop = ((void)0)
__assume = lambda x: ((void)0)
__debugbreak = lambda : __builtin_trap()

# __declspec(x) -> NTL_DECLSPEC_x, so each attribute maps to its GCC/Clang form.
__declspec = lambda x: NTL_DECLSPEC_##x
NTL_DECLSPEC_dllexport = __attribute__((visibility("default")))
NTL_DECLSPEC_dllimport = True
NTL_DECLSPEC_novtable = True
NTL_DECLSPEC_noinline = __attribute__((noinline))
NTL_DECLSPEC_noreturn = __attribute__((noreturn))
NTL_DECLSPEC_nothrow = __attribute__((nothrow))
NTL_DECLSPEC_thread = thread_local
NTL_DECLSPEC_selectany = __attribute__((weak))
NTL_DECLSPEC_naked = __attribute__((naked))
NTL_DECLSPEC_deprecated = __attribute__((deprecated))
NTL_DECLSPEC_align = lambda n: __attribute__((aligned(n)))
NTL_DECLSPEC_property = lambda ...: None
NTL_DECLSPEC_uuid = lambda ...: None

UNREFERENCED_PARAMETER = lambda P: ((P))
DBG_UNREFERENCED_PARAMETER = lambda P: ((P))
DBG_UNREFERENCED_LOCAL_VARIABLE = lambda V: ((V))

#-----------------------------------------------------------------------------
# Base types (Windows LLP64 sizes; 64-bit types are long long like unsigned __int64)
#-----------------------------------------------------------------------------
BOOL = int
BOOLEAN = uint8_t
BYTE = uint8_t
WORD = uint16_t
DWORD = uint32_t
LONG = int32_t
ULONG = uint32_t
SHORT = int16_t
USHORT = uint16_t
CHAR = char
UCHAR = unsigned char
INT = int
UINT = unsigned int
FLOAT = float
DOUBLE = double
INT8 = int8_t
UINT8 = uint8_t
INT16 = int16_t
UINT16 = uint16_t
INT32 = int32_t
UINT32 = uint32_t
INT64 = long long
UINT64 = unsigned long long
LONG32 = int32_t
ULONG32 = uint32_t
DWORD32 = uint32_t
LONG64 = long long
ULONG64 = unsigned long long
DWORD64 = unsigned long long
LONGLONG = long long
ULONGLONG = unsigned long long
INT_PTR = intptr_t
UINT_PTR = uintptr_t
LONG_PTR = intptr_t
ULONG_PTR = uintptr_t
DWORD_PTR = uintptr_t
SIZE_T = size_t
SSIZE_T = intptr_t
HRESULT = LONG
ATOM = WORD
COLORREF = DWORD
LCID = DWORD
ACCESS_MASK = DWORD

# #ifdef __cplusplus
WCHAR = char16_t  # UTF-16, 2 bytes like Windows (see NtlWide.h)
# #else
WCHAR = uint16_t
# #endif
TCHAR = char  # projects are built with CharacterSet=MultiByte
_TCHAR = char
_TUCHAR = unsigned char

VOID = void
PVOID = void
LPVOID = void
LPCVOID = const void
PCHAR = CHAR
LPSTR = CHAR
PSTR = CHAR
LPCSTR = const CHAR
PCSTR = const CHAR
LPWSTR = WCHAR
PWSTR = WCHAR
LPCWSTR = const WCHAR
PCWSTR = const WCHAR
PWCHAR = WCHAR
LPTSTR = TCHAR
LPCTSTR = const TCHAR
PBYTE = BYTE
LPBYTE = BYTE
PWORD = WORD
LPWORD = WORD
PDWORD = DWORD
LPDWORD = DWORD
PLONG = LONG
LPLONG = LONG
PULONG = ULONG
PINT = INT
LPINT = INT
PUINT = UINT
PBOOL = BOOL
LPBOOL = BOOL
PFLOAT = FLOAT
PSIZE_T = SIZE_T
PULONG_PTR = ULONG_PTR
PLONGLONG = LONGLONG
PULONGLONG = ULONGLONG

HANDLE = void
PHANDLE = HANDLE
LPHANDLE = HANDLE
HMODULE = void
HINSTANCE = void
HWND = void
HKEY = void
HGLOBAL = void
HLOCAL = void
FARPROC = void

# #ifndef TRUE
TRUE = 1
# #endif
# #ifndef FALSE
FALSE = 0
# #endif
# #ifndef NULL
NULL = 0
# #endif

MAX_PATH = 260
_MAX_PATH = 260
_MAX_DRIVE = 3
_MAX_DIR = 256
_MAX_FNAME = 256
_MAX_EXT = 256
INFINITE = 0xFFFFFFFF
INVALID_HANDLE_VALUE = ((intptr_t)-1)
INVALID_FILE_SIZE = ((DWORD)0xFFFFFFFF)
INVALID_FILE_ATTRIBUTES = ((DWORD)-1)
INVALID_SET_FILE_POINTER = ((DWORD)-1)

MAXBYTE = 0xff
MAXWORD = 0xffff
MAXDWORD = 0xffffffff
MAXCHAR = 0x7f
MAXSHORT = 0x7fff
MAXLONG = 0x7fffffff
MINCHAR = 0x80
MINSHORT = 0x8000
MINLONG = 0x80000000
MAXLONGLONG = (0x7fffffffffffffff)
MAXINT_PTR = INTPTR_MAX
MAXUINT_PTR = UINTPTR_MAX
MAXUINT8 = ((UINT8)~((UINT8)0))
MAXUINT16 = ((UINT16)~((UINT16)0))
MAXUINT32 = ((UINT32)~((UINT32)0))
MAXUINT64 = ((UINT64)~((UINT64)0))
MAXINT32 = ((MAXUINT32 >> 1))
MAXINT64 = ((MAXUINT64 >> 1))
_I64_MAX = INT64_MAX
_I64_MIN = INT64_MIN
_UI64_MAX = UINT64_MAX
_I32_MAX = INT32_MAX
_UI32_MAX = UINT32_MAX

S_OK = ((HRESULT)0)
S_FALSE = ((HRESULT)1)
E_FAIL = ((HRESULT)0x80004005)
SUCCEEDED = lambda hr: (((hr)) >= 0)
FAILED = lambda hr: (((hr)) < 0)

LOBYTE = lambda w: ((((w)) & 0xff))
HIBYTE = lambda w: (((((w)) >> 8) & 0xff))
LOWORD = lambda l: ((((l)) & 0xffff))
HIWORD = lambda l: (((((l)) >> 16) & 0xffff))
MAKEWORD = lambda a, b: ((((((a)) & 0xff)) | (((((b)) & 0xff))) << 8))
MAKELONG = lambda a, b: ((((((a)) & 0xffff)) | (((((b)) & 0xffff))) << 16))
MAKELPARAM = lambda l, h: (MAKELONG(l, h))

ZeroMemory = lambda d, n: memset((d), 0, (n))
SecureZeroMemory = lambda d, n: memset((d), 0, (n))
FillMemory = lambda d, n, f: memset((d), (f), (n))
CopyMemory = lambda d, s, n: memcpy((d), (s), (n))
MoveMemory = lambda d, s, n: memmove((d), (s), (n))
RtlZeroMemory = ZeroMemory
RtlCopyMemory = CopyMemory

# #ifdef __cplusplus
# template <typename T, size_t N> char (&NtlCountOfHelper(T (&)[N]))[N]  (duck typing has entered the chat)
_countof = lambda a: (len(NtlCountOfHelper(a)))
ARRAYSIZE = lambda a: _countof(a)
# #else
_countof = lambda a: (len(a) / len((a)[0]))
# #endif

class _LARGE_INTEGER:
    struct
    struct
    self.QuadPart: "LONGLONG" = None
PLARGE_INTEGER: "LARGE_INTEGER," = None

class _ULARGE_INTEGER:
    struct
    struct
    self.QuadPart: "ULONGLONG" = None
PULARGE_INTEGER: "ULARGE_INTEGER," = None

@dataclass  # was a struct
class _FILETIME:
    self.dwLowDateTime: "DWORD" = None
    self.dwHighDateTime: "DWORD" = None
FILETIME, *PFILETIME, *LPFILETIME

@dataclass  # was a struct
class _SYSTEMTIME:
    self.wYear: "WORD" = None
    self.wMonth: "WORD" = None
    self.wDayOfWeek: "WORD" = None
    self.wDay: "WORD" = None
    self.wHour: "WORD" = None
    self.wMinute: "WORD" = None
    self.wSecond: "WORD" = None
    self.wMilliseconds: "WORD" = None
SYSTEMTIME, *PSYSTEMTIME, *LPSYSTEMTIME

@dataclass  # was a struct
class _SYSTEM_INFO:
    self.wProcessorArchitecture: "WORD" = None
    self.wReserved: "WORD" = None
    self.dwPageSize: "DWORD" = None
    self.lpMinimumApplicationAddress: "LPVOID" = None
    self.lpMaximumApplicationAddress: "LPVOID" = None
    self.dwActiveProcessorMask: "DWORD_PTR" = None
    self.dwNumberOfProcessors: "DWORD" = None
    self.dwProcessorType: "DWORD" = None
    self.dwAllocationGranularity: "DWORD" = None
    self.wProcessorLevel: "WORD" = None
    self.wProcessorRevision: "WORD" = None
LPSYSTEM_INFO: "SYSTEM_INFO," = None

@dataclass  # was a struct
class _MEMORYSTATUSEX:
    self.dwLength: "DWORD" = None
    self.dwMemoryLoad: "DWORD" = None
    self.ullTotalPhys: "ULONGLONG" = None
    self.ullAvailPhys: "ULONGLONG" = None
    self.ullTotalPageFile: "ULONGLONG" = None
    self.ullAvailPageFile: "ULONGLONG" = None
    self.ullTotalVirtual: "ULONGLONG" = None
    self.ullAvailVirtual: "ULONGLONG" = None
    self.ullAvailExtendedVirtual: "ULONGLONG" = None
LPMEMORYSTATUSEX: "MEMORYSTATUSEX," = None

@dataclass  # was a struct
class _SECURITY_ATTRIBUTES:
    self.nLength: "DWORD" = None
    self.lpSecurityDescriptor: "LPVOID" = None
    self.bInheritHandle: "BOOL" = None
SECURITY_ATTRIBUTES, *PSECURITY_ATTRIBUTES, *LPSECURITY_ATTRIBUTES

@dataclass  # was a struct
class _OVERLAPPED:
    self.Internal: "ULONG_PTR" = None
    self.InternalHigh: "ULONG_PTR" = None
    union
    self.hEvent: "HANDLE" = None
LPOVERLAPPED: "OVERLAPPED," = None

# #ifdef __cplusplus
# extern "C++"  (no idea what this block is)
if True:
    #-----------------------------------------------------------------------------
    # min / max: windows.h macros accept mixed argument types. These templates do
    # the same without being macros (macros would break the C++ standard library).
    # For equal types std::min/std::max stay the better match.
    #-----------------------------------------------------------------------------
    # template <typename A, typename B>  (duck typing has entered the chat)
    def min(a, b) -> "typename std.common_type<A, B>.type":
        T = typename std.common_type<A, B>.type
        return (b < a) ? b : a
    # template <typename A, typename B>  (duck typing has entered the chat)
    def max(a, b) -> "typename std.common_type<A, B>.type":
        T = typename std.common_type<A, B>.type
        return (a < b) ? b : a
# #endif

#-----------------------------------------------------------------------------
# Errors
#-----------------------------------------------------------------------------
ERROR_SUCCESS = 0
NO_ERROR = 0
ERROR_FILE_NOT_FOUND = 2
ERROR_PATH_NOT_FOUND = 3
ERROR_ACCESS_DENIED = 5
ERROR_INVALID_HANDLE = 6
ERROR_NOT_ENOUGH_MEMORY = 8
ERROR_NO_MORE_FILES = 18
ERROR_HANDLE_EOF = 38
ERROR_FILE_EXISTS = 80
ERROR_INVALID_PARAMETER = 87
ERROR_INSUFFICIENT_BUFFER = 122
ERROR_ALREADY_EXISTS = 183
ERROR_IO_PENDING = 997
WAIT_OBJECT_0 = 0x00000000
WAIT_ABANDONED = 0x00000080
WAIT_TIMEOUT = 0x00000102
ERROR_TIMEOUT = 1460
WAIT_FAILED = ((DWORD)0xFFFFFFFF)
STILL_ACTIVE = 259

def GetLastError() -> "DWORD": ...
def SetLastError(dwErrCode) -> None: ...

#-----------------------------------------------------------------------------
# MSVC CRT: narrow strings
#-----------------------------------------------------------------------------
_TRUNCATE = ((size_t)-1)
STRUNCATE = 80
errno_t = int

_stricmp = strcasecmp
_strnicmp = strncasecmp
stricmp = strcasecmp
strnicmp = strncasecmp
_strcmpi = strcasecmp
strcmpi = strcasecmp
_strdup = strdup
_snprintf = snprintf
_vsnprintf = vsnprintf
_atoi64 = lambda s: ((long long)strtoll((s), None, 10))
_strtoi64 = strtoll
_strtoui64 = strtoull
_fileno = fileno
_unlink = unlink
_access = access
_getcwd = getcwd
_chdir = chdir
_rmdir = rmdir
_getpid = getpid
_isnan = isnan
_finite = isfinite
_hypot = hypot
_alloca = alloca
_strlwr = NtlStrLwr
_strupr = NtlStrUpr
strlwr = NtlStrLwr
strupr = NtlStrUpr
strtok_s = strtok_r
_mkdir = lambda p: mkdir((p), 0755)

def NtlStrLwr(s) -> "char": ...
def NtlStrUpr(s) -> "char": ...
def _strlwr_s(s, size_t) -> "errno_t":
    NtlStrLwr( s )
    return 0
def _strupr_s(s, size_t) -> "errno_t":
    NtlStrUpr( s )
    return 0
def _itoa(value, buf, radix) -> "char": ...
def _ltoa(value, buf, radix) -> "char": ...
def _ultoa(value, buf, radix) -> "char": ...
def _i64toa(value, buf, radix) -> "char": ...
def _ui64toa(value, buf, radix) -> "char": ...
def _itoa_s(value, buf, size, radix) -> "errno_t": ...
def _i64toa_s(value, buf, size, radix) -> "errno_t": ...
def _ui64toa_s(value, buf, size, radix) -> "errno_t": ...

def strcpy_s(dst, size, src) -> "errno_t": ...
def strncpy_s(dst, size, src, count) -> "errno_t": ...
def strcat_s(dst, size, src) -> "errno_t": ...
def strncat_s(dst, size, src, count) -> "errno_t": ...
def sprintf_s(dst, size, fmt, printf) -> "int": ...
def vsprintf_s(dst, size, fmt, args) -> "int": ...
def _snprintf_s(dst, size, count, fmt, printf) -> "int": ...
def _vsnprintf_s(dst, size, count, fmt, args) -> "int": ...
def fopen_s(ppFile, name, mode) -> "errno_t": ...
def localtime_s(out, t) -> "errno_t": ...  # MSVC argument order
def gmtime_s(out, t) -> "errno_t": ...
def memcpy_s(dst, dstSize, src, count) -> "errno_t": ...
def memmove_s(dst, dstSize, src, count) -> "errno_t": ...
def _dupenv_s(pBuffer, pSize, name) -> "errno_t": ...
def strnlen_s(s, maxCount) -> "size_t": ...
def _mkgmtime(t) -> "time_t": ...
_time64 = time
_localtime64 = localtime
_localtime64_s = localtime_s
_localtime32_s = localtime_s // __time32_t is time_t here
_gmtime64_s = gmtime_s
_mktime64 = mktime
_mkgmtime64 = _mkgmtime
__time64_t = time_t
__time32_t = time_t

# #ifdef __cplusplus
# extern "C++"  (no idea what this block is)
if True:
    # Array overloads of the *_s functions (MSVC deduces the size from the array).
    def strcpy_s(dst, src) -> "errno_t":
        return strcpy_s( dst, N, src )
    def strncpy_s(dst, src, count) -> "errno_t":
        return strncpy_s( dst, N, src, count )
    def strcat_s(dst, src) -> "errno_t":
        return strcat_s( dst, N, src )
    def strncat_s(dst, src, count) -> "errno_t":
        return strncat_s( dst, N, src, count )
    def vsprintf_s(dst, fmt, args) -> "int":
        return vsprintf_s( dst, N, fmt, args )
    def _vsnprintf_s(dst, count, fmt, args) -> "int":
        return _vsnprintf_s( dst, N, count, fmt, args )
    def _itoa_s(value, buf, radix) -> "errno_t":
        return _itoa_s( value, buf, N, radix )
    def _i64toa_s(value, buf, radix) -> "errno_t":
        return _i64toa_s( value, buf, N, radix )
    def _strlwr_s(s) -> "errno_t":
        NtlStrLwr( s )
        return 0
    def _strupr_s(s) -> "errno_t":
        NtlStrUpr( s )
        return 0
    # template <size_t N, typename... Args> inline int sprintf_s( char (&dst)[N], const char* fmt, Args... args )  (duck typing has entered the chat)
    if True:  # scoped block (python does not have those, so here is an if)
        return sprintf_s( dst, N, fmt, args... )
    # template <size_t N, typename... Args> inline int _snprintf_s( char (&dst)[N], size_t count, const char* fmt, Args... args )  (duck typing has entered the chat)
    if True:  # scoped block (python does not have those, so here is an if)
        return _snprintf_s( dst, N, count, fmt, args... )
# #endif

#-----------------------------------------------------------------------------
# io.h / share.h / sys/stat.h (low-level file descriptors)
#-----------------------------------------------------------------------------
HFILE = int
HFILE_ERROR = ((HFILE)-1)
_O_RDONLY = O_RDONLY
_O_WRONLY = O_WRONLY
_O_RDWR = O_RDWR
_O_APPEND = O_APPEND
_O_CREAT = O_CREAT
_O_TRUNC = O_TRUNC
_O_EXCL = O_EXCL
_O_BINARY = 0
_O_TEXT = 0
_O_NOINHERIT = O_CLOEXEC
_O_SEQUENTIAL = 0
_O_RANDOM = 0
_SH_DENYRW = 0x10
_SH_DENYWR = 0x20
_SH_DENYRD = 0x30
_SH_DENYNO = 0x40
_S_IREAD = S_IRUSR
_S_IWRITE = S_IWUSR
_S_IFDIR = S_IFDIR
_S_IFREG = S_IFREG
def _sopen_s(pfh, name, oflag, shflag, pmode) -> "errno_t": ...  # sharing flags are ignored
_tsopen_s = _sopen_s
def _open(name, oflag, *args) -> "int": ...
_close = close
_read = read
_write = write
_lseek = lseek
_lseeki64 = lseek
_tell = lambda fd: lseek((fd), 0, SEEK_CUR)
_telli64 = lambda fd: lseek((fd), 0, SEEK_CUR)
_commit = fsync
_fdopen = fdopen
_dup = dup
_dup2 = dup2
def _filelength(fd) -> "long": ...

#-----------------------------------------------------------------------------
# tchar.h (CharacterSet=MultiByte: TCHAR is char)
#-----------------------------------------------------------------------------
_T = lambda x: x
_TEXT = lambda x: x
TEXT = lambda x: x
__T = lambda x: x
_tmain = main
_tcslen = strlen
_tcscpy = strcpy
_tcscpy_s = strcpy_s
_tcsncpy = strncpy
_tcsncpy_s = strncpy_s
_tcscat = strcat
_tcscat_s = strcat_s
_tcscmp = strcmp
_tcsicmp = strcasecmp
_tcsncmp = strncmp
_tcsnicmp = strncasecmp
_tcschr = strchr
_tcsrchr = strrchr
_tcsstr = strstr
_tcstok = strtok
_tcstok_s = strtok_r
_tcsdup = strdup
_tcstol = strtol
_tcstoul = strtoul
_tcstod = strtod
_ttoi = atoi
_ttol = atol
_tstoi = atoi
_ttoi64 = _atoi64
_stprintf = sprintf
_stprintf_s = sprintf_s
_sntprintf = snprintf
_sntprintf_s = _snprintf_s
_vstprintf = vsprintf
_vstprintf_s = vsprintf_s
_vsntprintf = vsnprintf
_tprintf = printf
_ftprintf = fprintf
_stscanf = sscanf
_tfopen = fopen
_tfopen_s = fopen_s
_tcsftime = strftime
_tcslwr = NtlStrLwr
_tcsupr = NtlStrUpr
_itot = _itoa
_itot_s = _itoa_s
_istspace = isspace
_istdigit = isdigit
_istalpha = isalpha
_totlower = tolower
_totupper = toupper

#-----------------------------------------------------------------------------
# crtdbg.h
#-----------------------------------------------------------------------------
# Like MSVC crtdbg.h: these exist only in _DEBUG builds (Release servers never ran them)
# #if defined(_DEBUG)
_ASSERT = lambda expr: assert(expr)
_ASSERTE = lambda expr: assert(expr)
_ASSERT_EXPR = lambda expr, msg: assert(expr)
# #else
_ASSERT = lambda expr: ((void)0)
_ASSERTE = lambda expr: ((void)0)
_ASSERT_EXPR = lambda expr, msg: ((void)0)
# #endif
_CRT_WARN = 0
_CRT_ERROR = 1
_CRT_ASSERT = 2
_CRTDBG_ALLOC_MEM_DF = 0x01
_CRTDBG_LEAK_CHECK_DF = 0x20
_CrtSetDbgFlag = lambda f: (0)
_CrtDumpMemoryLeaks = lambda : (0)
_CrtSetReportMode = lambda t, m: (0)
_CrtSetBreakAlloc = lambda n: (0)
_CrtCheckMemory = lambda : (1)
_RPT0 = lambda t, m: ((void)0)
_RPT1 = lambda t, m, a: ((void)0)
_RPT2 = lambda t, m, a, b: ((void)0)

#-----------------------------------------------------------------------------
# Interlocked (32-bit LONG like Windows), full barrier like the Win32 versions
#-----------------------------------------------------------------------------
def InterlockedIncrement(p) -> "LONG":
    return __atomic_add_fetch( p, 1, __ATOMIC_SEQ_CST )
def InterlockedDecrement(p) -> "LONG":
    return __atomic_sub_fetch( p, 1, __ATOMIC_SEQ_CST )
def InterlockedExchange(p, v) -> "LONG":
    return __atomic_exchange_n( p, v, __ATOMIC_SEQ_CST )
def InterlockedExchangeAdd(p, v) -> "LONG":
    return __atomic_fetch_add( p, v, __ATOMIC_SEQ_CST )
def InterlockedCompareExchange(p, v, cmp) -> "LONG":
    __atomic_compare_exchange_n( p, cmp, v, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST )
    return cmp
def InterlockedIncrement64(p) -> "LONG64":
    return __atomic_add_fetch( p, 1, __ATOMIC_SEQ_CST )
def InterlockedDecrement64(p) -> "LONG64":
    return __atomic_sub_fetch( p, 1, __ATOMIC_SEQ_CST )
def InterlockedExchange64(p, v) -> "LONG64":
    return __atomic_exchange_n( p, v, __ATOMIC_SEQ_CST )
def InterlockedExchangeAdd64(p, v) -> "LONG64":
    return __atomic_fetch_add( p, v, __ATOMIC_SEQ_CST )
def InterlockedCompareExchange64(p, v, cmp) -> "LONG64":
    __atomic_compare_exchange_n( p, cmp, v, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST )
    return cmp
def InterlockedExchangePointer(p, v) -> "PVOID":
    return __atomic_exchange_n( p, v, __ATOMIC_SEQ_CST )
def InterlockedCompareExchangePointer(p, v, cmp) -> "PVOID":
    __atomic_compare_exchange_n( p, cmp, v, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST )
    return cmp
# #ifdef __cplusplus
# extern "C++"  (no idea what this block is)
if True:
    # The code also calls these on DWORD / unsigned counters, which MSVC accepts via LONG casts.
    def InterlockedIncrement(p) -> "LONG":
        return InterlockedIncrement( (volatile LONG*)p )
    def InterlockedDecrement(p) -> "LONG":
        return InterlockedDecrement( (volatile LONG*)p )
    def InterlockedExchange(p, v) -> "LONG":
        return InterlockedExchange( (volatile LONG*)p, v )
    def InterlockedExchangeAdd(p, v) -> "LONG":
        return InterlockedExchangeAdd( (volatile LONG*)p, v )
    def InterlockedCompareExchange(p, v, cmp) -> "LONG":
        return InterlockedCompareExchange( (volatile LONG*)p, v, cmp )
# #endif
MemoryBarrier = lambda : __atomic_thread_fence(__ATOMIC_SEQ_CST)
YieldProcessor = lambda : __builtin_ia32_pause()

#-----------------------------------------------------------------------------
# Critical sections (recursive, like Win32)
#-----------------------------------------------------------------------------
@dataclass  # was a struct
class _CRITICAL_SECTION:
    self.mutex: "pthread_mutex_t" = None
CRITICAL_SECTION, *LPCRITICAL_SECTION, *PCRITICAL_SECTION

def InitializeCriticalSection(cs) -> None: ...
def InitializeCriticalSectionAndSpinCount(cs, dwSpinCount) -> "BOOL": ...
def InitializeCriticalSectionEx(cs, dwSpinCount, flags) -> "BOOL": ...
def DeleteCriticalSection(cs) -> None: ...
def EnterCriticalSection(cs) -> None:
    pthread_mutex_lock( cs.mutex )
def LeaveCriticalSection(cs) -> None:
    pthread_mutex_unlock( cs.mutex )
def TryEnterCriticalSection(cs) -> "BOOL":
    return pthread_mutex_trylock( cs.mutex ) == 0

#-----------------------------------------------------------------------------
# Time
#-----------------------------------------------------------------------------
def GetTickCount() -> "DWORD": ...  # ms since an arbitrary start, wraps at 2^32 like Windows
def GetTickCount64() -> "ULONGLONG": ...
def timeGetTime() -> "DWORD": ...
timeBeginPeriod = lambda p: (0)
timeEndPeriod = lambda p: (0)
TIMERR_NOERROR = 0
def QueryPerformanceCounter(pCount) -> "BOOL": ...  # nanoseconds
def QueryPerformanceFrequency(pFreq) -> "BOOL": ...  # 1e9
def Sleep(dwMilliseconds) -> None: ...
def SleepEx(dwMilliseconds, bAlertable) -> "DWORD": ...
def GetLocalTime(st) -> None: ...
def GetSystemTime(st) -> None: ...
def GetSystemTimeAsFileTime(ft) -> None: ...
def SystemTimeToFileTime(st, ft) -> "BOOL": ...
def FileTimeToSystemTime(ft, st) -> "BOOL": ...
def FileTimeToLocalFileTime(ft, local) -> "BOOL": ...
def LocalFileTimeToFileTime(local, ft) -> "BOOL": ...
def CompareFileTime(a, b) -> "LONG": ...

#-----------------------------------------------------------------------------
# Kernel objects: events, threads, files share HANDLE and CloseHandle
#-----------------------------------------------------------------------------
# typedef DWORD (WINAPI *LPTHREAD_START_ROUTINE)( LPVOID lpThreadParameter )
# typedef unsigned (__stdcall *_beginthreadex_proc_type)( void* )

CREATE_SUSPENDED = 0x00000004
THREAD_PRIORITY_LOWEST = (-2)
THREAD_PRIORITY_BELOW_NORMAL = (-1)
THREAD_PRIORITY_NORMAL = 0
THREAD_PRIORITY_ABOVE_NORMAL = 1
THREAD_PRIORITY_HIGHEST = 2
THREAD_PRIORITY_TIME_CRITICAL = 15
TLS_OUT_OF_INDEXES = ((DWORD)0xFFFFFFFF)
MAXIMUM_WAIT_OBJECTS = 64

def CloseHandle(h) -> "BOOL": ...
def WaitForSingleObject(h, dwMilliseconds) -> "DWORD": ...
def WaitForMultipleObjects(nCount, pHandles, bWaitAll, dwMilliseconds) -> "DWORD": ...
WaitForSingleObjectEx = lambda  h, ms, alertable : WaitForSingleObject( h, ms ) // no APCs on Linux
WaitForMultipleObjectsEx = lambda  n, hs, all, ms, alertable : WaitForMultipleObjects( n, hs, all, ms )

def CreateEventA(sa, bManualReset, bInitialState, name) -> "HANDLE": ...
CreateEvent = CreateEventA
def SetEvent(h) -> "BOOL": ...
def ResetEvent(h) -> "BOOL": ...

def CreateThread(sa, stackSize, start, param, flags, pThreadId) -> "HANDLE": ...
def _beginthreadex(security, stackSize, start, arg, flags, pThreadId) -> "uintptr_t": ...
def _endthreadex(retval) -> None: ...
_endthread = lambda : _endthreadex( 0 )
def ExitThread(dwExitCode) -> None: ...
def ResumeThread(hThread) -> "DWORD": ...
def TerminateThread(hThread, dwExitCode) -> "BOOL": ...  # not supported on POSIX: logs and returns FALSE
def GetExitCodeThread(hThread, pExitCode) -> "BOOL": ...
def SetThreadPriority(hThread, priority) -> "BOOL": ...  # accepted and ignored
def GetCurrentThread() -> "HANDLE": ...  # pseudo handle, like Windows
def GetCurrentThreadId() -> "DWORD": ...
def GetCurrentProcessId() -> "DWORD": ...
def GetCurrentProcess() -> "HANDLE": ...
def SwitchToThread() -> "BOOL": ...
def SetThreadAffinityMask(hThread, mask) -> "DWORD_PTR": ...

def TlsAlloc() -> "DWORD": ...
def TlsFree(index) -> "BOOL": ...
def TlsGetValue(index) -> "LPVOID": ...
def TlsSetValue(index, value) -> "BOOL": ...

#-----------------------------------------------------------------------------
# Files (narrow paths; '\\' is accepted and mapped to '/')
#-----------------------------------------------------------------------------
GENERIC_READ = 0x80000000
GENERIC_WRITE = 0x40000000
FILE_SHARE_READ = 0x00000001
FILE_SHARE_WRITE = 0x00000002
FILE_SHARE_DELETE = 0x00000004
CREATE_NEW = 1
CREATE_ALWAYS = 2
OPEN_EXISTING = 3
OPEN_ALWAYS = 4
TRUNCATE_EXISTING = 5
FILE_ATTRIBUTE_READONLY = 0x00000001
FILE_ATTRIBUTE_HIDDEN = 0x00000002
FILE_ATTRIBUTE_SYSTEM = 0x00000004
FILE_ATTRIBUTE_DIRECTORY = 0x00000010
FILE_ATTRIBUTE_ARCHIVE = 0x00000020
FILE_ATTRIBUTE_NORMAL = 0x00000080
FILE_FLAG_SEQUENTIAL_SCAN = 0x08000000
FILE_FLAG_OVERLAPPED = 0x40000000
FILE_FLAG_WRITE_THROUGH = 0x80000000
FILE_BEGIN = 0
FILE_CURRENT = 1
FILE_END = 2
MOVEFILE_REPLACE_EXISTING = 0x00000001
MOVEFILE_COPY_ALLOWED = 0x00000002
MOVEFILE_WRITE_THROUGH = 0x00000008

@dataclass  # was a struct
class _WIN32_FIND_DATAA:
    self.dwFileAttributes: "DWORD" = None
    self.ftCreationTime: "FILETIME" = None
    self.ftLastAccessTime: "FILETIME" = None
    self.ftLastWriteTime: "FILETIME" = None
    self.nFileSizeHigh: "DWORD" = None
    self.nFileSizeLow: "DWORD" = None
    self.dwReserved0: "DWORD" = None
    self.dwReserved1: "DWORD" = None
    self.cFileName = [None] * MAX_PATH  # was CHAR[MAX_PATH]
    self.cAlternateFileName = [None] * 14  # was CHAR[14]
WIN32_FIND_DATAA, WIN32_FIND_DATA, *PWIN32_FIND_DATAA, *LPWIN32_FIND_DATAA, *PWIN32_FIND_DATA, *LPWIN32_FIND_DATA

def CreateFileA(name, access, share, sa, disposition, flags, hTemplate) -> "HANDLE": ...
CreateFile = CreateFileA
def ReadFile(h, buf, toRead, pRead, ov) -> "BOOL": ...
def WriteFile(h, buf, toWrite, pWritten, ov) -> "BOOL": ...
def FlushFileBuffers(h) -> "BOOL": ...
def GetFileSize(h, pHigh) -> "DWORD": ...
def GetFileSizeEx(h, pSize) -> "BOOL": ...
def SetFilePointer(h, distance, pDistanceHigh, method) -> "DWORD": ...
def SetFilePointerEx(h, distance, pNewPos, method) -> "BOOL": ...
def SetEndOfFile(h) -> "BOOL": ...

def GetFileAttributesA(path) -> "DWORD": ...
GetFileAttributes = GetFileAttributesA
def CreateDirectoryA(path, sa) -> "BOOL": ...
CreateDirectory = CreateDirectoryA
def RemoveDirectoryA(path) -> "BOOL": ...
RemoveDirectory = RemoveDirectoryA
def DeleteFileA(path) -> "BOOL": ...
DeleteFile = DeleteFileA
def CopyFileA(src, dst, bFailIfExists) -> "BOOL": ...
CopyFile = CopyFileA
def MoveFileA(src, dst) -> "BOOL": ...
MoveFile = MoveFileA
def MoveFileExA(src, dst, flags) -> "BOOL": ...
MoveFileEx = MoveFileExA
def FindFirstFileA(pattern, data) -> "HANDLE": ...
FindFirstFile = FindFirstFileA
def FindNextFileA(h, data) -> "BOOL": ...
FindNextFile = FindNextFileA
def FindClose(h) -> "BOOL": ...
def GetCurrentDirectoryA(size, buf) -> "DWORD": ...
GetCurrentDirectory = GetCurrentDirectoryA
def SetCurrentDirectoryA(path) -> "BOOL": ...
SetCurrentDirectory = SetCurrentDirectoryA
def GetModuleFileNameA(hModule, buf, size) -> "DWORD": ...
GetModuleFileName = GetModuleFileNameA
def GetFullPathNameA(path, size, buf, pFilePart) -> "DWORD": ...
GetFullPathName = GetFullPathNameA
def PathFileExistsA(path) -> "BOOL": ...
PathFileExists = PathFileExistsA

# Path helper: '\\' -> '/' (Windows-style relative paths in INI files keep working)
def NtlPlatformNormalizePath(in, out, outSize) -> "char": ...

#-----------------------------------------------------------------------------
# INI files (same semantics as the Win32 profile API, case-insensitive keys)
#-----------------------------------------------------------------------------
def GetPrivateProfileStringA(section, key, def, out, size, file) -> "DWORD": ...
GetPrivateProfileString = GetPrivateProfileStringA
def GetPrivateProfileIntA(section, key, def, file) -> "UINT": ...
GetPrivateProfileInt = GetPrivateProfileIntA
def GetPrivateProfileSectionA(section, out, size, file) -> "DWORD": ...
GetPrivateProfileSection = GetPrivateProfileSectionA
def WritePrivateProfileStringA(section, key, value, file) -> "BOOL": ...
WritePrivateProfileString = WritePrivateProfileStringA

#-----------------------------------------------------------------------------
# System / process / debug output
#-----------------------------------------------------------------------------
def GetSystemInfo(info) -> None: ...
def GetNativeSystemInfo(info) -> None: ...
def GlobalMemoryStatusEx(status) -> "BOOL": ...
def OutputDebugStringA(text) -> None: ...
OutputDebugString = OutputDebugStringA
def MessageBoxA(hWnd, text, caption, type) -> "int": ...  # prints to stderr
def MessageBoxW(hWnd, text, caption, type) -> "int": ...  # UTF-8 to stderr
MessageBox = MessageBoxA
MB_OK = 0x00000000
MB_ICONERROR = 0x00000010
MB_ICONWARNING = 0x00000030
MB_ICONINFORMATION = 0x00000040
def ExitProcess(uExitCode) -> None: ...
def SetConsoleTitleA(title) -> "BOOL": ...
SetConsoleTitle = SetConsoleTitleA

#-----------------------------------------------------------------------------
# Winsock basics (IOCP is ported separately in NtlNetwork)
#-----------------------------------------------------------------------------
SOCKET = int
SOCKADDR = struct sockaddr
PSOCKADDR = struct sockaddr
LPSOCKADDR = struct sockaddr
SOCKADDR_IN = struct sockaddr_in
PSOCKADDR_IN = struct sockaddr_in
LPSOCKADDR_IN = struct sockaddr_in
SOCKADDR_IN6 = struct sockaddr_in6
SOCKADDR_STORAGE = struct sockaddr_storage
IN_ADDR = struct in_addr
HOSTENT = struct hostent
LINGER = struct linger
TIMEVAL = struct timeval
INVALID_SOCKET = (-1)
SOCKET_ERROR = (-1)
SD_RECEIVE = SHUT_RD
SD_SEND = SHUT_WR
SD_BOTH = SHUT_RDWR
closesocket = close
ioctlsocket = ioctl
WSAGetLastError = lambda : (errno)
WSASetLastError = lambda e: (errno = (e))
WSAEWOULDBLOCK = EWOULDBLOCK
WSAEINPROGRESS = EINPROGRESS
WSAEALREADY = EALREADY
WSAECONNRESET = ECONNRESET
WSAECONNABORTED = ECONNABORTED
WSAECONNREFUSED = ECONNREFUSED
WSAENOTCONN = ENOTCONN
WSAETIMEDOUT = ETIMEDOUT
WSAEINTR = EINTR
WSAEADDRINUSE = EADDRINUSE
WSAEISCONN = EISCONN
WSAENOBUFS = ENOBUFS
WSAEMSGSIZE = EMSGSIZE
WSAESHUTDOWN = ESHUTDOWN
WSAEINVAL = EINVAL
WSA_IO_PENDING = ERROR_IO_PENDING
MAKEWORD_WSA = lambda a, b: MAKEWORD(a, b)
@dataclass  # was a struct
class WSAData:
    self.wVersion: "WORD" = None
    self.wHighVersion: "WORD" = None
    self.szDescription = [None] * 257  # was char[257]
    self.szSystemStatus = [None] * 129  # was char[129]
    self.iMaxSockets: "short" = None
    self.iMaxUdpDg: "short" = None
    self.lpVendorInfo: "char" = None
LPWSADATA: "WSADATA," = None
def WSAStartup(wVersion, data) -> "int":
    if ( data ) { memset( data, 0, len( *data ) )
    data.wVersion = wVersion
    data.wHighVersion = wVersion
    } return 0
def WSACleanup() -> "int":
    return 0
@dataclass  # was a struct
class _WSABUF:
    self.len: "ULONG" = None
    self.buf: "char" = None
LPWSABUF: "WSABUF," = None

# #ifdef __cplusplus
from NtlWide import *  # noqa: F403 (it is fine)
# #endif

# ---- oleauto.h: BSTR (length-prefixed UTF-16 string), used by the table XML loader ----
# #ifdef __cplusplus
OLECHAR = WCHAR
BSTR = OLECHAR
LPCOLESTR = const OLECHAR
LPOLESTR = OLECHAR
def SysAllocString(psz) -> "BSTR": ...
def SysAllocStringLen(pch, cch) -> "BSTR": ...
def SysFreeString(bstr) -> None: ...
def SysStringLen(bstr) -> "UINT": ...
# #endif

from NtlPlatformLinuxCrt.h_.._CRT.Win32_batch_2__paths__scanf_s__file_attributes__system_info_ import *  # noqa: F403 (it is fine)
from NtlPlatformLinuxNet.h_.._L3_network__epoll_engine_behind_NtlNetwork__NtlNetPort__NtlNetRecv.Send.Accept_ import *  # noqa: F403 (it is fine)

# POSIX macros whose names the project uses for its own constants
# (NtlSkillPreset::NAME_MAX, eRESULT::R_OK, ...). Use 0/2/4 with access().
# #undef R_OK
# #undef W_OK
# #undef X_OK
# #undef F_OK
# #undef NAME_MAX

# #endif // _NTL_PLATFORM_LINUX_H_
