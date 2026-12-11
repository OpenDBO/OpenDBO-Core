# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringW.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringW.h` (252 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringW.h
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___C_FIXED_STRING_W_H___  (preprocessor? i barely know her)
___C_FIXED_STRING_W_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

Get16BitsFromWchar = lambda  VAL : (*((VAL)))


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from FixedStringBase import *  # noqa: F403 (it is fine)
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Type Forward Definition Table
    #-----------------------------------------------------------------------------

    CFixedStringA = object  # forward declaration (python: "what is a forward declaration")


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Type Definition Table
    #-----------------------------------------------------------------------------


    #=============================================================================
    # Name       : CFixedStringW
    # Desc       :
    # Author     :
    #=============================================================================

    class CFixedStringW:
        # protected:  (we are all consenting adults here)

        self.m_pchBuffer: "WCHAR" = None
        self.m_nLength: "size_t" = None
        self.m_nKey: "UInt32" = None

        # #ifdef _DEBUG_STRING_
        self.m_bMonitor: "bool" = None
        # #endif //_DEBUG_STRING_

        # public:  (we are all consenting adults here)

        def __init__(self, L):
            pass
        def __init__(self, L):
            Assign( rcSourceString )
        def __init__(self, L):
            Assign( rcSourceString )
        def __init__(self, L):
            Assign( pchSourceString )
        def __init__(self, L):
            Assign( pchSourceString )
        #										CFixedStringW( wchar_t * pchFormat ... );

        def __del__(self):
            Assert( m_pchBuffer != None )
            Clear()

        # public:  (we are all consenting adults here)

        inline CFixedStringW & operator =( const CFixedStringW & rcSourceString )
        inline CFixedStringW & operator =( const CFixedStringA & rcSourceString )
        inline CFixedStringW & operator =( const WCHAR * pchSourceString )
        inline CFixedStringW & operator =( const char * pchSourceString )

        inline bool operator ==( const CFixedStringW & rcCompareString ) const
        inline bool operator ==( const CFixedStringA & rcCompareString ) const
        inline bool operator ==( const WCHAR * pchCompareString ) const

        inline bool operator !=( const CFixedStringW & rcCompareString ) const
        inline bool operator !=( const CFixedStringA & rcCompareString ) const
        inline bool operator !=( const WCHAR * pchCompareString ) const

        def LPCWSTR(self) -> "operator":
            return GetBuffer()
        def LPWSTR(self) -> "operator":
            return LPWSTR(GetBuffer())

        def __operator__5b_5d__(self, nIndex) -> "WCHAR":
            return GetAt( nIndex )

        # public:  (we are all consenting adults here)

        def GetBuffer(self) -> "LPCWSTR":
            return m_pchBuffer
        def GetLength(self) -> "size_t":
            return m_nLength
        def GetBufferSize(self) -> "size_t":
            return m_nLength * len( WCHAR )

        def Clear(self) -> None: ...

        def Assign(self, rcSourceString) -> None: ...
        def Assign(self, rcSourceString) -> None: ...
        def Assign(self, pchCompareString) -> None: ...
        def Assign(self, pchCompareString) -> None: ...

        def Append(self, rcSourceString) -> None: ...
        def Append(self, rcSourceString) -> None: ...
        def Append(self, pchCompareString) -> None: ...
        def Append(self, pchCompareString) -> None: ...

        def Clone(self) -> "CFixedStringW": ...

        def CreateSubString(self, nBegin, nEnd) -> "CFixedStringW": ...
        def CreateSubStringFrom(self, rcSourceString, nBegin, nEnd) -> None: ...

        def Format(self, pchFormat, *args) -> "size_t": ...
        def AppendFormat(self, pchFormat, *args) -> "size_t": ...

        def GetAt(self, nIndex) -> "WCHAR": ...
        def GetAtFast(self, nIndex) -> "WCHAR":
            return m_pchBuffer[nIndex]

        def GetFirst(self) -> "WCHAR":
            return GetAtFast( 0 )
        def GetLast(self) -> "WCHAR":
            return GetAtFast( Max( m_nLength, size_t( 1 ) ) - 1 )

        def SetAt(self, nIndex, chLetter) -> None: ...
        def SetAtFast(self, nIndex, chLetter) -> None:
            m_pchBuffer[nIndex] = chLetter

        def FindLetter(self, chLetterToFind) -> "size_t": ...
        def FindLetter(self, chLetterToFind, nPositionToBegin, nPositionToEnd) -> "size_t": ...

        def IsEqual(self, rcCompareString) -> "bool": ...
        def IsEqual(self, rcCompareString) -> "bool": ...
        def IsEqual(self, pchCompareString) -> "bool": ...

        def IsEqual(self, rcCompareString, nLength) -> "bool": ...
        def IsEqual(self, rcCompareString, nLength) -> "bool": ...
        def IsEqual(self, pchCompareString, nLength) -> "bool": ...

        def IsEquivalent(self, rcCompareString) -> "bool": ...
        def IsEquivalent(self, rcCompareString) -> "bool": ...
        def IsEquivalent(self, pchCompareString) -> "bool": ...

        def IsEquivalent(self, rcCompareString, nLength) -> "bool": ...
        def IsEquivalent(self, rcCompareString, nLength) -> "bool": ...
        def IsEquivalent(self, pchCompareString, nLength) -> "bool": ...

        def GetKey(self) -> "UInt32":
            return m_nKey

        def ConvertToLowercase(self) -> "size_t": ...
        def ConvertToUppercase(self) -> "size_t": ...

        def ConvertToInt32(self) -> "Int32": ...
        def ConvertToFloat32(self) -> "Float32": ...

        def IsValid(self) -> "bool": ...

        def GenerateKey(self, pchBuffer, nLength) -> "UInt32": ...

        # #ifdef _DEBUG_STRING_
        def SetMonitor(self, bMonitor) -> None:
            m_bMonitor = bMonitor
        def IsMonitored(self) -> "bool":
            return m_bMonitor
        # #endif //_DEBUG_STRING_

        def ReportState(self) -> "bool": ...

        # protected:  (we are all consenting adults here)

        def DestroyBuffer(self) -> None: ...
        def ResetBuffer(self) -> None: ...

        def CreateBuffer(self, pchBuffer, nLength) -> None: ...
        def CreateBuffer(self, pchBuffer, nLength) -> None: ...

        def ExpandBuffer(self, pchBuffer, nLength) -> None: ...
        def ExpandBuffer(self, pchBuffer, nLength) -> None: ...

        def ConvertBinToInt32(self, bPositive, nPosition) -> "Int32": ...
        def ConvertOctToInt32(self, bPositive, nPosition) -> "Int32": ...
        def ConvertHexToInt32(self, bPositive, nPosition) -> "Int32": ...

        def GenerateKey(self) -> None:
            m_nKey = GenerateKey( m_pchBuffer, m_nLength )

        # public:  (we are all consenting adults here)

        self.VERSION: "SVersionInfo" = None

        self.END_OF_STRING: "WCHAR" = None
        self.SEARCH_FAIL: "UInt32" = None

        self.NULLSTRING: "CFixedStringW" = None
        self.SEPARATORS: "CFixedStringW" = None

        self.CONVERSION_CODE_PAGE: "UINT" = None
        self.CONVERSION_FLAGS: "DWORD" = None

        self.m_nLastError: "UInt32" = None

        # public:  (we are all consenting adults here)

        def IsSeparator(self, chChar) -> "bool": ...

        def SetLastError(self, nErrorCode) -> None:
            m_nLastError = nErrorCode
        def GetLastError(self) -> "UInt32":
            return m_nLastError

