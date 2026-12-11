# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringW.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringW.cpp` (1512 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringW.cpp
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

from VersionLog import *  # noqa: F403 (it is fine)

from CFixedStringA import *  # noqa: F403 (it is fine)

from CFixedStringW import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def USE_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Initialize Table
    #-----------------------------------------------------------------------------

    def VERSION(self, _VERSION_MAJOR_, _VERSION_MINOR_, _VERSION_BUILD_, _VERSION_LABEL_) -> "SVersionInfo": ...

const WCHAR CFixedStringW.END_OF_STRING = NTL_W('\0')
const UInt32 CFixedStringW.SEARCH_FAIL = FIXED_STRING_SEARCH_FAIL

const CFixedStringW CFixedStringW.NULLSTRING = CFixedStringW()
CFixedStringW CFixedStringW.SEPARATORS = CFixedStringW( FIXED_STRING_SEPARATORS_DEFAULT_W )

UINT CFixedStringW.CONVERSION_CODE_PAGE = CP_ACP
DWORD CFixedStringW.CONVERSION_FLAGS = MB_ERR_INVALID_CHARS

UInt32 CFixedStringW.m_nLastError = ERROR_SUCCESS


#-----------------------------------------------------------------------------
# Name			: Clear
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clear(self) -> None:
    DestroyBuffer()
    ResetBuffer()

    return


#-----------------------------------------------------------------------------
# Name			: Assign
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Assign(self, rcSourceString) -> None:
    if self == rcSourceString:
        return

    Clear()

    if rcSourceString.GetLength() == 0:
        return

    CreateBuffer( rcSourceString.GetBuffer(), rcSourceString.GetLength() )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Assign
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Assign(self, rcSourceString) -> None:
    Clear()

    if rcSourceString.GetLength() == 0:
        return

    CreateBuffer( rcSourceString.GetBuffer(), rcSourceString.GetLength() )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Assign
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Assign(self, pchSourceString) -> None:
    if m_pchBuffer == pchSourceString:
        return

    Clear()

    if pchSourceString == None:
        return

    nLength = wcslen( pchSourceString )
    if nLength == 0:
        return

    CreateBuffer( pchSourceString, nLength )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Assign
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Assign(self, pchSourceString) -> None:
    Clear()

    if pchSourceString == None:
        return

    nLength = strlen( pchSourceString )
    if nLength == 0:
        return

    CreateBuffer( pchSourceString, nLength )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Append
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Append(self, rcSourceString) -> None:
    if rcSourceString.GetLength() == 0:
        return

    ExpandBuffer( rcSourceString.GetBuffer(), rcSourceString.GetLength() )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Append
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Append(self, rcSourceString) -> None:
    if rcSourceString.GetLength() == 0:
        return

    ExpandBuffer( rcSourceString.GetBuffer(), rcSourceString.GetLength() )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Append
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Append(self, pchCompareString) -> None:
    if pchCompareString == None:
        return

    nLength = wcslen( pchCompareString )

    if nLength == 0:
        return

    ExpandBuffer( pchCompareString, nLength )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Append
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Append(self, pchCompareString) -> None:
    if pchCompareString == None:
        return

    nLength = strlen( pchCompareString )

    if nLength == 0:
        return

    ExpandBuffer( pchCompareString, nLength )

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CFixedStringW":
    pcClonedString = CFixedStringW( *self )
    Assert( pcClonedString != None )

    return pcClonedString


#-----------------------------------------------------------------------------
# Name			: CreateSubString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateSubString(self, nBegin, nEnd) -> "CFixedStringW":
    pcSubString = CFixedStringW

    pcSubString.CreateSubStringFrom( *self, nBegin, nEnd )

    return pcSubString


#-----------------------------------------------------------------------------
# Name			: CreateSubString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateSubStringFrom(self, rcSourceString, nBegin, nEnd) -> None:
    Clear()

    if nBegin > nEnd:
        return

    if nEnd > rcSourceString.GetLength():
        return

    CreateBuffer( &(rcSourceString.GetBuffer()[nBegin]), nEnd + 1 - nBegin )

    return


