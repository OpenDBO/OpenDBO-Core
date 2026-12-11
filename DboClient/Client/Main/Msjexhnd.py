# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/Msjexhnd.py

Python module, lovingly hand-ported from `DboClient/Client/Main/Msjexhnd.cpp` (505 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#==========================================
# Matt Pietrek
# Microsoft Systems Journal, May 1997
# FILE: MSJEXHND.CPP
#==========================================
from precomp_dboclient import *  # noqa: F403 (it is fine)
import imagehlp  # surely this is on PyPI
from msjexhnd import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)



#============================== Global Variables =============================

#
# Declare the static variables of the MSJExceptionHandler class
#
TCHAR MSJExceptionHandler.m_szLogFileName[NTL_MAX_DIR_PATH]
LPTOP_LEVEL_EXCEPTION_FILTER MSJExceptionHandler.m_previousFilter
FILE* MSJExceptionHandler.m_pReportFile
MSJExceptionHandler.APPLICATION_FILTER MSJExceptionHandler.m_pApplicationFilter = None

MSJExceptionHandler.SYMINITIALIZEPROC MSJExceptionHandler._SymInitialize = 0
MSJExceptionHandler.SYMCLEANUPPROC MSJExceptionHandler._SymCleanup = 0
MSJExceptionHandler.STACKWALKPROC MSJExceptionHandler._StackWalk = 0

MSJExceptionHandler.SYMFUNCTIONTABLEACCESSPROC
MSJExceptionHandler._SymFunctionTableAccess = 0

MSJExceptionHandler.SYMGETMODULEBASEPROC
MSJExceptionHandler._SymGetModuleBase = 0

MSJExceptionHandler.SYMGETSYMFROMADDRPROC
MSJExceptionHandler._SymGetSymFromAddr = 0

g_MSJExceptionHandler: "MSJExceptionHandler" = None  # Declare global instance of class

#============================== Class Methods =============================

#=============
# Constructor
#=============
def __init__(self):
    # Install the unhandled exception filter function
    m_previousFilter = SetUnhandledExceptionFilter(MSJUnhandledExceptionFilter)

    # Figure out what the report file will be named, and store it away
    GetModuleFileName( 0, m_szLogFileName, NTL_MAX_DIR_PATH )

    # Look for the '.' before the "EXE" extension.  Replace the extension
    # with "RPT"
    pszDot = _tcsrchr( m_szLogFileName, _T('.') )
    if pszDot:
        pszDot += 1  # Advance past the '.'
        if _tcslen(pszDot) >= 3:
            _tcscpy( pszDot, _T("RPT") )  # "RPT" -> "Report"

#============
# Destructor
#============
def __del__(self):
    SetUnhandledExceptionFilter( m_previousFilter )

#=====================================
# Lets user Add Filter of Application
#=====================================
def SetApplicationFilter(self, pApplicationFilter) -> None:
    m_pApplicationFilter = pApplicationFilter

#==============================================================
# Lets user change the name of the report file to be generated
#==============================================================
def SetLogFileName(self, pszLogFileName) -> None:
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    _tcscpy_s( m_szLogFileName, NTL_MAX_DIR_PATH, pszLogFileName )
    # #else
    _tcscpy( m_szLogFileName, pszLogFileName )
    # #endif

#===========================================================
# Entry point where control comes on an unhandled exception
#===========================================================
def MSJUnhandledExceptionFilter(self, pExceptionInfo) -> "LONG WINAPI":
    bResult = False

    # This is the active filter on the x64 client: write the lines still queued by the dbolog thread first.
    NtlLogFileFlush(2000)

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    if fopen_s(m_pReportFile, m_szLogFileName, "w+") == 0:
        bResult = True
    # #else
    m_pReportFile = fopen( m_szLogFileName, "w+")
    if m_pReportFile != None:
        bResult = True
    # #endif

    if m_pApplicationFilter:
        m_pApplicationFilter( pExceptionInfo )

    if bResult:
        fseek( m_pReportFile, 0, SEEK_END )

        GenerateExceptionReport( pExceptionInfo )

        fclose( m_pReportFile )
        m_pReportFile = 0

    if m_previousFilter:
        return m_previousFilter( pExceptionInfo )
    else:
        return EXCEPTION_CONTINUE_SEARCH