#=============================================================================
# End of Class : CFixedStringW
#=============================================================================

def IsLetterUppercase(tLetter) -> "bool":
    return ( ( ( tLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_A ) and ( tLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_Z ) ) ? True : False )

def ConvertToUppercase(tLetter) -> "WCHAR":
    return ( ( ( tLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_A ) and ( tLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_Z ) ) ? tLetter : tLetter + ANSI_INDEX_OFFSET_UPPERCASE_TO_LOWERCASE )

def ConvertToLowercase(tLetter) -> "WCHAR":
    return ( ( ( tLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_A ) and ( tLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_Z ) ) ? tLetter - ANSI_INDEX_OFFSET_UPPERCASE_TO_LOWERCASE : tLetter )

def CreateFileSafe(rcFileName, dwDesiredAccess, dwShareMode=FILE_SHARE_DEFAULT, lpSecurityAttributes=None, dwCreationDisposition=CREATE_DEFAULT, dwFlagsAndAttributes=FILE_ATTRIBUTE_DEFAULT, hTemplateFile=None) -> "HANDLE":
    return CreateFileSafeW( rcFileName.GetBuffer(), dwDesiredAccess, dwShareMode, lpSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile )


def END_NAMESPACE(str):
    pass  # TODO(snake): port the rest of this

    # #endif //___C_FIXED_STRING_W_H___

    #*****************************************************************************
    #
    # End of File : CFixedStringW.h
    #
    #*****************************************************************************
