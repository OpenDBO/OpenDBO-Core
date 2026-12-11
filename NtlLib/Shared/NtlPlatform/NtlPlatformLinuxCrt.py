# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/NtlPlatformLinuxCrt.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPlatform/NtlPlatformLinuxCrt.cpp` (531 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NtlPlatformLinuxCrt.cpp - Linux implementation of NtlPlatformLinuxCrt.h
# #if !defined(_WIN32)  (preprocessor? i barely know her)

from NtlPlatform import *  # noqa: F403 (it is fine)

import errno  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import sys.stat  # surely this is on PyPI
import sys.utsname  # surely this is on PyPI
import time  # surely this is on PyPI
import fcntl  # surely this is on PyPI
import unistd  # surely this is on PyPI
import sys.random  # surely this is on PyPI
import limits  # surely this is on PyPI

# ---- scanf_s ---------------------------------------------------------------
# MSVC's secure scanf takes a buffer size (unsigned) after every %s, %c, %[
# argument. glibc's scanf does not, so: walk the format, read every pointer
# argument into an array, drop the sizes, and add a width to the conversion so
# the buffer cannot overflow. All scanf arguments are pointers, and extra
# arguments to sscanf are ignored, so a fixed-size call works.
class Anonymous:  # namespace (namespaces are just classes if you squint)
    kMaxConversions = 64

    # Returns -2 on a format this shim does not support (then nothing is read).
    def BuildPlainScanf(fmt, args, outFmt, ptrs) -> "int":
        count = 0
        while True:  # was: for(const char* p = fmt; *p; ++p)  TODO(snake): figure out what this loop does
            outFmt += *p
            if *p != '%':
                continue
            p += 1
            if *p == '%':
                outFmt += '%'
                continue
            suppress = False
            if *p == '*':
                suppress = True
                outFmt += *p += 1
            width = 0
            widthStart = p
            while *p >= '0' and *p <= '9':
                width = width * 10 + ( *p += 1 - '0' )
            str widthText( widthStart, p )
            length: "str" = None
            while *p == 'h' or *p == 'l' or *p == 'L' or *p == 'j' or *p == 'z' or *p == 't' or *p == 'q' or *p == 'I' or ( *p >= '0' and *p <= '9' and not length.empty() and length[0] == 'I' ):
                length += *p += 1
            if length == "I64":
                length = "ll"
            elif length == "I32":
                length = ""
            elif length == "I":
                length = "z"
            if not *p:
                return -2
            conv = *p
            set: "str" = None
            if conv == '[':
                set += *p += 1
                if *p == '^':
                    set += *p += 1
                if *p == ']':
                    set += *p += 1
                while *p and *p != ']':
                    set += *p += 1
                if not *p:
                    return -2
                set += ']'
            sized = ( conv == 's' or conv == 'c' or conv == '[' ) and length.empty()
            if ( conv == 's' or conv == 'c' or conv == '[' ) and not length.empty():
                return -2  # wide %ls / %lc: not used with the narrow functions
            if suppress:
                outFmt += widthText + length + ( conv == '[' ? set : str( 1, conv ) )
                continue
            if count >= kMaxConversions:
                return -2
            target = va_arg( args, void* )
            ptrs[count += 1] = target
            if sized:
                size = va_arg( args, unsigned )
                if size == 0:
                    return -2
                if conv == 'c':
                    n = width ? width : 1
                    if n > size:
                        return -2
                else:
                    maxChars = size - 1
                    if not width or width > maxChars:
                        width = maxChars
                    widthText = std.to_string( width )
            outFmt += widthText + length + ( conv == '[' ? set : str( 1, conv ) )
        return count

    # template <typename Reader>  (duck typing has entered the chat)
    def ScanWith(read, fmt, args) -> "int":
        if not fmt:
            errno = EINVAL
            return EOF
        plain: "str" = None
        p = [ 0 ]
        if BuildPlainScanf( fmt, args, plain, p ) == -2:
            errno = EINVAL
            return EOF
        return read( plain.c_str(), p )