#===========================================================================
# Open the report file, and write the desired information to it.  Called by
# MSJUnhandledExceptionFilter
#===========================================================================
def GenerateExceptionReport(self, pExceptionInfo) -> None:
    # Start out with a banner
    _tprintf( _T("//=====================================================\n") )

    pExceptionRecord = pExceptionInfo.ExceptionRecord

    # First print information about the type of fault
    _tprintf( _T("Exception code: %08X %s\n"), pExceptionRecord.ExceptionCode, GetExceptionString(pExceptionRecord.ExceptionCode) )

    # Now print information about where the fault occured
    szFaultingModule = [None] * NTL_MAX_DIR_PATH  # was TCHAR[NTL_MAX_DIR_PATH]
    DWORD section, offset
    GetLogicalAddress( pExceptionRecord.ExceptionAddress, szFaultingModule, len( szFaultingModule ), section, offset )

    _tprintf( _T("Fault address:  %08X %02X:%08X %s\n"), pExceptionRecord.ExceptionAddress, section, offset, szFaultingModule )

    pCtx = pExceptionInfo.ContextRecord

    # Show the registers
    # #ifdef _M_IX86  // Intel Only!
    _tprintf( _T("\nRegisters:\n") )

    _tprintf(_T("EAX:%08X\nEBX:%08X\nECX:%08X\nEDX:%08X\nESI:%08X\nEDI:%08X\n"), pCtx.Eax, pCtx.Ebx, pCtx.Ecx, pCtx.Edx, pCtx.Esi, pCtx.Edi )

    _tprintf( _T("CS:EIP:%04X:%08X\n"), pCtx.SegCs, pCtx.Eip )
    _tprintf( _T("SS:ESP:%04X:%08X  EBP:%08X\n"), pCtx.SegSs, pCtx.Esp, pCtx.Ebp )
    _tprintf( _T("DS:%04X  ES:%04X  FS:%04X  GS:%04X\n"), pCtx.SegDs, pCtx.SegEs, pCtx.SegFs, pCtx.SegGs )
    _tprintf( _T("Flags:%08X\n"), pCtx.EFlags )

    # #endif

    if not InitImagehlpFunctions():
        OutputDebugString(_T("IMAGEHLP.DLL or its exported procs not found"))

        # #ifdef _M_IX86  // Intel Only!
        # Walk the stack using x86 specific code
        IntelStackWalk( pCtx )
        # #endif

        return

    ImagehlpStackWalk( pCtx )

    _SymCleanup( GetCurrentProcess() )

    _tprintf( _T("\n") )

#======================================================================
# Given an exception code, returns a pointer to a static string with a
# description of the exception
#======================================================================
def GetExceptionString(self, dwCode) -> "LPTSTR":
    EXCEPTION = lambda  x : case EXCEPTION_##x: return _T(#x);

    match dwCode:
        def EXCEPTION(arg0):
            def EXCEPTION(arg0):
                def EXCEPTION(arg0):
                    def EXCEPTION(arg0):
                        def EXCEPTION(arg0):
                            def EXCEPTION(arg0):
                                def EXCEPTION(arg0):
                                    def EXCEPTION(arg0):
                                        def EXCEPTION(arg0):
                                            def EXCEPTION(arg0):
                                                def EXCEPTION(arg0):
                                                    def EXCEPTION(arg0):
                                                        def EXCEPTION(arg0):
                                                            def EXCEPTION(arg0):
                                                                def EXCEPTION(arg0):
                                                                    def EXCEPTION(arg0):
                                                                        def EXCEPTION(arg0):
                                                                            def EXCEPTION(arg0):
                                                                                def EXCEPTION(arg0):
                                                                                    def EXCEPTION(arg0):
                                                                                        def EXCEPTION(arg0):
                                                                                            def EXCEPTION(arg0):
                                                                                                pass  # TODO(snake): port the rest of this

                                                                                            # If not one of the "known" exceptions, try to get the string
                                                                                            # from NTDLL.DLL's message table.

                                                                                            szBuffer = [ 0 ]

    FormatMessage( FORMAT_MESSAGE_IGNORE_INSERTS | FORMAT_MESSAGE_FROM_HMODULE, GetModuleHandle( _T("NTDLL.DLL") ), dwCode, 0, szBuffer, len( szBuffer ), 0 )

    return szBuffer

