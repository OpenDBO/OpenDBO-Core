# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringA.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringA.h` (251 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringA.h
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___C_FIXED_STRING_A_H___  (preprocessor? i barely know her)
___C_FIXED_STRING_A_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

Get16BitsFromChar = lambda  VAL : (*((VAL)))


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

    CFixedStringW = object  # forward declaration (python: "what is a forward declaration")


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Type Definition Table
    #-----------------------------------------------------------------------------


    #=============================================================================
    # Name       : CFixedStringA
    # Desc       :
    # Author     :
    #=============================================================================

    class CFixedStringA:
        # protected:  (we are all consenting adults here)

        self.m_pchBuffer: "char" = None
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
        #										CFixedStringA( char * pchFormat, ... );

        def __del__(self):
            DestroyBuffer()

        # public:  (we are all consenting adults here)

        inline CFixedStringA & operator =( const CFixedStringA & rcSourceString )
        inline CFixedStringA & operator =( const CFixedStringW & rcSourceString )
        inline CFixedStringA & operator =( const char * pchSourceString )
        inline CFixedStringA & operator =( const WCHAR * pchSourceString )

        inline bool operator ==( const CFixedStringA & rcCompareString ) const
        inline bool operator ==( const CFixedStringW & rcCompareString ) const
        inline bool operator ==( const char * pchCompareString ) const

        inline bool operator !=( const CFixedStringA & rcCompareString ) const
        inline bool operator !=( const CFixedStringW & rcCompareString ) const
        inline bool operator !=( const char * pchCompareString ) const

        def LPCSTR(self) -> "operator":
            return GetBuffer()
        def LPSTR(self) -> "operator":
            return LPSTR(GetBuffer())

        def __operator__5b_5d__(self, nIndex) -> "char":
            return GetAt( nIndex )

        # public:  (we are all consenting adults here)

        def GetBuffer(self) -> "LPCSTR":
            return m_pchBuffer
        def GetLength(self) -> "size_t":
            return m_nLength
        def GetBufferSize(self) -> "size_t":
            return GetLength() * len( char )

        def Clear(self) -> None: ...

        def Assign(self, rcSourceString) -> None: ...
        def Assign(self, rcSourceString) -> None: ...
        def Assign(self, pchCompareString) -> None: ...
        def Assign(self, pchCompareString) -> None: ...

        def Append(self, rcSourceString) -> None: ...
        def Append(self, rcSourceString) -> None: ...
        def Append(self, pchCompareString) -> None: ...
        def Append(self, pchCompareString) -> None: ...

        def Clone(self) -> "CFixedStringA": ...

        def CreateSubString(self, nBegin, nEnd) -> "CFixedStringA": ...
        def CreateSubStringFrom(self, rcSourceString, nBegin, nEnd) -> None: ...

        def Format(self, pchFormat, *args) -> "size_t": ...
        def AppendFormat(self, pchFormat, *args) -> "size_t": ...

        def GetAt(self, nIndex) -> "char": ...
        def GetAtFast(self, nIndex) -> "char":
            return m_pchBuffer[nIndex]

        def GetFirst(self) -> "char":
            return GetAtFast( 0 )
        def GetLast(self) -> "char":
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

        self.END_OF_STRING: "char" = None
        self.SEARCH_FAIL: "UInt32" = None

        self.NULLSTRING: "CFixedStringA" = None
        self.SEPARATORS: "CFixedStringA" = None

        self.CONVERSION_CODE_PAGE: "UINT" = None
        self.CONVERSION_FLAGS: "DWORD" = None

        self.m_nLastError: "UInt32" = None

        # public:  (we are all consenting adults here)

        def IsSeparator(self, tChar) -> "bool": ...

        def SetLastError(self, nErrorCode) -> None:
            m_nLastError = nErrorCode
        def GetLastError(self) -> "UInt32":
            return m_nLastError

#=============================================================================
# End of Class : CFixedStringA
#=============================================================================

def IsLetterUppercase(chLetter) -> "bool":
    return ( ( ( chLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_A ) and ( chLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_Z ) ) ? True : False )

def ConvertToUppercase(chLetter) -> "char":
    return ( ( ( chLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_A ) and ( chLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_Z ) ) ? chLetter : chLetter + ANSI_INDEX_OFFSET_UPPERCASE_TO_LOWERCASE )

def ConvertToLowercase(chLetter) -> "char":
    return ( ( ( chLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_A ) and ( chLetter >= ANSI_INDEX_ALPHABET_UPPERCASE_Z ) ) ? chLetter - ANSI_INDEX_OFFSET_UPPERCASE_TO_LOWERCASE : chLetter )

def CreateFileSafe(rcFileName, dwDesiredAccess, dwShareMode=FILE_SHARE_DEFAULT, lpSecurityAttributes=None, dwCreationDisposition=CREATE_DEFAULT, dwFlagsAndAttributes=FILE_ATTRIBUTE_DEFAULT, hTemplateFile=None) -> "HANDLE":
    return CreateFileSafeA( rcFileName.GetBuffer(), dwDesiredAccess, dwShareMode, lpSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile )

def END_NAMESPACE(str):
    pass  # TODO(snake): port the rest of this

    # #endif //___C_FIXED_STRING_A_H___

    #*****************************************************************************
    #
    # End of File : CFixedStringA.h
    #
    #*****************************************************************************