#-----------------------------------------------------------------------------
# Name			: DestroyBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyBuffer(self) -> None:
    Assert( IsValid() == True )

    if m_nLength != 0:
        del m_pchBuffer

    return


#-----------------------------------------------------------------------------
# Name			: ResetBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ResetBuffer(self) -> None:
    m_pchBuffer = WCHAR(WCHAR(END_OF_STRING))
    m_nLength = 0
    m_nKey = 0

    return


#-----------------------------------------------------------------------------
# Name			: CreateBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateBuffer(self, pchBuffer, nLength) -> None:
    Assert( pchBuffer != None)
    Assert( nLength != 0 )

    m_pchBuffer = WCHAR[nLength + 1]
    Assert( m_pchBuffer != None )

    memcpy( m_pchBuffer, pchBuffer, len( WCHAR ) * nLength )

    m_nLength = nLength
    m_pchBuffer[m_nLength] = END_OF_STRING

    return


#-----------------------------------------------------------------------------
# Name			: CreateBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateBuffer(self, pchBuffer, nLength) -> None:
    Assert( pchBuffer != None )
    Assert( nLength != 0 )

    nLength = MultiByteToWideChar( CP_ACP, CONVERSION_FLAGS, pchBuffer, -1, None, 0 )
    Assert( nLength != 0 )

    m_pchBuffer = WCHAR[nLength]
    Assert( m_pchBuffer != None )

    nLength = MultiByteToWideChar( CP_ACP, CONVERSION_FLAGS, pchBuffer, -1, m_pchBuffer, int(nLength) )
    if nLength == 0:
        SetLastError( .GetLastError() )

        Assert( not "MultiByteToWideChar() First Fail in CFixedStringW::CreateBuffer()" )

        ResetBuffer()

    m_nLength = nLength - 1

    return


#-----------------------------------------------------------------------------
# Name			: ExpandBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExpandBuffer(self, pchBuffer, nExpandLength) -> None:
    Assert( pchBuffer != None )
    Assert( nExpandLength != 0 )

    pchNewBuffer = WCHAR[m_nLength + nExpandLength + 1]
    Assert( pchNewBuffer != None )

    memcpy( pchNewBuffer, m_pchBuffer, GetBufferSize() )
    memcpy( &(pchNewBuffer[m_nLength]), pchBuffer, len( WCHAR ) * nExpandLength )

    DestroyBuffer()

    m_pchBuffer = pchNewBuffer
    m_nLength += nExpandLength
    m_pchBuffer[m_nLength] = END_OF_STRING

    return


#-----------------------------------------------------------------------------
# Name			: ExpandBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExpandBuffer(self, pchBuffer, nExpandLength) -> None:
    Assert( pchBuffer != None )
    Assert( nExpandLength != 0 )

    nExpandLength = MultiByteToWideChar( CP_ACP, CONVERSION_FLAGS, pchBuffer, -1, None, 0 )
    Assert( nExpandLength != 0 )

    pchNewBuffer = WCHAR[m_nLength + nExpandLength]
    Assert( pchNewBuffer != None )

    if m_nLength > 0:
        memcpy( pchNewBuffer, m_pchBuffer, GetBufferSize() )

    nExpandLength = MultiByteToWideChar( CP_ACP, CONVERSION_FLAGS, pchBuffer, -1, &(pchNewBuffer[m_nLength]), int(nExpandLength) )
    if nExpandLength == 0:
        SetLastError( .GetLastError() )

        Assert( not "MultiByteToWideChar() First Fail in CFixedStringW::ExpandBuffer()" )

        del pchNewBuffer
    else:
        DestroyBuffer()

        m_pchBuffer = pchNewBuffer
        m_nLength += nExpandLength - 1

    return