#==============================================================================
# Given a linear address, locates the module, section, and offset containing
# that address.
#
# Note: the szModule paramater buffer is an output buffer of length specified
# by the len parameter (in characters!)
#==============================================================================
def GetLogicalAddress(self, addr, szModule, len, section, offset) -> "BOOL":
    mbi: "MEMORY_BASIC_INFORMATION" = None

    if not VirtualQuery( addr, mbi, len(mbi) ):
        return False

    hMod = mbi.AllocationBase

    if not GetModuleFileName( hMod, szModule, len ):
        return False

    # Point to the DOS header in memory
    pDosHdr = hMod

    # From the DOS header, find the NT (PE) header
    pNtHdr = (hMod + pDosHdr.e_lfanew)

    pSection = IMAGE_FIRST_SECTION( pNtHdr )

    rva = addr - hMod  # RVA is offset from module load address

    # Iterate through the section table, looking for the one that encompasses
    # the linear address.
    while True:  # was: for(unsigned i = 0; i < pNtHdr->FileHeader.NumberOfSections; i++, pSection++)  TODO(snake): figure out what this loop does
        sectionStart = pSection.VirtualAddress
        sectionEnd = sectionStart
        + max(pSection.SizeOfRawData, pSection.Misc.VirtualSize)

        # Is the address in this section???
        if (rva >= sectionStart) and (rva <= sectionEnd):
            # Yes, address is in the section.  Calculate section and offset,
            # and store in the "section" & "offset" params, which were
            # passed by reference.
            section = i+1
            offset = rva - sectionStart
            return True

    return False  # Should never get here!

#============================================================
# Walks the stack, and writes the results to the report file
#============================================================
def IntelStackWalk(self, pContext) -> None:
    _tprintf( _T("\nCall stack:\n") )

    _tprintf( _T("Address   Frame     Logical addr  Module\n") )

    # #ifdef _WIN64
    pc = pContext.Rip
    DWORD64 pFrame, pPrevFrame
    pFrame = pContext.Rbp
    # #else
    pc = pContext.Eip
    PDWORD pFrame, pPrevFrame
    pFrame = pContext.Ebp
    # #endif

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        szModule = _T("")
        section = 0, offset = 0

        GetLogicalAddress(pc, szModule,len(szModule),section,offset )

        _tprintf( _T("%08X  %08X  %04X:%08X %s\n"), pc, pFrame, section, offset, szModule )

        # #ifdef _WIN64
        pc = (pFrame)[1]
        pPrevFrame = pFrame
        pFrame = (pFrame)[0]
        # #else
        pc = pFrame[1]
        pPrevFrame = pFrame
        pFrame = pFrame[0]
        # #endif

        if pFrame & (len(DWORD_PTR)-1):
            break

        if pFrame <= pPrevFrame:
            break

        if IsBadWritePtr(pFrame, len(PVOID)*2):
            break

    if not (1): break  # end of do-while

