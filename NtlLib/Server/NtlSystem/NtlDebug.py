# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlDebug.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlDebug.cpp` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlDebug.cpp
#
#	Begin		:	2005-12-06
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	디버그 관련 유틸리티
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)


# #ifdef __NTL_DEBUG_PRINT__  (preprocessor? i barely know her)

import stdarg  # surely this is on PyPI
import string  # surely this is on PyPI
import tchar  # surely this is on PyPI


#-----------------------------------------------------------------------------------
# static variable
#-----------------------------------------------------------------------------------
PRINT_BUF_SIZE = 2048
s_dwCurFlag = 0xFFFFFFFF
s_curStream = stderr
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlSetPrintStream(fp) -> None:
    s_curStream = fp


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlSetPrintFlag(dwFlag) -> None:
    s_dwCurFlag = dwFlag

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlDebugPrint(dwFlag, lpszText, *args) -> None:
    if dwFlag & s_dwCurFlag:
        szLogBuffer = [ 0x00, ]
        nBuffSize = len( szLogBuffer )
        nWriteSize = 0

        systemTime: "SYSTEMTIME" = None
        GetLocalTime( systemTime )
        nWriteSize += _stprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, TEXT("[%d-%02d-%02d %d:%d:%d:%d] "), systemTime.wYear, systemTime.wMonth, systemTime.wDay, systemTime.wHour, systemTime.wMinute, systemTime.wSecond, systemTime.wMilliseconds )

        args: "va_list" = None
        va_start( args, lpszText )
        nWriteSize += _vstprintf_s( szLogBuffer + nWriteSize, nBuffSize - nWriteSize, lpszText, args )
        va_end( args )

        fprintf( stderr, "%s\n", szLogBuffer )
        fflush( stderr )

        if s_curStream and s_curStream != stderr:
            fprintf( s_curStream, "%s\n", szLogBuffer )
            fflush( s_curStream )


# #endif // __NTL_DEBUG_PRINT__
