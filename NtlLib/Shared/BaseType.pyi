# -*- coding: utf-8 -*-
"""
NtlLib/Shared/BaseType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/BaseType.h` (577 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType.h
# Desc       : Base Type Header
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___BASE_TYPE_H___  (preprocessor? i barely know her)
___BASE_TYPE_H___ = True

from NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

BEGIN_NAMESPACE = lambda  NAME : namespace NAME {
END_NAMESPACE = lambda  NAME : } using namespace NAME;
##define END_NAMESPACE( NAME )					}

USE_NAMESPACE = lambda  NAME : using namespace NAME;
USE_NAMESPACE_ELEMENT = lambda  NAME, ELEMENT : using NAME.ELEMENT;
USE_STD_ELEMENT = lambda  ELEMENT : using std.ELEMENT;

down_cast = reinterpret_cast
up_cast = reinterpret_cast


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(bas):


    #-----------------------------------------------------------------------------
    # Type Forward Definition Table
    #-----------------------------------------------------------------------------

    Int8 = signed char
UInt8 = unsigned char
Int16 = signed short
UInt16 = unsigned short
# #if defined(_WIN32)
Int32 = signed long
UInt32 = unsigned long
# #else	// long is 64-bit on Linux: keep these 32-bit like on Windows
Int32 = signed int
UInt32 = unsigned int
# #endif

Float32 = float
Float64 = double

# I don't use Boolean2 instead of bool, because it may be confused with BOOL.
# In bool case, ( A == !B ) == ( A != B ).
# But in BOOL case, ( A == !B ) ==/!= ( A != B ).
# So, if you have to use BOOL,
# express ( A != FALSE ) instead of ( A == TRUE ),
# and ( A == FALSE ) instead of ( A != TRUE ).


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from NtlSharedCommon import *  # noqa: F403 (it is fine)

import tchar  # surely this is on PyPI


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

# #ifndef ERROR_DATATYPE_MISMATCH
ERROR_DATATYPE_MISMATCH = ( 1629 )
# #endif //ERROR_DATATYPE_MISMATCH

# #ifndef ERROR_UNSUPPORTED_TYPE
ERROR_UNSUPPORTED_TYPE = ( 1630 )
# #endif //ERROR_UNSUPPORTED_TYPE


# #ifndef VK_ENTER
VK_ENTER = VK_RETURN
# #endif //VK_ENTER

# #ifndef VK_ESC
VK_ESC = VK_ESCAPE
# #endif //VK_ESC

# #ifndef VK_PAGEUP
VK_PAGEUP = VK_PRIOR
# #endif //VK_PGUP

# #ifndef VK_PAGEDOWN
VK_PAGEDOWN = VK_NEXT
# #endif //VK_PAGEDOWN

# #ifndef VK_CONSOLE
VK_CONSOLE = VK_OEM_3
# #endif //VK_CONSOLE

# #ifndef VK_BACKSPACE
VK_BACKSPACE = VK_BACK
# #endif //VK_BACKSPACE


#-----------------------------------------------------------------------------
# Type Table
#-----------------------------------------------------------------------------

# #ifndef SIZES
@dataclass  # was a struct
class SIZES:
    self.sx: "short" = None
    self.sy: "short" = None
# #endif SIZES


# #ifndef SVersionInfo

INT_TYPE_16 = ( 16 )
INT_TYPE_32 = ( 32 )
INT_TYPE_64 = ( 64 )

BLD_TYPE_DEBUG = ( 1 )
BLD_TYPE_RELEASE = ( 2 )
BLD_TYPE_TEST = ( 8 )

CHR_TYPE_ANSI = ( 1 ) // MBCS
CHR_TYPE_UTF_7 = ( 7 )
CHR_TYPE_UTF_8 = ( 8 )
CHR_TYPE_UCS_2 = ( 16 ) // UNICODE
CHR_TYPE_UCS_4 = ( 32 )

@dataclass  # was a struct
class SVersionInfo:
    self.MAJOR: "UInt8" = None
    self.MINOR: "UInt8" = None
    self.BUILD: "UInt16" = None
    self.LABEL: "char" = None
    self.INT_TYPE: "char" = None
    self.BLD_TYPE: "char" = None
    self.CHR_TYPE: "char" = None

    def __init__(self, nNewMajor, nNewMinor, nNewBuild, chNewLable):
        MAJOR = nNewMajor
        MINOR = nNewMinor
        BUILD = nNewBuild
        LABEL = chNewLable

        INT_TYPE = len( int ) << 3

        # #ifdef _DEBUG
        BLD_TYPE = BLD_TYPE_DEBUG
        # #else //_DEBUG
        BLD_TYPE = BLD_TYPE_RELEASE
        # #endif //_DEBUG

        # #ifdef _UNICODE
        CHR_TYPE = CHR_TYPE_UCS_2
        # #else //_UNICODE
        CHR_TYPE = CHR_TYPE_ANSI
        # #endif //_UNICODE
# #endif //SVersionInfo


#-----------------------------------------------------------------------------
# Macro, Inline & Template Function Table
#-----------------------------------------------------------------------------

# #ifndef LoHalf
def LoHalf(wWord) -> "BYTE":
    return ( wWord & 0x0F )
# #endif //LoHalf


# #ifndef HiHalf
def HiHalf(wWord) -> "BYTE":
    return ( wWord >> 4 )
# #endif //HiHalf


# #ifndef LoByte
def LoByte(wWord) -> "BYTE":
    return BYTE( wWord & 0x00FF )
# #endif //LoByte


# #ifndef HiByte
def HiByte(wWord) -> "BYTE":
    return BYTE( wWord >> 8 )
# #endif //HiByte


# #ifndef LoWord
def LoWord(dwDblWord) -> "WORD":
    return WORD( dwDblWord & 0x0000FFFF )
# #endif //LoWord


# #ifndef HiWord
def HiWord(dwDblWord) -> "WORD":
    return WORD( dwDblWord >> 16 )
# #endif //HiWord


# #ifndef MakeBool
def MakeBool(tVal) -> "bool":
    return ( tVal == 0 ) ? False : True
# #endif //MakeBool


# #ifndef MakeByte
def MakeByte(btLowHalf, btHighHalf) -> "BYTE":
    return ( ( btHighHalf << 4 ) | ( btLowHalf & 0x0F ) )
# #endif //MakeByte


# #ifndef MakeWord
def MakeWord(btLowByte, btHighByte) -> "WORD":
    wWord = btHighByte

    return ( ( wWord << 8 ) | btLowByte )
# #endif //MakeWord


# #ifndef MakeDword
def MakeDword(wLowWord, wHighWord) -> "DWORD":
    dwDlbWord = wHighWord

    return ( ( dwDlbWord << 16 ) | wLowWord )

def MakeDword(wLowLowByte, wLowHighByte, wHighLowByte, wHighHighByte) -> "DWORD":
    return MakeDword( MakeWord( wLowLowByte, wLowHighByte ), MakeWord( wHighLowByte, wHighHighByte ) )
# #endif// MakeDword


# #ifndef ForceByte
# template <class TCLASS>  (duck typing has entered the chat)
def ForceByte(tVal) -> "BYTE":
    if tVal < 0:
        return 0
    elif tVal > 255:
        return 255
    else:
        return BYTE(tVal)
# #endif //ForceByte


# #ifndef AfxMessageBox
def AfxMessageBox(pchMessage, pchTitle=_T( "AfxMessage\0" ), nFlag=MB_OK) -> "int":
    return MessageBox( None, pchMessage, pchTitle, nFlag )

def AfxMessageBoxA(pchMessage, pchTitle="AfxMessage\0", nFlag=MB_OK) -> "int":
    return MessageBoxA( None, pchMessage, pchTitle, nFlag )

def AfxMessageBoxW(pchMessage, pchTitle=NTL_W("AfxMessage\0"), nFlag=MB_OK) -> "int":
    return MessageBoxW( None, pchMessage, pchTitle, nFlag )
# #endif AfxMessageBox


# #ifndef IsEqualString
def IsEqualString(pchString1, pchString2) -> "BOOL":
    return not ( _tcscmp( pchString1, pchString2 ) )
# #endif IsEqualString


# #ifndef Swap
def Swap(rtVal1, rtVal2) -> None:
    tTemp = rtVal1
    rtVal1 = rtVal2
    rtVal2 = tTemp
# #endif //Swap


# #ifndef Min
def Min(tVal1, tVal2) -> "TCLASS":
    return (( tVal1 < tVal2 ) ? tVal1 : tVal2 )

def Min(tVal1, tVal2, tVal3) -> "TCLASS":
    return (( tVal1 < tVal2 ) ? (( tVal1 < tVal3 ) ? tVal1 : tVal3 ) : (( tVal2 < tVal3 ) ? tVal2 : tVal3 ))
# #endif //Min


# #ifndef Max
def Max(tVal1, tVal2) -> "TCLASS":
    return ( ( tVal1 > tVal2 ) ? tVal1 : tVal2 )

def Max(tVal1, tVal2, tVal3) -> "TCLASS":
    return (( tVal1 > tVal2 ) ? (( tVal1 > tVal3 ) ? tVal1 : tVal3 ) : (( tVal2 > tVal3 ) ? tVal2 : tVal3 ))
# #endif //Max


# #ifndef Med
def Med(tVal1, tVal2, tVal3) -> "TCLASS":
    return ( ( tVal2 > tVal3 ) ? (( tVal2 > tVal1 ) ? (( tVal3 > tVal1 ) ? tVal3 : tVal1 ) : tVal2 ) : (( tVal1 > tVal2 ) ? (( tVal3 > tVal1 ) ? tVal1 : tVal3 ) : tVal2 ) )
# #endif //Med


# #ifndef GetElapsedTickCount
def GetElapsedTickCount() -> "DWORD":
    dwUpdatedCount = GetTickCount()
    dwCurrentCount = GetTickCount()
    dwElapsedTickCount = dwCurrentCount - dwUpdatedCount
    dwUpdatedCount = dwCurrentCount

    return dwElapsedTickCount
# #endif //GetElapsedTickCount


FILE_SHARE_DEFAULT = ( 0 )
CREATE_DEFAULT = ( 0 )
FILE_ATTRIBUTE_DEFAULT = ( 0 )

def CreateFileSafeW(pchFileName, dwDesiredAccess, dwShareMode=FILE_SHARE_DEFAULT, pSecurityAttributes=None, dwCreationDisposition=CREATE_DEFAULT, dwFlagsAndAttributes=FILE_ATTRIBUTE_DEFAULT, hTemplateFile=None) -> "HANDLE":
    if dwShareMode == FILE_SHARE_DEFAULT:
        if dwDesiredAccess & GENERIC_WRITE:
            dwShareMode = FILE_SHARE_WRITE

        if dwDesiredAccess & GENERIC_READ:
            dwShareMode |= FILE_SHARE_READ

    if dwCreationDisposition == CREATE_DEFAULT:
        if dwDesiredAccess & GENERIC_WRITE:
            dwCreationDisposition = CREATE_ALWAYS
        else:
            dwCreationDisposition = OPEN_EXISTING

    if dwFlagsAndAttributes == FILE_ATTRIBUTE_DEFAULT:
        dwFlagsAndAttributes = FILE_ATTRIBUTE_NORMAL

    sOSVersionInfo: "OSVERSIONINFO" = None

    sOSVersionInfo.dwOSVersionInfoSize = len( OSVERSIONINFO )
    GetVersionEx( sOSVersionInfo )

    match sOSVersionInfo.dwPlatformId:
        case VER_PLATFORM_WIN32s:
            case VER_PLATFORM_WIN32_WINDOWS:
                nLength = int(wcslen( pchFileName ))
                pchFileNameAnsi = char[(nLength << 1) + 1]

                if WideCharToMultiByte( CP_ACP, WC_SEPCHARS, pchFileName, -1, pchFileNameAnsi, nLength + 1, None, None ) == 0:
                    del pchFileNameAnsi

                    return INVALID_HANDLE_VALUE

                hFile = CreateFileA( pchFileNameAnsi, dwDesiredAccess, dwShareMode, pSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile )

                del pchFileNameAnsi

                return hFile

        case VER_PLATFORM_WIN32_NT:
            return CreateFileW( pchFileName, dwDesiredAccess, dwShareMode, pSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile )

        case _:
            SetLastError( ERROR_OLD_WIN_VERSION )

            return INVALID_HANDLE_VALUE


def CreateFileSafeA(pchFileName, dwDesiredAccess, dwShareMode=FILE_SHARE_DEFAULT, pSecurityAttributes=None, dwCreationDisposition=CREATE_DEFAULT, dwFlagsAndAttributes=FILE_ATTRIBUTE_DEFAULT, hTemplateFile=None) -> "HANDLE":
    if dwShareMode == FILE_SHARE_DEFAULT:
        if dwDesiredAccess & GENERIC_WRITE:
            dwShareMode = FILE_SHARE_WRITE

        if dwDesiredAccess & GENERIC_READ:
            dwShareMode |= FILE_SHARE_READ

    if dwCreationDisposition == CREATE_DEFAULT:
        if dwDesiredAccess & GENERIC_WRITE:
            dwCreationDisposition = CREATE_ALWAYS
        else:
            dwCreationDisposition = OPEN_EXISTING

    if dwFlagsAndAttributes == FILE_ATTRIBUTE_DEFAULT:
        dwFlagsAndAttributes = FILE_ATTRIBUTE_NORMAL

    hFile = CreateFileA( pchFileName, dwDesiredAccess, dwShareMode, pSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile )

    return hFile


# #ifndef CreateFileSafe
# #ifdef _UNICODE
def CreateFileSafe(lpcFileName, dwDesiredAccess, dwShareMode=FILE_SHARE_DEFAULT, lpSecurityAttributes=None, dwCreationDisposition=CREATE_DEFAULT, dwFlagsAndAttributes=FILE_ATTRIBUTE_DEFAULT, hTemplateFile=None) -> "HANDLE":
    return CreateFileSafeW( lpcFileName, dwDesiredAccess, dwShareMode, lpSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile )
# #else //_UNICODE
def CreateFileSafe(lpcFileName, dwDesiredAccess, dwShareMode=FILE_SHARE_DEFAULT, lpSecurityAttributes=None, dwCreationDisposition=CREATE_DEFAULT, dwFlagsAndAttributes=FILE_ATTRIBUTE_DEFAULT, hTemplateFile=None) -> "HANDLE":
    return CreateFileSafeA( lpcFileName, dwDesiredAccess, dwShareMode, lpSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile )
# #endif //_UNICODE
# #endif //CreateFileSafe


def Power10(nPower) -> "UInt32":
    nValue = 1

    while nPower != 0:
        nValue = (nValue << 3) + (nValue << 1)

        nPower -= 1

    return nValue

def END_NAMESPACE(bas):
    pass  # TODO(snake): port the rest of this

    # #endif //___BASE_TYPE_H___

    #*****************************************************************************
    #
    # End of File : BaseType.h
    #
    #*****************************************************************************
