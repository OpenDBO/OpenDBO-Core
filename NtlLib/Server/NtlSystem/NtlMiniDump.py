# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlMiniDump.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlMiniDump.cpp` (749 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlMiniDump.cpp
#
#	Begin		:	2007-03-05
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlMiniDump import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
# #if defined(_WIN32)  (preprocessor? i barely know her)
from Dbghelp import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI
import tchar  # surely this is on PyPI

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
# typedef BOOL (WINAPI *MINIDUMPWRITEDUMP)(HANDLE hProcess, DWORD dwPid, HANDLE hFile, MINIDUMP_TYPE DumpType, CONST PMINIDUMP_EXCEPTION_INFORMATION ExceptionParam, CONST PMINIDUMP_USER_STREAM_INFORMATION UserStreamParam, CONST PMINIDUMP_CALLBACK_INFORMATION CallbackParam)


s_previousExceptionFilter = None

char CNtlMiniDump.m_szDumpPath[MAX_PATH + 1] = "."
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnHandledExceptionFilter(pExceptionInfo) -> "LONG WINAPI":
    hDLL = LoadLibrary( TEXT( "DBGHELP.DLL") )
    if None == hDLL:
        return EXCEPTION_CONTINUE_SEARCH


    pfnDump = GetProcAddress( hDLL, "MiniDumpWriteDump" )
    if None == pfnDump:
        return EXCEPTION_CONTINUE_SEARCH


    szDumpPath = [ 0x00, ]
    SystemTime: "SYSTEMTIME" = None

    GetLocalTime( SystemTime )
    _stprintf_s( szDumpPath, TEXT("%s\\%04d-%02d-%02d %02d_%02d_%02d.dmp"), CNtlMiniDump.GetDumpPath(), SystemTime.wYear, SystemTime.wMonth, SystemTime.wDay, SystemTime.wHour, SystemTime.wMinute, SystemTime.wSecond )

    hFile = CreateFile( szDumpPath, GENERIC_WRITE, FILE_SHARE_WRITE, None, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, None)

    if hFile == INVALID_HANDLE_VALUE:
        return EXCEPTION_CONTINUE_SEARCH


    MiniDumpExceptionInfo: "_MINIDUMP_EXCEPTION_INFORMATION" = None

    MiniDumpExceptionInfo.ThreadId = GetCurrentThreadId()
    MiniDumpExceptionInfo.ExceptionPointers = pExceptionInfo
    MiniDumpExceptionInfo.ClientPointers = None

    if False == pfnDump( GetCurrentProcess(), GetCurrentProcessId(), hFile, #if definedMiniDumpWithFullMemory, #else MiniDumpNormal, #endif MiniDumpExceptionInfo, None, None ):
        CloseHandle( hFile )
        return EXCEPTION_EXECUTE_HANDLER


    CloseHandle( hFile )

    return EXCEPTION_CONTINUE_SEARCH


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Start()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Stop()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Start(self) -> "bool":
    SetErrorMode( SEM_FAILCRITICALERRORS )

    s_previousExceptionFilter = SetUnhandledExceptionFilter( UnHandledExceptionFilter )

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Stop(self) -> None:
    SetUnhandledExceptionFilter( s_previousExceptionFilter )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Snapshot(self) -> None:
    exceptionPointers: "_EXCEPTION_POINTERS" = None
    ZeroMemory( exceptionPointers, len( exceptionPointers ) )

    exceptionRecord: "_EXCEPTION_RECORD" = None
    ZeroMemory( exceptionRecord, len( exceptionRecord ) )

    contextRecord: "CONTEXT" = None
    ZeroMemory( contextRecord, len( contextRecord ) )
    contextRecord.ContextFlags = CONTEXT_ALL  #CONTEXT_FULL | CONTEXT_CONTROL | CONTEXT_DEBUG_REGISTERS | CONTEXT_EXTENDED_REGISTERS | CONTEXT_FLOATING_POINT;


    exceptionPointers.ContextRecord = contextRecord
    exceptionPointers.ExceptionRecord = exceptionRecord


    # Get Thread Context
    if False == GetThreadContext( GetCurrentThread(), contextRecord ):
        NTL_ASSERT( 0 )
        return

    # Set Virtual Exception Record
    exceptionRecord.ExceptionCode
    exceptionRecord.ExceptionFlags
    exceptionRecord.ExceptionRecord
    # #if defined(_AMD64_)
    exceptionRecord.ExceptionAddress = contextRecord.Rip
    # #else
    exceptionRecord.ExceptionAddress = contextRecord.Eip
    # #endif
    exceptionRecord.NumberParameters
    exceptionRecord.ExceptionInformation

    UnHandledExceptionFilter( exceptionPointers )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnitTest(self) -> "int":
    class CTest:
        # public:  (we are all consenting adults here)
        self.m_nNumber: "int" = None


    CNtlMiniDump.Start()


    pTest = None

    pTest.m_nNumber = 1


    CNtlMiniDump.Stop()

    return 0

def SetDumpPath(self, lptFilePath) -> None:
    _tcscpy_s( m_szDumpPath, MAX_PATH, lptFilePath )

    return

# #else // !_WIN32
#-----------------------------------------------------------------------------------
# Linux: SetUnhandledExceptionFilter + MiniDumpWriteDump become
#  * sigaction for SIGSEGV/SIGBUS/SIGFPE/SIGILL/SIGABRT/SIGSYS/SIGTRAP on an alternate signal stack;
#  * a text report "<DumpPath>/YYYY-MM-DD HH_MM_SS.<pid>.crash" (same name pattern as the .dmp files):
#    signal, fault address, registers, thread, backtrace (backtrace_symbols_fd) and /proc/self/maps,
#    written with async-signal-safe calls only; the backtrace is also printed to stderr;
#  * then the default action runs, so the kernel writes a core dump (Start raises the soft
#    RLIMIT_CORE to the hard limit; where it goes depends on /proc/sys/kernel/core_pattern).
# Symbolize offline: addr2line -e <exe> <address> (or open the core with gdb).
#-----------------------------------------------------------------------------------
import signal  # surely this is on PyPI
import execinfo  # surely this is on PyPI
import ucontext  # surely this is on PyPI
import sys.prctl  # surely this is on PyPI
import sys.resource  # surely this is on PyPI
import sys.syscall  # surely this is on PyPI
import sys.wait  # surely this is on PyPI

char CNtlMiniDump.m_szDumpPath[MAX_PATH + 1] = "."

class Anonymous:  # namespace (namespaces are just classes if you squint)
    s_crashSignals = [ SIGSEGV, SIGBUS, SIGFPE, SIGILL, SIGABRT, SIGSYS, SIGTRAP ]
    CRASH_SIGNAL_COUNT = ( len( s_crashSignals ) / len( s_crashSignals[0] ) )
    struct sigaction s_previousActions[CRASH_SIGNAL_COUNT]
    s_bInstalled = False
    s_gmtOffset = 0  # seconds east of UTC, taken in Start() (localtime is not signal-safe)
    s_nCrashing = 0  # first crashing thread writes the report
    s_szLastReport = ""

    ALT_STACK_SIZE = 64 * 1024
    thread_local void* t_pAltStack = None

    #------------------------------------------------------------------ async-signal-safe output
    def SafeWrite(fd, p, n) -> None:
        while n > 0:
            w = write( fd, p, n )
            if w <= 0:
                if w < 0 and EINTR == errno:
                    continue
                return
            p += w
            n -= w

    def SafeStr(fd, s) -> None:
        SafeWrite( fd, s, strlen( s ) )

    # unsigned number in base 10 or 16 into buf, returns length
    def FormatNum(buf, v, base, minWidth) -> "size_t":
        tmp = [None] * 32  # was char[32]
        n = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            d = ( v % base )
            tmp[n += 1] = ( d < 10 ? '0' + d : 'a' + d - 10 )
            v /= base
        if not (v and n < len( tmp )): break  # end of do-while
        while n < minWidth and n < len( tmp ):
            tmp[n += 1] = '0'
        for i in range(0, n):
            buf[i] = tmp[n - 1 - i]
        buf[n] = '\0'
        return n

    def SafeNum(fd, v, base=10) -> None:
        buf = [None] * 40  # was char[40]
        if 16 == base:
            SafeStr( fd, "0x" )
        SafeWrite( fd, buf, FormatNum( buf, v, base, 16 == base ? 16 : 0 ) )

    def SignalName(sig) -> "char":
        match sig:
            case SIGSEGV:
                return "SIGSEGV (invalid memory access)"
            case SIGBUS:
                return "SIGBUS (bus error)"
            case SIGFPE:
                return "SIGFPE (arithmetic error)"
            case SIGILL:
                return "SIGILL (illegal instruction)"
            case SIGABRT:
                return "SIGABRT (abort)"
            case SIGSYS:
                return "SIGSYS (bad system call)"
            case SIGTRAP:
                return "SIGTRAP (trap / __debugbreak)"
            case _:
                return "signal"

    # civil date from days since 1970-01-01 (H. Hinnant), signal-safe replacement for localtime
    def CivilFromEpoch(t, y, mo, d, h, mi, s) -> None:
        long long days = t / 86400
        long long rem = t % 86400
        if rem < 0:
            rem += 86400
            days -= 1
        *h = ( rem / 3600 ); *mi = ( rem % 3600 / 60 ); *s = ( rem % 60 )
        days += 719468
        long long era = ( days >= 0 ? days : days - 146096 ) / 146097
        doe = ( days - era * 146097 )
        yoe = ( doe - doe / 1460 + doe / 36524 - doe / 146096 ) / 365
        long long yy = (long long)yoe + era * 400
        doy = doe - ( 365 * yoe + yoe / 4 - yoe / 100 )
        mp = ( 5 * doy + 2 ) / 153
        *d = ( doy - ( 153 * mp + 2 ) / 5 + 1 )
        *mo = ( mp < 10 ? mp + 3 : mp - 9 )
        *y = ( yy + ( *mo <= 2 ? 1 : 0 ) )

    # "<DumpPath>/YYYY-MM-DD HH_MM_SS.<pid>.<ext>" without snprintf (signal-safe)
    def BuildReportPath(out, outSize, ext) -> None:
        int y, mo, d, h, mi, s
        CivilFromEpoch( (long long)time( None ) + s_gmtOffset, y, mo, d, h, mi, s )

        n = 0
        dir = CNtlMiniDump.GetDumpPath()
        while True:  # was: for(; *dir && n + 1 < outSize; ++dir)  TODO(snake): figure out what this loop does
            out[n += 1] = ( '\\' == *dir ) ? '/' : *dir

        tmp = [None] * 64  # was char[64]
        t = 0
        tmp[t += 1] = '/'
        t += FormatNum( tmp + t, y, 10, 4 ); tmp[t += 1] = '-'
        t += FormatNum( tmp + t, mo, 10, 2 ); tmp[t += 1] = '-'
        t += FormatNum( tmp + t, d, 10, 2 ); tmp[t += 1] = ' '
        t += FormatNum( tmp + t, h, 10, 2 ); tmp[t += 1] = '_'
        t += FormatNum( tmp + t, mi, 10, 2 ); tmp[t += 1] = '_'
        t += FormatNum( tmp + t, s, 10, 2 ); tmp[t += 1] = '.'
        t += FormatNum( tmp + t, getpid(), 10, 0 ); tmp[t += 1] = '.'
        while True:  # was: for(const char* e = ext; *e && t + 1 < sizeof( tmp ); ++e)  TODO(snake): figure out what this loop does
            tmp[t += 1] = *e
        for i in range(0, t and n + 1 < outSize):
            out[n += 1] = tmp[i]
        out[n] = '\0'

    def WriteThreadLine(fd) -> None:
        szName = [ 0 ]
        prctl( PR_GET_NAME, szName, 0, 0, 0 )
        SafeStr( fd, "Thread    : " )
        SafeNum( fd, (unsigned long long)syscall( SYS_gettid ) )
        SafeStr( fd, " \"" )
        SafeStr( fd, szName )
        SafeStr( fd, "\"\n" )

    def WriteBacktrace(fd) -> None:
        frames = [None] * 64  # was void[64]
        n = backtrace( frames, 64 )
        SafeStr( fd, "Backtrace (addr2line -e <exe> <address>):\n" )
        backtrace_symbols_fd( frames, n, fd )

    def WriteMaps(fd) -> None:
        SafeStr( fd, "\nMemory map (/proc/self/maps):\n" )
        maps = open( "/proc/self/maps", O_RDONLY | O_CLOEXEC )
        if maps < 0:
            return
        buf = [None] * 4096  # was char[4096]
        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
            r = read( maps, buf, len( buf ) )
            if r < 0 and EINTR == errno:
                continue
            if r <= 0:
                break
            SafeWrite( fd, buf, r )
        close( maps )

    def WriteRegisters(fd, pContext) -> None:
        # #if defined(__x86_64__)
        if None == pContext:
            return
        uc = pContext
        struct: "const" = None
        SafeStr( fd, "Registers :\n" )
        for i in range(0, len( regs ) / len( regs[0] )):
            SafeStr( fd, "  " )
            SafeStr( fd, regs[i].name )
            SafeStr( fd, " = " )
            SafeNum( fd, (unsigned long long)uc.uc_mcontext.gregs[regs[i].reg], 16 )
            SafeStr( fd, ( i % 4 == 3 ) ? "\n" : "" )
        SafeStr( fd, "\n" )
        # #else
        fd; pContext
        # #endif

    def WriteReport(fd, sig, pInfo, pContext, title) -> None:
        SafeStr( fd, title )
        SafeStr( fd, "\nSignal    : " )
        if sig > 0:
            SafeStr( fd, SignalName( sig ) )
            SafeStr( fd, " (" ); SafeNum( fd, (unsigned long long)sig ); SafeStr( fd, ")" )
            if pInfo:
                SafeStr( fd, " code " )
                SafeNum( fd, (unsigned long long)pInfo.si_code )
                SafeStr( fd, " address " )
                SafeNum( fd, (unsigned long long)pInfo.si_addr, 16 )
        else:
            SafeStr( fd, "none (snapshot)" )
        SafeStr( fd, "\nProcess   : " )
        SafeNum( fd, (unsigned long long)getpid() )
        SafeStr( fd, "\n" )
        WriteThreadLine( fd )
        WriteRegisters( fd, pContext )
        WriteBacktrace( fd )
        WriteMaps( fd )

    def CopyReportPath(path) -> None:
        i = 0
        while True:  # was: for(; path[i] && i + 1 < sizeof( s_szLastReport ); ++i)  TODO(snake): figure out what this loop does
            s_szLastReport[i] = path[i]
        s_szLastReport[i] = '\0'

    def CrashHandler(sig, pInfo, pContext) -> None:
        savedErrno = errno

        # SA_RESETHAND already restored the default action for sig. Only the first crashing
        # thread writes the report; others fall through to the default action (the process dies anyway).
        if 0 == __atomic_exchange_n( s_nCrashing, 1, __ATOMIC_SEQ_CST ):
            szPath = [None] * MAX_PATH + 64  # was char[MAX_PATH + 64]
            BuildReportPath( szPath, len( szPath ), "crash" )
            CopyReportPath( szPath )

            SafeStr( STDERR_FILENO, "\n*** DBO server crash: " )
            SafeStr( STDERR_FILENO, SignalName( sig ) )
            SafeStr( STDERR_FILENO, ", report: " )
            SafeStr( STDERR_FILENO, szPath )
            SafeStr( STDERR_FILENO, "\n" )
            WriteThreadLine( STDERR_FILENO )
            WriteBacktrace( STDERR_FILENO )

            fd = open( szPath, O_WRONLY | O_CREAT | O_TRUNC | O_CLOEXEC, 0644 )
            if fd >= 0:
                WriteReport( fd, sig, pInfo, pContext, "DBO server crash report" )
                close( fd )

        errno = savedErrno

        # Faults (SIGSEGV from a bad pointer...) re-execute the instruction on return and die with the
        # default action, keeping the original registers in the core. Signals sent by raise/abort/kill
        # do not come back, so send them again (the default action is in place, SA_NODEFER is set).
        if None == pInfo or pInfo.si_code <= 0:
            raise( sig )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Start()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Stop()


#-----------------------------------------------------------------------------------
#		Purpose	: install the crash handler (SetUnhandledExceptionFilter on Windows)
#		Return	:
#-----------------------------------------------------------------------------------
def Start(self) -> "bool":
    # local time offset now: the handler cannot call localtime
    now = time( None )
    struct tm local
    if localtime_r( now, local ):
        s_gmtOffset = local.tm_gmtoff

    # backtrace() loads libgcc on its first call (malloc): do it here, not in the handler
    warm = [None] * 2  # was void[2]
    backtrace( warm, 2 )

    # allow core dumps up to the hard limit (the minidump equivalent)
    struct rlimit rl
    if 0 == getrlimit( RLIMIT_CORE, rl ) and rl.rlim_cur != rl.rlim_max:
        rl.rlim_cur = rl.rlim_max
        setrlimit( RLIMIT_CORE, rl )
    prctl( PR_SET_DUMPABLE, 1, 0, 0, 0 )

    PrepareThread()

    if s_bInstalled:
        return True

    struct sigaction sa
    memset( sa, 0, len( sa ) )
    sa.sa_sigaction = CrashHandler
    sa.sa_flags = SA_SIGINFO | SA_ONSTACK | SA_RESETHAND | SA_NODEFER
    sigemptyset( sa.sa_mask )

    for i in range(0, CRASH_SIGNAL_COUNT):
        sigaction( s_crashSignals[i], sa, s_previousActions[i] )

    s_bInstalled = True
    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Stop(self) -> None:
    if False == s_bInstalled:
        return

    for i in range(0, CRASH_SIGNAL_COUNT):
        sigaction( s_crashSignals[i], s_previousActions[i], None )

    s_bInstalled = False


#-----------------------------------------------------------------------------------
#		Purpose	: alternate signal stack for the calling thread (stack overflow reports)
#		Return	:
#-----------------------------------------------------------------------------------
def PrepareThread(self) -> None:
    if None != t_pAltStack:
        return

    # keep a stack someone else (a sanitizer runtime) already installed
    current: "stack_t" = None
    if 0 == sigaltstack( None, current ) and 0 == ( current.ss_flags & SS_DISABLE ):
        return

    pStack = malloc( ALT_STACK_SIZE )
    if None == pStack:
        return

    ss: "stack_t" = None
    memset( ss, 0, len( ss ) )
    ss.ss_sp = pStack
    ss.ss_size = ALT_STACK_SIZE
    ss.ss_flags = 0
    if 0 != sigaltstack( ss, None ):
        free( pStack )
        return

    t_pAltStack = pStack


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReleaseThread(self) -> None:
    if None == t_pAltStack:
        return

    current: "stack_t" = None
    if 0 == sigaltstack( None, current ) and current.ss_sp == t_pAltStack:
        ss: "stack_t" = None
        memset( ss, 0, len( ss ) )
        ss.ss_flags = SS_DISABLE
        sigaltstack( ss, None )

    free( t_pAltStack )
    t_pAltStack = None


#-----------------------------------------------------------------------------------
#		Purpose	: report of the current thread without stopping the process
#				  ("<DumpPath>/....snapshot" text file). With DBO_SNAPSHOT_CORE=1 a forked
#				  copy of the process also aborts to leave a core dump of this moment.
#		Return	:
#-----------------------------------------------------------------------------------
def Snapshot(self) -> None:
    szPath = [None] * MAX_PATH + 64  # was char[MAX_PATH + 64]
    BuildReportPath( szPath, len( szPath ), "snapshot" )
    CopyReportPath( szPath )

    fd = open( szPath, O_WRONLY | O_CREAT | O_TRUNC | O_CLOEXEC, 0644 )
    if fd >= 0:
        WriteReport( fd, 0, None, None, "DBO server snapshot (CNtlMiniDump::Snapshot, process keeps running)" )
        close( fd )

    pCore = getenv( "DBO_SNAPSHOT_CORE" )
    if pCore and '1' == pCore[0]:
        pid = fork()
        if 0 == pid:
            signal( SIGABRT, SIG_DFL )
            abort()
        elif pid > 0:
            status = 0
            waitpid( pid, status, 0 )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def UnitTest(self) -> "int":
    class CTest:
        # public:  (we are all consenting adults here)
        self.m_nNumber: "int" = None


    CNtlMiniDump.Start()


    CTest * volatile pTest = None

    pTest.m_nNumber = 1


    CNtlMiniDump.Stop()

    return 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetDumpPath(self, lptFilePath) -> None:
    _tcscpy_s( m_szDumpPath, MAX_PATH, lptFilePath )

    return


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLastReportPath(self) -> "char":
    return s_szLastReport

# #endif // _WIN32
