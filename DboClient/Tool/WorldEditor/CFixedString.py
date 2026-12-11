# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CFixedString.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CFixedString.cpp` (871 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedString.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CFixedString import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

const TCHAR CFixedString.END_OF_STRING = _T( '\0' )
const UINT CFixedString.SEARCH_FAIL = FIXED_STRING_SEARCH_FAIL


#-----------------------------------------------------------------------------
# Name			: CFixedString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __init__(self):
    m_ptBuffer = None
    m_nLength = 0
    m_nKey = 0

    Assign( None )

    return


#-----------------------------------------------------------------------------
# Name			: CFixedString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __init__(self, lptSourceString):
    m_ptBuffer = None
    m_nLength = 0
    m_nKey = 0

    Assign( lptSourceString )

    return


#-----------------------------------------------------------------------------
# Name			: CFixedString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __init__(self, rcSourceString):
    m_ptBuffer = None
    m_nLength = 0
    m_nKey = 0

    Assign( rcSourceString )

    return


#-----------------------------------------------------------------------------
# Name			: ~CFixedString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __del__(self):
    Assert( m_ptBuffer != None )

    Clear()

    return


#-----------------------------------------------------------------------------
# Name			: Clear
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clear(self) -> None:
    if m_ptBuffer != None:
        DestroyBuffer()
        m_nLength = 0
        m_nKey = 0

    Assert( m_nLength == 0 )

    return


#-----------------------------------------------------------------------------
# Name			: DestroyBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyBuffer(self) -> None:
    if m_nLength > 0:
        del m_ptBuffer

    m_ptBuffer = None

    return


#-----------------------------------------------------------------------------
# Name			: CreateBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateBuffer(self, lptBuffer) -> None:
    if lptBuffer == None:
        m_nLength = 0
    else:
        m_nLength = UINT(_tcslen( lptBuffer ))

    if m_nLength > 0:
        m_ptBuffer = TCHAR[m_nLength + 1]
        Assert( m_ptBuffer != None )

        memcpy( m_ptBuffer, lptBuffer, GetBufferSize() )

        m_ptBuffer[m_nLength] = END_OF_STRING
    else:
        m_ptBuffer = TCHAR(TCHAR(END_OF_STRING))

    return


#-----------------------------------------------------------------------------
# Name			: CreateBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateBuffer(self, rString) -> None:
    m_nLength = rString.GetLength()

    if m_nLength > 0:
        m_ptBuffer = TCHAR[m_nLength + 1]
        Assert( m_ptBuffer != None )

        Assert( rString.GetBuffer() != m_ptBuffer )

        memcpy( m_ptBuffer, rString.GetBuffer(), GetBufferSize() )

        m_ptBuffer[m_nLength] = END_OF_STRING
    else:
        m_ptBuffer = TCHAR(TCHAR(END_OF_STRING))

    return


#-----------------------------------------------------------------------------
# Name			: ExpandBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExpandBuffer(self, lptBuffer) -> None:
    Assert( IsValid() == True )

    nEnpandLength: "UINT" = None

    if lptBuffer != None:
        nEnpandLength = UINT(_tcslen( lptBuffer ))
    else:
        nEnpandLength = 0

    if nEnpandLength == 0:
        return

    lptNewBuffer = TCHAR[m_nLength + nEnpandLength + 1]
    Assert( lptNewBuffer != None )

    if m_nLength > 0:
        memcpy( lptNewBuffer, m_ptBuffer, m_nLength )

    memcpy( &(lptNewBuffer[m_nLength]), lptBuffer, nEnpandLength * len( TCHAR ) )

    DestroyBuffer()

    m_ptBuffer = lptNewBuffer

    m_nLength += nEnpandLength

    m_ptBuffer[m_nLength] = END_OF_STRING

    return


