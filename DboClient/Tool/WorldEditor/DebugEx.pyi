# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/DebugEx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/DebugEx.h` (3326 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DebugEx.h - Extended tracing/dumping/asserting utility set
#
#////////////////////////////////////////////////////////////////////////

# pragma once: Python only imports a module once, so this is now a feature

import windows  # surely this is on PyPI
import stdio  # surely this is on PyPI
import limits  # surely this is on PyPI
import math  # surely this is on PyPI
import tchar  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import malloc  # surely this is on PyPI
import crtdbg  # surely this is on PyPI
import imagehlp  # surely this is on PyPI

# #pragma comment( lib, "imagehlp.lib" )

# #pragma warning (disable: 4005 4530 4267 4786)

import algorithm  # surely this is on PyPI
import string  # surely this is on PyPI
import vector  # surely this is on PyPI
import list  # surely this is on PyPI
import set  # surely this is on PyPI

# #if !defined(MAX_SUPPORTED_TRACE_LEVEL)  (preprocessor? i barely know her)
MAX_SUPPORTED_TRACE_LEVEL = 9
# #endif
# #if !defined(MAX_FORMAT_LEN)
MAX_FORMAT_LEN = 1024
# #endif
# #if !defined(MAX_TRACE_MSG_LEN)
MAX_TRACE_MSG_LEN = 1024
# #endif
# #if !defined(MAX_DUMPED_DATA_LEN)
MAX_DUMPED_DATA_LEN = 2048
# #endif

# #if !defined(BLIND_ARG_LIST_DEPTH)
BLIND_ARG_LIST_DEPTH = 5
# #endif

MAX_ROLLBACKS = 32

# #if !defined(MAX_STR_ARG_LEN)
MAX_STR_ARG_LEN = 32
# #endif

# #if !defined(MAX_THREADS)
MAX_THREADS = 64
# #endif

ALL_TRACE_LEVELS = (-1)
CRASH_REPORT_LEVEL = (-2)

class dbgTracer_FileOpts(IntEnum):
    TraceWriteThrough = 0x01
    TraceNewLog = 0x02

class dbgTracer_TraceOpts(IntEnum):
    # Additional information flags
    TraceSystemTime = 0x01
    TraceLocation = 0x02
    TracePID = 0x04
    TraceTID = 0x08
    TracePrTime = 0x10
    TraceThrTime = 0x20
    TraceRealPrThrTime = 0x40
    TraceAddInfoMask = 0xFF
    # Functions information flags
    TraceFnName = 0x0100
    TraceFnArgTypes = 0x0200
    TraceFnArgs = 0x0400
    TraceFnCallDisp = 0x0800
    TraceFnStripTemplArgs = 0x1000
    TraceFnStripStringArgs = 0x2000
    TraceFnNoRawWideStrings = 0x4000
    TraceFnDontUndecorate = 0x8000
    TraceFnInfoMask = TraceFnName | TraceFnArgTypes | TraceFnArgs | TraceFnCallDisp |
    TraceFnStripStringArgs | TraceFnStripTemplArgs | TraceFnDontUndecorate = auto()
    # Representation flags
    TraceMicroseconds = 0x00010000
    TraceRtiHex = 0x00020000
    TraceFnDecIntArgs = 0x00040000
    TraceFnHexIntArgs = 0x00080000
    TraceFnDispHex = 0x00100000
    TraceFnReprMask = TraceFnDecIntArgs | TraceFnHexIntArgs | TraceFnDispHex
    TraceFnMask = TraceFnInfoMask | TraceFnReprMask
    # Destination flags
    TraceDbgOutput = 0x00400000
    TraceMemBuffer = 0x00800000
    # Predefined flag combinations
    TracePrThrID = TracePID | TraceTID
    TracePrThrTime = TracePrTime | TraceThrTime
    TraceRTI = TracePrThrID | TracePrThrTime
    TraceFnArgsStripped = TraceFnArgs | TraceFnStripTemplArgs | TraceFnStripStringArgs
    TraceFnArgTypesStripped = TraceFnArgTypes | TraceFnStripTemplArgs
    TraceStdInfo = TraceDbgOutput | TraceSystemTime | TraceTID | TraceMicroseconds
    TraceAll = TraceDbgOutput | TraceSystemTime | TraceLocation | TraceRTI | TraceFnArgs | TraceMicroseconds
    TraceStdStackInfo = TraceLocation | TraceFnArgsStripped | TraceFnCallDisp

class dbgTracer_DumpTypes(IntEnum):
    DumpHex = 0
    DumpDec = 1
    DumpRadixMask = 1

    DumpBytes = 0
    DumpWords = 2
    DumpDwords = 4
    DumpQwords = 6
    Dump8 = 0
    Dump16 = 2
    Dump32 = 4
    Dump64 = 6
    DumpElemSizeMask = 0x0E  # 1110

    DumpNoText = 0
    DumpAscii = 16
    DumpUnicode = 32
    DumpTchars = 48
    DumpTextReprMask = 0x30  # 0011 0000

    DumpBoundNone = 0
    DumpBoundBrackets = 64
    DumpBoundBraces = 128
    DumpBoundAngleBrackets = 192
    DumpBoundMask = 0xC0  # 1100 0000

    DumpDelimSpace = 0
    DumpDelimComma = 256
    DumpDelimMask = 0x100

# #if defined(TRACE)
# #undef  TRACE
# #endif
# #if  defined(VERIFY)
# #undef  VERIFY
# #endif
# #if  defined(ASSERT)
# #undef  ASSERT
# #endif

# typedef  void  (*COMPUTER_CFG_INFO) ( LPTSTR pszBuf )  # The size of pszBuf is 4K.

# typedef  void  (*CRASHREPORTCALLBACK) ( PEXCEPTION_POINTERS pExceptionInfo, HANDLE hRptFile, LPCTSTR pcszRptFullPath, LPCTSTR pcszRptFileName, LPCTSTR pcszAppFullPath, LPCTSTR pcszAppFileName)

# #if defined(_DEBUG)  ||  defined(RELEASE_TRACE)  ||  !defined(TRACE_NO_CRASH_REPORT)