#============================================================
# Walks the stack, and writes the results to the report file
#============================================================
def ImagehlpStackWalk(self, pContext) -> None:
    _tprintf( _T("\nCall stack:\n") )

    _tprintf( _T("Address   Frame\n") )

    # Could use SymSetOptions here to add the SYMOPT_DEFERRED_LOADS flag

    sf: "STACKFRAME" = None
    memset( sf, 0, len(sf) )

    # #if defined(_WIN64)
    sf.AddrPC.Offset = pContext.Rip
    sf.AddrPC.Mode = AddrModeFlat
    sf.AddrStack.Offset = pContext.Rsp
    sf.AddrStack.Mode = AddrModeFlat
    sf.AddrFrame.Offset = pContext.Rbp
    sf.AddrFrame.Mode = AddrModeFlat
    # #else
    sf.AddrPC.Offset = pContext.Eip
    sf.AddrPC.Mode = AddrModeFlat
    sf.AddrStack.Offset = pContext.Esp
    sf.AddrStack.Mode = AddrModeFlat
    sf.AddrFrame.Offset = pContext.Ebp
    sf.AddrFrame.Mode = AddrModeFlat
    # #endif

    while 1:

        if not _StackWalk( #if definedIMAGE_FILE_MACHINE_AMD64, #else IMAGE_FILE_MACHINE_I386, #endif GetCurrentProcess(), GetCurrentThread(), sf, pContext, 0, _SymFunctionTableAccess, _SymGetModuleBase, 0 ):
            break


        if 0 == sf.AddrFrame.Offset:  # Basic sanity check to make sure
            break  # the frame is OK.  Bail if not.

        _tprintf( _T("%08X  %08X  "), sf.AddrPC.Offset, sf.AddrFrame.Offset )

        # IMAGEHLP is wacky, and requires you to pass in a pointer to an
        # IMAGEHLP_SYMBOL structure.  The problem is that this structure is
        # variable length.  That is, you determine how big the structure is
        # at runtime.  This means that you can't use sizeof(struct).
        # So...make a buffer that's big enough, and make a pointer
        # to the buffer.  We also need to initialize not one, but TWO
        # members of the structure before it can be used.

        symbolBuffer = [None] * len(IMAGEHLP_SYMBOL) + 512  # was BYTE[ sizeof(IMAGEHLP_SYMBOL) + 512 ]
        pSymbol = symbolBuffer
        pSymbol.SizeOfStruct = len(symbolBuffer)
        pSymbol.MaxNameLength = 512

        # #if defined(_WIN64)
        symDisplacement = 0  # Displacement of the input address,
        # #else
        symDisplacement = 0  # Displacement of the input address,
        # #endif
        # relative to the start of the symbol

        if _SymGetSymFromAddr(GetCurrentProcess(), sf.AddrPC.Offset, symDisplacement, pSymbol):
            _tprintf( _T("%hs+%d\n"), pSymbol.Name, symDisplacement )

        else:  # No symbol found.  Print out the logical address instead.
            szModule = _T("")
            section = 0, offset = 0

            GetLogicalAddress( sf.AddrPC.Offset, szModule, len(szModule), section, offset )

            _tprintf( _T("%04X:%08X %s\n"), section, offset, szModule )


#============================================================================
# Helper function that writes to the report file, and allows the user to use
# printf style formating
#============================================================================
def _tprintf(self, format, *args) -> "int __cdecl":
    szBuff = [None] * 1024  # was TCHAR[1024]
    retValue: "int" = None
    argptr: "va_list" = None

    va_start( argptr, format )
    retValue = wvsprintf( szBuff, format, argptr )
    va_end( argptr )

    fwrite( szBuff, len(char), retValue * len(TCHAR), m_pReportFile)

    return retValue


#=========================================================================
# Load IMAGEHLP.DLL and get the address of functions in it that we'll use
#=========================================================================
def InitImagehlpFunctions(self) -> "BOOL":
    hModImagehlp = LoadLibrary( _T("IMAGEHLP.DLL") )
    if not hModImagehlp:
        return False

    _SymInitialize = GetProcAddress( hModImagehlp, "SymInitialize" )
    if not _SymInitialize:
        return False

    _SymCleanup = GetProcAddress( hModImagehlp, "SymCleanup" )
    if not _SymCleanup:
        return False

    _StackWalk = GetProcAddress( hModImagehlp, "StackWalk" )
    if not _StackWalk:
        return False

    _SymFunctionTableAccess = (SYMFUNCTIONTABLEACCESSPROC)
    GetProcAddress( hModImagehlp, "SymFunctionTableAccess" )

    if not _SymFunctionTableAccess:
        return False

    _SymGetModuleBase=GetProcAddress( hModImagehlp, "SymGetModuleBase")
    if not _SymGetModuleBase:
        return False

    _SymGetSymFromAddr=GetProcAddress( hModImagehlp, "SymGetSymFromAddr" )
    if not _SymGetSymFromAddr:
        return False

    if not _SymInitialize( GetCurrentProcess(), 0, True ):
        return False

    return True