#-----------------------------------------------------------------------------
# Name			: ExpandBuffer
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ExpandBuffer(self, rString) -> None:
    Assert( IsValid() == True )

    if rString.GetLength() == 0:
        return

    nNewLength = m_nLength + rString.GetLength()
    lptNewBuffer = TCHAR[nNewLength + 1]
    Assert( lptNewBuffer != None )

    if m_nLength > 0:
        memcpy( lptNewBuffer, m_ptBuffer, m_nLength )

    memcpy( &(lptNewBuffer[m_nLength]), rString.GetBuffer(), rString.GetBufferSize() )
    lptNewBuffer[nNewLength] = END_OF_STRING

    DestroyBuffer()

    m_ptBuffer = lptNewBuffer

    m_nLength = nNewLength

    return


#-----------------------------------------------------------------------------
# Name			: Assign
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Assign(self, rcSourceString) -> "CFixedString":
    if self == rcSourceString:
        return *self

    Clear()

    CreateBuffer( rcSourceString )

    GenerateKey()

    return *self


#-----------------------------------------------------------------------------
# Name			: Assign
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Assign(self, lptSourceString) -> "CFixedString":
    if lptSourceString != None and m_ptBuffer == lptSourceString:
        return *self

    Clear()

    CreateBuffer( lptSourceString )

    GenerateKey()

    return *self


#-----------------------------------------------------------------------------
# Name			: AssignInteger
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AssignInteger(self, nValue, bHexa) -> "CFixedString":
    Clear()

    szBuffer = [None] * 64  # was TCHAR[64]

    if bHexa == True:
        _stprintf( szBuffer, _T( "0x%08X" ), nValue )
    else:
        _stprintf( szBuffer, _T( "%d" ), nValue )

    return Assign( szBuffer )


#-----------------------------------------------------------------------------
# Name			: AssignFloat
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AssignFloat(self, fValue, nFraction) -> "CFixedString":
    Clear()

    szBuffer = [None] * 64  # was TCHAR[64]

    if nFraction < 0:
        _stprintf( szBuffer, _T( "%f" ), fValue )
    else:
        _stprintf( szBuffer, _T( "%f" ), fValue )

    return Assign( szBuffer )


#-----------------------------------------------------------------------------
# Name			: Append
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Append(self, rcSourceString) -> "CFixedString":
    Assert( IsValid() == True )

    ExpandBuffer( rcSourceString )

    GenerateKey()

    return *self


#-----------------------------------------------------------------------------
# Name			: Append
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Append(self, lptCompareString) -> "CFixedString":
    Assert( IsValid() == True )

    ExpandBuffer( lptCompareString )

    GenerateKey()

    return *self


#-----------------------------------------------------------------------------
# Name			: Clone
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Clone(self) -> "CFixedString":
    pClonedString = CFixedString
    if pClonedString != None:
        pClonedString.Assign( *self )

    return pClonedString


#-----------------------------------------------------------------------------
# Name			: GetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetAt(self, nIndex) -> "TCHAR":
    Assert( IsValid() == True )

    if nIndex > m_nLength:
        return m_ptBuffer[m_nLength]
    else:
        return m_ptBuffer[nIndex]


#-----------------------------------------------------------------------------
# Name			: SetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetAt(self, nIndex, tLetter) -> None:
    Assert( IsValid() == True )

    if nIndex >= m_nLength:
        return

    m_ptBuffer[nIndex] = tLetter

    if tLetter == NULL_CHAR:
        Assert( not _T( "String Length Modified" ) )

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

def FindLetter(self, tLetterToFind) -> "UINT":
    Assert( IsValid() == True )

    if m_nLength == 0:
        return SEARCH_FAIL

    for nIndex in range(0, m_nLength):
        if m_ptBuffer[nIndex] == tLetterToFind:
            return nIndex

    return SEARCH_FAIL


