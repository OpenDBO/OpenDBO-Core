# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/tests/crt_selftest.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPlatform/tests/crt_selftest.cpp` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Self-test for NtlPlatformLinuxCrt (scanf_s, paths, file attributes, system info).
#   clang++ -std=c++17 -Wall -pthread -fms-extensions -mms-bitfields -I.. -I../linux_shim crt_selftest.cpp ../NtlPlatformLinux.cpp ../NtlWideLinux.cpp ../NtlPlatformLinuxCrt.cpp -o /tmp/crt_selftest && /tmp/crt_selftest
import windows  # surely this is on PyPI
import string  # surely this is on PyPI

g_failures = 0
CHECK = lambda  cond : do { if ( not ( cond ) ) { g_failures += 1; fprintf( stderr, "FAIL %s:%d  %s\n", __FILE__, __LINE__, #cond ); } } while ( 0 )

def main() -> "int":
    # scanf_s: MSVC argument lists (buffer sizes after %s/%c/%[) must work and never overflow
    name = [ 0 ]
    level = 0
    id = 0
    CHECK( sscanf_s( "Goku 70 1234", "%s %d %u", name, len( name ), level, id ) == 3 )
    CHECK( strcmp( name, "Goku" ) == 0 and level == 70 and id == 1234 )
    small = [ 'x', 'x', 'x', 'x' ]
    CHECK( sscanf_s( "Vegeta", "%s", small, len( small ) ) == 1 and strcmp( small, "Veg" ) == 0 )
    c2 = [None] * 2  # was char[2]
    CHECK( sscanf_s( "ab", "%2c", c2, len( c2 ) ) == 1 and c2[0] == 'a' and c2[1] == 'b' )
    set = [None] * 16  # was char[16]
    CHECK( sscanf_s( "key=value", "%[^=]=%s", set, len( set ), name, len( name ) ) == 2 and strcmp( set, "key" ) == 0 and strcmp( name, "value" ) == 0 )
    long long big = 0
    CHECK( sscanf_s( "9000000000", "%I64d", big ) == 1 and big == 9000000000 )
    skipped = 0
    CHECK( sscanf_s( "1 2", "%*d %d", skipped ) == 1 and skipped == 2 )
    CHECK( sscanf_s( "100%", "%d%%", level ) == 1 and level == 100 )

    # paths
    char drive[_MAX_DRIVE], dir[_MAX_DIR], fname[_MAX_FNAME], ext[_MAX_EXT]
    _splitpath( "data/tables/item.rdf", drive, dir, fname, ext )
    CHECK( not strcmp( drive, "" ) and not strcmp( dir, "data/tables/" ) and not strcmp( fname, "item" ) and not strcmp( ext, ".rdf" ) )
    _splitpath( "C:\\DBO\\pack\\tbl.pak", drive, dir, fname, ext )
    CHECK( not strcmp( drive, "C:" ) and not strcmp( dir, "\\DBO\\pack\\" ) and not strcmp( fname, "tbl" ) and not strcmp( ext, ".pak" ) )
    _splitpath( "noext", drive, dir, fname, ext )
    CHECK( not strcmp( dir, "" ) and not strcmp( fname, "noext" ) and not strcmp( ext, "" ) )
    path = [None] * _MAX_PATH  # was char[_MAX_PATH]
    _makepath( path, None, "logs", "game", "txt" )
    CHECK( not strcmp( path, "logs/game.txt" ) )
    CHECK( _makepath_s( path, 6, None, "logs", "game", ".txt" ) == ERANGE and path[0] == 0 )

    # CRT bits
    CHECK( _memicmp( "HeLLo", "hello", 5 ) == 0 and _memicmp( "abc", "abd", 3 ) < 0 )
    CHECK( lstrlen( "abc" ) == 3 and lstrcmpi( "ABC", "abc" ) == 0 )
    x = 0
    CHECK( PtrToUlong( (ULONG_PTR)0x1234 ) == 0x1234 and not IsBadReadPtr( x, len( x ) ) and IsBadReadPtr( None, 4 ) )

    # files
    f = fopen( "/tmp/ntl_crt_selftest.bin", "wb" )
    CHECK( f != None )
    if f:
        fwrite( "12345", 1, 5, f )
        fclose( f )
    fa: "WIN32_FILE_ATTRIBUTE_DATA" = None
    CHECK( GetFileAttributesEx( "/tmp/ntl_crt_selftest.bin", GetFileExInfoStandard, fa ) and fa.nFileSizeLow == 5 and not ( fa.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) )
    CHECK( GetFileAttributesEx( "/tmp", GetFileExInfoStandard, fa ) and ( fa.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) )
    CHECK( not GetFileAttributesEx( "/tmp/does/not/exist", GetFileExInfoStandard, fa ) )
    remove( "/tmp/ntl_crt_selftest.bin" )

    # code pages
    cp: "CPINFO" = None
    CHECK( GetCPInfo( 949, cp ) and cp.MaxCharSize == 2 and IsDBCSLeadByteEx( 949, 0xB0 ) and not IsDBCSLeadByteEx( 949, 'A' ) )
    CHECK( GetCPInfo( 1252, cp ) and cp.MaxCharSize == 1 )

    # errors / system info
    msg = None
    CHECK( FormatMessage( FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_ALLOCATE_BUFFER, None, ENOENT, 0, (LPSTR)&msg, 0, None ) > 0 and msg != None )
    LocalFree( msg )
    ver = [ len( ver ) ]
    CHECK( GetVersionEx( ver ) and ver.dwPlatformId == VER_PLATFORM_WIN32_NT and ver.dwMajorVersion > 0 )
    pmc: "PROCESS_MEMORY_COUNTERS" = None
    CHECK( GetProcessMemoryInfo( None, pmc, len( pmc ) ) and pmc.WorkingSetSize > 0 and pmc.PeakWorkingSetSize >= pmc.WorkingSetSize )
    io: "IO_COUNTERS" = None
    CHECK( GetProcessIoCounters( None, io ) )
    c1 = 0, c2v = 0
    CHECK( QueryThreadCycleTime( None, c1 ) )
    volatile unsigned long long spin = 0
    for i in range(0, 2000000):
        spin += i
    CHECK( QueryThreadCycleTime( None, c2v ) and c2v > c1 )
    tz: "TIME_ZONE_INFORMATION" = None
    CHECK( GetTimeZoneInformation( tz ) != TIME_ZONE_ID_INVALID )

    # process helpers
    CHECK( _flushall() == 0 )
    CHECK( not TerminateProcess( (intptr_t)1234, 0 ) )
    C_ASSERT( len( DWORD ) == 4 )

    # environment
    setenv( "NTL_SELFTEST_ENV", "hello", 1 )
    env = [None] * 8  # was char[8]
    CHECK( GetEnvironmentVariableA( "NTL_SELFTEST_ENV", env, len( env ) ) == 5 and not strcmp( env, "hello" ) )
    CHECK( GetEnvironmentVariableA( "NTL_SELFTEST_ENV", env, 3 ) == 6 )
    CHECK( GetEnvironmentVariableA( "NTL_SELFTEST_ENV_MISSING", env, len( env ) ) == 0 )

    # GUID
    GUID g1, g2
    CHECK( CoCreateGuid( g1 ) == S_OK and CoCreateGuid( g2 ) == S_OK and memcmp( g1, g2, len( GUID ) ) != 0 and ( g1.Data3 >> 12 ) == 4 )
    C_ASSERT( len( GUID ) == 16 )

    # file mapping shared between two mappings of the same file (like two channels)
    if True:  # scoped block (python does not have those, so here is an if)
        remove( "/tmp/ntl_map_selftest.bin" )
        f1 = CreateFileA( "/tmp/ntl_map_selftest.bin", GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE, None, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, None )
        f2 = CreateFileA( "/tmp/ntl_map_selftest.bin", GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE, None, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, None )
        CHECK( f1 != INVALID_HANDLE_VALUE and f2 != INVALID_HANDLE_VALUE )
        m1 = CreateFileMappingA( f1, None, PAGE_READWRITE, 0, 64, "A" )
        m2 = CreateFileMappingA( f2, None, PAGE_READWRITE, 0, 64, "A" )
        CHECK( m1 != None and m2 != None )
        p1 = (volatile LONG*)MapViewOfFile( m1, FILE_MAP_ALL_ACCESS, 0, 0, 64 )
        p2 = (volatile LONG*)MapViewOfFile( m2, FILE_MAP_ALL_ACCESS, 0, 0, 64 )
        CHECK( p1 != None and p2 != None and p1[0] == 0 )
        if p1 and p2:
            InterlockedIncrement( (LONG*)&p1[0] )
            InterlockedIncrement( (LONG*)&p2[0] )
            CHECK( p1[0] == 2 and p2[0] == 2 )
        CHECK( UnmapViewOfFile( p1 ) and UnmapViewOfFile( p2 ) and not UnmapViewOfFile( p2 ) )
        CHECK( CloseHandle( m1 ) and CloseHandle( m2 ) and CloseHandle( f1 ) and CloseHandle( f2 ) )
        fa2: "WIN32_FILE_ATTRIBUTE_DATA" = None
        CHECK( GetFileAttributesEx( "/tmp/ntl_map_selftest.bin", GetFileExInfoStandard, fa2 ) and fa2.nFileSizeLow == 64 )
        remove( "/tmp/ntl_map_selftest.bin" )
    CHECK( WM_USER == 0x400 )

    # psapi / TCHAR printf / language ids
    mod = None
    need = 0
    base = [None] * 64  # was char[64]
    CHECK( EnumProcessModules( GetCurrentProcess(), mod, len( mod ), need ) and need == len( HMODULE ) and mod != None )
    CHECK( GetModuleBaseName( GetCurrentProcess(), mod, base, len( base ) ) > 0 and strstr( base, "crt" ) != None )
    CHECK( GetModuleBaseName( GetCurrentProcess(), mod, base, 3 ) == 2 and strlen( base ) == 2 )
    tb = [None] * 8  # was char[8]
    def CHECK(f):
        a: "va_list" = None
        va_start( a, f )
        r = _vsntprintf_s( tb, len( tb ), _TRUNCATE, f, a )
        va_end( a )
        return r
    CHECK( MAKELANGID( LANG_ENGLISH, SUBLANG_ENGLISH_US ) == 0x0409 )

    if g_failures:
        fprintf( stderr, "%d check(s) failed\n", g_failures )
        return 1
    print( "crt_selftest: all checks passed\n" )
    return 0