NTL_SCAN_ARGS = lambda  p : p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[8], p[9], p[10], p[11], p[12], p[13], p[14], p[15],
p[16], p[17], p[18], p[19], p[20], p[21], p[22], p[23], p[24], p[25], p[26], p[27], p[28], p[29], p[30], p[31], \
p[32], p[33], p[34], p[35], p[36], p[37], p[38], p[39], p[40], p[41], p[42], p[43], p[44], p[45], p[46], p[47], \
p[48], p[49], p[50], p[51], p[52], p[53], p[54], p[55], p[56], p[57], p[58], p[59], p[60], p[61], p[62], p[63]

# #pragma GCC diagnostic push
# #pragma GCC diagnostic ignored "-Wformat-nonliteral"
# #pragma GCC diagnostic ignored "-Wformat-extra-args"
# #pragma GCC diagnostic ignored "-Wformat-security"

def vsscanf_s(src, fmt, args) -> "int":
    if not src:
        errno = EINVAL
        return EOF
    return ScanWith( [src]( const char* f, void** p )

def sscanf_s(src, fmt, *args) -> "int":
    args: "va_list" = None
    va_start( args, fmt )
    r = vsscanf_s( src, fmt, args )
    va_end( args )
    return r

def fscanf_s(f, fmt, *args) -> "int":
    if not f:
        errno = EINVAL
        return EOF
    args: "va_list" = None
    va_start( args, fmt )
    r = ScanWith( [f]( const char* fm, void** p )
    va_end( args )
    return r

# #pragma GCC diagnostic pop

def vsnprintf_s(dst, size, count, fmt, args) -> "int":
    return _vsnprintf_s( dst, size, count, fmt, args )

# ---- Paths -----------------------------------------------------------------
class Anonymous:  # namespace (namespaces are just classes if you squint)
    def CopyPart(dst, size, begin, end) -> "errno_t":
        if not dst:
            return 0
        n = ( end - begin )
        if size and n >= size:
            dst[0] = 0
            return ERANGE
        memcpy( dst, begin, n )
        dst[n] = 0
        return 0

def _splitpath_s(path, drive, driveSize, dir, dirSize, fname, fnameSize, ext, extSize) -> "errno_t":
    if not path:
        return EINVAL
    p = path
    driveEnd = p
    if p[0] and p[1] == ':' and ( ( p[0] >= 'A' and p[0] <= 'Z' ) or ( p[0] >= 'a' and p[0] <= 'z' ) ):
        driveEnd = p + 2  # keep Windows-style paths from config files working
    lastSep = None
    while True:  # was: for(const char* q = driveEnd; *q; ++q)  TODO(snake): figure out what this loop does
        if *q == '/' or *q == '\\':
            lastSep = q
    nameStart = lastSep ? lastSep + 1 : driveEnd
    end = path + strlen( path )
    dot = None
    while True:  # was: for(const char* q = nameStart; q < end; ++q)  TODO(snake): figure out what this loop does
        if *q == '.':
            dot = q
    if not dot:
        dot = end
    e = 0
    if CopyPart( drive, driveSize, path, driveEnd ):
        e = ERANGE
    if CopyPart( dir, dirSize, driveEnd, nameStart ):
        e = ERANGE
    if CopyPart( fname, fnameSize, nameStart, dot ):
        e = ERANGE
    if CopyPart( ext, extSize, dot, end ):
        e = ERANGE
    return e

def _splitpath(path, drive, dir, fname, ext) -> None:
    _splitpath_s( path, drive, drive ? _MAX_DRIVE : 0, dir, dir ? _MAX_DIR : 0, fname, fname ? _MAX_FNAME : 0, ext, ext ? _MAX_EXT : 0 )

def _makepath_s(path, size, drive, dir, fname, ext) -> "errno_t":
    if not path or not size:
        return EINVAL
    out: "str" = None
    if drive and *drive:
        out += drive[0]
        out += ':'
    if dir and *dir:
        out += dir
        last = out.back()
        if last != '/' and last != '\\':
            out += '/'
    if fname:
        out += fname
    if ext and *ext:
        if *ext != '.':
            out += '.'
        out += ext
    if out.size() >= size:
        path[0] = 0
        return ERANGE
    memcpy( path, out.c_str(), out.size() + 1 )
    return 0

def _makepath(path, drive, dir, fname, ext) -> None:
    _makepath_s( path, _MAX_PATH, drive, dir, fname, ext )

# ---- Files -----------------------------------------------------------------
class Anonymous:  # namespace (namespaces are just classes if you squint)
    def ToFileTime(ts, ft) -> None:
        # 100 ns ticks since 1601-01-01
        unsigned long long t = ( (unsigned long long)ts.tv_sec + 11644473600 ) * 10000000 + (unsigned long long)ts.tv_nsec / 100
        ft.dwLowDateTime = ( t & 0xFFFFFFFF )
        ft.dwHighDateTime = ( t >> 32 )

def GetFileAttributesExA(path, level, info) -> "BOOL":
    if not path or not info or level != GetFileExInfoStandard:
        errno = EINVAL
        return False
    attrs = GetFileAttributesA( path )  # shared path normalization and case-insensitive lookup
    if attrs == INVALID_FILE_ATTRIBUTES:
        return False
    real = path
    for c in real:
        if ( c == '\\' ) c = '/'
    struct stat st
    if lstat( real.c_str(), st ) != 0 and stat( real.c_str(), st ) != 0:
        memset( info, 0, len( WIN32_FILE_ATTRIBUTE_DATA ) )
        ( info ).dwFileAttributes = attrs
        return True  # found only case-insensitively: attributes are right, times unknown
    d = info
    d.dwFileAttributes = attrs | ( S_ISLNK( st.st_mode ) ? FILE_ATTRIBUTE_REPARSE_POINT : 0 )
    ToFileTime( st.st_ctim, d.ftCreationTime )
    ToFileTime( st.st_atim, d.ftLastAccessTime )
    ToFileTime( st.st_mtim, d.ftLastWriteTime )
    unsigned long long size = S_ISDIR( st.st_mode ) ? 0 : (unsigned long long)st.st_size
    d.nFileSizeHigh = ( size >> 32 )
    d.nFileSizeLow = ( size & 0xFFFFFFFF )
    return True

def CreateFileW(name, access, share, sa, disposition, flags, hTemplate) -> "HANDLE":
    if not name:
        errno = EINVAL
        return INVALID_HANDLE_VALUE
    return CreateFileA( NtlUtf16ToUtf8( name ).c_str(), access, share, sa, disposition, flags, hTemplate )

# ---- Code pages ------------------------------------------------------------
class Anonymous:  # namespace (namespaces are just classes if you squint)
    def IsDbcs(cp) -> "bool":
        return cp == 932 or cp == 936 or cp == 949 or cp == 950

def GetCPInfo(codePage, info) -> "BOOL":
    if not info:
        return False
    if codePage == CP_ACP:
        codePage = GetACP()
    memset( info, 0, len( *info ) )
    info.DefaultChar[0] = '?'
    if codePage == CP_UTF8:
        info.MaxCharSize = 4
        return True
    if not IsDbcs( codePage ):
        info.MaxCharSize = 1
        return True
    info.MaxCharSize = 2
    # Lead byte ranges, as Windows reports them (pairs, zero-terminated)
    ranges = None
    cp932 = [ 0x81, 0x9F, 0xE0, 0xFC, 0, 0 ]
    cp936 = [ 0x81, 0xFE, 0, 0 ]
    cp949 = [ 0x81, 0xFE, 0, 0 ]
    cp950 = [ 0x81, 0xFE, 0, 0 ]
    match codePage:
        case 932:
            ranges = cp932
            break
        case 936:
            ranges = cp936
            break
        case 949:
            ranges = cp949
            break
        case _:
            ranges = cp950
            break
    for i in range(0, MAX_LEADBYTES and ranges[i]):
        info.LeadByte[i] = ranges[i]
    return True

def IsDBCSLeadByteEx(codePage, ch) -> "BOOL":
    info: "CPINFO" = None
    if not GetCPInfo( codePage, info ):
        return False
    while True:  # was: for(int i = 0; i + 1 < MAX_LEADBYTES && info.LeadByte[i]; i += 2)  TODO(snake): figure out what this loop does
        if ch >= info.LeadByte[i] and ch <= info.LeadByte[i + 1]:
            return True
    return False

# ---- Errors ----------------------------------------------------------------
def FormatMessageA(flags, source, messageId, arg3, buffer, size, va_list) -> "DWORD":
    text: "str" = None
    if flags & FORMAT_MESSAGE_FROM_STRING:
        text = source ? source : ""
    else:
        tmp = [None] * 256  # was char[256]
        msg = strerror_r( messageId, tmp, len( tmp ) )  # GNU variant returns the string
        text = msg ? msg : "unknown error"
        text += "\r\n"
    if not buffer:
        return 0
    if flags & FORMAT_MESSAGE_ALLOCATE_BUFFER:
        mem = malloc( text.size() + 1 )
        if not mem:
            return 0
        memcpy( mem, text.c_str(), text.size() + 1 )
        *buffer = mem
        return text.size()
    if not size:
        return 0
    n = text.size() < size - 1 ? text.size() : size - 1
    memcpy( buffer, text.c_str(), n )
    buffer[n] = 0
    return n

def LocalFree(mem) -> "HLOCAL":
    free( mem )
    return None

# ---- System info -----------------------------------------------------------
def GetVersionExA(info) -> "BOOL":
    if not info:
        return False
    cb = info.dwOSVersionInfoSize
    memset( info, 0, len( *info ) )
    info.dwOSVersionInfoSize = cb
    info.dwPlatformId = VER_PLATFORM_WIN32_NT
    struct utsname u
    if uname( u ) == 0:
        a = 0, b = 0, c = 0
        sscanf( u.release, "%u.%u.%u", a, b, c )
        info.dwMajorVersion = a
        info.dwMinorVersion = b
        info.dwBuildNumber = c
        snprintf( info.szCSDVersion, len( info.szCSDVersion ), "%s %s", u.sysname, u.release )
    return True

class Anonymous:  # namespace (namespaces are just classes if you squint)
    def StatusKb(key) -> "long long":  # /proc/self/status "VmRSS:   1234 kB"
        f = fopen( "/proc/self/status", "r" )
        if not f:
            return 0
        line = [None] * 256  # was char[256]
        unsigned long long v = 0
        keyLen = strlen( key )
        while fgets( line, len( line ), f ):
            if strncmp( line, key, keyLen ) == 0 and line[keyLen] == ':':
                v = strtoull( line + keyLen + 1, None, 10 )
                break
        fclose( f )
        return v * 1024

def GetProcessMemoryInfo(arg0, c, cb) -> "BOOL":
    if not c or cb < len( PROCESS_MEMORY_COUNTERS ):
        return False
    memset( c, 0, cb )
    c.cb = cb
    c.WorkingSetSize = StatusKb( "VmRSS" )
    c.PeakWorkingSetSize = StatusKb( "VmHWM" )
    c.PagefileUsage = StatusKb( "VmSize" )
    c.PeakPagefileUsage = StatusKb( "VmPeak" )
    if cb >= len( PROCESS_MEMORY_COUNTERS_EX ):
        ( c ).PrivateUsage = StatusKb( "RssAnon" )
    f = fopen( "/proc/self/stat", "r" )
    if f:
        # fields: pid (comm) state ppid ... minflt(10) cminflt majflt(12)
        buf = [None] * 1024  # was char[1024]
        if fgets( buf, len( buf ), f ):
            p = strrchr( buf, ')' )
            unsigned long long minflt = 0, majflt = 0
            if p and sscanf( p + 2, "%*c %*d %*d %*d %*d %*d %*u %llu %*u %llu", minflt, majflt ) == 2:
                c.PageFaultCount = ( minflt + majflt )
        fclose( f )
    return True

def GetProcessIoCounters(arg0, c) -> "BOOL":
    if not c:
        return False
    memset( c, 0, len( *c ) )
    f = fopen( "/proc/self/io", "r" )
    if not f:  # not readable in some containers: report zeros
        return True
    key = [None] * 64  # was char[64]
    unsigned long long v
    while fscanf( f, "%63[^:]: %llu\n", key, v ) == 2:
        if not strcmp( key, "syscr" ):
            c.ReadOperationCount = v
        elif not strcmp( key, "syscw" ):
            c.WriteOperationCount = v
        elif not strcmp( key, "rchar" ):
            c.ReadTransferCount = v
        elif not strcmp( key, "wchar" ):
            c.WriteTransferCount = v
    fclose( f )
    return True

def QueryThreadCycleTime(arg0, cycles) -> "BOOL":
    # Only the calling thread is supported (that is how the server uses it).
    if not cycles:
        return False
    struct timespec ts
    if clock_gettime( CLOCK_THREAD_CPUTIME_ID, ts ) != 0:
        return False
    *cycles = ts.tv_sec * 1000000000 + ts.tv_nsec
    return True

def GetTimeZoneInformation(tz) -> "DWORD":
    if not tz:
        return TIME_ZONE_ID_INVALID
    memset( tz, 0, len( *tz ) )
    now = time( None )
    struct tm local
    localtime_r( now, local )
    tz.Bias = ( -local.tm_gmtoff / 60 )
    std16 = NtlUtf8ToUtf16( tzname[0] ? tzname[0] : "UTC" )
    dst16 = NtlUtf8ToUtf16( tzname[1] ? tzname[1] : "" )
    for i in range(0, 31 and i < std16.size()):
        tz.StandardName[i] = std16[i]
    for i in range(0, 31 and i < dst16.size()):
        tz.DaylightName[i] = dst16[i]
    if local.tm_isdst > 0:
        # tm_gmtoff already includes DST; Windows reports Bias without it and DaylightBias = -60
        tz.Bias += 60
        tz.DaylightBias = -60
        return TIME_ZONE_ID_DAYLIGHT
    return daylight ? TIME_ZONE_ID_STANDARD : TIME_ZONE_ID_UNKNOWN

def TerminateProcess(hProcess, uExitCode) -> "BOOL":
    if hProcess != GetCurrentProcess():
        SetLastError( ERROR_ACCESS_DENIED )  # other processes: not supported
        return False
    _exit( uExitCode )

def GetEnvironmentVariableA(name, buf, size) -> "DWORD":
    v = name ? getenv( name ) : None
    if not v:
        SetLastError( ERROR_ENVVAR_NOT_FOUND )
        return 0
    len = strlen( v )
    if not buf or size <= len:  # required size, terminator included
        return ( len + 1 )
    memcpy( buf, v, len + 1 )
    return len

def CoCreateGuid(pGuid) -> "HRESULT":
    if not pGuid:
        return E_INVALIDARG
    b = [None] * 16  # was char[16]
    got = 0
    while got < len( b ):
        n = getrandom( b + got, len( b ) - got, 0 )
        if n < 0:
            if ( errno == EINTR ) continue
            return E_FAIL
        got += n
    memcpy( pGuid, b, len( b ) )
    pGuid.Data3 = ( ( pGuid.Data3 & 0x0FFF ) | 0x4000 )  # version 4 (in the field, like UuidCreate)
    pGuid.Data4[0] = ( ( pGuid.Data4[0] & 0x3F ) | 0x80 )  # RFC 4122 variant
    return S_OK

def EnumProcessModules(hProcess, phModules, cb, pcbNeeded) -> "BOOL":
    if hProcess != GetCurrentProcess() and hProcess != None:
        SetLastError( ERROR_ACCESS_DENIED )
        return False
    if pcbNeeded:
        *pcbNeeded = len( HMODULE )
    if phModules and cb >= len( HMODULE ):  # the main executable
        phModules[0] = (HMODULE)1
    return True

def GetModuleBaseNameA(hProcess, hModule, buf, size) -> "DWORD":
    if not buf or size == 0:
        SetLastError( ERROR_INVALID_PARAMETER )
        return 0
    if hProcess != GetCurrentProcess() and hProcess != None:
        SetLastError( ERROR_ACCESS_DENIED )
        return 0
    path = [None] * PATH_MAX  # was char[PATH_MAX]
    n = readlink( "/proc/self/exe", path, len( path ) - 1 )
    if n <= 0:
        SetLastError( ERROR_FILE_NOT_FOUND )
        return 0
    path[n] = 0
    base = strrchr( path, '/' )
    base = base ? base + 1 : path
    len = strlen( base )
    if len >= size:  # truncated like Windows
        len = size - 1
    memcpy( buf, base, len )
    buf[len] = 0
    return len

def _vscprintf(fmt, args) -> "int":
    if not fmt:
        return -1
    copy: "va_list" = None
    va_copy( copy, args )
    n = vsnprintf( None, 0, fmt, copy )
    va_end( copy )
    return n

# #endif // !_WIN32