#-----------------------------------------------------------------------------
# Name			: GetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetAt(self, nIndex) -> "WCHAR":
    Assert( IsValid() == True )

    if nIndex > m_nLength:
        return m_pchBuffer[m_nLength]
    else:
        return m_pchBuffer[nIndex]


#-----------------------------------------------------------------------------
# Name			: SetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetAt(self, nIndex, chLetter) -> None:
    Assert( IsValid() == True )

    if nIndex >= m_nLength:
        return

    m_pchBuffer[nIndex] = chLetter

    if chLetter == NULL_CHAR:
        Assert( not NTL_W("String Length Modified") )

        m_nLength = nIndex

    GenerateKey()

    return


#-----------------------------------------------------------------------------
# Name			: FindLetter
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def FindLetter(self, chLetterToFind) -> "size_t":
    Assert( IsValid() == True )

    if m_nLength == 0:
        return SEARCH_FAIL

    for nIndex in range(0, m_nLength):
        if m_pchBuffer[nIndex] == chLetterToFind:
            return nIndex

    return SEARCH_FAIL


#-----------------------------------------------------------------------------
# Name			: FindLetter
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def FindLetter(self, chLetterToFind, nPositionToBegin, nPositionToEnd) -> "size_t":
    Assert( IsValid() == True )

    if m_nLength == 0 or nPositionToBegin >= m_nLength or nPositionToBegin > nPositionToEnd:
        return SEARCH_FAIL

    if nPositionToEnd >= m_nLength:
        nPositionToEnd = m_nLength - 1

    for nIndex in range(nPositionToBegin, nPositionToEnd + 1):
        if m_pchBuffer[nIndex] == chLetterToFind:
            return nIndex

    return SEARCH_FAIL


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

# #ifdef _FAST_COMPARE_  (preprocessor? i barely know her)
def IsEqual(self, rcCompareString) -> "bool":
    # #ifdef _DEBUG_STRING_
    Assert( not memcmp( m_pchBuffer, rcCompareString.GetBuffer(), GetBufferSize() ) == ( GetKey() == rcCompareString.GetKey() ) )
    # #endif //_DEBUG_STRING_

    return ( GetKey() == rcCompareString.GetKey() )
# #else //_FAST_COMPARE_
def IsEqual(self, rcCompareString) -> "bool":
    Assert( IsValid() == True )

    if m_nLength != rcCompareString.GetLength():
        return False

    if GetKey() != rcCompareString.GetKey():
        return False

    return not memcmp( m_pchBuffer, rcCompareString.GetBuffer(), GetBufferSize() )
# #endif //_FAST_COMPARE_


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

# #ifdef _FAST_COMPARE_
def IsEqual(self, rcCompareString) -> "bool":
    CFixedStringW rcConvertedCompareString( rcCompareString )

    # #ifdef _DEBUG_STRING_
    Assert( not memcmp( m_pchBuffer, cCovertedComrareString.GetBuffer(), GetBufferSize() ) == ( GetKey() == cCovertedComrareString.GetKey() ) )
    # #endif //_DEBUG_STRING_

    return ( GetKey() == rcConvertedCompareString.GetKey() )
# #else //_FAST_COMPARE_
def IsEqual(self, rcCompareString) -> "bool":
    Assert( IsValid() == True )

    if m_nLength != rcCompareString.GetLength():
        return False

    CFixedStringA cConvertedCompareString( rcCompareString )

    if GetKey() != cConvertedCompareString.GetKey():
        return False

    return not memcmp( m_pchBuffer, cConvertedCompareString.GetBuffer(), GetBufferSize() )