#-----------------------------------------------------------------------------
# Name			: FindLetter
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def FindLetter(self, tLetterToFind, nPositionToBegin, nPositionToEnd) -> "UINT":
    Assert( IsValid() == True )

    if m_nLength == 0 or nPositionToBegin >= m_nLength or nPositionToBegin > nPositionToEnd:
        return SEARCH_FAIL

    if nPositionToEnd >= m_nLength:
        nPositionToEnd = m_nLength - 1

    for nIndex in range(nPositionToBegin, nPositionToEnd + 1):
        if m_ptBuffer[nIndex] == tLetterToFind:
            return nIndex

    return SEARCH_FAIL


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEqual(self, rcCompareString) -> "bool":
    Assert( IsValid() == True )

    if m_nLength != rcCompareString.GetLength():
        return False

    if GetKey() != rcCompareString.GetKey():
        return False

    return not memcmp( m_ptBuffer, rcCompareString.GetBuffer(), GetBufferSize() )


#-----------------------------------------------------------------------------
# Name			: IsEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEqual(self, ptCompareString) -> "bool":
    Assert( IsValid() == True )

    ptBufferString = m_ptBuffer

    while *ptCompareString == *ptBufferString:
        if *ptCompareString == NULL_CHAR:
            return True

        ptCompareString += 1
        ptBufferString += 1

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

    tLetterOfThis: "TCHAR" = None
    tLetterOfParam: "TCHAR" = None

    for nIndex in range(0, m_nLength):
        tLetterOfThis = .ConvertToLowercase( m_ptBuffer[nIndex] )
        tLetterOfParam = .ConvertToLowercase( rcCompareString.GetAtFast( nIndex ) )

        if tLetterOfThis != tLetterOfParam:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: IsEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsEquivalent(self, ptCompareString) -> "bool":
    Assert( IsValid() == True )

    if m_ptBuffer == ptCompareString:
        return True

    if m_ptBuffer == None or ptCompareString == None:
        return False

    ptBufferString = m_ptBuffer

    while .ConvertToLowercase( *ptCompareString ) == .ConvertToLowercase( *ptBufferString ):
        if *ptCompareString == NULL_CHAR:
            return True

        ptCompareString += 1
        ptBufferString += 1

    return False


#-----------------------------------------------------------------------------
# Name			: GenerateKey
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GenerateKey(self) -> None:
    Assert( IsValid() == True )

    m_nKey = 0x00000001

    for nIndex in range(0, m_nLength):
        # #ifdef UNICODE  (preprocessor? i barely know her)
        m_nKey ^= LOBYTE( m_ptBuffer[nIndex] ) ^ HIBYTE( m_ptBuffer[nIndex] )
        # #else
        m_nKey ^= m_ptBuffer[nIndex]
        # #endif
        if m_nKey & 0x80000000:
            m_nKey <<= 1
            m_nKey ^= 0x00000001
        else:
            m_nKey <<= 1

    return


#-----------------------------------------------------------------------------
# Name			: ConvertToUppercase
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ConvertToUppercase(self) -> "UINT":
    Assert( IsValid() == True )

    nCount = 0
    tChar: "TCHAR" = None

    for nIndex in range(0, m_nLength):
        tChar = .ConvertToUppercase( m_ptBuffer[nIndex] )

        if tChar != m_ptBuffer[nIndex]:
            m_ptBuffer[nIndex] = tChar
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

def ConvertToLowercase(self) -> "UINT":
    Assert( IsValid() == True )

    nCount = 0
    tChar: "TCHAR" = None

    for nIndex in range(0, m_nLength):
        tChar = .ConvertToLowercase( m_ptBuffer[nIndex] )

        if tChar != m_ptBuffer[nIndex]:
            m_ptBuffer[nIndex] = tChar
            nCount += 1

    if nCount > 0:
        GenerateKey()

    return nCount


#-----------------------------------------------------------------------------
# Name			: IsValid
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsValid(self) -> "bool":
    if self == None:
        return False

    if m_ptBuffer == None:
        return False

    if _tcslen( m_ptBuffer ) != m_nLength:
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


#*****************************************************************************
#
# End of File : CFixedString.cpp
#
#*****************************************************************************
