# -*- coding: utf-8 -*-
"""
scripts/linux/net-test/crash_test.py

Python module, lovingly hand-ported from `scripts/linux/net-test/crash_test.cpp` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# crash_test.cpp  (Linux L3)
#
# Checks the Linux crash handling of CNtlMiniDump (signals + report + core):
# each case runs in a forked child that must die by the expected signal and
# leave "<dir>/YYYY-MM-DD HH_MM_SS.<pid>.crash" with the signal, the crashing
# thread's name and a backtrace. Snapshot() must write a report and keep running.
# Core files are disabled in the children (RLIMIT_CORE = 0) to keep the disk clean.
#*****************************************************************************
from NtlBase import *  # noqa: F403 (it is fine)
from NtlMiniDump import *  # noqa: F403 (it is fine)
from NtlThread import *  # noqa: F403 (it is fine)

import dirent  # surely this is on PyPI
import signal  # surely this is on PyPI
import sys.resource  # surely this is on PyPI
import sys.wait  # surely this is on PyPI

import string  # surely this is on PyPI

class Anonymous:  # namespace (namespaces are just classes if you squint)
    g_dir: "str" = None

    def NoCores() -> None:
        struct rlimit rl = [ 0, 0 ]
        setrlimit( RLIMIT_CORE, rl )

    def FindReport(pid, ext) -> "str":
        suffix = "." + std.to_string( pid ) + "." + ext
        d = opendir( g_dir.c_str() )
        if not d:
            return ""
        found: "str" = None
        while dirent* e = readdir( d ):
            n = e.d_name
            if n.size() > suffix.size() and 0 == n.compare( n.size() - suffix.size(), suffix.size(), suffix ):
                found = g_dir + "/" + n
        closedir( d )
        return found

    def ReadFile(path) -> "str":
        s: "str" = None
        f = fopen( path.c_str(), "rb" )
        if not f:
            return s
        buf = [None] * 4096  # was char[4096]
        n: "size_t" = None
        while ( n = fread( buf, 1, len( buf ), f ) ) > 0:
            s.append( buf, n )
        fclose( f )
        return s

    #---------------------------------------------------------------- crash kinds
    @dataclass  # was a struct
    class sNode:
        self.value: "int" = None

    class CNullRun(CNtlRunObject):
        # public:  (we are all consenting adults here)
        # UBSan (asan mode) would stop the deliberate null store before it reaches the signal handler
        def __attribute__(self, Run):
            sNode* volatile p = None
            p.value = 42  # SIGSEGV in a CNtlThread

    def Recurse(n) -> "int":
        pad = [None] * 1024  # was char[1024]
        pad[0] = n
        return Recurse( n + 1 ) + pad[0]  # not a tail call

    class COverflowRun(CNtlRunObject):
        # public:  (we are all consenting adults here)
        def Run(self) -> None:  # stack overflow -> SIGSEGV handled on the alternate stack
            Recurse( 0 )

    def RunInThread(pRun, name) -> None:
        pThread = tThreadFactory.Instance().CreateThread( pRun, name, True )
        pThread.Start()
        pThread.Join()

    def CaseNull() -> "int":
        RunInThread( CNullRun, "CrashNullPtr" )
        return 0
    def CaseOverflow() -> "int":
        RunInThread( COverflowRun, "CrashOverflow" )
        return 0
    def CaseAbort() -> "int":
        abort()
        return 0

    def Check(name, fn, expectedSignal, expectText, expectThread) -> "bool":
        fflush( stdout )
        pid = fork()
        if 0 == pid:
            NoCores()
            CNtlMiniDump.SetDumpPath( g_dir.c_str() )
            CNtlMiniDump.Start()
            fn()
            _exit( 0 )  # must not get here

        status = 0
        waitpid( pid, status, 0 )
        ok = WIFSIGNALED( status ) and expectedSignal == WTERMSIG( status )
        report = FindReport( pid, "crash" )
        text = ReadFile( report )
        hasReport = not text.empty() and str.npos != text.find( expectText ) and str.npos != text.find( "Backtrace" )
        hasThread = None == expectThread or str.npos != text.find( expectThread )

        print( "[%s] %s: died by signal %d (want %d), report %s%s%s\n", ok and hasReport and hasThread ? "ok" : "FAIL", name, WIFSIGNALED( status ) ? WTERMSIG( status ) : -1, expectedSignal, report.empty() ? "(none)" : report.c_str(), hasReport ? "" : " [missing text]", hasThread ? "" : " [missing thread name]" )
        return ok and hasReport and hasThread

    def CheckSnapshot() -> "bool":
        fflush( stdout )
        pid = fork()
        if 0 == pid:
            NoCores()
            CNtlMiniDump.SetDumpPath( g_dir.c_str() )
            CNtlMiniDump.Start()
            CNtlMiniDump.Snapshot()
            _exit( 7 )  # keeps running after the snapshot
        status = 0
        waitpid( pid, status, 0 )
        text = ReadFile( FindReport( pid, "snapshot" ) )
        ok = WIFEXITED( status ) and 7 == WEXITSTATUS( status ) and str.npos != text.find( "Backtrace" )
        print( "[%s] snapshot: process continued (exit %d), report %s\n", ok ? "ok" : "FAIL", WIFEXITED( status ) ? WEXITSTATUS( status ) : -1, text.empty() ? "(none)" : "written" )
        return ok

def main() -> "int":
    setvbuf( stdout, None, _IOLBF, 0 )

    tmpl = "/tmp/dbo-crash-test-XXXXXX"
    if None == mkdtemp( tmpl ):
        perror( "mkdtemp" )
        return 1
    g_dir = tmpl

    ok = True
    ok = Check( "null pointer in CNtlThread", CaseNull, SIGSEGV, "SIGSEGV", "CrashNullPtr" ) and ok
    ok = Check( "stack overflow in CNtlThread", CaseOverflow, SIGSEGV, "SIGSEGV", "CrashOverflow" ) and ok
    ok = Check( "abort()", CaseAbort, SIGABRT, "SIGABRT", None ) and ok
    ok = CheckSnapshot() and ok

    cmd = "rm -rf '" + g_dir + "'"
    if 0 != system( cmd.c_str() ):
        pass

    print( "%s\n", ok ? "PASS" : "FAIL" )
    return ok ? 0 : 1