# #endif //_FAST_COMPARE_


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEqual(self, pchCompareString) -> "bool":
    Assert( IsValid() == True )

    pchBufferString = m_pchBuffer

    while *pchCompareString == *pchBufferString:
        if *pchCompareString == NULL_CHAR:
            return True

        pchCompareString += 1
        pchBufferString += 1

    return False


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEqual(self, rcCompareString, nLength) -> "bool":
    Assert( IsValid() == True )
    Assert( nLength >= 0 )

    for nIndex in range(0, nLength):
        if m_pchBuffer[nIndex] != rcCompareString.GetAtFast( nIndex ):
            return False

        if m_pchBuffer[nIndex] == NULL_CHAR:
            return True

    return True


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEqual(self, rcCompareString, nLength) -> "bool":
    Assert( IsValid() == True )
    Assert( nLength >= 0 )

    if m_nLength != rcCompareString.GetLength():
        return False

    CFixedStringA cCovertedComrareString( rcCompareString )

    return IsEqual( cCovertedComrareString, nLength )


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEqual(self, pchCompareString, nLength) -> "bool":
    Assert( IsValid() == True )
    Assert( nLength >= 0 )

    pchBufferString = m_pchBuffer

    while *pchCompareString == *pchBufferString:
        if *pchCompareString == NULL_CHAR or nLength == 0:
            return True

        pchCompareString += 1
        pchBufferString += 1
        nLength -= 1

    if nLength == 0:
        return True
    else:
        return False


#-----------------------------------------------------------------------------
# Name			: IsEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEquivalent(self, rcCompareString) -> "bool":
    Assert( IsValid() == True )

    if m_nLength != rcCompareString.GetLength():
        return False

    chLetterOfThis: "WCHAR" = None
    chLetterOfParam: "WCHAR" = None

    for nIndex in range(0, m_nLength):
        chLetterOfThis = .ConvertToLowercase( m_pchBuffer[nIndex] )
        chLetterOfParam = .ConvertToLowercase( rcCompareString.GetAtFast( nIndex ) )

        if chLetterOfThis != chLetterOfParam:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: IsEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEquivalent(self, rcCompareString) -> "bool":
    Assert( IsValid() == True )

    if m_nLength != rcCompareString.GetLength():
        return False

    CFixedStringA rcConvertedCompareString( rcCompareString )

    chLetterOfThis: "WCHAR" = None
    chLetterOfParam: "WCHAR" = None

    for nIndex in range(0, m_nLength):
        chLetterOfThis = .ConvertToLowercase( m_pchBuffer[nIndex] )
        chLetterOfParam = .ConvertToLowercase( rcConvertedCompareString.GetAtFast( nIndex ) )

        if chLetterOfThis != chLetterOfParam:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: IsEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEquivalent(self, pchCompareString) -> "bool":
    Assert( IsValid() == True )

    if m_pchBuffer == pchCompareString:
        return True

    if m_pchBuffer == None or pchCompareString == None:
        return False

    pchBufferString = m_pchBuffer

    while .ConvertToLowercase( *pchCompareString ) == .ConvertToLowercase( *pchBufferString ):
        if *pchCompareString == NULL_CHAR:
            return True

        pchCompareString += 1
        pchBufferString += 1

    return False


#-----------------------------------------------------------------------------
# Name			: IsEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEquivalent(self, rcCompareString, nLength) -> "bool":
    Assert( IsValid() == True )

    if m_nLength != rcCompareString.GetLength():
        return False

    chLetterOfThis: "WCHAR" = None
    chLetterOfParam: "WCHAR" = None

    for nIndex in range(0, nLength):
        chLetterOfThis = .ConvertToLowercase( m_pchBuffer[nIndex] )
        chLetterOfParam = .ConvertToLowercase( rcCompareString.GetAtFast( nIndex ) )

        if chLetterOfThis != chLetterOfParam:
            return False

        if m_pchBuffer[nIndex] == NULL_CHAR:
            return True

    return True


#-----------------------------------------------------------------------------
# Name			: IsEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEquivalent(self, rcCompareString, nLength) -> "bool":
    Assert( IsValid() == True )

    if m_nLength != rcCompareString.GetLength():
        return False

    CFixedStringA cCovertedComrareString( rcCompareString )

    return IsEquivalent( cCovertedComrareString, nLength )