class __dbg_util:  # namespace (namespaces are just classes if you squint)

    #////////////////////////////////////////////////////////////////////////
    # class CBooster - Temporary priority boost
    #

    # #if defined(_MT)
    class CBooster:
        self.m_dwPrevPriority: "DWORD" = None
        self.m_hThread: "HANDLE" = None
        # public:  (we are all consenting adults here)
        def __init__(self, dwNewPriority=THREAD_PRIORITY_TIME_CRITICAL):
            super().__init__()  # was a C++ initializer list: m_hThread(NULL)
            Boost(dwNewPriority)
        def __init__(self, bBoost, dwNewPriority=THREAD_PRIORITY_TIME_CRITICAL):
            super().__init__()  # was a C++ initializer list: m_hThread(NULL)
            if bBoost:
                Boost(dwNewPriority)
        def __del__(self):
            Restore()

        def Boost(self, dwNewPriority=THREAD_PRIORITY_TIME_CRITICAL) -> None:
            m_dwPrevPriority = GetThreadPriority (m_hThread)
            if m_dwPrevPriority != dwNewPriority:
                m_hThread = GetCurrentThread()
                SetThreadPriority (m_hThread, dwNewPriority)

        def Restore(self) -> None:
            if m_hThread:
                SetThreadPriority (m_hThread, m_dwPrevPriority)
                m_hThread = None
    # #else
    class CBooster:
        # public:  (we are all consenting adults here)

        def __init__(self, dwNewPriority=THREAD_PRIORITY_TIME_CRITICAL):
            pass  # TODO(snake): port the rest of this

        def __init__(self, bBoost, dwNewPriority=THREAD_PRIORITY_TIME_CRITICAL):
            pass  # TODO(snake): port the rest of this

        def __del__(self):
            pass  # TODO(snake): port the rest of this

        def Boost(self, dwNewPriority=THREAD_PRIORITY_TIME_CRITICAL) -> None:
            pass  # TODO(snake): port the rest of this

        def Restore(self) -> None:
            pass  # TODO(snake): port the rest of this
    # #endif //_MT

    #////////////////////////////////////////////////////////////////////////
    # PSAPI declarations
    #
    # #ifndef _PSAPI_H_

    @dataclass  # was a struct
    class _MODULEINFO:
        self.lpBaseOfDll: "LPVOID" = None
        self.SizeOfImage: "DWORD" = None
        self.EntryPoint: "LPVOID" = None
    LPMODULEINFO: "MODULEINFO," = None

    # #endif  // !_PSAPI_H_

    # typedef  DWORD (WINAPI *GETMAPPEDFILENAMEA) ( HANDLE hProcess, LPVOID lpv, LPSTR lpFilename, DWORD nSize)
    # typedef  BOOL  (WINAPI *ENUMPROCESSMODULES) ( HANDLE hProcess, HMODULE *lphModule, DWORD cb, LPDWORD lpcbNeeded)
    # typedef  BOOL  (WINAPI *GETMODULEINFORMATION) ( HANDLE hProcess, HMODULE hModule, LPMODULEINFO lpmodinfo, DWORD cb)

    #////////////////////////////////////////////////////////////////////////
    # class CToolHelp
    #
    class CToolHelp:
        # public:  (we are all consenting adults here)
        # #ifndef _INC_TOOLHELP32

        @dataclass  # was a struct
        class tagMODULEENTRY32:
            self.dwSize: "DWORD" = None
            self.th32ModuleID: "DWORD" = None  # This module
            self.th32ProcessID: "DWORD" = None  # owning process
            self.GlblcntUsage: "DWORD" = None  # Global usage count on the module
            self.ProccntUsage: "DWORD" = None  # Module usage count in th32ProcessID's context
            self.modBaseAddr: "BYTE" = None  # Base address of module in th32ProcessID's context
            self.modBaseSize: "DWORD" = None  # Size in bytes of module starting at modBaseAddr
            self.hModule: "HMODULE" = None  # The hModule of this module in th32ProcessID's context
            self.szModule = [None] * 256  # was char[256]
            self.szExePath = [None] * MAX_PATH  # was char[MAX_PATH]
        PMODULEENTRY32 = MODULEENTRY32
        LPMODULEENTRY32 = MODULEENTRY32

        @dataclass  # was a struct
        class tagTHREADENTRY32:
            self.dwSize: "DWORD" = None
            self.cntUsage: "DWORD" = None
            self.th32ThreadID: "DWORD" = None  # this thread
            self.th32OwnerProcessID: "DWORD" = None  # Process this thread is associated with
            self.tpBasePri: "LONG" = None
            self.tpDeltaPri: "LONG" = None
            self.dwFlags: "DWORD" = None
        PTHREADENTRY32 = THREADENTRY32
        LPTHREADENTRY32 = THREADENTRY32

        TH32CS_SNAPHEAPLIST = 0x00000001
        TH32CS_SNAPPROCESS = 0x00000002
        TH32CS_SNAPTHREAD = 0x00000004
        TH32CS_SNAPMODULE = 0x00000008
        TH32CS_SNAPMODULE32 = 0x00000010
        TH32CS_SNAPALL = (TH32CS_SNAPHEAPLIST | TH32CS_SNAPPROCESS | TH32CS_SNAPTHREAD | TH32CS_SNAPMODULE)
        TH32CS_INHERIT = 0x80000000

        # #endif  // !_INC_TOOLHELP32

        class Flags(IntEnum):
            HeapList = TH32CS_SNAPHEAPLIST
            Process = TH32CS_SNAPPROCESS
            Thread = TH32CS_SNAPTHREAD
            Module = TH32CS_SNAPMODULE
            Module32 = TH32CS_SNAPMODULE32
            All = TH32CS_SNAPALL
            Inherit = TH32CS_INHERIT

        # private:  (we are all consenting adults here)
        # typedef  HANDLE  (WINAPI *CREATETOOLHELP32SNAPSHOT) ( DWORD dwFlags, DWORD th32ProcessID )
        # typedef  BOOL  (WINAPI *MODULE32FIRST) ( HANDLE hSnapshot, LPMODULEENTRY32 lpme )
        # typedef  BOOL  (WINAPI *MODULE32NEXT) ( HANDLE hSnapshot, LPMODULEENTRY32 lpme )
        # typedef  BOOL  (WINAPI *THREAD32FIRST) ( HANDLE hSnapshot, LPTHREADENTRY32 lpte )
        # typedef  BOOL  (WINAPI *THREAD32NEXT) ( HANDLE hSnapshot, LPTHREADENTRY32 lpte )
        # typedef  HANDLE  (WINAPI *OPENTHREAD) ( DWORD dwDesiredAccess, BOOL bInheritHandle, DWORD dwThreadId)

        self.m_fnCreateToolhelp32Snapshot: "CREATETOOLHELP32SNAPSHOT" = None
        self.m_fnModule32First: "MODULE32FIRST" = None
        self.m_fnModule32Next: "MODULE32NEXT" = None
        self.m_fnThread32First: "THREAD32FIRST" = None
        self.m_fnThread32Next: "THREAD32NEXT" = None
        self.m_fnOpenThread: "OPENTHREAD" = None

        self.m_hDll: "HMODULE" = None
        self.m_hSnapshot: "HANDLE" = None
        self.m_me32: "MODULEENTRY32" = None
        self.m_te32: "THREADENTRY32" = None

        # public:  (we are all consenting adults here)
        def __init__(self):
            super().__init__()  # was a C++ initializer list: m_hSnapshot(INVALID_HANDLE_VALUE)
            m_hDll = LoadLibrary (_T("kernel32.dll"))
            if m_hDll:
                m_fnCreateToolhelp32Snapshot = GetProcAddress(m_hDll, "CreateToolhelp32Snapshot")
                m_fnModule32First = GetProcAddress(m_hDll, "Module32First")
                m_fnModule32Next = GetProcAddress(m_hDll, "Module32Next")
                m_fnThread32First = GetProcAddress(m_hDll, "Thread32First")
                m_fnThread32Next = GetProcAddress(m_hDll, "Thread32Next")
                m_fnOpenThread = GetProcAddress(m_hDll, "OpenThread")
                if not m_fnCreateToolhelp32Snapshot or not m_fnModule32First or not m_fnModule32Next or not m_fnThread32First or not m_fnThread32Next:
                    FreeLibrary (m_hDll)
                    m_hDll = None
            ZeroMemory (m_me32, len(MODULEENTRY32))
            m_me32.dwSize = len(MODULEENTRY32)
            ZeroMemory (m_te32, len(THREADENTRY32))
            m_te32.dwSize = len(THREADENTRY32)
        def __del__(self):
            CloseSnapshot()
            if m_hDll:
                FreeLibrary (m_hDll)

        def IsAvailable(self) -> "bool":
            return m_hDll ? True : False
        def CanGetThreadHandles(self) -> "bool":
            return m_fnOpenThread ? True : False

        def CreateSnapshot(self, dwFlags, dwProcessID=0) -> "bool":
            if m_hDll:
                m_hSnapshot = m_fnCreateToolhelp32Snapshot(dwFlags, dwProcessID)
                if m_hSnapshot != INVALID_HANDLE_VALUE:
                    return True
            return False
        def CloseSnapshot(self) -> None:
            if m_hSnapshot != INVALID_HANDLE_VALUE:
                CloseHandle (m_hSnapshot)
                m_hSnapshot = INVALID_HANDLE_VALUE

        def Module32First(self) -> "BOOL":
            return m_fnModule32First (m_hSnapshot, m_me32)
        def Module32Next(self) -> "BOOL":
            return m_fnModule32Next (m_hSnapshot, m_me32)
        def GetModuleBaseAddr(self) -> "BYTE":
            return m_me32.modBaseAddr
        def GetModuleSize(self) -> "DWORD":
            return m_me32.modBaseSize
        def Thread32First(self) -> "BOOL":
            return m_fnThread32First (m_hSnapshot, m_te32)
        def Thread32Next(self) -> "BOOL":
            return m_fnThread32Next (m_hSnapshot, m_te32)
        def GetThreadID(self) -> "DWORD":
            return m_te32.th32ThreadID
        def GetThreadOwnerProcessID(self) -> "DWORD":
            return m_te32.th32OwnerProcessID
        def GetThreadHandle(self, dwDesiredAccess=THREAD_ALL_ACCESS, bInheritHandle=False) -> "HANDLE":
            return m_fnOpenThread (dwDesiredAccess, bInheritHandle, m_te32.th32ThreadID)


    #////////////////////////////////////////////////////////////////////////
    # Crash report callbacks

    # Processor information
    dw = dword ptr

    @dataclass  # was a struct
    class ProcessorSignature:
        DWORD m_Stepping : 4,
        m_Model : 4,
        m_InstFamily : 4

    @dataclass  # was a struct
    class ProcessorFeatureBits:
        DWORD m_FPU : 1,  # 0: Floating Point Unit
        m_VME : 1,  # 1: Virtual Mode Extension
        m_DE : 1,  # 2: Debugging Extension
        m_PSE : 1,  # 3: Page Size Extension
        m_RDTSC : 1,  # 4: Time Stamp Counter
        m_MSR : 1,  # 5: Model Specific Registers
        m_PAE : 1,  # 6: Physical Address Extension
        m_MCE : 1,  # 7: Machine Check Exception
        m_CMPXCHG8B : 1,  # 8: CMPXCHG8B instruction
        m_APIC : 1,  # 9: On-chip APIC unit
        m_Reserved : 1,
        m_SEP : 1,  # 11: Fast System Call (SYSENTER/SYSEXIT)
        m_MTRR : 1,  # 12: Memory Type Range Registers
        m_PGE : 1,  # 13: Paging Global Extension
        m_MCA : 1,  # 14: Machine-Check Architecture.
        m_CMOV : 1,  # 15: Conditional Move Instructions (CMOVcc/FCMOVcc/FCOMI)
        m_PAT : 1,  # 16: Page Attribute Table
        m_PSE36 : 1,  # 17: 36-bit Page Size Extension
        m_IntelAmdSpec : 5,  # Intel/AMD specific features
        m_MMX : 1,  # 23: MMX?Technology
        m_FXSR : 1,  # 24: Fast Save and Restore (FXSAVE/FXSTOR)
        m_SSE : 1  # 25: Streaming SIMD Extensions

    @dataclass  # was a struct
    class IntelFeatureBits:
        DWORD m_CommonBits1 : 19,
        m_CLFLUSH : 1,  # 19: CLFLUSH Instruction
        m_Reserved1 : 1,
        m_DS : 1,  # 21: Debug Trace Store.
        m_ACPI : 1,  # 22: ACPI Support.
        m_CommonBits2 : 3,
        m_SSE2 : 1,  # 26: Streaming SIMD Extensions - 2
        m_SS : 1,  # 27: Self-Snoop
        m_Reserved2 : 1,
        m_TM : 1  # 29: Thermal Monitor

    @dataclass  # was a struct
    class AmdFeatureBits:
        DWORD m_CommonBits1 : 19,
        m_MP : 1,  # 19: Multiprocessing Capable
        m_Reserved1 : 2,
        m_MME : 1,  # 22: Multimedia Instruction Extensions
        m_CommonBits2 : 3,
        m_Reserved2 : 4,
        m_3DNowExt : 1,  # 30: Extensions to the 3DNow! instructions set
        m_3DNow : 1  # 31: 3DNow! instructions set

    inline
    def CharToTchar(psz, ptsz, nLen) -> None:
        # #if defined(_UNICODE) || defined(UNICODE)
        MultiByteToWideChar (CP_ACP, 0, psz, nLen, ptsz, nLen)
        # #else
        lstrcpyA (ptsz, psz)
        # #endif  // !_UNICODE

    inline
    def TraceProcessorFeatures(pszBuf, bIntel, dwFeatures, dwExtFeatures) -> None:
        pfb = *(ProcessorFeatureBits*)&dwFeatures
        nLen = 0
        nLen += wsprintf (pszBuf + nLen, _T("        Processor features: "))
        # \r\n
        if pfb.m_FPU:
            nLen += wsprintf (pszBuf + nLen, _T("FPU, "))
        if pfb.m_MMX:
            nLen += wsprintf (pszBuf + nLen, _T("MMX, "))
        if pfb.m_SSE:
            nLen += wsprintf (pszBuf + nLen, _T("SSE, "))
        if bIntel:
            ifb = *(IntelFeatureBits*)&dwExtFeatures
            if ifb.m_SSE2:
                nLen += wsprintf (pszBuf + nLen, _T("SSE2, "))
            if ifb.m_CLFLUSH:
                nLen += wsprintf (pszBuf + nLen, _T("CLFLUSH, "))
        else:
            afb = *(AmdFeatureBits*)&dwExtFeatures
            if afb.m_MME:
                nLen += wsprintf (pszBuf + nLen, _T("MMX extensions, "))
            if afb.m_3DNow:
                nLen += wsprintf (pszBuf + nLen, _T("3DNow, "))
            if afb.m_3DNowExt:
                nLen += wsprintf (pszBuf + nLen, _T("3DNow extensions, "))
        if pfb.m_RDTSC:
            nLen += wsprintf (pszBuf + nLen, _T("RDTSC, "))
        if pfb.m_CMPXCHG8B:
            nLen += wsprintf (pszBuf + nLen, _T("CMPXCHG8B, "))
        if pfb.m_CMOV:
            nLen += wsprintf (pszBuf + nLen, _T("CMOV, "))

        if pszBuf[nLen - 2] == _T(','):
            nLen -= 2
        nLen += wsprintf (pszBuf + nLen, _T("\r\n        More processor features: "))

        if pfb.m_VME:
            nLen += wsprintf (pszBuf + nLen, _T("VME, "))
        if pfb.m_DE:
            nLen += wsprintf (pszBuf + nLen, _T("DE, "))
        if pfb.m_PSE:
            nLen += wsprintf (pszBuf + nLen, _T("PSE, "))
        if pfb.m_MSR:
            nLen += wsprintf (pszBuf + nLen, _T("MSR, "))
        if pfb.m_PAE:
            nLen += wsprintf (pszBuf + nLen, _T("PAE, "))
        if pfb.m_MCE:
            nLen += wsprintf (pszBuf + nLen, _T("MCE, "))
        if pfb.m_APIC:
            nLen += wsprintf (pszBuf + nLen, _T("APIC, "))
        if pfb.m_SEP:
            nLen += wsprintf (pszBuf + nLen, _T("SEP, "))
        if pfb.m_MTRR:
            nLen += wsprintf (pszBuf + nLen, _T("MTRR, "))
        if pfb.m_PGE:
            nLen += wsprintf (pszBuf + nLen, _T("PGE, "))
        if pfb.m_MCA:
            nLen += wsprintf (pszBuf + nLen, _T("MCA, "))
        if pfb.m_PAT:
            nLen += wsprintf (pszBuf + nLen, _T("PAT, "))
        if pfb.m_PSE36:
            nLen += wsprintf (pszBuf + nLen, _T("PSE36, "))
        if pfb.m_FXSR:
            nLen += wsprintf (pszBuf + nLen, _T("FXSR, "))

        if bIntel:
            ifb = *(IntelFeatureBits*)&dwExtFeatures
            if ifb.m_DS:
                nLen += wsprintf (pszBuf + nLen, _T("DS, "))
            if ifb.m_SS:
                nLen += wsprintf (pszBuf + nLen, _T("SS, "))
            if ifb.m_TM:
                nLen += wsprintf (pszBuf + nLen, _T("TM, "))
        else:
            afb = *(AmdFeatureBits*)&dwExtFeatures
            if afb.m_MP:
                nLen += wsprintf (pszBuf + nLen, _T("MP, "))
        if pszBuf[nLen - 2] == _T(','):
            nLen -= 2
        wsprintf (pszBuf + nLen, _T("\r\n"))

    inline
    def GetProcessorInfo(pszBuf) -> None:
        _ASSERTE (len(AmdFeatureBits) == 4 and len(IntelFeatureBits) == 4)

        int nMaxStdFn, nMaxExtFn
        char pszVendor[13],
        pszProcessorName[49]
        TCHAR ptszVendor[13],
        ptszProcessorName[49]
        pszVendor[12] = 0
        pszProcessorName[48] = 0

        # #if defined(_M_X64) || defined(_WIN64)
        import intrin  # surely this is on PyPI
        cpuInfo = [None] * 4  # was int[4]
        __cpuid(cpuInfo, 0)
        nMaxStdFn = cpuInfo[0]
        *((int*)&pszVendor[0]) = cpuInfo[1]
        *((int*)&pszVendor[4]) = cpuInfo[3]
        *((int*)&pszVendor[8]) = cpuInfo[2]
        __cpuid(cpuInfo, 0x80000000)
        nMaxExtFn = cpuInfo[0]
        # #else
        # __asm  (no idea what this block is)
        if True:
            xor eax, eax
            cpuid
            mov nMaxStdFn, eax
            mov dw pszVendor, ebx
            mov dw pszVendor[4], edx
            mov dw pszVendor[8], ecx
            mov eax, 80000000h
            cpuid
            mov nMaxExtFn, eax
        # #endif
        CharToTchar (pszVendor, ptszVendor, 13)

        bIntel = lstrcmpA (pszVendor, "AuthenticAMD") != 0

        ps: "ProcessorSignature" = None
        DWORD dwFeatures,
        dwExtFeatures
        # #if defined(_M_X64) || defined(_WIN64)
        if nMaxStdFn >= 1:
            __cpuid(cpuInfo, 1)
            ps = cpuInfo[0]
            dwFeatures = cpuInfo[3]
        if not bIntel and nMaxExtFn >= 0x80000001:
            __cpuid(cpuInfo, 0x80000001)
            dwExtFeatures = cpuInfo[3]
        else:
            dwExtFeatures = dwFeatures
        if nMaxExtFn >= 0x80000004:
            __cpuid(cpuInfo, 0x80000002)
            *((int*)&pszProcessorName[0]) = cpuInfo[0]
            *((int*)&pszProcessorName[4]) = cpuInfo[1]
            *((int*)&pszProcessorName[8]) = cpuInfo[2]
            *((int*)&pszProcessorName[12]) = cpuInfo[3]
            __cpuid(cpuInfo, 0x80000003)
            *((int*)&pszProcessorName[16]) = cpuInfo[0]
            *((int*)&pszProcessorName[20]) = cpuInfo[1]
            *((int*)&pszProcessorName[24]) = cpuInfo[2]
            *((int*)&pszProcessorName[28]) = cpuInfo[3]
            __cpuid(cpuInfo, 0x80000004)
            *((int*)&pszProcessorName[32]) = cpuInfo[0]
            *((int*)&pszProcessorName[36]) = cpuInfo[1]
            *((int*)&pszProcessorName[40]) = cpuInfo[2]
            *((int*)&pszProcessorName[44]) = cpuInfo[3]
        # #else
        if nMaxStdFn >= 1:
            __asm
            mov eax, 1
            cpuid
            mov dw ps, eax
            mov dwFeatures, edx
        if bIntel:
            dwExtFeatures = dwFeatures
        elif nMaxExtFn >= 0x80000001:
            __asm
            mov eax, 80000001h
            cpuid
            mov dwExtFeatures, edx

        if nMaxExtFn >= 0x80000004:
            __asm
            mov eax, 80000002h
            lea edi, pszProcessorName
            cpuid
            save_string: "call" = None
            mov eax, 80000003h
            cpuid
            save_string: "call" = None
            mov eax, 80000004h
            cpuid
            save_string: "call" = None
            end: "jmp" = None

            save_string:
                pass  # TODO(snake): port the rest of this
            mov dword ptr [edi], eax
            mov dword ptr [edi+4], ebx
            mov dword ptr [edi+8], ecx
            mov dword ptr [edi+12], edx
            add edi, 16
            ret
            end:
                pass  # TODO(snake): port the rest of this
        # #endif
        CharToTchar (pszProcessorName, ptszProcessorName, 49)

        nLen = 0
        nLen += wsprintf (pszBuf + nLen, _T("        Processor type: %s, stepping %u, model %u, instruction family %u\r\n"), ptszVendor, ps.m_Stepping, ps.m_Model, ps.m_InstFamily)
        if nMaxExtFn >= 0x80000004:
            nLen += wsprintf (pszBuf + nLen, _T("        Processor name: %s\r\n"), ptszProcessorName)

        TraceProcessorFeatures (pszBuf + nLen, bIntel, dwFeatures, dwExtFeatures)

    # Basic computer configuration info callback
    inline
    def ComputerCfgInfo(pszBuf) -> None:
        # The size of pszBuf is 4K
        vi = [ len(OSVERSIONINFO) ]
        si: "SYSTEM_INFO" = None
        GetVersionEx (vi)
        GetSystemInfo(si)
        nLen = 0
        nLen += wsprintf (pszBuf + nLen, _T("        OS type: %s\r\n"), (vi.dwPlatformId == VER_PLATFORM_WIN32_NT ? _T("WIN32 NT") : _T("WINDOWS")))
        nLen += wsprintf (pszBuf + nLen, _T("        OS version: major %u, minor %u, build %u\r\n"), vi.dwMajorVersion, vi.dwMinorVersion, vi.dwBuildNumber)
        nLen += wsprintf (pszBuf + nLen, _T("        Number of processors: %u\r\n"), si.dwNumberOfProcessors)
        GetProcessorInfo (pszBuf + nLen)

    # Custom message about failure
    inline
    def CrashReportCallback(pei, hRptFile, pcszRptPath, pcszRptFileName, pcszAppFullPath, pcszAppFileName) -> None:
        pszcErrorType = pei ? _T("Unexpected problem") : _T("Deadlock")
        pszMsg = [None] * 256  # was TCHAR[256]
        wsprintf (pszMsg, _T("%s detected in the program \"%s\".\r\n\r\n") _T("See the report file \"%s\" for more info."), pszcErrorType, pcszAppFileName, pcszRptPath)
        MessageBox (None, pszMsg, pcszAppFullPath, MB_OK | MB_ICONERROR)
        # Close file handle only if the process will be terminated by the callback.
        CloseHandle(hRptFile)
        #     This callback prevents standard Windows' application error message box from
        # being subsequently displayed by simply terminating the current process:
        TerminateProcess (GetCurrentProcess(), 1)
        #     A good idea is to use this callback in the release builds to mail crash report
        # to the developer.


    #////////////////////////////////////////////////////////////////////////
    # dbgTracer helpers
    #
    inline
    def AddNameToPath(pszPath, lPathBufSize, pcszFileName) -> "bool":
        # iStartPos is used to skip the possible leading (back-)slash in the pszFileName
        iStartPos = (pcszFileName[0] == _T('\\') or pcszFileName[0] == _T('/')) ? 1 : 0
        i: "long" = None
        while True:  # was: for(i = lstrlen(pszPath) - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
            if pszPath[i] == _T('\\') or pszPath[i] == _T('/'):
                break
        lstrcpyn (pszPath + i + 1, pcszFileName + iStartPos, max(lPathBufSize - (i + 2) , 0))
        pszPath[lPathBufSize - 1] = None
        return True
    inline
    def AddNameToModulePath(pszPath, lPathBufSize, pcszFileName) -> "bool":
        if not pcszFileName or not GetModuleFileName (GetModuleHandle(None), pszPath, lPathBufSize):
            return False
        return AddNameToPath (pszPath, lPathBufSize, pcszFileName)

    inline
    def GetFileNamePtr(pcszPath) -> "LPCTSTR":
        if not pcszPath or not pcszPath[0]:
            return None
        nLen = lstrlen(pcszPath)
        i: "int" = None
        while True:  # was: for(i = nLen - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
            if pcszPath[i] == '\\' or pcszPath[i] == '/':
                break
        return pcszPath + i + 1

    inline
    def GetTstr(str) -> "LPTSTR":
        psz = TCHAR[str.length() + 1]
        # #if defined(_UNICODE) || defined(UNICODE)
        MultiByteToWideChar (CP_ACP, 0, str.c_str(), str.length() + 1, psz, str.length() + 1)
        # #else
        lstrcpyA (psz, str.c_str())
        # #endif  // !_UNICODE
        return psz

    inline
    def ExtractPath(pszPath, nLen) -> "str":
        i: "int" = None
        while True:  # was: for(i = nLen - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
            if pszPath[i] == '\\' or pszPath[i] == '/':
                break
        pszPath[i + 1] = 0
        return pszPath
    inline
    def ExtractName(pszPath, nLen) -> "str":
        i: "int" = None
        while True:  # was: for(i = nLen - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
            if pszPath[i] == '\\' or pszPath[i] == '/':
                break
        return pszPath + i + 1


    #////////////////////////////////////////////////////////////////////////
    # class  dbgTracer
    #
    CheckTraceLevelCorrectness = lambda nLevel: None
    _ASSERTE ((nLevel >= 0 and nLevel <= MAX_SUPPORTED_TRACE_LEVEL) or nLevel == CRASH_REPORT_LEVEL); \
    if not (nLevel >= 0 and nLevel <= MAX_SUPPORTED_TRACE_LEVEL or nLevel == CRASH_REPORT_LEVEL):
        \
    return

    IsTraceLevelDisabled = lambda nLevel: None
    (m_pActiveLevelsSet.empty() ? \ ((nLevel > *m_pnMaxLevel or nLevel < 0) and \ nLevel != CRASH_REPORT_LEVEL) : \ not std.binary_search (m_pActiveLevelsSet.begin(), m_pActiveLevelsSet.end(), nLevel))

    enum TraceFlags { Prefix = 1, TrailingLineFeed = 2, RollbackInfo = 4,
    Pf = Prefix, Lf = TrailingLineFeed, Rb = RollbackInfo,
    PfLf = Prefix | TrailingLineFeed,
    PfLfRb = Prefix | TrailingLineFeed | RollbackInfo,
    DontAssert = 8,
    ExtraNestingMask = 0xC000
GET_EXTRA_NESTING = lambda dwFlags: ((dwFlags & ExtraNestingMask) >> 14)
SET_EXTRA_NESTING = lambda dwFlags, dwNesting: ((dwFlags & ~ExtraNestingMask) | (dwNesting & 3) << 14)

NO_SYM_HANDLER = (-1)

NPOS = str.npos

class dbgTracer:
    #     Because of the bug in STL (incorrect destruction of static containers based on
    # _Tree class), the m_pActiveLevelsSet member is compelled to be a pointer to the 'vector'
    # instead of more convenient 'set' container. This bug could have been worked around by
    # allocating a pointer to the set dynamically and never destroying it. Yet such a technique
    # causes MFC to produce memory leak report in debug builds (global allocator does not
    # help to get rid of the warning). Though this leak is harmless, the warnings are too
    # embarrassing to put up with them.

    FILE_POS_LIST = list
    PATHS_SET = set
    PATHS_SET_IT = PATHS_SET.iterator
    LEVELS_VEC = list
    LEVELS_VEC_IT = LEVELS_VEC.iterator

    #     m_hMutex:
    # Used to reveal whether symbolic info has already been initialized for the current process
    self.m_hMutex: "HANDLE" = None

    #     m_iLevel, m_pszFile, m_dwLine, m_dwTraceFlags:
    #     These members are set by the SetTraceInfo method (which is called by TRACE and
    # DUMP macros) to route this information to the Trace and Dump methods correspondingly.
    self.m_iLevel: "int" = None
    self.m_pszFile: "LPTSTR" = None
    self.m_dwLine: "DWORD" = None
    self.m_dwTraceFlags: "DWORD" = None

    int *m_pnMaxLevel, *m_pnActiveLevel
    self.m_pActiveLevelsSet: "LEVELS_VEC" = None

    #     m_pdwOpts, m_phRptFiles, m_pFilePosLists:
    #     These members point to the arrays of objects, which elements contain settings
    # associated with corresponding trace level. The settings for the CRASH_REPORT_LEVEL
    # are kept in the next group of members.
    self.m_pdwOpts: "DWORD" = None
    self.m_phRptFiles: "HANDLE" = None
    self.m_pFilePosLists: "FILE_POS_LIST" = None

    #     m_pdwCrashRptOpts, m_pdwCrashRptFileOpts, m_phCrashRptFile, m_pszCrashRptFile:
    #     Crash report related info (CRASH_REPORT_LEVEL). The file name is stored in order
    # to open the report file only when a fault occur. This prevents the previous crash
    # report from being instantly erased by the next run of the program, because by default
    # *m_pdwCrashRptOpts contains TraceNewLog flag.
    DWORD *m_pdwCrashRptOpts,
    *m_pdwCrashRptFileOpts
    self.m_pszCrashRptFile: "LPTSTR" = None
    self.m_phCrashRptFile: "HANDLE" = None

    #     m_pfnComputerCfgInfo, m_pfnCrashRptCallback:
    #     Callback functions that can be registered by the application to extend crash
    # reporting capabilities.
    self.m_pfnComputerCfgInfo: "COMPUTER_CFG_INFO" = None
    self.m_pfnCrashRptCallback: "CRASHREPORTCALLBACK" = None

    __int64 m_i64PerfFreq,
    self.m_i64PerfCntAmendmentUTC: "m_i64PerfCntAmendment," = None
    self.m_stCurrent: "SYSTEMTIME" = None

    self.m_pnObjects: "DWORD" = None

    self.m_ppszBuffer: "LPTSTR" = None
    long *m_pnBufferSize,
    *m_pnBufferCurPos,
    *m_pnBufferDeadLine,
    *m_pnBufferEnd

    long *m_pnExtraNesting,
    *m_pnPrepareFmtStringExtraNesting

    self.m_pdwStackTraceOpts: "DWORD" = None

    self.m_pnTestNumber: "DWORD" = None
    self.m_pszTestsSeparatorFmt: "LPTSTR" = None


    def GetExpectedBuf(self) -> "LPTSTR":
        s_pszExpected = [ 0 ]
        return s_pszExpected
    def GetResultedBuf(self) -> "LPTSTR":
        s_pszResulted = [None] * MAX_TRACE_MSG_LEN  # was TCHAR[MAX_TRACE_MSG_LEN]
        return s_pszResulted

    def GetTimes(self, ftCreationTime, ftKernelMode, ftUserMode, dwSec, dwMilliSec, dwMicroSec, bReal) -> "__int64":
        t = 0, i64PerfCnt = 0
        if bReal:
            t = ((ftKernelMode.dwHighDateTime + ftUserMode.dwHighDateTime)*__int64(ULONG_MAX) + (ftKernelMode.dwLowDateTime + ftUserMode.dwLowDateTime)) / 10
        else:
            ftCurTime: "FILETIME" = None
            if m_i64PerfFreq:
                QueryPerformanceCounter((PLARGE_INTEGER)&i64PerfCnt)
                *(PINT64)&ftCurTime = ((i64PerfCnt * 10000000) / m_i64PerfFreq + m_i64PerfCntAmendmentUTC)
            else:
                GetSystemTimeAsFileTime (ftCurTime)
            t = (*(PINT64)&ftCurTime - *(PINT64)&ftCreationTime) / 10
        dwMicroSec = t % 1000
        dwMilliSec = (t / 1000) % 1000
        dwSec = (t / 1000000) % 1000
        return t
    def GetCurThreadTime(self, dwSec, dwMilliSec, dwMicroSec, bReal) -> "__int64":
        FILETIME ftCreationTime, ftExit, ftKernelMode, ftUserMode
        if GetThreadTimes (GetCurrentThread(), ftCreationTime, ftExit, ftKernelMode, ftUserMode):
            return GetTimes (ftCreationTime, ftKernelMode, ftUserMode, dwSec, dwMilliSec, dwMicroSec, bReal)
        else:
            return 0
    def GetCurProcessTime(self, dwSec, dwMilliSec, dwMicroSec, bReal) -> "__int64":
        FILETIME ftCreationTime, ftExit, ftKernelMode, ftUserMode
        if GetProcessTimes (GetCurrentProcess(), ftCreationTime, ftExit, ftKernelMode, ftUserMode):
            return GetTimes (ftCreationTime, ftKernelMode, ftUserMode, dwSec, dwMilliSec, dwMicroSec, bReal)
        else:
            return 0

    def RemoveTrailingNewline(self, pszMsg) -> "DWORD":
        dwLen = lstrlen(pszMsg)
        if pszMsg[dwLen - 1] == _T('\n'):
            if pszMsg[dwLen - 2] == _T('\r'):
                dwLen -= 2
            else:
                dwLen -= 1
            pszMsg[dwLen] = 0
        return dwLen
    def AddTrailingNewline(self, pszMsg) -> None:
        dwLen = lstrlen(pszMsg)
        if pszMsg[dwLen - 1] == _T('\n'):
            if pszMsg[dwLen - 2] == _T('\r'):
                return
            dwLen -= 1
        pszMsg[dwLen] = _T('\r')
        pszMsg[dwLen + 1] = _T('\n')
        pszMsg[dwLen + 2] = 0

    def DumpData(self, pszMsg, pvData, dwDataSize, dwParams, nAbsentElems) -> None:
        bHex = (dwParams & DumpRadixMask) == DumpHex
        bComma = (dwParams & DumpDelimMask) == DumpDelimComma
        pszDumpFmt = [None] * 16  # was TCHAR[16]
        dwLen = lstrlen(pszMsg)

        match dwParams & DumpBoundMask:
            case DumpBoundBrackets:
                pszMsg[dwLen += 1] = _T('[')
            break
            case DumpBoundBraces:
                pszMsg[dwLen += 1] = _T('{')
            break
            case DumpBoundAngleBrackets:
                pszMsg[dwLen += 1] = _T('<')
            break
            case _:
                break
        if (dwParams & DumpBoundMask) != DumpBoundNone:
            pszMsg[dwLen += 1] = _T(' ')

        dwElemCellLen = 0
        match dwParams & DumpElemSizeMask:
            case DumpBytes:
                nElems = dwDataSize / len(BYTE)
                pbData = PBYTE&(pvData)
                wsprintf (pszDumpFmt, (bHex ? _T("%%02X%s") : _T("%%03u%s")), (bComma ? _T(", ") : _T(" ")))
                for i in range(0, nElems):
                    dwLen += _stprintf (pszMsg + dwLen, pszDumpFmt, pbData[i])
                dwElemCellLen = (bHex ? 2 : 3) + (bComma ? 2 : 1)
                break
            case DumpWords:
                nElems = dwDataSize / len(WORD)
                pwData = PWORD&(pvData)
                wsprintf (pszDumpFmt, (bHex ? _T("%%04X%s") : _T("%%05u%s")), (bComma ? _T(", ") : _T(" ")))
                for i in range(0, nElems):
                    dwLen += _stprintf (pszMsg + dwLen, pszDumpFmt, pwData[i])
                dwElemCellLen = (bHex ? 4 : 5) + (bComma ? 2 : 1)
                break
            case DumpDwords:
                nElems = dwDataSize / len(DWORD)
                pdwData = PDWORD&(pvData)
                wsprintf (pszDumpFmt, (bHex ? _T("%%08X%s") : _T("%%010u%s")), (bComma ? _T(", ") : _T(" ")))
                for i in range(0, nElems):
                    dwLen += _stprintf (pszMsg + dwLen, pszDumpFmt, pdwData[i])
                dwElemCellLen = (bHex ? 8 : 10) + (bComma ? 2 : 1)
                break
            case DumpQwords:
                nElems = dwDataSize / len(UINT64)
                pqwData = PUINT64&(pvData)
                wsprintf (pszDumpFmt, (bHex ? _T("%%016I64X%s") : _T("%%020I64u%s")), (bComma ? _T(", ") : _T(" ")))
                for i in range(0, nElems):
                    dwLen += _stprintf (pszMsg + dwLen, pszDumpFmt, pqwData[i])
                dwElemCellLen = (bHex ? 16 : 20) + (bComma ? 2 : 1)
                break
            case _:
                break
        if bComma:
            pszMsg[dwLen - 2] = _T(' ')  # removing trailing comma
        if nAbsentElems:
            while True:  # was: for(int i = 0; i < nAbsentElems * dwElemCellLen; i++, dwLen++)  TODO(snake): figure out what this loop does
                pszMsg[dwLen] = _T(' ')

        if dwParams & DumpTextReprMask:
            pszMsg[dwLen += 1] = _T(' ')
            match dwParams & DumpTextReprMask:
                case DumpAscii:
                    # #if defined(UNICODE) || defined(_UNICODE)
                    pcszCharFmt = _T("%C")
                    # #else
                    pcszCharFmt = _T("%c")
                    # #endif
                    nElems = dwDataSize / len(CHAR)
                    pcData = PCHAR&(pvData)
                    for i in range(0, nElems):
                        c = isprint(pcData[i]) ? pcData[i] : '.'
                        dwLen += wsprintf (pszMsg + dwLen, pcszCharFmt, c)
                    break
                case DumpUnicode:
                    # #if defined(UNICODE) || defined(_UNICODE)
                    pcszCharFmt = _T("%c")
                    # #else
                    pcszCharFmt = _T("%C")
                    # #endif
                    nElems = dwDataSize / len(WCHAR)
                    pwcData = PWCHAR&(pvData)
                    for i in range(0, nElems):
                        wc = iswprint(pwcData[i]) ? pwcData[i] : L'.'
                        dwLen += wsprintf (pszMsg + dwLen, pcszCharFmt, wc)
                    break
                case DumpTchars:
                    nElems = dwDataSize / len(TCHAR)
                    ptcData = TCHAR&(pvData)
                    for i in range(0, nElems):
                        tc = _istprint(ptcData[i]) ? ptcData[i] : _T('.')
                        dwLen += wsprintf (pszMsg + dwLen, _T("%c"), tc)
                    break
                case _:
                    break
            pszMsg[dwLen += 1] = _T(' ')

        match dwParams & DumpBoundMask:
            case DumpBoundBrackets:
                pszMsg[dwLen += 1] = _T(']')
            break
            case DumpBoundBraces:
                pszMsg[dwLen += 1] = _T('}')
            break
            case DumpBoundAngleBrackets:
                pszMsg[dwLen += 1] = _T('>')
            break
            case _:
                break
        pszMsg[dwLen] = _T('\r')
        pszMsg[dwLen + 1] = _T('\n')
        pszMsg[dwLen + 2] = 0

    def GetParams(self, nLevel, phFile=None, ppfpl=None) -> "DWORD":
        dwOpts: "DWORD" = None
        if nLevel == CRASH_REPORT_LEVEL:
            dwOpts = *m_pdwCrashRptOpts
            if phFile:
                if not *m_phCrashRptFile:
                    OpenRptFile (m_phCrashRptFile, m_pszCrashRptFile, *m_pdwCrashRptFileOpts)
                *phFile = *m_phCrashRptFile
        else:
            dwOpts = m_pdwOpts[nLevel]
            if phFile:
                *phFile = m_phRptFiles[nLevel]
                *ppfpl = m_pFilePosLists + nLevel
        return dwOpts

    def PrepareFmtString(self, nLevel, pszFmt, pcszSrcFmt, dwForceFnInfo=0, dwForceOpts=-1) -> None:
        nLen = 0,
        dwOpts = (dwForceOpts == -1 ? GetParams(nLevel) : dwForceOpts)

        pszFmt[0] = 0

        if dwOpts & TraceLocation:
            nLen += wsprintf (pszFmt + nLen, _T("%s(%d) : "), m_pszFile, m_dwLine)

        if dwOpts & TraceSystemTime:
            #EnterCriticalSection (&m_critSettings);
            DWORD dwHr, dwMin, dwSec, dwMs, dwMcs = 0
            if m_i64PerfFreq:
                i64PerfCnt: "__int64" = None
                QueryPerformanceCounter((PLARGE_INTEGER)&i64PerfCnt)
                i64PerfCnt = (i64PerfCnt * 10000000) / m_i64PerfFreq + m_i64PerfCntAmendment
                if dwOpts & TraceMicroseconds:
                    dwMcs = (i64PerfCnt / 10) % 1000
                dwMs = (i64PerfCnt / 10000) % 1000
                dwSec = (i64PerfCnt / 10000000) % 60
                dwMin = (i64PerfCnt / 600000000) % 60
                dwHr = (i64PerfCnt / 36000000000) % 24
            else:
                st: "SYSTEMTIME" = None
                GetLocalTime (st)
                dwMs = st.wMilliseconds
                dwSec = st.wSecond
                dwMin = st.wMinute
                dwHr = st.wHour
            if dwOpts & TraceMicroseconds:
                nLen += wsprintf (pszFmt + nLen, _T("%02d:%02d:%02d:%03d.%03d "), dwHr, dwMin, dwSec, dwMs, dwMcs)
            else:
                nLen += wsprintf (pszFmt + nLen, _T("%02d:%02d:%02d.%03d "), dwHr, dwMin, dwSec, dwMs)
            #LeaveCriticalSection (&m_critSettings);
        if dwOpts & TracePrThrID:
            if (dwOpts & TracePrThrID) == TracePrThrID:
                nLen += wsprintf (pszFmt + nLen, (dwOpts & TraceRtiHex ? _T("[%04X,%04X] ") : _T("[%05u,%05u] ")), GetCurrentProcessId(), GetCurrentThreadId())
            else:
                nLen += wsprintf (pszFmt + nLen, (dwOpts & TraceRtiHex ? _T("[%04X] ") : _T("[%05u] ")), (dwOpts & TracePID ? GetCurrentProcessId() : GetCurrentThreadId()))
        if dwOpts & TracePrThrTime:
            bReal = (dwOpts & TraceRealPrThrTime ? True : False),
            bMicroseconds = dwOpts & TraceMicroseconds and not bReal

            if (dwOpts & TracePrThrTime) == TracePrThrTime:
                DWORD dwSecThr, dwMilliSecThr, dwMicroSecThr,
                dwSecPr, dwMilliSecPr, dwMicroSecPr
                GetCurThreadTime (dwSecThr, dwMilliSecThr, dwMicroSecThr, bReal)
                GetCurProcessTime (dwSecPr, dwMilliSecPr, dwMicroSecPr, bReal)
                if bMicroseconds:
                    nLen += wsprintf (pszFmt + nLen, _T("
                else:
                    nLen += wsprintf (pszFmt + nLen, _T("
            else:
                DWORD dwSec, dwMilliSec, dwMicroSec
                if dwOpts & TracePrTime:
                    GetCurProcessTime (dwSec, dwMilliSec, dwMicroSec, bReal)
                else:
                    GetCurThreadTime (dwSec, dwMilliSec, dwMicroSec, bReal)
                if bMicroseconds:
                    nLen += wsprintf (pszFmt + nLen, _T("
                else:
                    nLen += wsprintf (pszFmt + nLen, _T("

        # #if !defined(TRACE_NO_SYM_INFO)
        dwExtraNesting = *m_pnPrepareFmtStringExtraNesting + GET_EXTRA_NESTING(dwForceFnInfo)
        dwForceFnInfo &= ~ExtraNestingMask
        dwForceFnInfo = dwForceFnInfo ? dwForceFnInfo : dwOpts & TraceFnMask
        if dwForceFnInfo & (TraceFnName | TraceFnArgTypes | TraceFnArgs):
            strFn = GetCallerFn(dwForceFnInfo, dwExtraNesting)
            if nLen + strFn.length() + 3 >= MAX_TRACE_MSG_LEN:
                _ASSERTE (not "The size of additional information prepended to the trace message exceeds MAX_TRACE_MSG_LEN limit")
                return
            pszFn = GetTstr (strFn.c_str())
            nLen += wsprintf (pszFmt + nLen, _T("%s : "), pszFn)
            del pszFn
        # #endif // !TRACE_NO_SYM_INFO

        if nLen:
            _ASSERTE (nLen > 1)
            if pszFmt[nLen - 2] != _T(':'):
                _ASSERTE (pszFmt[nLen - 1] == _T(' '))
                lstrcpy (pszFmt + nLen, _T(": "))
                nLen += 2
        wsprintf (pszFmt + nLen, _T("%s"), pcszSrcFmt)

    def OutputMsgToMemBuffer(self, pszMsg, nMsgSize) -> None:
        DWORD dwCurPos, dwNewPos, dwPrevPos, dwBufferEnd
        # Step 1: calculating nMsgSize - already done
        start:
            pass  # TODO(snake): port the rest of this
        # Step 2:
        dwCurPos = InterlockedExchangeAdd (m_pnBufferCurPos, nMsgSize)
        dwNewPos = *m_pnBufferCurPos
        dwBufferEnd = *m_pnBufferEnd
        if dwCurPos > *m_pnBufferDeadLine:
            #     We can get here only if the concurrent thread (thread 1) has been
            # preempted by this thread (thread 2) while it was storing the message that
            # was to cross the buffer's deadline. The context switch must have been
            # occured after step 2's InterlockedExchangeAdd but before the step 5's
            # InterlockedCompareExchange.
            #     If the thread 2 reaches step 2 just before being preempted in its turn
            # by the thread 1, the thread switch can occur between the steps 2 and 3.
            # In this case the thread 1 may update the *m_pnBufferCurPos itself in its
            # step 3 handler (because its step 5 won't do this update due to the the
            # thread 2's step 2, that has already modified (incremented) *m_pnBufferCurPos).
            # If this occur the thread 2 does not update the m_dwBufferCurPos variable
            # and repeat its step 2 in order to get correct position for writing.
            #     Note also that in such a case the thread 1 will properly update the
            # *m_pnBufferEnd variable in its step 5, because it has not been updated by
            # the thread 2 yet.

            # Step 3:
            dwPrevPos = InterlockedCompareExchange (m_pnBufferCurPos, nMsgSize, dwNewPos)
            if dwPrevPos == dwNewPos:
                # No context switches occured
                InterlockedCompareExchange (m_pnBufferEnd, dwCurPos, dwBufferEnd)
                dwCurPos = 0
            else:
                # There were context switches since the step 2 started - repeat it
                raise GotoError('start')  # python does not do goto. we are sorry.
        else:
            # Step 4:
            if dwNewPos > *m_pnBufferDeadLine:
                # Update *m_pnBufferCurPos and *m_pnBufferEnd only if they
                # has not been updated by a concurrent thread

                # Step 5:
                dwPrevPos = InterlockedCompareExchange (m_pnBufferCurPos, 0, dwNewPos)
                if dwPrevPos == dwNewPos:
                    # No context switches occured
                    InterlockedCompareExchange (m_pnBufferEnd, dwNewPos, dwBufferEnd)
                else:
                    raise GotoError('start')  # python does not do goto. we are sorry.
        CopyMemory (*m_ppszBuffer + dwCurPos, pszMsg, nMsgSize)

    def OutputMsgToFile(self, nLevel, pszMsg, nMsgSize, bSetRollbackInfo) -> None:
        hFile: "HANDLE" = None
        pFilePosList: "FILE_POS_LIST" = None
        dwOpts = GetParams(nLevel, hFile, pFilePosList)
        if not hFile:
            return

        dwWritten: "DWORD" = None
        bCritSectEntered = False
        # #if !defined(TRACE_NO_PRIORITY_BOOST)
        boost: "CBooster" = None
        # #endif
        SetFilePointer (hFile, None, None, FILE_END)
        if bSetRollbackInfo:
            pFilePosList.push_back (GetFileSize(hFile, None))
            if pFilePosList.size() > MAX_ROLLBACKS:
                pFilePosList.pop_front()
        WriteFile (hFile, pszMsg, nMsgSize, dwWritten, None)

    def OutputMsg(self, nLevel, pszMsg, bSetRollbackInfo=False) -> None:
        dwOpts = GetParams(nLevel)
        nMsgLen = lstrlen(pszMsg)

        if dwOpts & TraceMemBuffer and *m_ppszBuffer:
            OutputMsgToMemBuffer (pszMsg, nMsgLen + 1)
        else:
            if dwOpts & TraceDbgOutput:
                OutputDebugString (pszMsg)
            OutputMsgToFile (nLevel, pszMsg, nMsgLen * len(TCHAR), bSetRollbackInfo)

    def OpenRptFile(self, phFile, pcszFile, dwFileOpts) -> None:
        if *phFile:
            CloseHandle (*phFile)
        *phFile = CreateFile (pcszFile, GENERIC_WRITE,
        FILE_SHARE_WRITE | FILE_SHARE_READ | FILE_SHARE_DELETE, None, OPEN_ALWAYS,
        (dwFileOpts & TraceWriteThrough ? FILE_FLAG_WRITE_THROUGH : FILE_ATTRIBUTE_NORMAL), None)
        if *phFile == INVALID_HANDLE_VALUE:
            *phFile = None
        elif dwFileOpts & TraceNewLog:
            SetEndOfFile (*phFile)
        else:
            SetFilePointer (*phFile, None, None, FILE_END)

    def InternalDump(self, nLevel, pszMsg, pvData, dwDataSize, dwParams, pcszFmt, argptr) -> None:
        if pcszFmt:
            TCHAR *pszFmt, pszBuf[1024]
            if m_dwTraceFlags & Pf:
                pszFmt = pszBuf
                PrepareFmtString (nLevel, pszFmt, pcszFmt)
            else:
                pszFmt = pcszFmt
            _vstprintf (pszMsg, pszFmt, argptr)
            RemoveTrailingNewline (pszMsg)
            OutputMsg (nLevel, pszMsg)
        pszMsg[0] = 0
        DumpData (pszMsg, pvData, dwDataSize, dwParams, 0)
        OutputMsg (nLevel, pszMsg)

    def InternalDumpTable(self, nLevel, pszMsg, pvData, dwDataSize, nCols, dwParams, pcszFmt, argptr) -> None:
        DWORD nElemSize, nElems, nRows, nRowSize
        if pcszFmt:
            pszFmt = [None] * 1024  # was TCHAR[1024]
            PrepareFmtString (nLevel, pszFmt, pcszFmt)
            _vstprintf (pszMsg, pszFmt, argptr)
            AddTrailingNewline (pszMsg)
            OutputMsg (nLevel, pszMsg)
        match dwParams & DumpElemSizeMask:
            case DumpBytes:
                nElemSize = len(BYTE)
            break
            case DumpWords:
                nElemSize = len(WORD)
            break
            case DumpDwords:
                nElemSize = len(DWORD)
            break
            case DumpQwords:
                nElemSize = len(UINT64)
            break
            case _:
                break
        nElems = dwDataSize / nElemSize
        nRows = (nElems + nCols - 1) / nCols
        nRowSize = nCols * nElemSize
        for i in range(0, nRows):
            dwCurRowDataSize = min(nRowSize, dwDataSize)
            pszMsg[0] = 0
            DumpData (pszMsg, pvData, dwCurRowDataSize, dwParams, (nRowSize - dwCurRowDataSize) / nElemSize)
            OutputMsg (nLevel, pszMsg, False)
            pvData = pvData + nRowSize
            dwDataSize -= nRowSize

    def InternalTrace(self, nLevel, pszMsg, dwFlags, pcszFmt, argptr) -> None:
        if dwFlags & Prefix:
            pszFmt = [None] * MAX_FORMAT_LEN  # was TCHAR[MAX_FORMAT_LEN]
            PrepareFmtString (nLevel, pszFmt, pcszFmt, dwFlags & (TraceFnMask | ExtraNestingMask))
            _vstprintf (pszMsg, pszFmt, argptr)
        else:
            _vstprintf (pszMsg, pcszFmt, argptr)
        if dwFlags & TrailingLineFeed:
            AddTrailingNewline (pszMsg)
        OutputMsg (nLevel, pszMsg, (dwFlags & RollbackInfo ? True : False))

    def InternalTrace(self, nLevel, dwFlags, pcszFmt, argptr) -> None:
        pszMsg = [None] * MAX_TRACE_MSG_LEN  # was TCHAR[MAX_TRACE_MSG_LEN]
        InternalTrace (nLevel, pszMsg, dwFlags, pcszFmt, argptr)

    def InternalTraceStr(self, nLevel, pcszMsg, dwFlags) -> None:
        if dwFlags & Prefix:
            pszFmt = [None] * MAX_FORMAT_LEN  # was TCHAR[MAX_FORMAT_LEN]
            PrepareFmtString (nLevel, pszFmt, pcszMsg, dwFlags & TraceFnMask)
            OutputMsg (nLevel, pszFmt, False)
        else:
            OutputMsg (nLevel, pcszMsg, False)

    def AddPathFromEnvVar(self, strPath, pszEnvVarName) -> None:
        n: "DWORD" = None
        pszPath = [None] * MAX_PATH  # was CHAR[MAX_PATH]
        if (n = GetEnvironmentVariableA(pszEnvVarName, pszPath, MAX_PATH)) != 0:
            # #if !defined(_DEBUG)
            strEnvVar = pszPath
            if strEnvVar.find("symsrv*") != NPOS:
                return
            # #endif  // _DEBUG
            strPath += "
            "
            strPath += pszPath

    def EnumLoadedModulesProc(self, pszModuleName, dwModuleBase, dwModuleSize, pUserContext) -> "BOOL CALLBACK":
        n: "DWORD" = None
        pszPath = [None] * MAX_PATH  # was CHAR[MAX_PATH]
        pPathsSet = pUserContext
        if not (n = GetModuleFileNameA(dwModuleBase, pszPath, MAX_PATH)):
            return True
        strPath = ExtractPath (pszPath, n)
        if pPathsSet.find(strPath) == pPathsSet.end():
            pPathsSet.insert(strPath)
        return True

    def SetExtraNesting(self) -> None:
        pszPath = [None] * MAX_PATH  # was CHAR[MAX_PATH]
        strSearchPath: "str" = None
        AddPathFromEnvVar (strSearchPath, "_NT_SYMBOL_PATH")

        nSymsrvStart = strSearchPath.find("symsrv*")
        if nSymsrvStart != NPOS:
            nSymsrvStart += 7
            nSymsrvEnd = strSearchPath.find("*", nSymsrvStart)
            if nSymsrvEnd != NPOS and nSymsrvEnd != nSymsrvStart + 1:
                strSymSrv = strSearchPath.substr(nSymsrvStart, nSymsrvEnd - nSymsrvStart)
                if strSymSrv.find(':') != NPOS:
                    # Absolute path
                    lstrcpyA (pszPath, strSymSrv.c_str())
                else:
                    # Relative path
                    lstrcatA (pszPath, strSymSrv.c_str() + (strSymSrv[0] == '\\' or strSymSrv[0] == '/' ? 1 : 0))
                if GetFileAttributesA(pszPath) != 0xFFFFFFFF:
                    # Symbol server is available and will be used for this executable
                    # #if defined(_DEBUG)
                    *m_pnExtraNesting = 3
                    *m_pnPrepareFmtStringExtraNesting = 3
                    # #else
                    *m_pnExtraNesting = 2
                    *m_pnPrepareFmtStringExtraNesting = 2
                    # #endif
                    return
        # No symbol server will be used for this executable

        # #if defined(_DEBUG)
        *m_pnExtraNesting = 2
        *m_pnPrepareFmtStringExtraNesting = 3
        # #else
        *m_pnExtraNesting = 1
        *m_pnPrepareFmtStringExtraNesting = 2
        # #endif


    def InitializeModule(self) -> None:
        n = 0
        pszPath = [None] * MAX_PATH  # was CHAR[MAX_PATH]
        hDll = LoadLibrary (_T("psapi.dll"))
        if False and hDll:
            # The GetMappedFileName function does not work.
            fnEnumProcessModules = GetProcAddress(hDll, "EnumProcessModules")
            fnGetModuleInformation = GetProcAddress(hDll, "GetModuleInformation")
            if fnEnumProcessModules and fnGetModuleInformation:
                hProcess = GetCurrentProcess()
                ahm = [None] * 256  # was HMODULE[256]
                dwStored: "DWORD" = None
                mi: "MODULEINFO" = None
                n = fnEnumProcessModules (hProcess, ahm, 256 * len(HMODULE), dwStored)
                dwStored /= len(HMODULE)
                _ASSERTE (dwStored <= 256)
                for i in range(0, dwStored):
                    if not fnGetModuleInformation(hProcess, ahm[i], mi, len(MODULEINFO)):
                        continue
                    if mi.lpBaseOfDll > self or mi.lpBaseOfDll + mi.SizeOfImage < self:
                        continue
                    n = GetModuleFileNameA(mi.lpBaseOfDll, pszPath, MAX_PATH)
                    if n:
                        strName = ExtractName(pszPath, n)
                        SymLoadModule (GetCurrentProcess(), None, pszPath, strName.c_str(), mi.lpBaseOfDll, mi.SizeOfImage)
                    break
            FreeLibrary (hDll)
        else:
            th: "CToolHelp" = None
            if th.IsAvailable() and th.CreateSnapshot(CToolHelp.Module):
                bNext = th.Module32First()
                while bNext:
                    if th.GetModuleBaseAddr() > self or th.GetModuleBaseAddr() + th.GetModuleSize() < self:
                        bNext = th.Module32Next()
                        continue
                    n = GetModuleFileNameA(th.GetModuleBaseAddr(), pszPath, MAX_PATH)
                    if n:
                        strName = ExtractName(pszPath, n)
                        SymLoadModule (GetCurrentProcess(), None, pszPath, strName.c_str(), th.GetModuleBaseAddr(), th.GetModuleSize())
                    break

    def GetSymSearchPath(self, strSearchPath) -> "bool":
        n: "DWORD" = None
        pszPath = [None] * MAX_PATH  # was CHAR[MAX_PATH]
        pszMutexName = [None] * 32  # was TCHAR[32]
        if not (n = GetModuleFileNameA(GetModuleHandle(None), pszPath, MAX_PATH)):
            strSearchPath = "."
            _ASSERT (not "Unable to determine executable's path name")
        else:
            strSearchPath = ExtractPath (pszPath, n)

        wsprintf (pszMutexName, _T("z__dbg_util__mutex_%05u"), GetCurrentProcessId())
        m_hMutex = CreateMutex (None, False, pszMutexName)
        if GetLastError() == ERROR_ALREADY_EXISTS:
            # We are in the DLL module
            CloseHandle (m_hMutex)
            m_hMutex = None
            InitializeModule()
            return False

        AddPathFromEnvVar (strSearchPath, "_NT_SYMBOL_PATH")
        AddPathFromEnvVar (strSearchPath, "_NT_ALTERNATE_SYMBOL_PATH")
        AddPathFromEnvVar (strSearchPath, "SYSTEMROOT")
        # "symsrv*symsrv.dll*F:\\SymStore*http://msdl.microsoft.com/download/symbols"
        # "symsrv*F:\SymStore\symsrv.dll*F:\SymStore*http://msdl.microsoft.com/download/symbols"

        setPaths: "PATHS_SET" = None
        EnumerateLoadedModules (GetCurrentProcess(), EnumLoadedModulesProc, setPaths)
        itPath = setPaths.begin()
        while True:  # was: for(; itPath != setPaths.end(); itPath++)  TODO(snake): figure out what this loop does
            strSearchPath += "
            "
            strSearchPath += *itPath

        # #if defined(SYM_SEARCH_PATH)
        pszUserPath = SYM_SEARCH_PATH
        if pszUserPath != None and pszUserPath[0] != 0:
            strSearchPath += "
            "
            strSearchPath += pszUserPath,
        # #endif

        return True

    def InitSymHandler(self) -> None:
        strSearchPath = "."
        SymSetOptions (SYMOPT_DEFERRED_LOADS | SYMOPT_LOAD_LINES)
        # If the GetSymSearchPath returns false, we are in the DLL and no more initialization required
        if not GetSymSearchPath (strSearchPath) or SymInitialize(GetCurrentProcess(), strSearchPath.c_str(), True):
            SetExtraNesting ()
        else:
            *m_pnExtraNesting = NO_SYM_HANDLER
            *m_pnPrepareFmtStringExtraNesting = NO_SYM_HANDLER

    def GetModuleNameFromAddr(self, dwAddr, strModuleName) -> "bool":
        ihm = [ len(IMAGEHLP_MODULE) ]
        if SymGetModuleInfo(GetCurrentProcess(), dwAddr, ihm):
            strModuleName = ihm.ModuleName
            return True
        strModuleName = "?"
        return False

    def Replace(self, str, strOld, strNew) -> None:
        _DLen = strNew.length() - strOld.length()
        _Pos = 0
        while (_Pos = str.find(strOld, _Pos)) != NPOS:
            if _DLen < 0:
                str.erase (_Pos, -_DLen)
            elif _DLen > 0:
                str.insert (_Pos, _DLen, ' ')
            str.replace(_Pos, strNew.length(), strNew)
            _Pos += strNew.length()

    def GetTemplArgListPos(self, strSymName, dwPrevPos, dwCurPos, dwTmplArgListStartPos, dwTmplArgListEndPos) -> "bool":
        if strSymName[dwCurPos] != '<':
            dwTmplArgListStartPos = dwTmplArgListEndPos = 0
            return False
        dwTmplArgListStartPos = dwCurPos - dwPrevPos
        nNesting = 1
        while nNesting > 0 and (dwCurPos = strSymName.find_first_of("<>", dwCurPos += 1)) != NPOS:
            if strSymName[dwCurPos] == '<':
                nNesting += 1
            else:
                nNesting -= 1
        _ASSERTE (nNesting == 0 and strSymName[dwCurPos] == '>')
        dwTmplArgListEndPos = dwCurPos - dwPrevPos
        return True

    #     GetPtrLevel:
    #     Returns the pointer (and references) nesting (indirection) level: 0 for non
    # pointers, 1 for pointers, 2 for pointers to pointers, and so on.
    def GetPtrLevel(self, strType, dwTmplArgListEndPos, pbRef=None) -> "int":
        nLevel = 0
        dwCurPos = dwTmplArgListEndPos - 1
        if pbRef:
            *pbRef = False
        while (dwCurPos = strType.find_first_of ("&*", dwCurPos += 1)) != NPOS:
            if nLevel == 0:
                if pbRef:
                    if strType[dwCurPos] == '&':
                        *pbRef = True
                    else:
                        *pbRef = False
            nLevel += 1
        return nLevel

    def TraceStringPtr(self, dwInfoFlags, pszBuf, pdwArg, bWide) -> "int":
        if not *pdwArg:
            lstrcpyA (pszBuf, "NULL")
            return 4
        pszString = [None] * MAX_STR_ARG_LEN  # was char[MAX_STR_ARG_LEN]
        if bWide:
            pwszString = [None] * MAX_STR_ARG_LEN  # was wchar_t[MAX_STR_ARG_LEN]
            lstrcpynW (pwszString, (LPWSTR)*pdwArg, MAX_STR_ARG_LEN)
            WideCharToMultiByte (CP_ACP, 0, pwszString, -1, pszString, MAX_STR_ARG_LEN, None, None)
        else:
            lstrcpynA (pszString, (LPSTR)*pdwArg, MAX_STR_ARG_LEN)
        if lstrlenA (pszString) == MAX_STR_ARG_LEN - 1:
            pszString[MAX_STR_ARG_LEN - 2] = '.'
            pszString[MAX_STR_ARG_LEN - 3] = '.'
            pszString[MAX_STR_ARG_LEN - 4] = '.'
        nLen: "int" = None
        if dwInfoFlags & TraceFnStripStringArgs:
            nLen = wsprintfA (pszBuf, "\"%s\"", pszString)
        else:
            nLen = wsprintfA (pszBuf, "
        return nLen

    #     TraceStringObjArg:
    #     The dwObjSize is the size of the string object represented by the pdwArg argument
    # in DWORDs. The dwOffset is the offset in DWORDs from the beginning of the string object
    # to the character string pointer it contains.
    def TraceStringObjArg(self, strArgType, dwInfoFlags, dwTmplArgListEndPos, pszBuf, pdwArg, bWide, dwObjSize, dwOffset, nPtrLevel=-1) -> None:
        nPtrLevel = nPtrLevel == -1 ? GetPtrLevel(strArgType, dwTmplArgListEndPos) : nPtrLevel
        match nPtrLevel:
            case 0:
                TraceStringPtr (dwInfoFlags, pszBuf, pdwArg + dwOffset, bWide)
            break
            case 1:
                #TraceFnStripStringArgs
                pszString = [None] * 32 + MAX_STR_ARG_LEN  # was char[32 + MAX_STR_ARG_LEN]
                if *pdwArg:
                    TraceStringPtr (dwInfoFlags, pszString, PDWORD(*pdwArg) + dwOffset, bWide)
                else:
                    lstrcpyA (pszString, "NULL")
                if dwInfoFlags & TraceFnStripStringArgs:
                    wsprintfA (pszBuf, "%s", pszString)
                else:
                    wsprintfA (pszBuf, "0x%08X %s", *pdwArg, pszString)
                break
            case _:
                if *pdwArg:
                    wsprintfA (pszBuf, "0x%08X", *pdwArg)
            else:
                lstrcpyA (pszBuf, "NULL")
        # <- switch ( nPtrLevel )
        if dwObjSize != NPOS:
            pdwArg += nPtrLevel ? 1 : dwObjSize

    def IsStringChar(self, c) -> "bool":
        return isprint(c) or c == '\r' or c == '\n' or c == '\t'
    def IsStringChar(self, c) -> "bool":
        return iswprint(c) or c == L'\r' or c == L'\n' or c == L'\t'

    # template<class _E>  (duck typing has entered the chat)
    def IsValidString(self, pcsz) -> "bool":
        bString = True
        if not pcsz:
            return True
        n = 0
        try:
            while *pcsz and += 1n < MAX_STR_ARG_LEN:
                if not IsStringChar(*pcsz += 1):
                    bString = False
                    break
        except Exception:  # was catch(...)
            bString = False
        return bString

    IsType = lambda StrType, Type: None
    (nTypeLen == len(Type) - 1 and StrType.substr(0, nTypeLen) == Type)

    def GetArgValue(self, strArgType, dwInfoFlags, pdwArg, dwTmplArgListStartPos, dwTmplArgListEndPos, bUnknown) -> "str":
        pszBuf = [None] * 64 + MAX_STR_ARG_LEN  # was char[64 + MAX_STR_ARG_LEN]
        nTypeLen = strArgType.find_first_of(" ,&*<)")
        if nTypeLen == NPOS:
            nTypeLen = strArgType.length()
        bUnknown = False
        if dwTmplArgListStartPos:
            # Template class
            if IsType(strArgType, "basic_string") or IsType(strArgType, "BasicString"):
                # STL strings
                bWide = strArgType.substr(dwTmplArgListStartPos + 1, 4) == "WORD"
                if bWide:
                    Replace (strArgType, "WORD", "wchar_t")
                    dwTmplArgListEndPos += 9
                elif strArgType.find("BYTE") != NPOS:
                    Replace (strArgType, "BYTE", "u_char")
                    dwTmplArgListEndPos += 6
                try:
                    TraceStringObjArg (strArgType, dwInfoFlags, dwTmplArgListEndPos, pszBuf, pdwArg, bWide, 4, 1)
                except Exception:  # was catch(...)
                    wsprintfA (pszBuf, "0x%08X
                return pszBuf
        else:
            _ASSERTE (dwTmplArgListEndPos == 0)
            bRef: "bool" = None
            nPtrLevel = GetPtrLevel(strArgType, 0, bRef)
            if IsType(strArgType, "CString"):
                # #if defined(_UNICODE) || defined(UNICODE)
                bWide = True
                # #else
                bWide = False
                # #endif  // !_UNICODE
                try:
                    TraceStringObjArg (strArgType, dwInfoFlags, dwTmplArgListEndPos, pszBuf, pdwArg, bWide, 1, 0, nPtrLevel)
                except Exception:  # was catch(...)
                    wsprintfA (pszBuf, "0x%08X
                return pszBuf
            elif IsType(strArgType, "_bstr_t"):
                try:
                    TraceStringObjArg (strArgType, dwInfoFlags, dwTmplArgListEndPos, pszBuf, *pdwArg, True, NPOS, 0, nPtrLevel)
                except Exception:  # was catch(...)
                    wsprintfA (pszBuf, "0x%08X
                pdwArg += 1
                return pszBuf
            elif nPtrLevel == 1 and IsType(strArgType, "char") and IsValidString(*pdwArg):
                TraceStringObjArg (strArgType, dwInfoFlags, dwTmplArgListEndPos, pszBuf, pdwArg, False, 1, 0, 0)
                return pszBuf
            elif nPtrLevel == 1 and not (dwInfoFlags & TraceFnNoRawWideStrings) and IsType(strArgType, "WORD") and IsValidString(*pdwArg):
                Replace (strArgType, "WORD", "wchar_t")
                TraceStringObjArg (strArgType, dwInfoFlags, dwTmplArgListEndPos, pszBuf, pdwArg, True, 1, 0, 0)
                return pszBuf
            elif nPtrLevel == 0 or bRef and nPtrLevel == 1:
                # Not a pointer
                pcszFmt = None
                bForceDec = dwInfoFlags & TraceFnDecIntArgs and not (dwInfoFlags & TraceFnHexIntArgs)
                bForceHex = dwInfoFlags & TraceFnHexIntArgs and not (dwInfoFlags & TraceFnDecIntArgs)
                if IsType(strArgType, "char"):
                    pcszFmt = "'%c'"
                elif IsType(strArgType, "short"):
                    pcszFmt = bForceHex ? "0x%X" : "%hd"
                elif IsType(strArgType, "int"):
                    pcszFmt = bForceHex ? "0x%X" : "%d"
                elif IsType(strArgType, "long"):
                    pcszFmt = bForceHex ? "0x%X" : "%ld"
                elif IsType(strArgType, "DWORD"):
                    pcszFmt = bForceDec ? "%ld" : "0x%X"
                if pcszFmt:
                    sprintf (pszBuf, pcszFmt, (bRef ? **pdwArg += 1 : *pdwArg += 1))
                    return pszBuf
                if IsType(strArgType, "__int64"):
                    pcszFmt = bForceHex ? "0x%I64X" : "%I64d"
                elif IsType(strArgType, "DWORD64"):
                    pcszFmt = bForceDec ? "%I64d" : "0x%I64X"
                if pcszFmt:
                    if bRef:
                        sprintf (pszBuf, pcszFmt, **pdwArg += 1)
                    else:
                        sprintf (pszBuf, pcszFmt, *pdwArg)
                        pdwArg += 2
                    return pszBuf
                d: "double" = None
                if IsType(strArgType, "float"):
                    pcszFmt = "%g"
                    d = bRef ? **pdwArg += 1 : *pdwArg += 1
                elif IsType(strArgType, "double"):
                    pcszFmt = "%g"
                    if bRef:
                        d = **pdwArg += 1
                    else:
                        d = *pdwArg
                        pdwArg += 2
                if pcszFmt:
                    sprintf (pszBuf, pcszFmt, d)
                    return pszBuf
                if IsType(strArgType, "BYTE"):
                    pcszFmt = bForceDec ? "%hd('%hc')" : "0x%X('%hc')"
                elif IsType(strArgType, "WORD"):
                    pcszFmt = bForceDec ? "%hd('%lC')" : "0x%X('%lC')"
                if pcszFmt:
                    wVal = (bRef ? **pdwArg += 1 : *pdwArg += 1)
                    sprintf (pszBuf, pcszFmt, wVal, wVal)
                    return pszBuf
                # Unknown class or structure
                if not bRef:
                    lstrcpyA (pszBuf, GetRawDwordList(pdwArg, 3, "
                    bUnknown = True
                else:
                    pcszFmt = "0x%08X
                    sprintf (pszBuf, pcszFmt, *pdwArg, **pdwArg)
                    pdwArg += 1
                return pszBuf
        wsprintfA (pszBuf, "0x%08X", *(pdwArg += 1))
        return pszBuf

    ProcessPrefix = lambda str, prefix, flag: None
    (str.find(prefix) == 0 ? str.erase(0, len(prefix) - 1), flag = True : False )

    def GetSymFromAddr(self, dwAddr, dwStackAddr, dwInfoFlags, strSymbol) -> "bool":
        dwSymInfoSize = len(IMAGEHLP_SYMBOL) + MAX_SYM_NAME
        pihSym = _alloca (dwSymInfoSize)
        dwDisplacement = 0
        # Skip stack frame pointer and return address
        pdwCurParam = PDWORD(dwStackAddr + 2 * len(DWORD))
        strSymName: "str" = None
        dwCurPos = 0, dwPrevPos = 0
        CBooster boost(False)

        .ZeroMemory (pihSym, dwSymInfoSize)
        pihSym.SizeOfStruct = dwSymInfoSize
        pihSym.MaxNameLength = MAX_SYM_NAME

        _ASSERTE (dwInfoFlags & (TraceFnName | TraceFnArgTypes | TraceFnArgs))

        DWORD dwUndFlags =  #UNDNAME_NO_MS_KEYWORDS |
        UNDNAME_NO_FUNCTION_RETURNS |
        UNDNAME_NO_ALLOCATION_MODEL |
        #UNDNAME_NO_ALLOCATION_LANGUAGE |
        #UNDNAME_NO_MS_THISTYPE | UNDNAME_NO_CV_THISTYPE |
        #UNDNAME_NO_ACCESS_SPECIFIERS |
        UNDNAME_NO_THROW_SIGNATURES |
        UNDNAME_NO_RETURN_UDT_MODEL |
        UNDNAME_NO_SPECIAL_SYMS
        bSymInfoAvailable = SymGetSymFromAddr(GetCurrentProcess(), dwAddr, dwDisplacement, pihSym)
        if not bSymInfoAvailable or pihSym.Name[0] == 0:
            wsprintfA (pihSym.Name, "0x%08X", dwAddr)
            strSymbol = pihSym.Name
            if dwInfoFlags & TraceFnArgs:
                strSymbol += GetRawDwordList(pdwCurParam, BLIND_ARG_LIST_DEPTH, "(", ",...)")
            else:
                strSymbol += "()"
            raise GotoError('end')  # python does not do goto. we are sorry.
        if dwInfoFlags & TraceFnDontUndecorate:
            strSymbol = pihSym.Name
            raise GotoError('end')  # python does not do goto. we are sorry.
        dwRes: "DWORD" = None
        pszBuf = [None] * MAX_SYM_NAME  # was char[MAX_SYM_NAME]
        pszBuf[0] = 0
        if not (dwInfoFlags & (TraceFnArgTypes | TraceFnArgs)):
            dwCurPos = 0, dwTmplArgListStartPos = 0, dwTmplArgListEndPos = 0
            boost.Boost()
            dwRes = UnDecorateSymbolName (pihSym.Name, pszBuf, MAX_SYM_NAME, UNDNAME_NAME_ONLY)
            if not dwRes:
                Sleep(0)
                dwRes = UnDecorateSymbolName (pihSym.Name, pszBuf, MAX_SYM_NAME, UNDNAME_NAME_ONLY)
            boost.Restore()
            _ASSERTE (dwRes and pszBuf[0])
            strSymbol = pszBuf
            if (dwInfoFlags & TraceFnStripTemplArgs or not (dwInfoFlags & (TraceFnArgTypes | TraceFnArgs))) and (dwCurPos = strSymbol.find('<')) != NPOS and GetTemplArgListPos (strSymbol, 0, dwCurPos, dwTmplArgListStartPos, dwTmplArgListEndPos):
                strSymbol.erase (dwTmplArgListStartPos + 1, dwTmplArgListEndPos - dwTmplArgListStartPos - 1)
            raise GotoError('end')  # python does not do goto. we are sorry.
        boost.Boost()
        dwRes = UnDecorateSymbolName (pihSym.Name, pszBuf, MAX_SYM_NAME, dwUndFlags)
        if not dwRes:
            Sleep(0)
            dwRes = UnDecorateSymbolName (pihSym.Name, pszBuf, MAX_SYM_NAME, dwUndFlags)
        boost.Restore()
        strSymName = pszBuf
        dwCurPos = strSymName.find('('); if ( dwCurPos != NPOS ) { bool bMemberFn = False, bVirtual = False, bThisCall = False, bStdCall = False, bCDecl = False, bFastCall = False; int nArgsToSkip = 0; dwPrevPos = strSymName.find(": "); if ( dwPrevPos != NPOS ) { _ASSERTE (dwPrevPos < dwCurPos); if ( not ProcessPrefix(strSymName, "public: ", bMemberFn) ) if ( not ProcessPrefix(strSymName, "protected: ", bMemberFn) ) ProcessPrefix(strSymName, "private: ", bMemberFn); _ASSERTE (bMemberFn); ProcessPrefix(strSymName, "virtual ", bVirtual); } if ( not ProcessPrefix(strSymName, "__thiscall ", bThisCall) ) if ( not ProcessPrefix(strSymName, "__stdcall ", bStdCall) ) if ( not ProcessPrefix(strSymName, "__cdecl ", bCDecl) ) ProcessPrefix(strSymName, "__fastcall ", bFastCall); dwCurPos = strSymName.find('('); if ( bMemberFn and (bStdCall or bCDecl) ) { strSymName.insert (dwCurPos + 1, "this*,"); } if nArgsToSkip = bMemberFn ? 1 : 2; dwPrevPos = 0; DWORD dwTmplArgListStartPos = 0, dwTmplArgListEndPos = 0; if ( dwInfoFlags & TraceFnStripTemplArgs or not (dwInfoFlags & (TraceFnArgTypes | TraceFnArgs)) ) { dwPrevPos = strSymName.find('<'); if ( dwPrevPos != NPOS and dwPrevPos < dwCurPos ) { _ASSERTE (bMemberFn); GetTemplArgListPos (strSymName, 0, dwPrevPos, dwTmplArgListStartPos, dwTmplArgListEndPos); strSymName.erase (dwTmplArgListStartPos + 1, dwTmplArgListEndPos - dwTmplArgListStartPos - 1); } dwPrevPos = 0; } Replace (strSymName, " &", "&"); Replace (strSymName, " *", "*"); Replace (strSymName, "class ", ""); Replace (strSymName, "struct ", ""); Replace (strSymName, "std::", ""); Replace (strSymName, "unsigned char", "BYTE"); Replace (strSymName, "unsigned short", "WORD"); Replace (strSymName, "unsigned long", "DWORD"); Replace (strSymName, "unsigned __int64", "DWORD64"); dwCurPos = strSymName.find('('); if ( dwInfoFlags & (TraceFnArgTypes | TraceFnArgs) and strSymName.find("(void)") == NPOS and strSymName.find("()") == NPOS ) { bool bUnknown = False; str strArgType, strArgValue; strSymbol = strSymName.substr(dwPrevPos, dwCurPos - dwPrevPos + 1); dwPrevPos = dwCurPos += 1; while ( (dwCurPos = strSymName.find_first_of("<,)", dwCurPos)) != NPOS ) { if ( GetTemplArgListPos (strSymName, dwPrevPos, dwCurPos, dwTmplArgListStartPos, dwTmplArgListEndPos) ) { dwCurPos = strSymName.find_first_of(",)", dwCurPos += 1); _ASSERTE (dwCurPos != NPOS); } else if ( strSymName[dwCurPos] == ')' and strSymName.find("...", dwPrevPos) != NPOS )
            break

        strArgType = strSymName.substr(dwPrevPos, dwCurPos - dwPrevPos)
        if dwInfoFlags & TraceFnArgs:
            if not bUnknown and -= 1nArgsToSkip < 0:
                strArgValue = "="
                strArgValue += GetArgValue (strArgType, dwInfoFlags, pdwCurParam, dwTmplArgListStartPos, dwTmplArgListEndPos, bUnknown)
            else:
                strArgValue = "=??"
        if dwInfoFlags & TraceFnStripTemplArgs and dwTmplArgListStartPos:
            strArgType.erase (dwTmplArgListStartPos + 1, dwTmplArgListEndPos - dwTmplArgListStartPos - 1)
        strSymbol += strArgType
        strSymbol += strArgValue
        strSymbol += strSymName[dwCurPos]
        dwPrevPos = dwCurPos += 1
    strSymbol += strSymName.substr(dwPrevPos)
else:
    if dwInfoFlags & (TraceFnArgTypes | TraceFnArgs):
        strSymbol = strSymName.substr(dwPrevPos)
    else:
        # Store function name only
        strSymbol = strSymName.substr(dwPrevPos, dwCurPos - dwPrevPos)
else:
    nBytes: "int" = None
    if strSymName[0] == '_':
        if (dwCurPos = strSymName.find("@")) != NPOS and sscanf (strSymName.c_str() + dwCurPos + 1, "%u", nBytes) == 1:
            strSymName += GetRawDwordList(pdwCurParam, nBytes/len(DWORD))
    else:
        strSymName += GetRawDwordList(pdwCurParam, BLIND_ARG_LIST_DEPTH)
    strSymbol = strSymName
if strSymbol[strSymbol.length() - 1] == ' ':
    strSymbol.resize(strSymbol.length() - 1)

end:
    pass  # TODO(snake): port the rest of this
bRes = bSymInfoAvailable and pihSym.Name[0]
if bSymInfoAvailable and dwInfoFlags & TraceFnCallDisp:
    pszDisp = [None] * 32  # was CHAR[32]
    if dwAddr >= pihSym.Address:
        wsprintfA (pszDisp, (dwInfoFlags & TraceFnDispHex ? " + 0x%X bytes" : " + %d bytes"), dwAddr - pihSym.Address)
    else:
        #     When Microsoft's implementation of the symbol server is used (symsrv.dll),
        # the SymGetSymFromAddr API used above reports symbol's base address incorrectly.
        # Here we are trying to amend it (usually successfully).
        ihm = [ len(IMAGEHLP_MODULE) ]
        if SymGetModuleInfo(GetCurrentProcess(), dwAddr, ihm) and ihm.ModuleName[0]:
            # dwCurPos = strSymbol.find('('); if ( dwCurPos ) {    std::string		strFn = ihm.ModuleName; strFn += '!'; strFn += strSymbol.substr(0, dwCurPos); IMAGEHLP_SYMBOL		ihs = { sizeof(IMAGEHLP_SYMBOL) }; if ( SymGetSymFromName(GetCurrentProcess(), (PSTR)strFn.c_str(), &ihs)  && dwAddr >= ihs.Address ) { wsprintfA (pszDisp, (dwInfoFlags & TraceFnDispHex ? " + 0x%X bytes" : " + %d bytes"), dwAddr - ihs.Address); } } } } strSymbol += pszDisp; } return  bRes; }  std::string  GetRawDwordList ( DWORD*& pdwCurPos, DWORD nDwords, PSTR pszPrefix = "(", PSTR pszPostfix = ")" ) { CHAR	pszArgs[64 * 11 + 16]; int		nLen = 0, nLenSrc; nLen += wsprintfA (pszArgs, "%s", pszPrefix); nLenSrc = nLen; ProtectedGetRawDwordList (pszArgs, nLen, pdwCurPos, nDwords, pszPrefix, pszPostfix); if ( !nDwords  ||  nLen == nLenSrc ) nLen += 1; lstrcpyA (pszArgs + nLen - 1, pszPostfix); return  pszArgs; }  void  ProtectedGetRawDwordList ( LPSTR pszArgs, int& nLen, DWORD*& pdwCurPos, DWORD nDwords, PSTR pszPrefix, PSTR pszPostfix ) { __try  {  for ( int i = 0; i < nDwords; i++ ) nLen += wsprintfA (pszArgs + nLen, "0x%08X,", *pdwCurPos++);   } __except ( EXCEPTION_EXECUTE_HANDLER )  {} }  BOOL  GetLocationFromAddr ( DWORD dwAddr, std::string& strLocation ) { IMAGEHLP_LINE  ihLine = { sizeof(IMAGEHLP_LINE) }; DWORD          dwDisplacement = 0; char			pszBuf[32];  if ( SymGetLineFromAddr(GetCurrentProcess(), dwAddr, &dwDisplacement, &ihLine) ) { strLocation = ihLine.FileName; wsprintfA (pszBuf, "(%d)", ihLine.LineNumber); strLocation += pszBuf; return  true; } else  { GetModuleNameFromAddr (dwAddr, strLocation); strLocation += "(?)"; return  false; } }  void  TraceStackStr ( int nLevel, LPCTSTR pszText ) { if ( nLevel == CRASH_REPORT_LEVEL ) { DWORD	dwWritten = 0; SetFilePointer (*m_phCrashRptFile, NULL, NULL, FILE_END); WriteFile (*m_phCrashRptFile, pszText, lstrlen(pszText), &dwWritten, NULL); } else InternalTraceStr (nLevel, pszText, 0); }  BOOL  IntelStackWalk ( LPSTACKFRAME psf ) { PDWORD	pFrame = (PDWORD)psf->AddrFrame.Offset, pPrevFrame;  psf->AddrPC.Offset = pFrame[1]; pPrevFrame = pFrame; pFrame = (PDWORD)pFrame[0]; if ( (DWORD)pFrame & 3 ) return  FALSE; if ( pFrame <= pPrevFrame ) return  FALSE;  if ( IsBadWritePtr(pFrame, sizeof(PVOID)*2) ) return  FALSE; psf->AddrFrame.Offset = (DWORD)pFrame; return  TRUE; }  void  InternalTraceStack ( int nLevel, PCONTEXT	pCtx, DWORD nExtraNesting, HANDLE hThread, bool bImagehlpStackWalk = true ) { STACKFRAME	sf = { 0 }; HANDLE		hProcess = GetCurrentProcess();  sf.AddrPC.Offset    = pCtx->Eip; sf.AddrPC.Mode      = AddrModeFlat; sf.AddrStack.Offset = pCtx->Esp; sf.AddrStack.Mode   = AddrModeFlat; sf.AddrFrame.Offset = pCtx->Ebp; sf.AddrFrame.Mode   = AddrModeFlat;  bool			bStarted = false; int				nCurLevel = 0, nMaxLocationLen = 0; std::string		strSymbol, strLocation; typedef  std::list<std::pair<std::string, std::string> >	FN_INFO_LIST; typedef  FN_INFO_LIST::iterator								FN_INFO_LIST_IT; FN_INFO_LIST	listFnCalls;      while ( true ) { BOOL	bRes; if ( bImagehlpStackWalk )  { bRes = StackWalk (IMAGE_FILE_MACHINE_I386, hProcess, hThread, &sf, NULL, NULL, SymFunctionTableAccess, SymGetModuleBase, NULL); } else bRes = IntelStackWalk (&sf); if ( nCurLevel++ < nExtraNesting ) continue; if ( !bRes  ||  !sf.AddrFrame.Offset ) break;   GetSymFromAddr (sf.AddrPC.Offset, sf.AddrFrame.Offset, *m_pdwStackTraceOpts | TraceFnName, strSymbol);   if ( !bStarted  &&  strSymbol.find("__dbg_util::") != NPOS ) continue; bStarted = true; strSymbol += "\r\n"; if ( *m_pdwStackTraceOpts & TraceLocation ) { GetLocationFromAddr (sf.AddrPC.Offset, strLocation); strLocation.insert (0, "        "); strLocation += " : "; nMaxLocationLen = max(nMaxLocationLen, strLocation.length()); } listFnCalls.push_back(FN_INFO_LIST::value_type(strLocation, strSymbol)); } LPTSTR			pszSymbol = NULL, pszLocation = NULL; FN_INFO_LIST_IT	itFn = listFnCalls.begin(); CBooster		boost; for ( ; itFn != listFnCalls.end(); itFn++ ) { if ( *m_pdwStackTraceOpts & TraceLocation )  (no idea what this block is)
            if True:
                itFn.first.append (nMaxLocationLen - itFn.first.length(), ' ')
                pszLocation = GetTstr (itFn.first)
                TraceStackStr (nLevel, pszLocation)
                del pszLocation
            # Use TraceFnName to grant tracing at least function names
            pszSymbol = GetTstr (itFn.second)
            TraceStackStr (nLevel, pszSymbol)
            del pszSymbol

    def InternalTraceStack(nLevel, dwFlags, pcszFmt, argptr) -> None:
        ctx = [ 0 ]
        ctx.ContextFlags = CONTEXT_FULL
        if not GetThreadContext(GetCurrentThread(), ctx):
            return
        if pcszFmt:
            InternalTrace (nLevel, SET_EXTRA_NESTING(dwFlags, 0), pcszFmt, argptr)
        else:
            InternalTraceStr (nLevel, _T("Call stack info:\r\n"), Prefix)
        InternalTraceStack (nLevel, ctx, *m_pnExtraNesting, GetCurrentThread())

    def GetCallerFn(dwInfoFlags, nExtraNesting=0) -> "str":
        sf = [ 0 ]
        ctx = [ 0 ]
        hProcess = GetCurrentProcess()
        hThread = GetCurrentThread()
        strFn: "str" = None

        ctx.ContextFlags = CONTEXT_FULL
        if not GetThreadContext( hThread, ctx ):
            return strFn

        sf.AddrPC.Offset = ctx.Eip
        sf.AddrPC.Mode = AddrModeFlat
        sf.AddrStack.Offset = ctx.Esp
        sf.AddrStack.Mode = AddrModeFlat
        sf.AddrFrame.Offset = ctx.Ebp
        sf.AddrFrame.Mode = AddrModeFlat

        bRes = False
        nCurLevel = 0
        while True:
            bRes = StackWalk (IMAGE_FILE_MACHINE_I386, hProcess, hThread, sf, None, None, SymFunctionTableAccess, SymGetModuleBase, None)
            if nCurLevel += 1 < *m_pnExtraNesting + nExtraNesting:
                continue
            if bRes and sf.AddrFrame.Offset:
                GetSymFromAddr (sf.AddrPC.Offset, sf.AddrFrame.Offset, dwInfoFlags, strFn)
                if strFn.find("__dbg_util::") != NPOS:
                    continue
            break
        return strFn

    # #if !defined(TRACE_NO_CRASH_REPORT)

    def GetPevExceptionFilter() -> "PTOP_LEVEL_EXCEPTION_FILTER":
        static PTOP_LEVEL_EXCEPTION_FILTER pPrevExceptionFilter =
        SetUnhandledExceptionFilter(DbgUtilUnhandledExceptionFilter)
        return pPrevExceptionFilter

    def GetExceptionName(dwCode) -> "LPCTSTR":
        CheckException = lambda  x : case EXCEPTION_##x: return _T(#x);
        match dwCode:
            def CheckException(arg0):
                def CheckException(arg0):
                    def CheckException(arg0):
                        def CheckException(arg0):
                            def CheckException(arg0):
                                def CheckException(arg0):
                                    def CheckException(arg0):
                                        def CheckException(arg0):
                                            def CheckException(arg0):
                                                def CheckException(arg0):
                                                    def CheckException(arg0):
                                                        def CheckException(arg0):
                                                            def CheckException(arg0):
                                                                def CheckException(arg0):
                                                                    def CheckException(arg0):
                                                                        def CheckException(arg0):
                                                                            def CheckException(arg0):
                                                                                def CheckException(arg0):
                                                                                    def CheckException(arg0):
                                                                                        def CheckException(arg0):
                                                                                            def CheckException(arg0):
                                                                                                def CheckException(arg0):
                                                                                                    case _:
                                                                                                        return _T("UNKNOWN TYPE")

    def WriteCrashReportTitle(pszBuf) -> None:
        pszFmt: "LPTSTR" = None
        dwWritten = 0
        if *m_pdwCrashRptOpts & TraceAddInfoMask:
            # There are some additional information options
            pszFmt = pszBuf + lstrlen(pszBuf) + 1
            try:
                PrepareFmtString (CRASH_REPORT_LEVEL, pszFmt, pszBuf, 0)
            except Exception:  # was catch(...)
                pszFmt = pszBuf
        else:
            pszFmt = pszBuf
        SetFilePointer (*m_phCrashRptFile, None, None, FILE_END)
        WriteFile (*m_phCrashRptFile, pszFmt, lstrlen(pszFmt), dwWritten, None)

    static LONG WINAPI DbgUtilUnhandledExceptionFilter ( PEXCEPTION_POINTERS pExceptionInfo )
    # #endif // !defined(TRACE_NO_CRASH_REPORT)

    # public:  (we are all consenting adults here)
    dbgTracer ()
        nMaxLevel = MAX_SUPPORTED_TRACE_LEVEL
        vActiveLevels: "LEVELS_VEC" = None
        adwOpts = [None] * MAX_SUPPORTED_TRACE_LEVEL + 1  # was DWORD[MAX_SUPPORTED_TRACE_LEVEL + 1]
        ahRptFile = [None] * MAX_SUPPORTED_TRACE_LEVEL + 1  # was HANDLE[MAX_SUPPORTED_TRACE_LEVEL + 1]
        aFilePosList = [None] * MAX_SUPPORTED_TRACE_LEVEL + 1  # was FILE_POS_LIST[MAX_SUPPORTED_TRACE_LEVEL + 1]

        dwCrashRptOpts = 0
        dwCrashRptFileOpts = TraceWriteThrough | TraceNewLog
        pszCrashRptFile = [None] * MAX_PATH  # was TCHAR[MAX_PATH]
        hCrashRptFile = None
        fnComputerCfgInfo = None
        fnCrashRptCallback = CrashReportCallback

        pszBuffer = None
        nBufferSize = 0,
        nBufferCurPos = 0,
        nBufferDeadLine = 0,
        nBufferEnd = 0,
        nExtraNesting = NO_SYM_HANDLER,
        nPrepareFmtStringExtraNesting = NO_SYM_HANDLER
        dwStackTraceOpts = TraceStdStackInfo,
        nTestNumber = 0,
        nObjects = 0
        bStart = True

        m_pnMaxLevel = nMaxLevel
        m_pActiveLevelsSet = vActiveLevels
        m_pdwOpts = adwOpts
        m_phRptFiles = ahRptFile
        m_pFilePosLists = aFilePosList

        m_pdwCrashRptOpts = dwCrashRptOpts
        m_pdwCrashRptFileOpts = dwCrashRptFileOpts
        m_pszCrashRptFile = pszCrashRptFile
        m_phCrashRptFile = hCrashRptFile
        m_pfnComputerCfgInfo = fnComputerCfgInfo
        m_pfnCrashRptCallback = fnCrashRptCallback

        m_ppszBuffer = pszBuffer
        m_pnBufferSize = nBufferSize
        m_pnBufferCurPos = nBufferCurPos
        m_pnBufferDeadLine = nBufferDeadLine
        m_pnBufferEnd = nBufferEnd
        m_pnExtraNesting = nExtraNesting
        m_pnPrepareFmtStringExtraNesting = nPrepareFmtStringExtraNesting
        m_pdwStackTraceOpts = dwStackTraceOpts
        m_pnTestNumber = nTestNumber
        m_pnObjects = nObjects
        m_hMutex = None

        if not nObjects += 1:
            AddNameToModulePath (pszCrashRptFile, MAX_PATH, _T("CrashReport.txt"))
            # #if !defined(TRACE_NO_SYM_INFO)
            InitSymHandler()
            # #else
            SetExtraNesting()
            # #endif
            # #if !defined(TRACE_NO_CRASH_REPORT)
            # Force SetUnhandledExceptionFilter to be invoked:
            GetPevExceptionFilter()
            # #endif
            for i in range(0, MAX_SUPPORTED_TRACE_LEVEL + 1):
                if bStart:
                    ahRptFile[i] = 0
                adwOpts[i] = TraceStdInfo
            bStart = False

        m_pszTestsSeparatorFmt = None
        SetTestsSeparator (_T("%02u --------------------------------------------------------------------------------------"))
        #InitializeCriticalSection (&m_critSettings);
        if QueryPerformanceFrequency((PLARGE_INTEGER)&m_i64PerfFreq):
            i64PerfCnt: "__int64" = None
            FILETIME ftPrev, ft, ftLocal
            GetSystemTimeAsFileTime (ft)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                ftPrev.dwLowDateTime = ft.dwLowDateTime
                GetSystemTimeAsFileTime (ft)
            if not (ftPrev.dwLowDateTime == ft.dwLowDateTime): break  # end of do-while
            QueryPerformanceCounter((PLARGE_INTEGER)&i64PerfCnt)
            FileTimeToLocalFileTime(ft, ftLocal)
            m_i64PerfCntAmendment = *(PINT64)&ftLocal - (i64PerfCnt * 10000000) / m_i64PerfFreq
            m_i64PerfCntAmendmentUTC = *(PINT64)&ft - (i64PerfCnt * 10000000) / m_i64PerfFreq
        else:
            m_i64PerfFreq = m_i64PerfCntAmendment = 0

    ~dbgTracer()
        if m_pszTestsSeparatorFmt:
            del m_pszTestsSeparatorFmt
        #DeleteCriticalSection (&m_critSettings);
        if not -= 1*m_pnObjects:
            # #if !defined(TRACE_NO_SYM_INFO)
            if m_hMutex:
                SymCleanup (GetCurrentProcess())
            # #endif
            #for ( int i = 0; i <= MAX_SUPPORTED_TRACE_LEVEL; i++ )  {
            #if ( m_phRptFiles[i] )  {
            #	CloseHandle (m_phRptFiles[i]);
            #	m_phRptFiles[i] = NULL;
            #}
            #m_pFilePosLists[i].clear();
            #}
        if m_hMutex:
            CloseHandle (m_hMutex)

    def TraceCrashReport(pExceptionInfo, bKillProcess=False) -> "LONG":
        bAllThreads = pExceptionInfo or bKillProcess,
        bOK = True
        pszBuf = None,
        pszPath
        dwBufSize: "DWORD" = None
        pCtx: "CONTEXT" = None
        dwWritten = 0
        nThreads = 1,
        dwCurProcessID = GetCurrentProcessId(),
        adwThreads[MAX_THREADS] = [ GetCurrentThreadId() ]
        ahThreads = [ GetCurrentThread() ]

        boost: "CBooster" = None
        # Try to enumerate and suspend all threads except the current one.
        # This won't have any effect on NT4 or Win98.
        if bAllThreads:
            try
            th: "CToolHelp" = None
            if th.IsAvailable() and th.CanGetThreadHandles() and th.CreateSnapshot(CToolHelp.Thread):
                bNext = th.Thread32First()
                while bNext:
                    if th.GetThreadOwnerProcessID() == dwCurProcessID and th.GetThreadID() != adwThreads[0]:
                        adwThreads[nThreads] = th.GetThreadID()
                        ahThreads[nThreads] = th.GetThreadHandle (THREAD_GET_CONTEXT | THREAD_SUSPEND_RESUME)
                        if ahThreads[nThreads]:
                            SuspendThread (ahThreads[nThreads])
                        nThreads += 1
                    bNext = th.Thread32Next()
        except Exception:  # was catch(...)
            pass

        nBaseBufLen = 4096
        dwBufSize = (nBaseBufLen + MAX_PATH) * len(TCHAR) + len(CONTEXT)
        # Allocate report buffer, sequentially trying different memory banks (an exception
        # might probably have corrupted some of them, but at least one should stay working).
        # This buffer won't be freed later since the program will be completed all the same.
        try:
            pszBuf = _alloca(dwBufSize)
        except Exception:  # was catch(...)
            try:
                pszBuf = BYTE[dwBufSize]
                if not pszBuf:
                    raise Exception(0)
            except Exception:  # was catch(...)
                try:
                    pszBuf = GlobalAlloc(GMEM_FIXED, dwBufSize)
                    if not pszBuf:
                        raise Exception(0)
                except Exception:  # was catch(...)
                    try:
                        pszBuf = VirtualAlloc(None, dwBufSize, MEM_COMMIT, PAGE_READWRITE)
                    except Exception:  # was catch(...)
                        pszBuf = None
        if not pszBuf:
            return EXCEPTION_CONTINUE_SEARCH

        pCtx = (pszBuf + nBaseBufLen + MAX_PATH)
        pszPath = pszBuf + nBaseBufLen

        try:
            if not *m_phCrashRptFile:
                OpenRptFile (m_phCrashRptFile, m_pszCrashRptFile, *m_pdwCrashRptFileOpts)
        except Exception:  # was catch(...)
            bOK = False
        if not bOK:
            return EXCEPTION_CONTINUE_SEARCH

        if pExceptionInfo:
            try
            # Called from the unhandled exceptions handler
            pExceptionRecord = pExceptionInfo.ExceptionRecord
            pCtx = pExceptionInfo.ContextRecord
            dwLastError = -1
            try:
                dwLastError = GetLastError()
            except Exception:  # was catch(...)
                pass
            wsprintf (pszBuf, _T("Unhandled exception 0x%08X (%s) caught at address 0x%08X in the thread %d.\r\n") _T(" -> Registers:\r\n") _T("        EAX = 0x%08X, EBX = 0x%08X, ECX = 0x%08X, EDX = 0x%08X, \r\n") _T("        ESI = 0x%08X, EDI = 0x%08X, EBP = 0x%08X, ESP = 0x%08X, \r\n") _T("        EFlags = 0x%08X, CS = 0x%04X, SS = 0x%04X, DS = 0x%04X, ES = 0x%0X, FS = 0x%04X, GS = 0x%04X\r\n") _T(" -> Last error: 0x%08X\r\n") _T(" -> Call stack (thread %d):\r\n"), pExceptionRecord.ExceptionCode, GetExceptionName(pExceptionRecord.ExceptionCode), pExceptionRecord.ExceptionAddress, adwThreads[0], pCtx.Eax, pCtx.Ebx, pCtx.Ecx, pCtx.Edx, pCtx.Esi, pCtx.Edi, pCtx.Ebp, pCtx.Esp, pCtx.EFlags, pCtx.SegCs, pCtx.SegSs, pCtx.SegDs, pCtx.SegEs, pCtx.SegFs, pCtx.SegGs, dwLastError, adwThreads[0] )
            _ASSERTE (not (*m_pdwCrashRptOpts & (TraceDbgOutput | TraceFnMask | ExtraNestingMask)))
            WriteCrashReportTitle (pszBuf)
        except Exception:  # was catch(...)
            pass

        try:
            pCtx.ContextFlags = CONTEXT_FULL
            SetFilePointer (*m_phCrashRptFile, None, None, FILE_END)
            if pExceptionInfo:
                CopyMemory (pCtx, pExceptionInfo.ContextRecord, len(CONTEXT))
                InternalTraceStack (CRASH_REPORT_LEVEL, pCtx, 0, ahThreads[0])
            elif GetThreadContext(GetCurrentThread(), pCtx):
                wsprintf (pszBuf, _T("Deadlock detected in the thread %d. Call stack:\r\n"), adwThreads[0])
                WriteCrashReportTitle (pszBuf)
                InternalTraceStack (CRASH_REPORT_LEVEL, pCtx, *m_pnExtraNesting, GetCurrentThread())
                #wsprintf (pszBuf, _T("    Call stack (thread %d) using simple StackWalk:\r\n"), adwThreads[0]);
                #WriteFile (*m_phCrashRptFile, pszBuf, lstrlen(pszBuf), &dwWritten, NULL);
                #TraceStack (&ctx, 0, ahThreads[0], true, false);
            if bAllThreads:
                for i in range(1, nThreads):
                    if not ahThreads[i] or not GetThreadContext(ahThreads[i], pCtx):
                        continue
                    wsprintf (pszBuf, _T(" -> Call stack (thread %d):\r\n"), adwThreads[i])
                    WriteFile (*m_phCrashRptFile, pszBuf, lstrlen(pszBuf), dwWritten, None)
                    InternalTraceStack (CRASH_REPORT_LEVEL, pCtx, 0, ahThreads[i])
        except Exception:  # was catch(...)
            pass

        try:
            COMPUTER_CFG = _T(" -> Computer configuration:\r\n")
            ADDITIONAL_INFO = _T(" -> Additional information:\r\n")
            WriteFile (*m_phCrashRptFile, COMPUTER_CFG, len(COMPUTER_CFG) - len(TCHAR), dwWritten, None)
            ComputerCfgInfo(pszBuf)
            WriteFile (*m_phCrashRptFile, pszBuf, lstrlen(pszBuf), dwWritten, None)
            if *m_pfnComputerCfgInfo:
                pszBuf[0] = 0
                (*m_pfnComputerCfgInfo)(pszBuf)
                if pszBuf[0]:
                    WriteFile (*m_phCrashRptFile, ADDITIONAL_INFO, len(ADDITIONAL_INFO) - len(TCHAR), dwWritten, None)
                    WriteFile (*m_phCrashRptFile, pszBuf, lstrlen(pszBuf), dwWritten, None)
        except Exception:  # was catch(...)
            pass

        try:
            BUFFERED_TRACES = _T(" -> Buffered traces:\r\n")
            bMemBuffer = False
            for i in range(0, MAX_SUPPORTED_TRACE_LEVEL + 1):
                if m_pdwOpts[i] & TraceMemBuffer:
                    bMemBuffer = True
                    break
            if bMemBuffer:
                WriteFile (*m_phCrashRptFile, BUFFERED_TRACES, len(BUFFERED_TRACES) - len(TCHAR), dwWritten, None)
                FlushTraceBuffer(CRASH_REPORT_LEVEL)
        except Exception:  # was catch(...)
            pass
        if *m_pfnCrashRptCallback:
            try
            pszPath[0] = 0
            try:
                GetModuleFileName (GetModuleHandle(None), pszPath, MAX_PATH)
            except Exception:  # was catch(...)
                pass
            (*m_pfnCrashRptCallback)(pExceptionInfo, *m_phCrashRptFile, m_pszCrashRptFile, GetFileNamePtr(m_pszCrashRptFile), pszPath, GetFileNamePtr(pszPath))
        except Exception:  # was catch(...)
            pass

        if bKillProcess:
            TerminateProcess (GetCurrentProcess(), 1)

        # Never close *m_phCrashRptFile if there is a chance of process continuation.

        #     If this method is called from the unhandled exceptions handler, don't
        # resume other threads, because they may crash as well and produce unnecessary
        # crash reports.
        if bAllThreads and not pExceptionInfo:
            for i in range(1, nThreads):
                if ahThreads[i]:
                    ResumeThread(ahThreads[i])
                    CloseHandle(ahThreads[i])
        if pExceptionInfo and GetPevExceptionFilter():
            return GetPevExceptionFilter()(pExceptionInfo)
        else:
            return EXCEPTION_CONTINUE_SEARCH

    def SetTraceInfo(pcszFile, uLine, dwFlags) -> "dbgTracer":
        m_pszFile = LPTSTR(pcszFile)
        m_dwLine = uLine
        m_dwTraceFlags = dwFlags
        return self

    def SetRptOpts(nLevel, dwOpts) -> None:
        if nLevel == CRASH_REPORT_LEVEL:
            *m_pdwCrashRptOpts = dwOpts & ~(TraceDbgOutput | TraceFnMask | ExtraNestingMask)
            return
        if nLevel == ALL_TRACE_LEVELS:
            for i in range(0, MAX_SUPPORTED_TRACE_LEVEL + 1):
                m_pdwOpts[i] = dwOpts
            return
        CheckTraceLevelCorrectness(nLevel)
        m_pdwOpts[nLevel] = dwOpts

    def SetRptFile(nLevel, pcszFile, dwFileOpts) -> None:
        if nLevel == CRASH_REPORT_LEVEL:
            if not *m_phCrashRptFile:
                CloseHandle(*m_phCrashRptFile)
                *m_phCrashRptFile = None
            lstrcpy (m_pszCrashRptFile, pcszFile)
            *m_pdwCrashRptFileOpts = dwFileOpts
            return
        if nLevel == ALL_TRACE_LEVELS:
            for i in range(0, MAX_SUPPORTED_TRACE_LEVEL + 1):
                SetRptFile ( i, pcszFile, dwFileOpts )
            return
        CheckTraceLevelCorrectness(nLevel)
        OpenRptFile (m_phRptFiles + nLevel, pcszFile, dwFileOpts)

    def SetStackTraceOpts(dwOpts) -> None:
        *m_pdwStackTraceOpts = dwOpts

    def SetMaxTraceLevel(nLevel) -> None:
        CheckTraceLevelCorrectness(nLevel)
        *m_pnMaxLevel = nLevel
        m_pActiveLevelsSet.clear()

    def SetActiveTraceLevel(nLevel) -> None:
        CheckTraceLevelCorrectness(nLevel)
        m_pActiveLevelsSet.clear()
        m_pActiveLevelsSet.push_back (nLevel)

    def SetActiveTraceLevels(nCount, pLevels) -> None:
        if not pLevels:
            return
        m_pActiveLevelsSet.clear()
        for i in range(0, nCount):
            CheckTraceLevelCorrectness(pLevels[i])
            # Keep up the vector sorted
            itNext = std.lower_bound (m_pActiveLevelsSet.begin(), m_pActiveLevelsSet.end(), pLevels[i])
            m_pActiveLevelsSet.insert (itNext, pLevels[i])

    def SetComputerCfgInfo(fnComputerCfgInfo) -> None:
        *m_pfnComputerCfgInfo = fnComputerCfgInfo

    def SetCrashRptCallback(fnCrashRptCallback) -> None:
        *m_pfnCrashRptCallback = fnCrashRptCallback

    def SetTraceBuffer(pszBuffer, nBufferSize) -> None:
        *m_ppszBuffer = pszBuffer
        *m_pnBufferSize = nBufferSize
        *m_pnBufferCurPos = 0
        *m_pnBufferDeadLine = nBufferSize - MAX_TRACE_MSG_LEN
        *m_pnBufferEnd = *m_pnBufferDeadLine

    def FlushTraceBuffer(nLevel, pszBuffer, nCurPos, nBufferEnd, dwOpts) -> None:
        while pszBuffer[nCurPos] and nCurPos < nBufferEnd:
            nMsgLen = lstrlen(pszBuffer + nCurPos)
            if dwOpts & TraceDbgOutput:
                OutputDebugString (pszBuffer + nCurPos)
            OutputMsgToFile (nLevel, pszBuffer + nCurPos, nMsgLen * len(TCHAR), False)
            nCurPos += nMsgLen + 1

    def FlushTraceBuffer(nLevel) -> None:
        CheckTraceLevelCorrectness(nLevel)
        if not *m_ppszBuffer:
            return

        boost: "CBooster" = None
        m_iLevel = nLevel
        nCurPosSrc = *m_pnBufferCurPos,
        nBufferEnd = *m_pnBufferEnd
        pszBuffer = _alloca(nBufferEnd * len(TCHAR))
        CopyMemory (pszBuffer, *m_ppszBuffer, nBufferEnd * len(TCHAR))
        *m_pnBufferCurPos = 0
        *m_pnBufferEnd = *m_pnBufferDeadLine
        ZeroMemory(*m_ppszBuffer, *m_pnBufferSize)

        nCurPos = nCurPosSrc
        dwOpts = GetParams(nLevel)

        if nCurPos < nBufferEnd and pszBuffer[nCurPos] or nCurPos < nBufferEnd - 1 and pszBuffer[nCurPos + 1]:
            while pszBuffer[nCurPos += 1]:  # skips partially overwritten message
                FlushTraceBuffer (nLevel, pszBuffer, nCurPos, nBufferEnd, dwOpts)
        FlushTraceBuffer (nLevel, pszBuffer, 0, nCurPosSrc, dwOpts)

    def RemoveLastTrace(nLevel=0) -> None:
        hFile: "HANDLE" = None
        pFilePosList: "FILE_POS_LIST" = None
        dwOpts = GetParams(nLevel, hFile, pFilePosList)

        boost: "CBooster" = None
        if hFile and pFilePosList.size():
            SetFilePointer (hFile, pFilePosList.back(), None, FILE_BEGIN)
            pFilePosList.pop_back()
            SetEndOfFile (hFile)

    def Dump(pvData, dwDataSize, dwParams=0, pcszFmt=None, *args) -> None:
        if IsTraceLevelDisabled(0):
            return
        pszMsg = [None] * max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)  # was TCHAR[max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)]
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalDump (0, pszMsg, pvData, dwDataSize, dwParams, pcszFmt, argptr)
        va_end (argptr)
    def Dump(nLevel, pvData, dwDataSize, dwParams=0, pcszFmt=None, *args) -> None:
        CheckTraceLevelCorrectness(nLevel)
        if IsTraceLevelDisabled(nLevel):
            return
        pszMsg = [None] * max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)  # was TCHAR[max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)]
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalDump (nLevel, pszMsg, pvData, dwDataSize, dwParams, pcszFmt, argptr)
        va_end (argptr)

    def DumpTable(pvData, dwDataSize, nCols, dwParams=0, pcszFmt=None, *args) -> None:
        if IsTraceLevelDisabled(0):
            return
        pszMsg = [None] * max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)  # was TCHAR[max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)]
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalDumpTable (0, pszMsg, pvData, dwDataSize, nCols, dwParams, pcszFmt, argptr)
        va_end (argptr)
    def DumpTable(nLevel, pvData, dwDataSize, nCols, dwParams=0, pcszFmt=None, *args) -> None:
        CheckTraceLevelCorrectness(nLevel)
        if IsTraceLevelDisabled(nLevel):
            return
        pszMsg = [None] * max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)  # was TCHAR[max(MAX_TRACE_MSG_LEN, MAX_DUMPED_DATA_LEN)]
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalDumpTable (nLevel, pszMsg, pvData, dwDataSize, nCols, dwParams, pcszFmt, argptr)
        va_end (argptr)

    def Trace(pcszFmt, *args) -> None:
        if IsTraceLevelDisabled(0):
            return
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalTrace (0, m_dwTraceFlags, pcszFmt, argptr)
        va_end (argptr)

    def Trace(nLevel, pcszFmt, *args) -> None:
        if IsTraceLevelDisabled(nLevel):
            return
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalTrace (nLevel, m_dwTraceFlags, pcszFmt, argptr)
        va_end (argptr)

    def TraceStr(pcszMsg) -> None:
        if IsTraceLevelDisabled(0):
            return
        InternalTraceStr (0, pcszMsg, 0)

    def TraceStr(nLevel, pcszMsg) -> None:
        if IsTraceLevelDisabled(nLevel):
            return
        InternalTraceStr (nLevel, pcszMsg, 0)

    def TraceStrPrefix(pcszMsg) -> None:
        if IsTraceLevelDisabled(0):
            return
        InternalTraceStr (0, pcszMsg, Prefix)

    def TraceStrPrefix(nLevel, pcszMsg) -> None:
        if IsTraceLevelDisabled(nLevel):
            return
        InternalTraceStr (nLevel, pcszMsg, Prefix)

    def TraceStack(pcszFmt=None, *args) -> None:
        if IsTraceLevelDisabled(0):
            return
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalTraceStack (0, m_dwTraceFlags, pcszFmt, argptr)
        va_end (argptr)

    def TraceStack(nLevel, pcszFmt=None, *args) -> None:
        if IsTraceLevelDisabled(nLevel):
            return
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalTraceStack (nLevel, m_dwTraceFlags, pcszFmt, argptr)
        va_end (argptr)

    def TrAssert(bExpr, pcszFmt, *args) -> None:
        if bExpr:
            return
        pszMsg = [None] * MAX_TRACE_MSG_LEN  # was TCHAR[MAX_TRACE_MSG_LEN]
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalTrace (0, pszMsg, m_dwTraceFlags, pcszFmt, argptr)
        va_end (argptr)
        # #if defined(_DEBUG)
        pszMsgA = [None] * MAX_TRACE_MSG_LEN  # was CHAR[MAX_TRACE_MSG_LEN]
        pszFileA = [None] * MAX_PATH * 2  # was CHAR[MAX_PATH * 2]
        if len(TCHAR) == len(WCHAR):
            WideCharToMultiByte (CP_ACP, 0, pszMsg, -1, pszMsgA, MAX_TRACE_MSG_LEN, None, None)
            WideCharToMultiByte (CP_ACP, 0, m_pszFile, -1, pszFileA, MAX_PATH * 2, None, None)
        else:
            lstrcpyA (pszMsgA, pszMsg)
            lstrcpyA (pszFileA, m_pszFile)
        if _CrtDbgReport(_CRT_ASSERT, pszFileA, m_dwLine, None, pszMsgA) == 1:
            _CrtDbgBreak()
        # #endif

    def SetTestsSeparator(pcszTestsSeparatorFmt) -> None:
        if m_pszTestsSeparatorFmt:
            del m_pszTestsSeparatorFmt
        if pcszTestsSeparatorFmt:
            m_pszTestsSeparatorFmt = TCHAR[lstrlen(pcszTestsSeparatorFmt) + 1]
            lstrcpy (m_pszTestsSeparatorFmt, pcszTestsSeparatorFmt)
        else:
            m_pszTestsSeparatorFmt = None

    def ResetTestNumber() -> None:
        *m_pnTestNumber = 0

    def TraceExpected(pcszFmt, *args) -> None:
        if m_pszTestsSeparatorFmt:
            m_dwTraceFlags = PfLf
            Trace (m_pszTestsSeparatorFmt, ++(*m_pnTestNumber))
        m_dwTraceFlags = Pf
        Trace (_T("Expected: "))
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalTrace (0, GetExpectedBuf(), Lf, pcszFmt, argptr)
        va_end (argptr)

    def TraceResulted(pcszFmt, *args) -> None:
        bAssert = not (m_dwTraceFlags & DontAssert)
        m_dwTraceFlags = Pf
        Trace (_T("Resulted: "))
        argptr: "va_list" = None
        va_start (argptr, pcszFmt)
        InternalTrace (0, GetResultedBuf(), Lf, pcszFmt, argptr)
        va_end (argptr)
        if bAssert and lstrcmp(GetExpectedBuf(), GetResultedBuf()) != 0:
            GetExpectedBuf()[lstrlen(GetExpectedBuf()) - 2] = 0  # suppress trailing \r\n
            m_dwTraceFlags = Lf
            TrAssert (False, _T("Expectation \"%s\" failed"), GetExpectedBuf())


# end namespace __dbg_util

__dbg_util__dbgTracer: "__dbg_util.dbgTracer" = None

inline
def DbgUtilUnhandledExceptionFilter(self, pExceptionInfo) -> "LONG WINAPI":
    return __dbg_util__dbgTracer.TraceCrashReport(pExceptionInfo)

@dataclass  # was a struct
class dbgTracer__FileInitializer:
    def __init__(self, nLevel, pcszFile, dwOpts):
        __dbg_util__dbgTracer.SetRptFile (nLevel, pcszFile, dwOpts)

@dataclass  # was a struct
class dbgTracer__OptInitializer:
    def __init__(self, nLevel, dwOpts):
        __dbg_util__dbgTracer.SetRptOpts (nLevel, dwOpts)

@dataclass  # was a struct
class dbgTracer__StackTraceOptInitializer:
    def __init__(self, dwOpts):
        __dbg_util__dbgTracer.SetStackTraceOpts (dwOpts)

@dataclass  # was a struct
class dbgTracer__CompCfgInfoInitializer:
    def __init__(self, fnComputerCfgInfo):
        __dbg_util__dbgTracer.SetComputerCfgInfo (fnComputerCfgInfo)

@dataclass  # was a struct
class dbgTracer__CrashRptCallbackInitializer:
    def __init__(self, fnCrashRptCallback):
        __dbg_util__dbgTracer.SetCrashRptCallback (fnCrashRptCallback)

SET_TRACE_FILE = lambda nLevel, pcszFile, dwOpts: static dbgTracer__FileInitializer __dbg_util__fi__##nLevel(nLevel, pcszFile, dwOpts)
SET_TRACE_OPTS = lambda nLevel, dwOpts: static dbgTracer__OptInitializer __dbg_util__oi__##nLevel(nLevel, dwOpts)
SET_STACK_TRACE_OPTS = lambda dwOpts: static dbgTracer__StackTraceOptInitializer __dbg_util__sti__(dwOpts)
SET_COMPUTER_CFG_INFO = lambda fnComputerCfgInfo: static dbgTracer__CompCfgInfoInitializer __dbg_util__ccii__(fnComputerCfgInfo)
SET_CRASH_RPT_CALLBACK = lambda fnCrashRptCallback: static dbgTracer__CrashRptCallbackInitializer __dbg_util__crci__(fnCrashRptCallback)

TRACE_DEADLOCK = lambda bKillProcess: None
__dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, 0).TraceCrashReport(None, bKillProcess)

# #else  // if  !defined(_DEBUG)  &&  !defined(RELEASE_TRACE)  &&  defined(TRACE_NO_CRASH_REPORT)

SET_TRACE_FILE = lambda nLevel, pcszFile, dwOpts: None
SET_TRACE_OPTS = lambda nLevel, dwOpts: None
SET_STACK_TRACE_OPTS = lambda dwOpts: None
SET_COMPUTER_CFG_INFO = lambda fnComputerCfgInfo: None
SET_CRASH_RPT_CALLBACK = lambda fnCrashRptCallback: None
TRACE_DEADLOCK = lambda bKillProcess: None

# #endif  // !defined(_DEBUG)  &&  !defined(RELEASE_TRACE)  &&  defined(TRACE_NO_CRASH_REPORT)



# #if defined(_DEBUG)  ||  defined(RELEASE_TRACE)


@dataclass  # was a struct
class dbgTracer__TraceLevelInitializer:
    def __init__(self, nLevel, bMax):
        if bMax:
            __dbg_util__dbgTracer.SetMaxTraceLevel (nLevel)
        else:
            __dbg_util__dbgTracer.SetActiveTraceLevel (nLevel)
    def __init__(self, nCount, pLevels):
        __dbg_util__dbgTracer.SetActiveTraceLevels (nCount, pLevels)

@dataclass  # was a struct
class dbgTracer__TraceBufferInitializer:
    def __init__(self, pszBuffer, nBufferSize):
        __dbg_util__dbgTracer.SetTraceBuffer (pszBuffer, nBufferSize)


SET_TRACE_BUFFER = lambda dwLen: None
__gs__dbg_util__trace_buffer = [ 0 ]; \
def __dbg_util__bi__(__gs__dbg_util__trace_buffer, MAX_TRACE_MSG_LEN) -> "dbgTracer__TraceBufferInitializer":

    SET_MAX_TRACE_LEVEL = lambda nLevel: static dbgTracer__TraceLevelInitializer __dbg_util__li__(nLevel, True)
    SET_ACTIVE_TRACE_LEVEL = lambda nLevel: static dbgTracer__TraceLevelInitializer __dbg_util__li__(nLevel, False)
    SET_ACTIVE_TRACE_LEVELS = lambda nCount, pLevels: static dbgTracer__TraceLevelInitializer __dbg_util__li__(nCount, pLevels)

    FileLineInfo = _T(__FILE__), __LINE__

    TRACE = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.PfLf).Trace
    ELSE_TRACE = else __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.PfLf).Trace
    TRACENP = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.Lf).Trace
    TRACENL = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.Pf).Trace
    TRACENLP = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, 0).Trace
    TRACENPL = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, 0).Trace
    TRACERB = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.PfLfRb).Trace
    REMOVE_LAST_TRACE = __dbg_util__dbgTracer.RemoveLastTrace
    TRACESTR = __dbg_util__dbgTracer.TraceStr
    TRACESTRP = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.Pf).TraceStrPrefix
    DUMP = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.Pf).Dump
    DUMPNP = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, 0).Dump
    DUMPTBL = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.Pf).DumpTable

    TRACE_ARGS = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.PfLf | TraceFnArgsStripped).Trace
    TRACE_ARGS_FULL = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.PfLf | TraceFnArgs).Trace

    TRACE_STACK = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.PfLf).TraceStack
    TRACE_STACKNP = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.Lf).TraceStack

    FLUSH_TRACE_BUFFER = lambda nLevel: __dbg_util__dbgTracer.FlushTraceBuffer(nLevel);

    # Simple testing routines support
    SET_TESTS_SEPARATOR = lambda strFmt: __dbg_util__dbgTracer.SetTestsSeparator(strFmt)
    RESET_TEST_NUM = lambda : __dbg_util__dbgTracer.ResetTestNumber()
    EXPECTED = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, 0).TraceExpected
    RESULTED = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, 0).TraceResulted
    RESULTEDNA = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.DontAssert).TraceResulted


    # #else  //if !defined(_DEBUG)  &&  !defined(RELEASE_TRACE)

    def __dbg_util__release_Trace(arg0=0, *args) -> None:
        pass
    def __dbg_util__release_Trace(int, arg1=0, *args) -> None:
        pass
    def __dbg_util__release_RemoveLastTrace(int=0) -> None:
        pass
    def __dbg_util__release_Dump(arg0, arg1, arg2=0, arg3=None, *args) -> None:
        pass
    def __dbg_util__release_Dump(int, arg1, arg2, arg3=0, arg4=None, *args) -> None:
        pass
    def __dbg_util__release_DumpTable(arg0, arg1, arg2, arg3=0, arg4=None, *args) -> None:
        pass
    def __dbg_util__release_DumpTable(int, arg1, arg2, arg3, arg4=0, arg5=None, *args) -> None:
        pass

    SET_TRACE_BUFFER = lambda dwSize: None
    FLUSH_TRACE_BUFFER = lambda nLevel: None
    SET_MAX_TRACE_LEVEL = lambda nLevel: None
    SET_ACTIVE_TRACE_LEVEL = lambda nLevel: None
    SET_ACTIVE_TRACE_LEVELS = lambda nCount, pLevels: None
    TRACE = 1 ? (void)0 : __dbg_util__release_Trace
    ELSE_TRACE = 1 ? (void)0 : __dbg_util__release_Trace
    TRACENP = 1 ? (void)0 : __dbg_util__release_Trace
    TRACENL = 1 ? (void)0 : __dbg_util__release_Trace
    TRACERB = 1 ? (void)0 : __dbg_util__release_Trace
    TRACENLP = 1 ? (void)0 : __dbg_util__release_Trace
    TRACENPL = 1 ? (void)0 : __dbg_util__release_Trace
    REMOVE_LAST_TRACE = 1 ? (void)0 : __dbg_util__release_RemoveLastTrace
    TRACESTR = 1 ? (void)0 : __dbg_util__release_Trace
    TRACESTRP = 1 ? (void)0 : __dbg_util__release_Trace
    DUMP = 1 ? (void)0 : __dbg_util__release_Dump
    DUMPNP = 1 ? (void)0 : __dbg_util__release_Dump
    DUMPTBL = 1 ? (void)0 : __dbg_util__release_DumpTable

    TRACE_ARGS = 1 ? (void)0 : __dbg_util__release_Trace
    TRACE_ARGS_STRIPPED = 1 ? (void)0 : __dbg_util__release_Trace

    TRACE_STACK = 1 ? (void)0 : __dbg_util__release_Trace
    TRACE_STACKNP = 1 ? (void)0 : __dbg_util__release_Trace

    # Simple testing routines support
    SET_TESTS_SEPARATOR = lambda strFmt: None
    RESET_TEST_NUM = lambda : None
    EXPECTED = 1 ? (void)0 : __dbg_util__release_Trace
    RESULTED = 1 ? (void)0 : __dbg_util__release_Trace
    RESULTEDNA = 1 ? (void)0 : __dbg_util__release_Trace

    # #endif  // !defined(_DEBUG)  &&  !defined(RELEASE_TRACE)


    # #if defined(_DEBUG)
    TRASSERT = __dbg_util__dbgTracer.SetTraceInfo(FileLineInfo, __dbg_util.Lf).TrAssert
    VERIFY = lambda expr: _ASSERTE(expr)
    # #else
    def __dbg_util__release_TrAssert(arg0, arg1, *args) -> None:
        pass
    TRASSERT = 1 ? (void)0 : __dbg_util__release_TrAssert
    VERIFY = lambda expr: ((expr))
    # #endif  // !_DEBUG

    ASSERT = _ASSERTE
    ASSERTEX = TRASSERT
    RESULTED_ = RESULTEDNA

    # #pragma warning (default: 4005 4530)