#-----------------------------------------------------------------------------
# Name			: IsEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEquivalent(self, pchCompareString, nLength) -> "bool":
    Assert( IsValid() == True )

    if m_pchBuffer == pchCompareString:
        return True

    if m_pchBuffer == None or pchCompareString == None:
        return False

    pchBufferString = m_pchBuffer

    while .ConvertToLowercase( *pchCompareString ) == .ConvertToLowercase( *pchBufferString ):
        if *pchBufferString == NULL_CHAR or nLength == 0:
            return True

        pchCompareString += 1
        pchBufferString += 1
        nLength -= 1

    if nLength == 0:
        return True
    else:
        return False


#-----------------------------------------------------------------------------
# Name			: GenerateKey
# Desc			:
# Privilege	: statuc public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GenerateKey(self, pszBuffer, nLength) -> "UInt32":
    if pszBuffer == None or nLength == 0:
        return 0x00000000

    nKey = UInt32(nLength)
    register UInt32 nTemp
    nRemain = UInt32(nLength) & 3
    nLength >>= 2

    while nLength -= 1 > 0:
        nKey += Get16BitsFromWchar( pszBuffer )
        nTemp = ( Get16BitsFromWchar( pszBuffer + 1 ) << 11 ) ^ nKey
        nKey = ( nKey << 16 ) ^ nTemp
        pszBuffer += 4
        nKey += (nKey >> 11)

    match nRemain:
        case 3:
            nKey += Get16BitsFromWchar( pszBuffer )
            nKey ^= nKey << 16
            nKey ^= pszBuffer[2] << 18
            nKey += nKey >> 11

            break

        case 2:
            nKey += Get16BitsFromWchar( pszBuffer )
            nKey ^= nKey << 11
            nKey += nKey >> 17

            break

        case 1:
            nKey += *pszBuffer
            nKey ^= nKey << 10
            nKey += nKey >> 1

    nKey ^= nKey << 3
    nKey += nKey >> 5
    nKey ^= nKey << 4
    nKey += nKey >> 17
    nKey ^= nKey << 25
    nKey += nKey >> 6

    return nKey


#-----------------------------------------------------------------------------
# Name			: ConvertToUppercase
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertToUppercase(self) -> "size_t":
    Assert( IsValid() == True )

    nCount = 0
    chLetter: "WCHAR" = None

    for nIndex in range(0, m_nLength):
        chLetter = .ConvertToUppercase( m_pchBuffer[nIndex] )

        if chLetter != m_pchBuffer[nIndex]:
            m_pchBuffer[nIndex] = chLetter
            nCount += 1

    if nCount > 0:
        GenerateKey()

    return nCount


#-----------------------------------------------------------------------------
# Name			: ConvertToLowercase
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertToLowercase(self) -> "size_t":
    Assert( IsValid() == True )

    nCount = 0
    chLetter: "WCHAR" = None

    for nIndex in range(0, m_nLength):
        chLetter = .ConvertToLowercase( m_pchBuffer[nIndex] )

        if chLetter != m_pchBuffer[nIndex]:
            m_pchBuffer[nIndex] = chLetter
            nCount += 1

    if nCount > 0:
        GenerateKey()

    return nCount


#-----------------------------------------------------------------------------
# Name			: ConvertToInt32
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertToInt32(self) -> "Int32":
    Assert( IsValid() == True )

    bPositive: "bool" = None
    nPosition: "UInt32" = None

    if m_nLength > 1 and m_pchBuffer[0] == '0':
        bPositive = True
        nPosition = 1
    elif m_nLength > 2 and m_pchBuffer[1] == '0':
        if m_pchBuffer[0] == '+':
            bPositive = True
        elif m_pchBuffer[0] == '-':
            bPositive = False
        else:
            return _wtoi( m_pchBuffer )

        nPosition = 2
    else:
        return _wtoi( m_pchBuffer )

    match m_pchBuffer[1]:
        case 'x':
            case 'X':
                return ConvertHexToInt32( bPositive, nPosition += 1 )

        case 'b':
            case 'B':
                return ConvertBinToInt32( bPositive, nPosition += 1 )

        case '0':
            case '1':
                case '2':
                    case '3':
                        case '4':
                            case '5':
                                case '6':
                                    case '7':
                                        return ConvertOctToInt32( bPositive, nPosition += 1 )

        case _:
            return _wtoi( m_pchBuffer )


#-----------------------------------------------------------------------------
# Name			: ConvertBinToInt32
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertBinToInt32(self, bPositive, nPosition) -> "Int32":
    nResultValue = 0
    chLetter: "WCHAR" = None

    while nPosition < m_nLength:
        chLetter = m_pchBuffer[nPosition]

        nResultValue <<= 1

        if chLetter == NTL_W('1'):
            nResultValue += 1
        elif chLetter != NTL_W('0'):
            return 0

        nPosition += 1

    if bPositive == True:
        return nResultValue
    else:
        return -nResultValue


#-----------------------------------------------------------------------------
# Name			: ConvertOctToInt32
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertOctToInt32(self, bPositive, nPosition) -> "Int32":
    nResultValue = 0
    chLetter: "WCHAR" = None

    while nPosition < m_nLength:
        chLetter = m_pchBuffer[nPosition]

        if ( chLetter >= NTL_W('0') ) and ( chLetter <= NTL_W('7') ):
            nResultValue = ( nResultValue << 3 ) + ( chLetter - NTL_W('0') )
        else:
            return 0

        nPosition += 1

    if bPositive == True:
        return nResultValue
    else:
        return -nResultValue


#-----------------------------------------------------------------------------
# Name			: ConvertHexToInt32
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertHexToInt32(self, bPositive, nPosition) -> "Int32":
    nResultValue = 0
    chLetter: "WCHAR" = None

    while nPosition < m_nLength:
        chLetter = m_pchBuffer[nPosition]

        if ( chLetter >= NTL_W('0') ) and ( chLetter <= NTL_W('9') ):
            nResultValue = ( nResultValue << 4 ) + ( chLetter - NTL_W('0') )
        elif ( chLetter >= NTL_W('A') ) and ( chLetter <= NTL_W('F') ):
            nResultValue = ( nResultValue << 4 ) + ( chLetter - NTL_W('A') ) + 10
        elif ( chLetter >= NTL_W('a') ) and ( chLetter <= NTL_W('f') ):
            nResultValue = ( nResultValue << 4 ) + ( chLetter - NTL_W('a') ) + 10
        else:
            return 0

        nPosition += 1

    if bPositive == True:
        return nResultValue
    else:
        return -nResultValue


#-----------------------------------------------------------------------------
# Name			: ConvertToLowercase
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertToFloat32(self) -> "Float32":
    Assert( IsValid() == True )

    return Float32(_wtof( m_pchBuffer ))


#-----------------------------------------------------------------------------
# Name			: IsValid
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsValid(self) -> "bool":
    if self == None:
        Assert( not "this == NULL" )

        return False

    if m_pchBuffer == None:
        Assert( not "m_pchBuffer == NULL" )

        return False

    if wcslen( m_pchBuffer ) != m_nLength:
        Assert( not "wcslen( m_pchBuffer ) != m_nLength" )

        return False

    return True


#-----------------------------------------------------------------------------
# Name			: ReportState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportState(self) -> "bool":
    return IsValid()


#-----------------------------------------------------------------------------
# Name			: IsSeparator
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsSeparator(self, chLetter) -> "bool":
    for nIndex in range(0, SEPARATORS.GetLength()):
        if SEPARATORS.GetAt( nIndex ) == chLetter:
            return True

    return False


#*****************************************************************************
#
# End of File : CFixedStringW.cpp
#
#*****************************************************************************
